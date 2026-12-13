"""Small parts of KBK's class code (tracerah.c, necro.c) that several files
use: KBK's affects on rooms, the necromancer's undead, and a corpse's name.
Shared code of the pack (README, "Shared code"): get it with
``api.pack_module("kbk/lib/classes_helpers.py")`` inside the function that
uses it. It registers nothing and keeps no state: a room's affects live in
its section (sections.py Room.affects); hooks/classes_hooks.py runs them.

    helpers = api.pack_module("kbk/lib/classes_helpers.py")
    helpers.affect_to_room(room, "blizzard", level, duration, owner, tick_fun="kbk/spells/x.py:tick")
"""

from __future__ import annotations

from typing import TYPE_CHECKING, Any, cast

from rom24 import api, instance

if TYPE_CHECKING:
    from rom24.handler_room import Room
    from rom24.living import Living

TO_WPN_V3 = 6  # KBK merc.h 733: an object's affect that sets a weapon's value[3] (its attack)
# KBK merc.h 837-858, 1301, 1379-1385: the necromancer's mobs and objects.
MOB_VNUM_ZOMBIE, MOB_VNUM_L_GOLEM, MOB_VNUM_G_GOLEM, MOB_VNUM_SKELETON, MOB_VNUM_MUMMY = 2901, 2911, 2915, 2921, 2922
OBJ_VNUM_SKELETON = 2925
OBJ_VNUM_CORPSE_PC = 11
BODY_PARTS = (12, 13, 14, 15, 16, 17)  # severed head, torn heart, sliced arm, sliced leg, guts, brains


def _state() -> Any:  # noqa: ANN401 the module lib/state.py
    return api.pack_module("kbk/lib/state.py")


# --- KBK's room affects (handler.c 3920-4100, update.c room_update 2194-2228) -----------------


type RoomAffect = dict[str, str | int]  # sections.py Room.affects: KBK's room_affect_data


def room_affects(room: Room) -> list[RoomAffect]:
    """KBK room->affected: the room's affects, newest first. Each is a dict:
    name (raf->type), aftype, level, duration, modifier, owner_name, tick_fun
    and end_fun."""
    return cast("list[RoomAffect]", room.packs["kbk"].affects)


def is_affected_room(room: Room | None, name: str) -> bool:
    """KBK is_affected_room."""
    return room is not None and any(raf["name"] == name for raf in room_affects(room))


def affect_to_room(
    room: Room,
    name: str,
    level: int,
    duration: int,
    owner_name: str = "",
    *,
    aftype: int = 0,
    modifier: int = 0,
    tick_fun: str = "",
    end_fun: str = "",
) -> None:
    """KBK handler.c affect_to_room: the newest affect comes first. A
    function is named "<pack file>:<function>" ("kbk/spells/a.py:tick"),
    and is called with the room and the affect."""
    raf: RoomAffect = {
        "name": name, "aftype": aftype, "level": level, "duration": duration, "modifier": modifier,
        "owner_name": owner_name, "tick_fun": tick_fun, "end_fun": end_fun,
    }
    room.packs["kbk"].affects = [raf, *room_affects(room)]


def _call(fun: str | int, room: Room, raf: RoomAffect) -> None:
    """A room affect's tick_fun or end_fun, by its name."""
    if not fun:
        return
    source, name = str(fun).split(":")
    getattr(api.pack_module(source), name)(room, raf)


def affect_remove_room(room: Room, raf: RoomAffect) -> None:
    """KBK handler.c affect_remove_room 4055-4100: its end_fun, then it is
    gone."""
    if not any(other is raf for other in room_affects(room)):
        return
    _call(raf["end_fun"], room, raf)
    room.packs["kbk"].affects = [other for other in room_affects(room) if other is not raf]


def room_update() -> None:
    """KBK update.c room_update 2194-2228, at each area pulse: an affect with
    time left ticks, then loses an hour; one with none ends."""
    for room in list(instance.rooms.values()):
        if not room_affects(room):
            continue
        for raf in list(room_affects(room)):
            if not any(other is raf for other in room_affects(room)):
                continue  # a tick_fun took it off
            duration = cast("int", raf["duration"])
            if duration > 0:
                _call(raf["tick_fun"], room, raf)
                raf["duration"] = cast("int", raf["duration"]) - 1
            elif duration == 0:
                affect_remove_room(room, raf)


def room_echo(room: Room, text: str) -> None:
    """KBK act_wiz.c room_echo: a line to everyone in the room."""
    for number in list(room.people):
        person = instance.characters.get(number)
        if person is not None:
            person.send(text + "\n")


# --- the necromancer's undead -----------------------------------------------------------------


def mob_vnum(ch: Living) -> int:
    """A mob's index vnum; a player's 0."""
    return cast("int", getattr(ch, "vnum", 0)) if ch.is_npc() else 0


def is_master(mob: Living, ch: Living) -> bool:
    """KBK mob->master == ch."""
    return mob.master is not None and mob.master == ch.instance_id


def undead_control(ch: Living) -> tuple[int, int]:
    """KBK necro.c 1123-1134 and 1267-1281: what the undead that serve
    ``ch`` weigh (a zombie 6, a skeleton 4, a mummy 12), with 4 for the next
    one; and how many skeletons they are."""
    control, skeletons = 0, 0
    for mob in list(instance.characters.values()):
        if not mob.is_npc() or not is_master(mob, ch):
            continue
        vnum = mob_vnum(mob)
        if vnum == MOB_VNUM_ZOMBIE:
            control += 6
        elif vnum == MOB_VNUM_SKELETON:
            control += 4
            skeletons += 1
        elif vnum == MOB_VNUM_MUMMY:
            control += 12
    return control + 4, skeletons


def too_many_undead(ch: Living, control: int) -> bool:
    """KBK necro.c 1136 and 1283: past the most ``ch``'s level lets it hold."""
    return (
        (ch.level < 30 and control > 12)
        or (ch.level < 35 and control > 18)
        or (ch.level < 40 and control > 24)
        or (ch.level < 52 and control > 30)
        or control >= 36
    )


def whose(short_descr: str) -> str:
    """KBK's three one_argument calls on "the corpse of X": what follows the
    third word."""
    words = short_descr.split(maxsplit=3)
    return words[3] if len(words) > 3 else ""
