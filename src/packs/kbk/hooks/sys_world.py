"""KBK's answers to the engine's rules of the world (KBK act_obj.c wear_obj,
db.c create_mobile, act_comm.c is_same_group and die_follower, act_move.c
move_char, comm.c write_to_buffer). The code is lib/sys_world.py's."""

from __future__ import annotations

from typing import TYPE_CHECKING, Literal, cast

from rom24 import api, game_utils, instance, merc, nanny

if TYPE_CHECKING:
    from rom24.handler_item import Items
    from rom24.handler_npc import Npc
    from rom24.living import Living
    from rom24.world_classes import Area


@api.hook(api.hooks.may_wear)
def no_level_gate(ch: Living, item: Items) -> bool:
    """KBK act_obj.c wear_obj 1630-1925 and wield_obj 4496-4657: no level
    gate. Anyone may wear what it has, but for a ghost's rules and a limited
    thing's (hooks/limits.py), which tell ``ch`` why."""
    reason = api.pack_module("kbk/hooks/limits.py").wear_refusal(ch, item)
    if reason:
        ch.send(reason + "\n")
        return False
    return True


@api.hook(api.hooks.mob_comm)
def mobs_talk(npc: Npc) -> int:
    """KBK db.c create_mobile 2600-2770 sets no comm flags: a mob starts with
    none (recycle.c new_char zeroes them), so it may tell, shout and use the
    channels."""
    return 0


@api.hook(api.hooks.same_group)
def same_group(ach: Living, bch: Living) -> bool:
    """KBK act_comm.c is_same_group 2448-2469."""
    return bool(api.pack_module("kbk/lib/sys_world.py").is_same_group(ach, bch))


@api.hook(api.hooks.master_gone)
def charmies_fade(fch: Living, master: Living) -> bool | None:
    """KBK act_comm.c die_follower 2060-2095."""
    return cast("bool | None", api.pack_module("kbk/lib/sys_world.py").master_gone(fch, master))


@api.hook(api.hooks.char_moves)
def kbk_move(ch: Living, door: int, follow: bool) -> Literal[True]:
    """KBK act_move.c move_char 61-578."""
    api.pack_module("kbk/lib/sys_world.py").move_char(ch, door, follow)
    return True


@api.hook(api.hooks.text_out)
def looking_glass(ch: Living, text: str) -> str | None:
    """KBK comm.c write_to_buffer 1512-1516, 1557-1558: one under the looking
    glass (AFF_LOOKING_GLASS) reads each word backward, while it plays."""
    if ch.desc is None or not ch.desc.is_connected(nanny.con_playing):
        return None
    if not ch.is_affected(api.pack_module("kbk/lib/state.py").flag(api.AffectFlag, "looking_glass")):
        return None
    return str(api.pack_module("kbk/lib/sys_world.py").reverse_txt(text))


@api.hook(api.hooks.area_due)
def explore_waits(area: Area) -> bool:
    """KBK db.c area_update 2207: an area for exploration resets only
    once no player is in it, at 15; any other as stock's."""
    explore, age = bool(area.packs["kbk"].explore), area.age
    if explore:
        return area.player_count == 0 and age >= 15
    return (not area.empty and (area.player_count == 0 or age >= 15)) or age >= 31


@api.hook(api.hooks.quick_reset)
def quick_areas(area: Area) -> bool:
    """KBK db.c area_update 2214-2223: the mud school's area, and those of
    rooms 9401, 23100 and 26000."""
    return any(_area_of(vnum) is area for vnum in (merc.ROOM_VNUM_SCHOOL, *QUICK_ROOMS))


QUICK_ROOMS = (9401, 23100, 26000)


def _area_of(vnum: int) -> Area | None:
    rooms = instance.instances_by_room.get(vnum)
    room = instance.rooms.get(rooms[0]) if rooms else None
    return room.in_area if room is not None else None


# KBK comm.c check_parse_name 2688: words no name may start (is_name).
RESERVED = (
    "all auto immortal self zzz someone something the you demise balance circle loner honor outlaw rager arcana "
    "knight life enforcer ancient empire sylvan builder"
)


@api.hook(api.hooks.name_refused)
def kbk_names(name: str) -> Literal[True] | None:
    """KBK comm.c check_parse_name 2682-2746: no name of fewer than 3
    letters, and none that starts one of KBK's reserved words. (Stock's
    other refusals stay: KBK has no clan names and no test of capitals or
    of "Alan", but the engine asks for refusals only.)"""
    return True if len(name) < 3 or game_utils.is_name(name, RESERVED) else None  # None: the other answers count
