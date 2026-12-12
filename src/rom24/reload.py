"""New versions of a pack or an area in the running game.

Everything new is read and checked before the first thing changes. Whatever is
wrong raises ReloadError, and the old version stays. It all happens between two
commands, so no one ever sees half of it.

A restart is needed for the engine (src/rom24), and for a flag that gets
another bit.
"""

from __future__ import annotations

import logging
from typing import TYPE_CHECKING, Any

from rom24 import handler_pc, hooks, instance, loading, merc, packs, registry, sections
from rom24.database.read import read_tables

if TYPE_CHECKING:
    from collections.abc import Callable

logger = logging.getLogger(__name__)


class ReloadError(ValueError):
    """Why nothing was changed."""


def reload_pack(name: str) -> str:
    """Load a pack's code and all tables again. Returns the load report's line
    of the pack."""
    return _whole(name, _pack)


def _whole(target: str, read: Callable[[str], Callable[[], str]]) -> str:
    """Read and check the new version, then put it in place."""
    try:
        swap = read(target)
    except Exception as exc:
        logger.error("%s is not reloaded; the old version stays.", target, exc_info=True)
        told = str(exc) if isinstance(exc, ValueError) else "%s: %s" % (type(exc).__name__, exc)
        hooks.reload_failed(target, told)
        raise ReloadError(told) from exc
    line = swap()
    logger.info("Reloaded %s", line)
    hooks.reload_finished(target)
    return line


def _pack(name: str) -> Callable[[], str]:
    chosen = packs.active()
    pack = next((pack for pack in chosen if pack.name == name), None)
    if pack is None:
        raise ReloadError("no pack %r is on; these are: %s" % (name, ", ".join(pack.name for pack in chosen)))
    files = packs.code_files(pack)
    there = {source for _path, source in files}
    gone = [
        source
        for source in registry.sources()
        if source.startswith(name + "/") and not source.startswith(name + "/areas/") and source not in there
    ]
    failed = {source: loading.report.failed.pop(source) for source in [*loading.report.failed] if source in there}
    classes = dict(sections.SECTIONS.table)
    undo: Callable[[], None] | None = None
    try:
        undo = registry.change(files, gone)
        swap_tables = read_tables.stage(chosen)
        renewed = _renewed_sections() if sections.SECTIONS.table != classes else []
    except BaseException:
        if undo:
            undo()
        loading.report.failed.update(failed)
        raise

    def swap() -> str:
        swap_tables()
        for thing, held in renewed:
            thing.packs = held
        return loading.report.line(name)

    return swap


def _renewed_sections() -> list[tuple[Any, dict[str, Any]]]:
    """Every thing that holds pack sections, with its data read again: the
    sections' classes are new ones. SectionError names the first that the new
    class cannot read."""
    connected = [d.character for d in merc.descriptor_list if isinstance(d.character, handler_pc.Pc)]
    kinds: list[tuple[sections.Kind, list[Any]]] = [
        ("player", [*{id(ch): ch for ch in [*instance.players.values(), *connected]}.values()]),
        ("mob", [*instance.npcs.values(), *instance.npc_templates.values()]),
        ("object", [*instance.items.values(), *instance.item_templates.values()]),
        ("room", [*instance.rooms.values(), *instance.room_templates.values()]),
        ("area", [*instance.areas.values(), *instance.area_templates.values()]),
    ]
    renewed: list[tuple[Any, dict[str, Any]]] = []
    for kind, things in kinds:
        for thing in things:
            try:
                renewed.append((thing, sections.read(kind, sections.write(thing.packs))))
            except sections.SectionError as exc:
                raise ReloadError("%r cannot keep its data: %s" % (thing, exc)) from exc
    return renewed
