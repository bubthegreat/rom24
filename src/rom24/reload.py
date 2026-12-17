"""New versions of a pack or an area in the running game.

Everything new is read and checked before the first thing changes. Whatever is
wrong raises ReloadError, and the old version stays. It all happens between two
commands, so no one ever sees half of it.

A restart is needed for the engine (src/rom24), and for a flag that gets
another bit.
"""

from __future__ import annotations

import contextlib
import logging
import operator
import os
from dataclasses import dataclass
from typing import TYPE_CHECKING, Any, cast

from rom24 import (
    area_loader_json,
    boundary,
    const,
    db,
    handler_pc,
    hooks,
    instance,
    loading,
    merc,
    packs,
    registry,
    sections,
    settings,
)
from rom24.database.read import read_tables
from rom24.world_classes import Exit

if TYPE_CHECKING:
    from collections.abc import Callable, Generator

    from rom24.handler_npc import Npc
    from rom24.living import Living

logger = logging.getLogger(__name__)


class ReloadError(ValueError):
    """Why nothing was changed."""


class UnknownTargetError(ReloadError):
    """The name is no pack that is on and no area, or more than one area:
    the immortal is told so, and the log gets no error."""


def reload(target: str) -> str:
    """Give a pack ("core") or an area ("midgaard", "mypack/limbo") its new
    version. Returns a line of what it has now."""
    try:
        swap = _read(target)
    except UnknownTargetError as exc:
        logger.info("%s is not reloaded: %s", target, exc)
        hooks.reload_failed(target, str(exc))
        raise
    except (Exception, SystemExit) as exc:  # a file that calls sys.exit() must not end the game
        logger.error("%s is not reloaded; the old version stays.", target, exc_info=True)
        told = str(exc) if isinstance(exc, ValueError) else "%s: %s" % (type(exc).__name__, exc)
        for folder in (settings.AREAS_DIR, settings.PACKS_DIR, *settings.EXTRA_PACKS_DIRS):
            told = told.replace(folder + os.sep, "")
        hooks.reload_failed(target, told)
        raise ReloadError(told) from exc
    line = swap()
    logger.info("Reloaded %s", line)
    hooks.reload_finished(target)
    return line


def _read(target: str) -> Callable[[], str]:
    """Read and check the new version. Returns the function that puts it in
    place, which cannot fail."""
    chosen = packs.active()
    names = [pack.name for pack in chosen]
    if names != packs.running or [*area_loader_json.area_roots().values()] != area_loader_json.roots:
        raise ReloadError(
            "the game runs with the packs %s, and their files now ask for %s; that takes a restart"
            % (", ".join(packs.running), ", ".join(names) if names != packs.running else "other areas")
        )
    if target in names:
        return _pack(chosen[names.index(target)], chosen)
    areas = area_loader_json.area_folders().items()
    found = [(folder, owner) for folder, owner in areas if target in (owner, _area_name(owner))]
    # The folder's name alone will do, when only one pack has it.
    found = found or [(folder, owner) for folder, owner in areas if owner.split("/")[-1] == target]
    if len(found) > 1:
        raise UnknownTargetError("which one: %s?" % ", ".join(_area_name(owner) for _folder, owner in found))
    if not found:
        raise UnknownTargetError(
            "no pack that is on and no area has the name %r; the packs are: %s" % (target, ", ".join(names))
        )
    return _area(*found[0])


def _area_name(owner: str) -> str:
    """ "areas/midgaard" is midgaard, "mypack/areas/limbo" mypack/limbo."""
    return owner.removeprefix("areas/").replace("/areas/", "/")


@contextlib.contextmanager
def _new_code(files: list[tuple[str, str]], owner: str) -> Generator[None]:
    """Load the code that a pack or an area has now in the place of what it
    had, and take that back when the block raises."""
    there = {source for _path, source in files}
    failed = {source: loading.report.failed.pop(source) for source in [*loading.report.failed] if source in there}
    undo: Callable[[], None] | None = None
    try:
        undo = registry.change(files, [source for source in registry.files_of(owner) if source not in there])
        yield
    except BaseException:
        if undo:
            undo()
        loading.report.failed.update(failed)
        raise


def _pack(pack: packs.Pack, chosen: list[packs.Pack]) -> Callable[[], str]:
    """Its code, and every table, help and social."""
    classes = dict(sections.SECTIONS.table)
    with _new_code(packs.code_files(pack), pack.name):
        tables = read_tables.stage(chosen)
        _check_characters(tables)
        swap_globals = area_loader_json.read_globals()
        renewed = _renewed_sections(classes)

    def swap() -> str:
        tables.swap()
        swap_globals()
        for thing, held in renewed:
            thing.packs = held
        return loading.report.line(pack.name)

    return swap


def _check_characters(tables: read_tables.Staged) -> None:
    """ReloadError when a character in the game has a race or a class that will
    be gone."""
    for what, live, new, of in (
        ("race", const.race_table, tables.rows["race_table"], operator.attrgetter("_race")),
        ("class", const.guild_table, tables.rows["guild_table"], operator.attrgetter("_guild")),
    ):
        for ch in instance.characters.values():
            if of(ch) in live and of(ch) not in new:
                raise ReloadError("the %s %r is gone, and %s has it" % (what, of(ch), _who(ch)))


def _who(ch: Living) -> str:
    return "a mob (%d)" % cast("Npc", ch).vnum if ch.is_npc() else ch.name


# --- an area ------------------------------------------------------------------


def _area(folder: str, owner: str) -> Callable[[], str]:
    """Its code and its world data. Rooms keep who and what is in them; mobs
    and objects in the game stay as they are."""
    name = area_loader_json.loaded.get(owner)
    classes = dict(sections.SECTIONS.table)
    with _new_code(packs.folder_files(folder, owner), owner):
        found = area_loader_json.read_area(folder, owner)
        gone = _gone(found, name) if name else _Gone([], [], [])
        rooms = {row.vnum for row in found.rooms} | set(area_loader_json.dropped(found)["room"])
        renewed = _renewed_sections(classes)

    def swap() -> str:
        for thing, held in renewed:
            thing.packs = held
        loading.report.failed.pop(owner, None)
        exits = {vnum: room.exit for vnum, room in instance.room_templates.items() if vnum in rooms}
        live = area_loader_json.make_area(found)
        lost = sum(_drop_room(vnum) for vnum in gone.rooms)
        for vnum in gone.mobs:
            del instance.npc_templates[vnum]
        for vnum in gone.objects:
            del instance.item_templates[vnum]
        for kind, vnums in (("room", gone.rooms), ("mob", gone.mobs), ("object", gone.objects)):
            for vnum in vnums:
                del area_loader_json.layers[kind][vnum]
        _join_exits(rooms, exits)
        for mob in instance.npcs.values():
            if mob.vnum in instance.npc_templates:
                mob.pShop = instance.npc_templates[mob.vnum].pShop  # stock reads its index's
        db.flag_closed_rooms(rooms)
        area_loader_json.count_resets()
        if name is None:
            with boundary.guard("reset_area %s" % owner):
                db.reset_area(live)
        line = "%s: room %d, mob %d, object %d, reset %d, shop %d" % (
            _area_name(owner),
            len(found.rooms),
            len(found.mobs),
            len(found.objects),
            len(found.resets),
            len(found.shops),
        )
        return line + ("; %d objects went with the rooms that are gone" % lost if lost else "")

    return swap


@dataclass
class _Gone:
    """The vnums that an area's old version had and its new one has not."""

    rooms: list[int]
    mobs: list[int]
    objects: list[int]


def _gone(found: area_loader_json.AreaRows, name: str) -> _Gone:
    """ReloadError when something in the game still needs one of them."""
    told: list[str] = []
    if found.area.name != name:
        told.append("the area's name was %r and is %r; that takes a restart" % (name, found.area.name))
    gone = _Gone(
        *(
            [
                vnum
                for vnum, template in templates.items()
                if template.area == name and vnum not in {row.vnum for row in rows}
            ]
            for templates, rows in (
                (instance.room_templates, found.rooms),
                (instance.npc_templates, found.mobs),
                (instance.item_templates, found.objects),
            )
        )
    )
    for kind, vnums in (("room", gone.rooms), ("mob", gone.mobs), ("object", gone.objects)):
        told += [
            "%s %d is gone, and %s overrides it" % (kind, vnum, area_loader_json.layers[kind][vnum][-1].owner)
            for vnum in vnums
            if len(area_loader_json.layers[kind][vnum]) > 1
        ]
    waiting = {ch.was_in_room.vnum: ch for ch in instance.players.values() if ch.was_in_room}  # idle players
    for vnum in gone.rooms:
        rooms = [instance.rooms[number] for number in instance.instances_by_room[vnum]]
        people = [instance.characters[number] for room in rooms for number in room.people]
        if vnum in area_loader_json.NEEDED:
            told.append("the game needs room %d" % vnum)
        elif people or vnum in waiting:
            told.append("%s is in room %d, which is gone" % (_who(people[0] if people else waiting[vnum]), vnum))
        elif any(instance.items[number].item_type == merc.ITEM_CORPSE_PC for room in rooms for number in room.items):
            told.append("a player's corpse is in room %d, which is gone" % vnum)
    for what, vnums, living in (
        ("mob", gone.mobs, instance.instances_by_npc),
        ("object", gone.objects, instance.instances_by_item),
    ):
        told += [
            "%s %d is gone, and the game has %d of it" % (what, vnum, len(living[vnum]))
            for vnum in vnums
            if living.get(vnum)
        ]
    if told:
        raise ReloadError("\n".join(told[:10] + ["and %d more" % (len(told) - 10)] * (len(told) > 10)))
    return gone


def _drop_room(vnum: int) -> int:
    """Take a room out of the game. Returns how many objects went with it."""
    before = len(instance.items)
    for number in list(instance.instances_by_room[vnum]):
        room = instance.rooms[number]
        for item in room.items:
            instance.items[item].extract()
        room.instance_destructor()
    del instance.instances_by_room[vnum]
    del instance.room_templates[vnum]
    return before - len(instance.items)


def _join_exits(vnums: set[int], old: dict[int, list[Exit | None]]) -> None:
    """Give the rooms with those vnums the exits of their templates. One that
    the area files did not change stays as the game has it: a door open, a
    maze shuffled (a reset "R"). Then every exit leads where its vnum says, or
    nowhere."""
    for vnum in vnums:
        for door, new in enumerate(instance.room_templates[vnum].exit):
            before = old[vnum][door] if vnum in old else None
            if before and new and vars(before) == vars(new) or (vnum in old and before is new is None):
                continue
            for number in instance.instances_by_room[vnum]:
                instance.rooms[number].exit[door] = Exit(new) if new else None
    for room in instance.rooms.values():
        for pexit in room.exit:
            if pexit:
                there = instance.instances_by_room.get(pexit.to_room_vnum or 0)
                pexit.to_room = there[0] if there else None
                pexit.is_broken = there is None


# --- pack data ------------------------------------------------------------------


def _renewed_sections(
    classes: dict[tuple[sections.Kind, str], type[sections.Section]],
) -> list[tuple[Any, dict[str, Any]]]:
    """When the sections' classes are no longer those: every thing that holds
    some, with its data read again by the new ones. ReloadError names the first
    that cannot be."""
    if sections.SECTIONS.table == classes:
        return []
    connected = [d.character for d in merc.descriptor_list if isinstance(d.character, handler_pc.Pc)]
    kinds: list[tuple[sections.Kind, list[Any]]] = [
        ("player", [*{id(ch): ch for ch in [*instance.players.values(), *connected]}.values()]),
        ("mob", [*instance.npcs.values(), *instance.npc_templates.values()]),
        ("object", [*instance.items.values(), *instance.item_templates.values()]),
        ("room", [*instance.rooms.values(), *instance.room_templates.values()]),
        ("area", [*instance.areas.values(), *instance.area_templates.values()]),
    ]
    # Players, mobs, objects, and live rooms (a template room has no affects).
    holders = [*(thing for _kind, things in kinds[:3] for thing in things), *instance.rooms.values()]
    kinds.append(("affect", [paf for thing in holders for paf in getattr(thing, "affected", [])]))
    renewed: list[tuple[Any, dict[str, Any]]] = []
    for kind, things in kinds:
        for thing in things:
            try:
                renewed.append((thing, sections.read(kind, sections.write(thing.packs))))
            except sections.SectionError as exc:
                raise ReloadError("%r cannot keep its data: %s" % (thing, exc)) from exc
    return renewed
