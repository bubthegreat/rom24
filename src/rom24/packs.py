"""Content-pack discovery and load ordering.

A pack is a directory under ``settings.PACKS_DIR`` containing a ``pack.json``
manifest. Packs contribute static game tables (races, classes, skills, ...) and
declare the code directories that self-register commands/spells. This module
finds packs and orders them so every pack loads after the packs it depends on.
"""
from __future__ import annotations

import importlib
import importlib.util
import json
import logging
import os
from typing import TYPE_CHECKING, override

import jsonschema

from rom24 import boundary, flags, settings

if TYPE_CHECKING:
    from collections.abc import Iterable
    from types import ModuleType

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

    def __init__(
        self,
        name: str,
        path: str,
        version: str = "0.0.0",
        depends: Iterable[str] | None = None,
        data_dir: str = ".",
        code_dirs: Iterable[str] | None = None,
    ) -> None:
        self.name = name
        self.path = path
        self.version = version
        self.depends = list(depends or [])
        self.data_dir = os.path.normpath(os.path.join(path, data_dir))
        self.code_dirs = list(code_dirs or [])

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
                logger.warning("Pack '%s' depends on missing pack '%s'; ignoring.", pack.name, dep)
                continue
            visit(dep_pack, chain + [pack.name])
        visiting.discard(pack.name)
        done.add(pack.name)
        ordered.append(pack)

    for pack in sorted(packs, key=lambda p: p.name):
        visit(pack, [])
    return ordered


def _import_file(path: str, mod_name: str) -> ModuleType:
    spec = importlib.util.spec_from_file_location(mod_name, path)
    # A .py path always gets a source loader. module_from_spec(None), or
    # a None loader, raised this same error.
    if spec is None or spec.loader is None:
        raise AttributeError("no import loader for %s" % path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def load_pack_code(packs_root: str | None = None) -> None:
    """Import each pack's declared code so it self-registers.

    A ``code_dirs`` entry is a subdirectory of the pack; every non-dunder
    ``.py`` in it is imported by path, running the ``register_command`` /
    ``register_spell`` side effects at import.

    A file that raises on import is skipped, and the rest still load. The
    failure goes through ``boundary.guard``, so it is logged and reported
    to Discord once per file (wave-6 backlog Robustness 2): a command
    that vanishes is never only a log line. The guard does not trip the
    halt breaker, because the failure is contained to that one file.

    A flag clash (``flags.FlagError``) is not contained: the game must not
    start with wrong flag bits, because it would save them.
    """
    # The engine modules import each other in a circle. Entered here, they
    # load in an order that works, before any pack file enters elsewhere.
    importlib.import_module("rom24.handler_ch")
    for pack in resolve_load_order(discover_packs(packs_root)):
        for code_dir in pack.code_dirs:
            directory = os.path.join(pack.path, code_dir)
            if not os.path.isdir(directory):
                continue
            for fname in sorted(os.listdir(directory)):
                if not fname.endswith(".py") or fname.startswith("_"):
                    continue
                mod_name = "rom24_pack_%s_%s_%s" % (pack.name, code_dir, fname[:-3])
                where = "%s/%s/%s" % (pack.name, code_dir, fname)
                clash = None
                with boundary.guard("load_pack_code %s" % where, trips=False):
                    try:
                        _import_file(os.path.join(directory, fname), mod_name)
                    except flags.FlagError as exc:
                        clash = exc
                if clash is not None:
                    raise clash
