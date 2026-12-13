"""KBK's affects of rooms at work (lib/room_affects_helpers.py has KBK's
functions): when they count down, the blizzard's cold (its tick_fun, in
spells/classes_tracerah.py), the owner's going, the tripwire (KBK handler.c
char_to_room and char_from_room, so any arrival trips it), and the explosive
that a thief plants (KBK update.c obj_update).

What a room's affect does to one who walks (hurricane, randomizer, snare,
drag snare, alarm) is in KBK's walk, lib/sys_world.py move_char, at the
places KBK act_move.c move_char has it.

KBK's own messages when a room's affect ends: none. KBK's room_update shows
nothing, and affect_to_room clears the only end_fun (blizzard_end,
tracerah.c 2093 and handler.c 3996), so hooks.room_affect_ended has no
listener here.
"""

from __future__ import annotations

from typing import TYPE_CHECKING, Literal, cast

from rom24 import api, game_utils, handler_game, merc, state_checks
from rom24.flags import AffectFlag

if TYPE_CHECKING:
    import types

    from rom24.handler_game import AFFECT_DATA
    from rom24.handler_item import Items
    from rom24.handler_room import Room
    from rom24.living import Living

OBJ_VNUM_THIEF_PLANT_EXPLOSIVE = 218  # KBK merc.h 1310


def _raffects() -> types.ModuleType:
    return api.pack_module("kbk/lib/room_affects_helpers.py")


def _kbk_fight() -> types.ModuleType:
    return api.pack_module("kbk/lib/fight.py")


def _state() -> types.ModuleType:
    return api.pack_module("kbk/lib/state.py")


# --- the count down ------------------------------------------------------------------------


@api.hook(api.hooks.room_affects_count_down)
def room_affects_count_down(kind: Literal["area", "tick"]) -> bool:
    """KBK update.c update_handler 2138-2142: room_update runs with
    area_update, at each area pulse, not at the tick."""
    return kind == "area"


@api.hook(api.hooks.room_affect_ticked)
def room_affect_ticked(room: Room, paf: AFFECT_DATA) -> None:
    """KBK update.c room_update 2208-2212: an affect's tick_fun. Only the
    blizzard has one (tracerah.c 2092)."""
    if paf.type == "blizzard":
        api.pack_module("kbk/spells/classes_tracerah.py").blizzard_update(room, paf)


# --- the owner leaves the game --------------------------------------------------------------


@api.hook(api.hooks.character_dead)
def character_dead(victim: Living, killer: Living) -> None:
    """KBK fight.c raw_kill 4180 extract_char(victim, FALSE): handler.c
    2714-2724 takes away the room affects that the dead player made."""
    if victim.is_pc:
        _raffects().strip_owned(victim)


@api.hook(api.hooks.logged_out)
def logged_out(ch: Living) -> None:
    """KBK act_comm.c do_quit_new 1922 extract_char: as above."""
    _raffects().strip_owned(ch)


# --- the tripwire (KBK handler.c char_from_room 1803-1824, char_to_room 1963-2006) -------------


@api.hook(api.hooks.leaving_room)
def leaving_room(ch: Living, room: Room) -> None:
    """KBK char_from_room: a player who leaves the room of its own tripwire
    loses it."""
    raffects = _raffects()
    if ch.is_npc() or not raffects.is_affected_room(room, "tripwire"):
        return
    for raf in room.affected[:]:
        if raf in room.affected and raf.type == "tripwire" and raffects.owner(raf) is ch:
            ch.affect_strip("tripwire")
            ch.send("You lost your trip wire.\n")
            raffects.affect_strip_room(room, "tripwire")


_TRIPS = {
    75: (
        "As you walk into the room, you stumble and fall over a concealed tripwire!",
        "As $n walks into the room, $e stumbles and falls over a concealed tripwire!",
    ),
    100: (
        "As you fly into the room, you find yourself caught on a concealed tripwire and lose your balance!",
        "As $n flies into the room, $e is caught upon a concealed tripwire and loses his equilibrium!",
    ),
    125: (
        "Your legs sweep from under you as you trigger a masterfully-placed tripwire!",
        "$n's legs sweep out from under $m as $e triggers a masterfully-placed tripwire!",
    ),
}


@api.hook(api.hooks.entered_room)
def entered_room(ch: Living, room: Room) -> None:
    """KBK char_to_room: a player not of its maker's cabal or group trips a
    wire: a low one if it does not fly, a high one if it flies, an advanced
    one always (and falls hard). The wire and its maker's affect go."""
    raffects, state = _raffects(), _state()
    if not raffects.is_affected_room(room, "tripwire") or ch.is_immortal():
        return
    if api.pack_module("kbk/lib/progs_helpers.py").is_ghost(ch):
        return
    for raf in room.affected[:]:
        owner = raffects.owner(raf)
        if owner is None or raf not in room.affected or raf.type != "tripwire":
            continue
        if state.char(ch).cabal == state.char(owner).cabal or ch.is_same_group(owner) or ch.is_npc() or ch is owner:
            continue
        flying = ch.is_affected(AffectFlag.FLYING)
        if not ((raf.level == 75 and not flying) or (raf.level == 100 and flying) or raf.level == 125):
            continue
        to_char, to_room = _TRIPS[raf.level]
        handler_game.act(to_char, ch, None, None, merc.TO_CHAR)
        handler_game.act(to_room, ch, None, None, merc.TO_ROOM)
        handler_game.act("$N wanders into your tripwire!", owner, None, ch, merc.TO_CHAR)
        if raf.level == 125:
            kbk_fight = _kbk_fight()
            kbk_fight.damage_newer(
                ch, ch, game_utils.number_range(160, 190), merc.TYPE_UNDEFINED, merc.DAM_BASH, True,
                kbk_fight.HIT_UNBLOCKABLE, kbk_fight.HIT_NOADD, kbk_fight.HIT_NOMULT, "The fall", kbk_fight.PLURAL,
                kbk_fight.DAM_NOT_POSSESSIVE, None, False,
            )
        state_checks.WAIT_STATE(ch, merc.PULSE_VIOLENCE * 2)
        owner.affect_strip("tripwire")
        raffects.affect_strip_room(room, "tripwire")


# --- the explosive (KBK update.c obj_update 1459-1506) -----------------------------------------


def _explosive_affect(ch: Living, sn: str, name: str, msg: str, duration: int, level: int) -> None:
    state = _state()
    paf = handler_game.AFFECT_DATA(type=sn, duration=duration, level=level)
    state.affect(paf).name = name
    state.affect(paf).affect_list_msg = msg
    state.affect(paf).aftype = state.AFT_SKILL
    ch.affect_add(paf)


@api.hook(api.hooks.item_expired)
def item_expired(item: Items) -> None:
    """KBK update.c obj_update 1459-1506: a planted explosive whose timer ran
    out bursts in the hands of who carries it (not in a container). One in a
    room bursts unseen: KBK's act there has no character, and shows nothing."""
    if item.vnum != OBJ_VNUM_THIEF_PLANT_EXPLOSIVE:
        return
    where = item.environment
    if where is None or not where.is_living:
        return  # in a room, or in a container: KBK's obj->carried_by is NULL
    carrier = cast("Living", where)  # Living: is_living above
    carrier.send("%s suddenly ignites and explodes into a million fragments!\n" % item.short_descr)
    handler_game.act("$n's $p suddenly ignites and explodes into a million fragments!", carrier, item, None, merc.TO_ROOM)
    progs = api.pack_module("kbk/lib/progs_helpers.py")
    look = api.pack_module("kbk/commands/cmds_info_look.py")
    if look.is_newbie(carrier) or progs.is_ghost(carrier):
        carrier.send("The gods protect you from harm.\n")
        return
    if game_utils.number_percent() <= 20:
        _explosive_affect(carrier, "critical strike", "fragmentation wounds", "induces uncontrollable bleeding", 5, 5)
        carrier.send("Fragments of the explosive pierce deep into your flesh!\n")
    if game_utils.number_percent() <= 20:
        _explosive_affect(
            carrier, "deafen", "explosive deafening", "prevents casting and induces a deafened state", 2, 50
        )
        carrier.send("Everything goes silent as the loud explosion consumes your hearing.\n")
    dam = (item.level * game_utils.c_div(item.level, 2) + 3) * 19
    kbk_fight = _kbk_fight()
    af_owner = _raffects().player_named(item.owner)
    kbk_fight.damage_newer(
        af_owner if af_owner is not None else carrier, carrier, dam, merc.TYPE_UNDEFINED, merc.DAM_NONE, True,
        kbk_fight.HIT_UNBLOCKABLE, kbk_fight.HIT_NOADD, kbk_fight.HIT_NOMULT, "A sudden explosion", kbk_fight.PLURAL,
        kbk_fight.DAM_NOT_POSSESSIVE, None, af_owner is not None,
    )
