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
uses to find the index's copy inside that list.

This tool never boots the world and never writes anything. It loads the
object indexes the same way ``db.boot_db`` does -- ``read_tables.
read_tables()`` then ``area_loader_json.load_areas_json()`` -- which only
parses the area JSON into ``instance.item_templates``; it skips every
other boot step (``fix_exits``, ``area_update``, ``update.
instance_number_save``, ...), so nothing is reset, reinstanced or saved to
disk. Each pfile object file is opened read-only with plain ``json.load``
(no ``object_hook``), so no live object, and no instance id, is ever
created for it.

That index load always runs in its own, short-lived child process (see
`scan`), never inside the caller's own process. ``area_loader_json.
load_areas_json`` is meant to run once per process: a second call re-adds
every reset to ``template.reset_num`` and re-instances every room, which
corrupts counts other tests depend on (tests/test_area_loader_json.py's
own docstring says the same, and isolates the same way, for the same
reason). A caller that already booted the world once -- the repo's
session-scoped ``booted_world`` pytest fixture -- must never see this
tool call ``load_areas_json`` again in that same process; a bare `uv run
python -m tools.pfile_scan` has no such fixture, but still isolates, so
the tool behaves the same way either way.

Usage::

    uv run python -m tools.pfile_scan <player_dir>
"""
import argparse
import json
import subprocess
import sys
from pathlib import Path

_REPO_ROOT = Path(__file__).resolve().parent.parent
_WORKER_FLAG = "--worker"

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


def _load_indexes():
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


def _ed_keyword(entry):
    """A saved extra-description entry's keyword: a raw JSON dict for a
    pfile's list, or a live ``ExtraDescrData`` for the index's."""
    if isinstance(entry, dict):
        return entry.get(_ED_KEY, {}).get("keyword", "")
    return entry.keyword


def _no_text(_entry):
    """Always "equal": feeding this to ``split_index_tail`` as its `text`
    argument makes it decide purely by keyword (its "keyword rule"), never
    by the text-equality half of its check. That is exactly the line the
    three sections draw: Case 1 (own entries before a matching-keyword
    tail) and the clean, unlisted case both have a keyword-matching tail,
    whether or not the tail's text still matches the index -- only Case
    1's is preceded by own entries."""
    return ""


def _read_item_file(path):
    """The Items object inside one pfile object file, or None when the
    file does not hold one. Plain ``json.load``: no ``object_hook``, so no
    live object is built and nothing is instanced."""
    with path.open("r") as fp:
        raw = json.load(fp)
    if not isinstance(raw, dict):
        return None
    return raw.get(_ITEMS_KEY)


def _scan_in_this_process(player_dir):
    """The real scan: loads the real indexes and classifies every
    unmarked object file under `player_dir`. Called only from inside the
    isolated worker subprocess `scan` starts (see the module docstring),
    never from a caller's own process."""
    templates = _load_indexes()
    from rom24 import handler_item

    sections = {title: [] for title in SECTION_TITLES}
    root = Path(player_dir)
    for path in sorted(root.rglob("*-item.json")):
        item = _read_item_file(path)
        if item is None or "ed_own_only" in item:
            continue
        vnum = item.get("vnum")
        template = templates.get(vnum)
        if template is None:
            continue
        index_entries = template.extra_descr
        entries = item.get("extra_descr") or []
        rel = path.relative_to(root).as_posix()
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
    return sections


def scan(player_dir):
    """The three sections, each a list of (relative path, vnum, reason),
    for every unmarked object file under `player_dir`.

    Runs the real scan (`_scan_in_this_process`) in a fresh child
    process, never in this one -- see the module docstring for why.
    Nothing is written in either process; the child's stdout is the only
    channel back, as a line of JSON."""
    proc = subprocess.run(
        [sys.executable, "-m", "tools.pfile_scan", _WORKER_FLAG, str(player_dir)],
        cwd=str(_REPO_ROOT),
        capture_output=True,
        text=True,
    )
    if proc.returncode != 0:
        raise RuntimeError(
            "tools.pfile_scan worker failed (exit %d):\n%s" % (proc.returncode, proc.stderr)
        )
    raw = json.loads(proc.stdout)
    return {title: [tuple(row) for row in raw[title]] for title in SECTION_TITLES}


def _print_report(sections, out):
    total = 0
    for title in SECTION_TITLES:
        print(title, file=out)
        for rel, vnum, reason in sections[title]:
            print("%s  vnum %s  %s" % (rel, vnum, reason), file=out)
            total += 1
        print(file=out)
    print("%d object file(s) flagged" % total, file=out)
    return total


def main(argv=None):
    parser = argparse.ArgumentParser(
        prog="python -m tools.pfile_scan",
        description=__doc__.splitlines()[0],
    )
    parser.add_argument("player_dir", help="a copy of the players volume (read-only)")
    parser.add_argument(_WORKER_FLAG, action="store_true", help=argparse.SUPPRESS)
    args = parser.parse_args(argv)
    if args.worker:
        # Inside the isolated child process `scan` started: do the real
        # work in-process (safe here -- this process loads the indexes
        # once and then exits) and hand the sections back as one line of
        # JSON, the only thing the parent process reads.
        sections = _scan_in_this_process(args.player_dir)
        json.dump(sections, sys.stdout)
        return 0
    sections = scan(args.player_dir)
    _print_report(sections, sys.stdout)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
