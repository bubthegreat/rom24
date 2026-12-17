"""Content packs: which there are, which are on, and loading their code.

A pack is a directory under ``settings.PACKS_DIR`` (or under a folder of
``settings.EXTRA_PACKS_DIRS``) with a ``pack.json`` manifest. It holds game
tables (races, classes, skills, ...), code that registers commands, spells and
the rest (rom24.registry), and areas.
"""

from __future__ import annotations

import graphlib
import importlib
import json
import logging
import os

from pydantic import BaseModel, ConfigDict, Field, ValidationError

from rom24 import flags, registry, settings

logger = logging.getLogger(__name__)

running: list[str] = []  # the packs that the game started with

ORDER_FILES = {"commands": "command_order.json", "skills": "skill_order.json"}


class Pack(BaseModel):
    """A pack.json, and the folder it is in. Other keys are left alone."""

    model_config = ConfigDict(strict=True, frozen=True)

    name: str = Field(min_length=1)
    version: str = Field(min_length=1)
    path: str
    depends: list[str] = []  # the names of the packs it loads after
    data: str = Field(".", alias="data_dir")  # where its <table>.json files are
    code_dirs: list[str] = []  # the folders of its code files
    # The whole sets it replaces, so that nothing is left of the packs before
    # it: a table's name ("race_table"); "areas", with their helps and socials;
    # or "commands" or "skills", of which the names in its command_order.json
    # or skill_order.json stay.
    replaces: list[str] = []

    @property
    def data_dir(self) -> str:
        """The pack's table folder: its data setting joined onto the pack's path."""
        return os.path.normpath(os.path.join(self.path, self.data))

    @property
    def areas(self) -> str:
        """Its folder of area folders."""
        return settings.AREAS_DIR if self.name == "core" else os.path.join(self.path, "areas")


def roots() -> list[str]:
    """The folders that hold packs: PACKS_DIR, then EXTRA_PACKS_DIRS, each
    once (a folder named twice, or by two spellings, would find each of its
    packs twice)."""
    found: dict[str, str] = {}
    for folder in (settings.PACKS_DIR, *settings.EXTRA_PACKS_DIRS):
        found.setdefault(os.path.realpath(folder), folder)
    return list(found.values())


def discover_packs(packs_root: str | None = None) -> list[Pack]:
    """Every pack of a folder whose manifest is right; with none named, of
    every folder of ``roots()``."""
    if packs_root is None:
        return [pack for root in roots() for pack in discover_packs(root)]
    found: list[Pack] = []
    if not os.path.isdir(packs_root):
        logger.warning("Packs root does not exist: %s", packs_root)
        return found
    for name in sorted(os.listdir(packs_root)):
        path = os.path.join(packs_root, name, "pack.json")
        if not os.path.isfile(path):
            continue
        try:
            with open(path, encoding="utf-8") as fp:
                found.append(Pack.model_validate({**json.load(fp), "path": os.path.dirname(path)}))
        except ValidationError as exc:
            told = "; ".join("%s: %s" % (".".join(map(str, e["loc"])), e["msg"]) for e in exc.errors())
            logger.error("Skipping pack '%s': manifest invalid at %s", path, told)
        except (ValueError, OSError, TypeError) as exc:
            logger.error("Skipping pack '%s': bad manifest: %s", path, exc)
    return found


def resolve_load_order(packs: list[Pack]) -> list[Pack]:
    """Each pack after those it depends on, else by name. ValueError for one
    that is not there, or for a circle."""
    by_name = {pack.name: pack for pack in sorted(packs, key=lambda pack: pack.name)}
    order = graphlib.TopologicalSorter({name: pack.depends for name, pack in by_name.items()}).static_order()
    try:
        return [by_name[name] for name in order]
    except KeyError as exc:
        needs = next(pack.name for pack in packs if exc.args[0] in pack.depends)
        raise ValueError(
            "pack %r needs pack %r, and there is none (or its pack.json is wrong)" % (needs, exc.args[0])
        ) from None


def active() -> list[Pack]:
    """The packs that are on (settings.PACKS) and what they depend on, in load
    order. ValueError for a pack nobody has, or one that cannot replace what it
    says it does."""
    from rom24.database.tracker import tables

    found: dict[str, Pack] = {}
    for pack in discover_packs():
        if pack.name in found:
            raise ValueError("two packs have the name %r: %s and %s" % (pack.name, found[pack.name].path, pack.path))
        found[pack.name] = pack
    chosen: dict[str, Pack] = {}
    todo = list(settings.PACKS)
    for name in todo:
        if name not in chosen and name in found:
            chosen[name] = found[name]
            todo += found[name].depends
    for name in settings.PACKS:
        if name not in found:
            raise ValueError(
                "PYROM_PACKS names the pack %r, and %s has none (or its pack.json is wrong)"
                % (name, " or ".join(roots()))
            )
    files = {"areas": "areas", **ORDER_FILES, **{tok.name: tok.name + settings.DATA_EXTN for tok in tables}}
    for pack in chosen.values():
        for word in pack.replaces:
            if word not in files:
                raise ValueError("pack %r replaces %r, which is no set" % (pack.name, word))
            folder = pack.path if word == "areas" else pack.data_dir
            if not os.path.exists(os.path.join(folder, files[word])):
                raise ValueError("pack %r replaces the %s, so it needs %s" % (pack.name, word, files[word]))
    return resolve_load_order(list(chosen.values()))


def folder_files(directory: str, owner: str) -> list[tuple[str, str]]:
    """Each .py file of a folder but _*.py: its path and its source name,
    which starts with ``owner``."""
    return [
        (os.path.join(directory, name), "%s/%s" % (owner, name))
        for name in sorted(os.listdir(directory))
        if name.endswith(".py") and not name.startswith("_")
    ]


def code_files(pack: Pack) -> list[tuple[str, str]]:
    """Each code file of a pack, in load order."""
    folders = [(os.path.join(pack.path, code_dir), "%s/%s" % (pack.name, code_dir)) for code_dir in pack.code_dirs]
    return [file for folder, owner in folders if os.path.isdir(folder) for file in folder_files(folder, owner)]


def load_code(files: list[tuple[str, str]]) -> None:
    """Load code files, so that each registers what it has (rom24.registry).

    A file that raises is skipped whole and reported once (wave-6 backlog
    Robustness 2): a command that vanishes is never only a log line. The
    rest still load. A flag clash (``flags.FlagError``) is not contained: the
    game must not start with wrong flag bits, because it would save them.
    """
    from rom24 import loading  # it imports hooks, and so the engine's circle

    for path, source in files:
        try:
            registry.load(path, source)
        except flags.FlagError:
            raise
        except Exception as exc:
            loading.failed("load_pack_code", source, path, exc)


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
    chosen = resolve_load_order(discover_packs(packs_root)) if packs_root else active()
    if not packs_root:
        running[:] = [pack.name for pack in chosen]
    for pack in chosen:
        load_code(code_files(pack))
