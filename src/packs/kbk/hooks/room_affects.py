"""KBK's affects of rooms at work (lib/room_affects_helpers.py has KBK's
functions): when they count down, the blizzard's cold (its tick_fun, in
spells/classes_tracerah.py), the owner's going, and the tripwire (KBK
handler.c char_to_room and char_from_room, so any arrival trips it). The
explosive that a thief plants is lib/sys_update.py's, with KBK's obj_update.

What a room's affect does to one who walks (hurricane, randomizer, snare,
drag snare, alarm) is in KBK's walk, lib/sys_world.py move_char, at the
places KBK act_move.c move_char has it.

KBK's own messages when a room's affect ends: none. KBK's room_update shows
nothing, and affect_to_room clears the only end_fun (blizzard_end,
tracerah.c 2093 and handler.c 3996), so hooks.room_affect_ended has no
listener here.
"""

from __future__ import annotations

from typing import TYPE_CHECKING, Literal

from rom24 import api, game_utils, handler_game, merc, state_checks
from rom24.flags import AffectFlag

if TYPE_CHECKING:
    import types

    from rom24.handler_game import AFFECT_DATA
    from rom24.handler_room import Room
    from rom24.living import Living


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
    if ch.is_npc() or not raffects.room_affected(room, "tripwire"):
        return
    for raf in room.affected[:]:
        if raf in room.affected and raf.type == "tripwire" and _state().owner(raf) is ch:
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
    if not raffects.room_affected(room, "tripwire") or ch.is_immortal():
        return
    if state.is_ghost(ch):
        return
    for raf in room.affected[:]:
        owner = state.owner(raf)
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
                ch,
                ch,
                game_utils.number_range(160, 190),
                merc.TYPE_UNDEFINED,
                merc.DAM_BASH,
                True,
                kbk_fight.HIT_UNBLOCKABLE,
                kbk_fight.HIT_NOADD,
                kbk_fight.HIT_NOMULT,
                "The fall",
                kbk_fight.PLURAL,
                kbk_fight.DAM_NOT_POSSESSIVE,
                None,
                False,
            )
        state_checks.WAIT_STATE(ch, merc.PULSE_VIOLENCE * 2)
        owner.affect_strip("tripwire")
        raffects.affect_strip_room(room, "tripwire")
