"""A read-only scan for stale extra descriptions in pfiles.

Parity wave 5, Task 8 (backlog Data 1). Before wave 4, every port version
saved, with each carried object, a copy of its area index's extra
descriptions at the end of the object's list. Wave 4's save keeps only an
object's own entries and marks the file ``"ed_own_only": true``
(``handler_item._drop_index_fields``). A load of a marked file always adds
the index's current list back (``Items._read_from_pfile``), so marked
files are never at risk. An *unmarked* file is at risk when an area change
to extra-description keywords leaves its saved list unable to agree with
``handler_item.split_index_tail``'s keyword rule, the same rule the load
uses to find the index's copy inside that list. The load reads
``"ed_own_only"``'s *value* (``self.__dict__.pop("ed_own_only", False)``,
``if ed_own_only:``), not just whether the key is present, and only when
it sits inside the pfile's ``"__class__/rom24.handler_item.Items"``
object -- a marker anywhere else is ignored. The scan does the same.

This tool reads the live area indexes from the checkout it is run from
(its own ``src/areas``), so run it from a checkout of the build you are
about to deploy. It never boots the world. It writes nothing anywhere,
outside one temporary directory it makes and deletes itself, and it
touches no directory or file in the checkout or in the scanned copy
either way -- a fresh, read-only or stripped-down checkout included --
even when the caller's own environment already points
``PYROM_PLAYER_DIR``, ``PYROM_WORLD_DIR``, ``PYROM_SYSTEM_DIR`` or
``HOME`` at something real (fix round 1, task review Important 1; fix
round 2 closed the rest of it, ``PYROM_DOC_DIR`` and ``PYROM_AREA_DIR``
-- see `scan`).

It loads the object indexes the same way ``db.boot_db`` does --
``read_tables.read_tables()`` then ``area_loader_json.load_areas_json()``
-- which only parses the area JSON into ``instance.item_templates``; it
skips every other boot step (``fix_exits``, ``area_update``, ``update.
instance_number_save``, ...), so nothing is reset, reinstanced or saved.
Each pfile object file is opened read-only with plain ``json.load`` (no
``object_hook``), so no live object, and no instance id, is ever created
for it.

That index load always runs in its own, short-lived child process (see
`scan`), never inside the caller's own process. ``area_loader_json.
load_areas_json`` is meant to run once per process: a second call re-adds
every reset to ``template.reset_num`` and re-instances every room, which
corrupts counts other tests depend on (tests/test_area_loader_json.py's
own docstring says the same, and isolates the same way, for the same
reason). A caller that already booted the world once -- the repo's
session-scoped ``booted_world`` pytest fixture -- must never see this
tool call ``load_areas_json`` again in that same process; a bare `uv run
python tools/pfile_scan.py` has no such fixture, but still isolates, so
the tool behaves the same way either way.

A path that is not an existing directory is an argparse error (exit 2),
never a silent, falsely-clean report. Every object file under the given
directory is either classified (and flagged, in one of the three
sections, or not) or counted as skipped, with its reason named --
"no Items object" (the file does not hold a
"__class__/rom24.handler_item.Items" object at all) or "no index for vnum
V" (no area ships that vnum; the load itself drops such an object for
good -- handler_item.py's ``_read_from_pfile``, "BUG: Fread_obj: bad
vnum"). Nothing is silently dropped.

Usage, with an interpreter that already has the project's packages
(DEPLOYMENT.md section 11 says why not ``uv run``). Run it as a plain
script, from any directory; it needs no environment variable::

    <python> tools/pfile_scan.py <player_dir>

Tests 17 (wave 6): the scan writes no bytecode into the checkout. Run as
a script, it sets ``sys.dont_write_bytecode`` (under ``__main__`` only,
so importing this module, as the tests do, changes nothing in the
importer), and the child process gets ``PYTHONDONTWRITEBYTECODE=1``.
Each of the two keeps the checkout clean without the other.
The script puts its own checkout's ``src`` on the worker's import path,
so a plain script run reads this checkout's code, never another install's.
"""

from __future__ import annotations

import argparse
import json
import os
import subprocess
import sys
import tempfile
from pathlib import Path
from typing import TYPE_CHECKING, cast

if TYPE_CHECKING:
    from collections.abc import Mapping, Sequence
    from typing import IO, Any, TypedDict

    from rom24.handler_item import Items
    from rom24.world_classes import ExtraDescrData

    # The JSON of one pfile object file is free-form; `Any` is its value type.
    type Item = dict[str, Any]
    type Row = tuple[str, int, str]

    class ScanResult(TypedDict):
        sections: dict[str, list[Row]]
        read: int
        skipped: list[tuple[str, str]]

_REPO_ROOT = Path(__file__).resolve().parent.parent
_WORKER_FLAG = "--worker"
_RESULT_FLAG = "--result-file"

# Every `rom24` import below is deferred into the functions that need it,
# as tools/stock_audit/audit_areas.py's load_port_tables/load_port also do.
# rom24.handler_item sits in a circular import chain with rom24.environment,
# rom24.handler_room and others; importing it cold, before init_monitoring()
# has pulled those modules in its own order, raises AttributeError on a
# partially initialized module. The worker subprocess is the first thing
# to import rom24 at all, so it must defer, the same way audit_areas.py
# does.

_ITEMS_KEY = "__class__/rom24.handler_item.Items"
_ED_KEY = "__class__/rom24.world_classes.ExtraDescrData"

OWN_BEFORE_COPY = "OWN ENTRIES BEFORE A COPY"
NO_COPY_AT_END = "NO INDEX COPY AT THE END"
INDEX_HAS_NONE = "INDEX HAS NONE"
SECTION_TITLES = (OWN_BEFORE_COPY, NO_COPY_AT_END, INDEX_HAS_NONE)

_OWN_BEFORE_COPY_REASON = "entries come before a tail whose keywords match the index's"
_NO_COPY_AT_END_REASON = "the list does not end in the index's current keywords"
_INDEX_HAS_NONE_REASON = "the index has no extra descriptions but the list is not empty"
_NO_ITEMS_OBJECT_REASON = "no Items object"
_NO_INDEX_REASON_FMT = "no index for vnum %s"


def _existing_dir(value: str) -> Path:
    """An argparse `type`: the given path, resolved against the caller's
    own cwd (never the worker subprocess's, which always runs with
    cwd=_REPO_ROOT -- see `scan`). A path that does not exist, or is not
    a directory, is an argparse error (exit 2), not a silent, falsely-
    clean report (fix round 1, task review Important 2)."""
    path = Path(value).expanduser().resolve()
    if not path.is_dir():
        raise argparse.ArgumentTypeError("%s is not an existing directory" % value)
    return path


def _load_indexes() -> Mapping[int, Items]:
    """Populate ``instance.item_templates`` the way ``db.boot_db`` does,
    without the rest of the boot (stock_audit/audit_areas.py's
    ``load_port_tables`` + ``area_loader_json.load_areas_json()`` is the
    same read-only pattern). Nothing here writes a file."""
    from rom24.hotfix import init_monitoring

    init_monitoring()
    from rom24.database.read import read_tables

    read_tables.read_tables()
    from rom24 import area_loader_json, instance

    area_loader_json.load_areas_json()
    return instance.item_templates


def _ed_keyword(entry: Item | ExtraDescrData) -> str:
    """A saved extra-description entry's keyword: a raw JSON dict for a
    pfile's list, or a live ``ExtraDescrData`` for the index's."""
    if isinstance(entry, dict):
        # A pfile list holds raw JSON, so the keyword is a str there (Any to ty).
        return cast("str", entry.get(_ED_KEY, {}).get("keyword", ""))
    return entry.keyword


def _no_text(_entry: Item | ExtraDescrData) -> str:
    """Always "equal": feeding this to ``split_index_tail`` as its `text`
    argument makes it decide purely by keyword (its "keyword rule"), never
    by the text-equality half of its check. That is exactly the line the
    three sections draw: Case 1 (own entries before a matching-keyword
    tail) and the clean, unlisted case both have a keyword-matching tail,
    whether or not the tail's text still matches the index -- only Case
    1's is preceded by own entries."""
    return ""


def _is_marked(item: Item) -> bool:
    """Whether the load treats this Items object as already holding just
    its own entries. ``Items._read_from_pfile`` pops ``"ed_own_only"``
    and reads its *value* (handler_item.py:1092 and :1148: ``ed_own_only =
    self.__dict__.pop("ed_own_only", False)``, then ``if ed_own_only:``).
    So ``"ed_own_only": false`` is unmarked, the same as the key being
    absent (fix round 1, task review, folded item 1)."""
    return bool(item.get("ed_own_only", False))


def _read_item_file(path: Path) -> Item | None:
    """The Items object inside one pfile object file, or None when the
    file does not hold one. Plain ``json.load``: no ``object_hook``, so no
    live object is built and nothing is instanced."""
    with path.open("r") as fp:
        raw = json.load(fp)
    if not isinstance(raw, dict):
        return None
    return raw.get(_ITEMS_KEY)


def _scan_in_this_process(player_dir: str | Path) -> ScanResult:
    """The real scan: loads the real indexes and classifies every object
    file under `player_dir`. Called only from inside the isolated worker
    subprocess `scan` starts (see the module docstring), never from a
    caller's own process.

    Returns ``{"sections": {...}, "read": N, "skipped": [(path, reason),
    ...]}``. A file the scan could not classify at all -- no Items
    object, or no index for its vnum -- is never silently dropped: it is
    named in "skipped", with its reason, and left out of "read"."""
    templates = _load_indexes()
    from rom24 import handler_item

    sections = {title: [] for title in SECTION_TITLES}
    skipped = []
    read_count = 0
    root = Path(player_dir)
    for path in sorted(root.rglob("*-item.json")):
        rel = path.relative_to(root).as_posix()
        item = _read_item_file(path)
        if item is None:
            skipped.append((rel, _NO_ITEMS_OBJECT_REASON))
            continue
        vnum = item.get("vnum")
        template = templates.get(vnum)
        if template is None:
            skipped.append((rel, _NO_INDEX_REASON_FMT % vnum))
            continue
        read_count += 1
        if _is_marked(item):
            continue
        index_entries = template.extra_descr
        entries = item.get("extra_descr") or []
        if not index_entries:
            if entries:
                sections[INDEX_HAS_NONE].append((rel, vnum, _INDEX_HAS_NONE_REASON))
            continue
        own, tail = handler_item.split_index_tail(
            entries, index_entries, key=_ed_keyword, text=_no_text
        )
        if tail:
            if own:
                sections[OWN_BEFORE_COPY].append((rel, vnum, _OWN_BEFORE_COPY_REASON))
            # else: the list is only the index's current tail -- the
            # common, healthy case. Not listed.
        elif entries:
            sections[NO_COPY_AT_END].append((rel, vnum, _NO_COPY_AT_END_REASON))
    return {"sections": sections, "read": read_count, "skipped": skipped}


def scan(player_dir: str | Path) -> ScanResult:
    """The scan result (see `_scan_in_this_process`) for every object
    file under `player_dir`.

    Runs the real scan in a fresh child process, never in this one (see
    the module docstring for why `load_areas_json` itself must not run
    twice in one process). The child writes its JSON answer to a file in
    the scratch directory below, never to stdout, so anything the import
    chain prints cannot corrupt it (Tests 14). A child that exits 0
    without leaving a readable answer is an error, never an all-clear.

    Fix round 1 (task review Important 1): the child runs with a
    throwaway ``HOME``, inside a fresh ``tempfile.TemporaryDirectory``,
    and ``PYROM_PLAYER_DIR``/``PYROM_WORLD_DIR``/``PYROM_SYSTEM_DIR``
    pointed into that same directory -- overriding whatever the caller's
    own environment already set them to, real live paths included. Left
    alone, importing ``rom24`` makes ``~/.rom24`` and starts a
    ``RotatingFileHandler`` on ``~/.rom24/info.log`` and ``error.log``
    (``rom24/__init__.py``), and ``rom24.settings`` makes ``~/rom24``
    (``BASE_DIR``) and, when they are not already there, the world,
    player, system, doc and (legacy) area directories (``settings.py``,
    about lines 61-85). Run as the live server's own user, with no
    override, that is the live server's own log files and, if a
    players-volume path in the environment is not yet mounted, a fresh
    empty directory at the real path -- exactly the false all-clear this
    fix round also closes (Important 2). Run from a fresh checkout or a
    read-only one -- a real deploy, which is what DEPLOYMENT.md tells the
    owner to scan from -- ``src/data/docs`` and ``src/data/system`` are
    not tracked by every checkout (fix round 2, task review), so without
    an override ``os.makedirs`` either creates a real, untracked
    directory inside that checkout, or, if it cannot write there, crashes
    the scan outright. Every one of those is pointed into this function's
    own scratch directory instead: ``PYROM_WORLD_DIR``,
    ``PYROM_PLAYER_DIR``, ``PYROM_SYSTEM_DIR``, ``PYROM_DOC_DIR`` and
    ``PYROM_AREA_DIR``. ``PYROM_AREAS_DIR`` and ``PYROM_PACKS_DIR`` are
    pinned to this checkout's own ``src/areas`` and ``src/packs``
    instead, so the scan always reads the areas of the checkout it runs
    from, never some other path an inherited environment variable names.
    ``PYTHONDONTWRITEBYTECODE=1`` keeps the child from writing a stray
    ``.pyc`` into the checkout, too. The whole directory -- everything
    the child wrote -- is deleted when this function returns."""
    with tempfile.TemporaryDirectory(prefix="pfile_scan_home_") as scratch:
        env = dict(os.environ)
        env["HOME"] = scratch
        env["PYROM_WORLD_DIR"] = os.path.join(scratch, "world")
        env["PYROM_PLAYER_DIR"] = os.path.join(scratch, "players")
        env["PYROM_SYSTEM_DIR"] = os.path.join(scratch, "system")
        env["PYROM_DOC_DIR"] = os.path.join(scratch, "docs")
        env["PYROM_AREA_DIR"] = os.path.join(scratch, "area")
        env["PYROM_AREAS_DIR"] = str(_REPO_ROOT / "src" / "areas")
        env["PYROM_PACKS_DIR"] = str(_REPO_ROOT / "src" / "packs")
        env["PYTHONDONTWRITEBYTECODE"] = "1"
        result_path = os.path.join(scratch, "result.json")
        proc = subprocess.run(
            [
                sys.executable,
                str(Path(__file__).resolve()),
                _WORKER_FLAG,
                _RESULT_FLAG,
                result_path,
                str(player_dir),
            ],
            cwd=str(_REPO_ROOT),
            env=env,
            capture_output=True,
            text=True,
        )
        if proc.returncode != 0:
            raise RuntimeError(
                "pfile_scan worker failed (exit %d):\n%s" % (proc.returncode, proc.stderr)
            )
        try:
            with open(result_path, "r") as fp:
                raw = json.load(fp)
        except (OSError, ValueError) as exc:
            raise RuntimeError(
                "pfile_scan worker left no readable answer (%s):\n%s" % (exc, proc.stderr)
            ) from exc
    sections = {
        title: [tuple(row) for row in raw["sections"][title]] for title in SECTION_TITLES
    }
    skipped = [tuple(row) for row in raw["skipped"]]
    return {"sections": sections, "read": raw["read"], "skipped": skipped}


def _print_report(result: ScanResult, out: IO[str]) -> int:
    sections = result["sections"]
    total_flagged = 0
    for title in SECTION_TITLES:
        print(title, file=out)
        for rel, vnum, reason in sections[title]:
            print("%s  vnum %s  %s" % (rel, vnum, reason), file=out)
            total_flagged += 1
        print(file=out)
    print(
        "%d object file(s) read, %d skipped" % (result["read"], len(result["skipped"])),
        file=out,
    )
    for rel, reason in result["skipped"]:
        print("%s  %s" % (rel, reason), file=out)
    print(file=out)
    print("%d object file(s) flagged" % total_flagged, file=out)
    return total_flagged


def main(argv: Sequence[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="python tools/pfile_scan.py",
        description=__doc__.splitlines()[0],
    )
    parser.add_argument(
        "player_dir",
        type=_existing_dir,
        help="a copy of the players volume (read-only)",
    )
    parser.add_argument(_WORKER_FLAG, action="store_true", help=argparse.SUPPRESS)
    parser.add_argument(_RESULT_FLAG, default=None, help=argparse.SUPPRESS)
    args = parser.parse_args(argv)
    if args.worker:
        # Inside the isolated child process `scan` started: do the real
        # work in-process (safe here -- this process loads the indexes
        # once and then exits) and hand the result back in the file the
        # parent named, the only thing the parent process reads.
        if not args.result_file:
            parser.error("%s needs %s" % (_WORKER_FLAG, _RESULT_FLAG))
        # A plain script run has only tools/ on its path: use this
        # checkout's own src, whatever else is installed.
        sys.path.insert(0, str(_REPO_ROOT / "src"))
        result = _scan_in_this_process(args.player_dir)
        with open(args.result_file, "w") as fp:
            json.dump(result, fp)
        return 0
    result = scan(str(args.player_dir))
    _print_report(result, sys.stdout)
    return 0


if __name__ == "__main__":
    sys.dont_write_bytecode = True  # a script run only: an import of this module must not change it
    raise SystemExit(main())
