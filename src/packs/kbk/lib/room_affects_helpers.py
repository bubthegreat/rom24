"""KBK's affects of rooms (merc.h 687-704 ROOM_AFFECT_DATA, handler.c
3915-4232), on the engine's (handler_room.Room.affect_add and its kin).

A room affect is the engine's AFFECT_DATA: type, level, duration, location,
modifier, bitvector, where. KBK's aftype and owner_name are in its KBK
section (sections.py Affect), as on a character's affect. KBK's tick_fun
(blizzard's only) is hooks/room_affects.py; KBK's end_fun is never called,
since affect_to_room clears it (handler.c 3996). Saved nowhere, as in KBK.
Shared code of the pack (README, "Shared code"):

    raffects = api.pack_module("kbk/lib/room_affects_helpers.py")
    raf = raffects.new_affect("ice slick", ch.level, ch.level // 5, bitvector=raffects.AFF_ROOM_ICE_SLICK)
    raffects.affect_to_room(ch.in_room, raf)
    if raffects.is_affected_room(room, "snare"): ...
"""

from __future__ import annotations

from typing import TYPE_CHECKING, cast

from rom24 import api, handler_game, handler_room, instance, merc

if TYPE_CHECKING:
    import types

    from rom24.handler_room import Room
    from rom24.living import Living

# KBK merc.h 1216-1227: the bits of rooms (room->affected_by).
AFF_ROOM_RANDOMIZER = 1 << 0  # A
AFF_ROOM_BLIZZARD = 1 << 2  # C
AFF_ROOM_ELECTRIC_STORM = 1 << 3  # D
AFF_ROOM_ICE_SLICK = 1 << 4  # E
AFF_ROOM_VACUME = 1 << 5  # F
AFF_ROOM_WALL_THORNS = 1 << 6  # G
AFF_ROOM_TRIPWIRE = 1 << 7  # H
AFF_ROOM_CURSE = 1 << 10  # K
AFF_ROOM_POISON = 1 << 12  # M
AFF_ROOM_SLEEP = 1 << 17  # R
AFF_ROOM_PLAGUE = 1 << 23  # X
AFF_ROOM_SLOW = 1 << 29  # dd


def _state() -> types.ModuleType:
    return api.pack_module("kbk/lib/state.py")


def new_affect(
    sn: str,
    level: int,
    duration: int,
    *,
    aftype: int = 0,
    where: int = merc.TO_ROOM_AFFECTS,
    location: int = merc.APPLY_ROOM_NONE,
    modifier: int = 0,
    bitvector: int = 0,
    owner: str = "",
) -> handler_game.AFFECT_DATA:
    """KBK handler.c init_affect_room 3915-3929, then the fields: a room
    affect of ``sn``. ``aftype`` is KBK's (AFT_SPELL 0 is init's); ``owner``
    is KBK's owner_name, the original name of who made it ("": none)."""
    raf = handler_game.AFFECT_DATA(
        type=sn, level=level, duration=duration, where=where, location=location, modifier=modifier, bitvector=bitvector
    )
    _state().affect(raf).aftype = aftype
    _state().affect(raf).owner_name = owner
    return raf


def affect_to_room(room: Room | None, raf: handler_game.AFFECT_DATA) -> None:
    """KBK handler.c affect_to_room 3994 and new_affect_to_room 4000: a copy
    of the affect goes first among the room's."""
    if room is not None:
        room.affect_add(raf)


def affect_remove_room(room: Room, raf: handler_game.AFFECT_DATA) -> None:
    """KBK handler.c affect_remove_room 4057."""
    room.affect_remove(raf)


def affect_strip_room(room: Room | None, sn: str) -> None:
    """KBK handler.c affect_strip_room 4135."""
    if room is not None:
        room.affect_strip(sn)


def affect_join_room(room: Room, raf: handler_game.AFFECT_DATA) -> None:
    """KBK handler.c affect_join_room 4169."""
    room.affect_join(raf)


def is_affected_room(room: Room | None, sn: str) -> bool:
    """KBK handler.c is_affected_room 4153: an affect of ``sn`` on the room."""
    return room is not None and room.is_affected(sn)


def room_affected(room: Room | None, bit: int) -> bool:
    """KBK merc.h 3292 IS_ROOM_AFFECTED: one of the room's bits."""
    return room is not None and room.is_affected(bit)


def room_affect_find(room: Room | None, sn: str) -> handler_game.AFFECT_DATA | None:
    """KBK handler.c room_affect_find 1389: the room's first affect of ``sn``."""
    return room.affect_find(sn) if room is not None else None


def owner_name(raf: handler_game.AFFECT_DATA) -> str:
    """KBK raf->owner_name ("": NULL)."""
    return cast("str", _state().affect(raf).owner_name)


def aftype(raf: handler_game.AFFECT_DATA) -> int:
    """KBK raf->aftype."""
    return cast("int", _state().affect(raf).aftype)


def player_named(name: str | None, case: bool = True) -> Living | None:
    """KBK lookup.c find_char_by_name 51-74: the player (never a mob) whose
    original name is ``name``; None for none or NULL. ``case`` False: KBK's
    str_cmp, which reads no case (tracerah.c blizzard_update)."""
    if not name:
        return None
    state = _state()
    for ch in instance.characters.values():
        own = state.original_name(ch) if ch.is_pc else None
        if own is not None and (own == name if case else own.lower() == name.lower()):
            return ch
    return None


def owner(raf: handler_game.AFFECT_DATA) -> Living | None:
    """KBK find_char_by_name(raf->owner_name)."""
    return player_named(owner_name(raf))


def raffect_loc_name(location: int) -> str:
    """KBK handler.c raffect_loc_name 4194-4210."""
    return {
        merc.APPLY_ROOM_NONE: "none",
        merc.APPLY_ROOM_HEAL: "heal rate",
        merc.APPLY_ROOM_MANA: "mana rate",
        merc.APPLY_ROOM_SECT: "sector",
    }.get(location, "(unknown)")


def raffect_bit_name(vector: int) -> str:
    """KBK handler.c raffect_bit_name 4215-4232."""
    names = (
        (AFF_ROOM_CURSE, "curse"),
        (AFF_ROOM_POISON, "poison"),
        (AFF_ROOM_PLAGUE, "plague"),
        (AFF_ROOM_SLEEP, "sleep"),
        (AFF_ROOM_SLOW, "slow"),
        (AFF_ROOM_TRIPWIRE, "tripwire"),
    )
    found = [name for bit, name in names if vector & bit]
    return " ".join(found) if found else "none"


def room_update() -> None:
    """KBK update.c room_update 2195-2228 (the engine's: handler_room.affect_update)."""
    handler_room.affect_update()


def strip_owned(ch: Living) -> None:
    """KBK handler.c extract_char 2714-2724: the room affects that ``ch``
    made go when it leaves the game."""
    for room in handler_room.affected_rooms[:]:
        for raf in room.affected[:]:
            if raf in room.affected and owner(raf) is ch:
                room.affect_remove(raf)
