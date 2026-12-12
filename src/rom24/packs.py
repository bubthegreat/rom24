"""Content-pack discovery and load ordering.

A pack is a directory under ``settings.PACKS_DIR`` containing a ``pack.json``
manifest. Packs contribute static game tables (races, classes, skills, ...) and
declare the code directories that self-register commands/spells. This module
finds packs and orders them so every pack loads after the packs it depends on.
"""
from __future__ import annotations

import importlib
import json
import logging
import os
from typing import TYPE_CHECKING, override

import jsonschema

from rom24 import boundary, flags, registry, settings

if TYPE_CHECKING:
    from collections.abc import Iterable

logger = logging.getLogger(__name__)

# Schema for a pack.json manifest. Extra keys are allowed (forward-compatible).
MANIFEST_SCHEMA = {
    "type": "object",
    "required": ["name", "version"],
    "properties": {
        "name": {"type": "string", "minLength": 1},
        "version": {"type": "string", "minLength": 1},
        "depends": {"type": "array", "items": {"type": "string"}},
        "data_dir": {"type": "string"},
        "code_dirs": {"type": "array", "items": {"type": "string"}},
        "provides": {"type": "array", "items": {"type": "string"}},
        "replaces": {"type": "array", "items": {"type": "string"}},
        "_comment": {"type": "string"},
    },
    "additionalProperties": True,
}


class Pack:
    name: str
    path: str  # the pack's directory
    version: str
    depends: list[str]  # the names of the packs it loads after
    data_dir: str  # where its <table>.json files are
    code_dirs: list[str]  # its code directories, relative to path
    # The whole sets it replaces, so that nothing of an earlier pack's is
    # left: a table's name ("race_table"), "areas", or "commands" or "skills"
    # (then only the names in its command_order.json or skill_order.json).
    replaces: set[str]
    areas: str  # its folder of area folders

    def __init__(
        self,
        name: str,
        path: str,
        version: str = "0.0.0",
        depends: Iterable[str] | None = None,
        data_dir: str = ".",
        code_dirs: Iterable[str] | None = None,
        replaces: Iterable[str] | None = None,
    ) -> None:
        self.name = name
        self.path = path
        self.version = version
        self.depends = list(depends or [])
        self.data_dir = os.path.normpath(os.path.join(path, data_dir))
        self.code_dirs = list(code_dirs or [])
        self.replaces = set(replaces or [])
        self.areas = settings.AREAS_DIR if name == "core" else os.path.join(path, "areas")

    @override
    def __repr__(self) -> str:
        return "Pack(%s @ %s)" % (self.name, self.path)


def _load_manifest(pack_dir: str) -> Pack | None:
    manifest_path = os.path.join(pack_dir, "pack.json")
    if not os.path.isfile(manifest_path):
        return None
    try:
        with open(manifest_path, "r") as fp:
            data = json.load(fp)
    except (ValueError, OSError) as exc:
        logger.error("Skipping pack '%s': bad manifest: %s", pack_dir, exc)
        return None
    try:
        jsonschema.validate(data, MANIFEST_SCHEMA)
    except jsonschema.ValidationError as exc:
        field = "/".join(str(p) for p in exc.absolute_path) or "(root)"
        logger.error(
            "Skipping pack '%s': manifest invalid at %s: %s", manifest_path, field, exc.message
        )
        return None
    name = data.get("name")
    return Pack(
        name=name,
        path=pack_dir,
        version=data.get("version", "0.0.0"),
        depends=data.get("depends", []),
        data_dir=data.get("data_dir", "."),
        code_dirs=data.get("code_dirs", []),
        replaces=data.get("replaces", []),
    )


def discover_packs(packs_root: str | None = None) -> list[Pack]:
    if packs_root is None:
        packs_root = settings.PACKS_DIR
    found: list[Pack] = []
    if not os.path.isdir(packs_root):
        logger.warning("Packs root does not exist: %s", packs_root)
        return found
    for name in sorted(os.listdir(packs_root)):
        pack_dir = os.path.join(packs_root, name)
        if not os.path.isdir(pack_dir):
            continue
        pack = _load_manifest(pack_dir)
        if pack is not None:
            found.append(pack)
    return found


def resolve_load_order(packs: list[Pack]) -> list[Pack]:
    by_name = {p.name: p for p in packs}
    ordered: list[Pack] = []
    done: set[str] = set()
    visiting: set[str] = set()

    def visit(pack: Pack, chain: list[str]) -> None:
        if pack.name in done:
            return
        if pack.name in visiting:
            raise ValueError("Pack dependency cycle: %s" % " -> ".join(chain + [pack.name]))
        visiting.add(pack.name)
        for dep in pack.depends:
            dep_pack = by_name.get(dep)
            if dep_pack is None:
                raise ValueError("Pack %r needs pack %r, and there is none" % (pack.name, dep))
            visit(dep_pack, chain + [pack.name])
        visiting.discard(pack.name)
        done.add(pack.name)
        ordered.append(pack)

    for pack in sorted(packs, key=lambda p: p.name):
        visit(pack, [])
    return ordered


def active() -> list[Pack]:
    """The packs that are on (settings.PACKS) and what they depend on, in load
    order. ValueError for a pack nobody has, or one that cannot replace what it
    says it does."""
    from rom24.database.tracker import tables

    found = {pack.name: pack for pack in discover_packs()}
    chosen: dict[str, Pack] = {}
    todo = list(settings.PACKS)
    for name in todo:
        if name not in found:
            raise ValueError("there is no pack %r in %s (PYROM_PACKS names it, or a pack's depends)" % (name, settings.PACKS_DIR))
        if name not in chosen:
            chosen[name] = found[name]
            todo += found[name].depends
    whole = {"areas", "commands", "skills"} | {tok.name for tok in tables}
    for pack in chosen.values():
        if unknown := pack.replaces - whole:
            raise ValueError("pack %r replaces %s, which is no set" % (pack.name, ", ".join(sorted(unknown))))
        for word, file in ORDER_FILES.items():
            if word in pack.replaces and not os.path.isfile(os.path.join(pack.data_dir, file)):
                raise ValueError("pack %r replaces the %s, so it needs a %s" % (pack.name, word, file))
    return resolve_load_order(list(chosen.values()))


ORDER_FILES = {"commands": "command_order.json", "skills": "skill_order.json"}


def read_order(word: str, locs: list[str]) -> dict[str, int] | None:
    """Each name's place in the order file of the last folder that has one."""
    for loc in reversed(locs):
        path = os.path.join(loc, ORDER_FILES[word])
        if os.path.isfile(path):
            with open(path, encoding="utf-8") as fp:
                names = json.load(fp)
            if not isinstance(names, list) or not all(isinstance(name, str) for name in names) or len(set(names)) != len(names):
                raise ValueError("%s: expected a list of different names" % path)
            return {name: place for place, name in enumerate(names)}
    return None


def load_code(directory: str, owner: str) -> None:
    """Load every .py file of a folder but _*.py, so that it registers what it
    has (rom24.registry). ``owner`` comes first in each file's source name.

    A file that raises is skipped whole, and the rest still load. The
    failure goes through ``boundary.guard``, so it is logged and reported
    to Discord once per file (wave-6 backlog Robustness 2): a command
    that vanishes is never only a log line. The guard does not trip the
    halt breaker, because the failure is contained to that one file.

    A flag clash (``flags.FlagError``) is not contained: the game must not
    start with wrong flag bits, because it would save them.
    """
    from rom24 import loading  # it imports hooks, and so the engine's circle

    for fname in sorted(os.listdir(directory)):
        if not fname.endswith(".py") or fname.startswith("_"):
            continue
        source = "%s/%s" % (owner, fname)
        clash = None
        with boundary.guard("load_pack_code %s" % source, trips=False):
            try:
                registry.load(os.path.join(directory, fname), source)
            except flags.FlagError as exc:
                clash = exc
            except Exception as exc:
                loading.failed(source, os.path.join(directory, fname), exc)
                raise
        if clash is not None:
            raise clash


def load_pack_code(packs_root: str | None = None) -> None:
    """Load the code of each pack that is on (with ``packs_root``, of each pack
    in that folder): the folders its ``code_dirs`` names."""
    # The engine modules import each other in a circle. Entered here, they
    # load in an order that works, before any pack file enters elsewhere. And
    # lifecycle registers the engine's own listeners: first imported by a pack
    # file, they would count as that file's.
    importlib.import_module("rom24.handler_ch")
    importlib.import_module("rom24.lifecycle")
    from rom24 import loading

    loading.start()
    for pack in resolve_load_order(discover_packs(packs_root)) if packs_root else active():
        for code_dir in pack.code_dirs:
            directory = os.path.join(pack.path, code_dir)
            if os.path.isdir(directory):
                load_code(directory, "%s/%s" % (pack.name, code_dir))
