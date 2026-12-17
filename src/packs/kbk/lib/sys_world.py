"""KBK's internal rules of the world that its commands and its engine share
(KBK act_move.c move_char and the triggers it fires, act_comm.c
die_follower and is_same_group, comm.c reverse_txt). hooks/sys_world.py
hands the engine's decisions to these. Shared code of the pack (README,
"Shared code"): it registers nothing and keeps no state.

    sys_world = api.pack_module("kbk/lib/sys_world.py")
    sys_world.move_char(ch, merc.DIR_NORTH, False)

Each roll is game_utils' (number_bits, number_percent, number_range), called
where KBK's C calls it, so the draws come in KBK's order.

What KBK's move_char does that this does not:

- A centurion's toll: the empire is not here, so nobody has paid one
  (empire_pay stays 0), and an anathema meets a wall.
"""

from __future__ import annotations

import logging
from typing import TYPE_CHECKING, Any, cast

from rom24 import (
    api,
    db,
    fight,
    game_utils,
    handler_ch,
    handler_game,
    instance,
    merc,
    object_creator,
    prog_triggers,
    state_checks,
)
from rom24.flags import ActFlag, AffectFlag, ExitFlag, OffFlag, RoomFlag

if TYPE_CHECKING:
    from rom24.handler_npc import Npc
    from rom24.handler_room import Room
    from rom24.living import Living

logger = logging.getLogger(__name__)

# KBK merc.h 1854-1867: the sectors past stock's.
SECT_ROAD = 11
SECT_UNDERWATER = 12
SECT_MAX = 13
# KBK act_move.c 44-46: movement_loss[SECT_MAX], its last two left 0 by C.
MOVEMENT_LOSS = (1, 2, 2, 3, 4, 6, 4, 1, 6, 10, 6, 0, 0)
ANGEL = merc.MAX_LEVEL - 7  # KBK merc.h 227
MOB_VNUM_ENFORCER = 4524  # KBK merc.h 864
MOB_VNUM_CENTURION = 8102  # KBK merc.h, morecabal.c is_centurion
MOB_VNUM_HYDRA = 13724  # KBK merc.h 879
MOB_VNUM_BONES = 13725  # KBK merc.h 880
MOB_VNUM_PIRANHA = 27501  # KBK act_move.c 3492
BONE_ROOMS = (13868, 13869, 13871, 13872, 13884, 13873)  # KBK act_move.c 3023
HYDRA_ROOM = 13874  # KBK act_move.c 3116
PROTECTED_CITIES = ("midgaard.are", "newthalos.are", "tarvalon.are", "arkham.are")  # KBK tracerah.c is_protected_city
CAMOUFLAGE_SECTORS = (merc.SECT_FOREST, merc.SECT_MOUNTAIN, merc.SECT_HILLS, merc.SECT_FIELD, merc.SECT_DESERT)
OPEN_SECTORS = (merc.SECT_CITY, SECT_ROAD, merc.SECT_INSIDE)  # one may stay hidden moving into these


def _state() -> Any:  # noqa: ANN401 the module lib/state.py
    return api.pack_module("kbk/lib/state.py")


def _room(ch: Living) -> Room:
    return cast("Room", ch.in_room)  # Room: KBK reads ch->in_room here, as one who moves is somewhere


def _raffects() -> Any:  # noqa: ANN401 the module lib/room_affects_helpers.py
    """The engine's room affects, as KBK reads them (lib/room_affects_helpers.py)."""
    return api.pack_module("kbk/lib/room_affects_helpers.py")


def imm_in_room(fmt: str, ch: Living, arg2: str | None = None) -> None:
    """KBK comm.c act_new TO_IMMINROOM 56-57: to each immortal in the room
    but ``ch`` who sees ``ch``."""
    for to in _state().people(ch.in_room):
        if to is not ch and state_checks.IS_IMMORTAL(to) and to.can_see(ch):
            handler_game.act(fmt.replace("$T", arg2 or ""), ch, None, to, merc.TO_VICT)


# --- out of hiding (the un_ functions of act_move.c) --------------------------------------------

# KBK const.c race_table 3, 4 and 5: they sneak by nature (un_sneak).
NATURAL_SNEAKS = ("elf", "svirfnebli", "dark-elf")


def un_camouflage(ch: Living) -> None:
    """KBK act_move.c un_camouflage 2289-2298."""
    camouflage = _state().flag(AffectFlag, "camouflage")
    if ch.is_affected(camouflage):
        ch.affected_by &= ~camouflage
        handler_game.act("$n steps out from their cover.", ch, None, None, merc.TO_ROOM)
        ch.send("You step out from your cover.\n")


def un_hide(ch: Living) -> None:
    """KBK act_move.c un_hide 2314-2323."""
    if ch.is_affected(AffectFlag.HIDE):
        ch.affected_by &= ~AffectFlag.HIDE
        handler_game.act("$n steps out of the shadows.", ch, None, None, merc.TO_ROOM)
        ch.send("You step out of the shadows.\n")


def un_invis(ch: Living) -> None:
    """KBK act_move.c un_invis 2325-2336."""
    if ch.is_affected(AffectFlag.INVISIBLE):
        ch.affect_strip("invisibility")
        ch.affect_strip("mass invis")
        ch.affected_by &= ~AffectFlag.INVISIBLE
        handler_game.act("$n fades into existence.\n", ch, None, None, merc.TO_ROOM)  # KBK's act has a \n\r too
        ch.send("You fade into existence.\n")


def un_sneak(ch: Living) -> None:
    """KBK act_move.c un_sneak 2337-2349."""
    if ch.race.name in NATURAL_SNEAKS:
        return
    if ch.is_affected(AffectFlag.SNEAK):
        ch.affect_strip("sneak")
        ch.affected_by &= ~AffectFlag.SNEAK
        ch.send("You trample around loudly again.\n")


def un_earthfade(ch: Living) -> None:
    """KBK act_move.c un_earthfade 2351-2364."""
    if ch.is_affected("earthfade"):
        ch.affect_strip("earthfade")
        handler_game.act("$n slowly emerges from the ground.", ch, None, None, merc.TO_ROOM)
        ch.send("You slowly emerge from the ground.\n")
        state_checks.WAIT_STATE(ch, 8)


def un_duo(ch: Living) -> None:
    """KBK act_move.c un_duo 2366-2376."""
    if ch.is_affected("duo dimension"):
        ch.affect_strip("duo dimension")
        handler_game.act("$n pops back into existence.", ch, None, None, merc.TO_ROOM)
        ch.send("You step back into three dimensions.\n")
        state_checks.WAIT_STATE(ch, 2)


def revealed(ch: Living) -> bool:
    """Faerie fog, faerie fire or incandescense. KBK's gsn_incandescense is never
    set (db.c 444), so it is KBK's skill 0; no affect here has that name."""
    return bool(ch.is_affected("faerie fog") or ch.is_affected("faerie fire") or ch.is_affected("incandescense"))


def visible(ch: Living) -> None:
    """KBK act_move.c do_visible 2378-2387: out of every way of hiding."""
    un_earthfade(ch)
    un_camouflage(ch)
    un_hide(ch)
    un_invis(ch)
    un_sneak(ch)
    un_duo(ch)


def un_forest_blend(ch: Living) -> None:
    """KBK act_move.c un_forest_blend 3384-3392."""
    if not ch.is_affected("forest blending"):
        return
    handler_game.act("$n steps into the open from the surrounding forest.", ch, None, None, merc.TO_ROOM)
    handler_game.act("You step into the open from the surrounding forest.", ch, None, None, merc.TO_CHAR)
    ch.affect_strip("forest blending")


def un_blackjack(ch: Living) -> None:
    """KBK act_move.c un_blackjack 2300-2305. KBK's C never calls it."""
    if ch.is_affected("blackjack"):
        ch.affect_strip("blackjack")


def un_garrotte(ch: Living) -> None:
    """KBK act_move.c un_garrotte 2307-2312. KBK's C never calls it."""
    if ch.is_affected("garrotte"):
        ch.affect_strip("garrotte")


# --- ways and places --------------------------------------------------------------------------


def find_door(ch: Living, arg: str) -> int:
    """KBK act_move.c find_door 759: the door, or -1 (no such keyword), -2 (no
    exit that way) or -3 (no door that way). It says nothing itself."""
    names = {
        "n": 0,
        "north": 0,
        "e": 1,
        "east": 1,
        "s": 2,
        "south": 2,
        "w": 3,
        "west": 3,
        "u": 4,
        "up": 4,
        "d": 5,
        "down": 5,
    }
    room = cast("Room", ch.in_room)  # Room: one who looks for a door is somewhere
    door = names.get(arg.lower())
    if door is None:
        for door in range(6):
            pexit = room.exit[door]
            if pexit and pexit.exit_info & ExitFlag.ISDOOR and pexit.keyword and game_utils.is_name(arg, pexit.keyword):
                return door
        return -1
    pexit = room.exit[door]
    if pexit is None:
        return -2
    if not pexit.exit_info & ExitFlag.ISDOOR:
        return -3
    return door


def in_wilderness(ch: Living) -> bool:
    """KBK act_move.c isInWilderness 3463-3470."""
    room = ch.in_room
    return room is not None and room.sector_type in (
        merc.SECT_FIELD,
        merc.SECT_FOREST,
        merc.SECT_HILLS,
        merc.SECT_MOUNTAIN,
        merc.SECT_DESERT,
    )


def random_room(ch: Living) -> Room:
    """KBK act_enter.c get_random_room 37-50: stock's, and never a room
    without gates."""
    no_gate = _state().flag(RoomFlag, "no_gate")
    while True:
        ids = instance.instances_by_room.get(game_utils.number_range(0, 65535))
        if not ids:
            continue
        room = instance.rooms[ids[0]]
        if (
            ch.can_see_room(room.instance_id)
            and not room.is_private()
            and not room.room_flags & (RoomFlag.PRIVATE | RoomFlag.SOLITARY | RoomFlag.SAFE | no_gate)
            and (ch.is_npc() or ch.act & ActFlag.AGGRESSIVE or not room.room_flags & RoomFlag.LAW)
        ):
            return room


# --- move_char --------------------------------------------------------------------------------


def move_char(ch: Living, door: int, follow: bool) -> None:  # noqa: C901, PLR0911, PLR0912, PLR0915 KBK's one long function, in its order
    """KBK act_move.c move_char 61-578."""
    state = _state()
    if door < 0 or door > 5:
        logger.error("BUG: Do_move: bad door %d.", door)
        return
    if ch.in_room is None:
        return
    if ch.is_npc() and state.mob_vnum(ch) == MOB_VNUM_CENTURION:  # morecabal.c is_centurion
        return
    if not ch.is_npc():
        if ch.is_affected("chameleon"):
            ch.affect_strip("chameleon")
        if ch.is_affected("confuse") and game_utils.number_percent() > 60:
            handler_game.act("You feel very confused.", ch, None, None, merc.TO_CHAR)
            handler_game.act("$n looks confused.", ch, None, None, merc.TO_ROOM)
            door = game_utils.number_range(0, 5)
    in_room = _room(ch)
    pexit = in_room.exit[door]
    if pexit is None or not pexit.to_room or not ch.can_see_room(pexit.to_room):
        ch.send("Alas, you cannot go that way.\n")
        return
    to_room = instance.rooms[pexit.to_room]
    if _hurricane(ch, to_room, 2) or _hurricane(ch, in_room, 1):
        return
    if ch.is_npc() and state.mob_vnum(ch) == MOB_VNUM_ENFORCER and _area_file(to_room) not in PROTECTED_CITIES:
        return
    _water(ch, in_room, to_room)
    if _randomized(in_room):
        for _try in range(1000):
            d0 = game_utils.number_range(0, 5)
            other = in_room.exit[d0]
            if other is None or not other.to_room or not ch.can_see_room(other.to_room):
                continue
            door, pexit, to_room = d0, other, instance.rooms[other.to_room]
            break
    if _centurions_block(ch, door):
        return
    if (
        pexit.exit_info & ExitFlag.CLOSED
        and (not ch.is_affected(AffectFlag.PASS_DOOR) or pexit.exit_info & ExitFlag.NOPASS)
        and not state_checks.IS_TRUSTED(ch, ANGEL)
    ):
        handler_game.act("You can't go that way.", ch, None, pexit.keyword, merc.TO_CHAR)
        return
    master = instance.characters.get(ch.master) if ch.master else None
    if ch.is_affected(AffectFlag.CHARM) and master is not None and in_room is master.in_room:
        ch.send("What?  And leave your beloved master?\n")
        return
    if not ch.is_room_owner(to_room) and to_room.is_private():
        ch.send("That room is private right now.\n")
        return
    if not ch.is_npc() and state.is_newbie(ch) and state.is_explore(to_room):
        ch.send("You are too young to go there.\n")
        return
    if not ch.is_npc() and state.char(ch).ghost_timer > 0 and state.is_explore(to_room):
        state.char(ch).ghost_timer = 0  # KBK 248-249: a short ghost that explores takes its form
    if not ch.is_npc() and not _pays_the_way(ch, door, in_room, to_room, state):
        return
    if ch.is_affected("forest blending"):
        un_forest_blend(ch)
    if ch.is_affected("drag snare"):  # KBK const.c 9514: gsn_dragsnare is "drag snare"
        ch.affect_strip("drag snare")
    creeps = ch.is_affected("creep")
    if ch.is_affected(state.flag(AffectFlag, "camouflage")) and not creeps:
        un_camouflage(ch)
    un_earthfade(ch)
    if ch.is_affected(AffectFlag.HIDE) and to_room.sector_type not in OPEN_SECTORS and not creeps:
        un_hide(ch)
    dir_name = merc.dir_name[door]
    seen = (
        ch.invis_level < merc.LEVEL_HERO
        and not creeps
        and not ch.is_affected(AffectFlag.SNEAK)
        and state.skill(ch, "shadowstep") <= 90
    )
    if seen:
        un_hide(ch)
        handler_game.act(_leaving(ch, in_room, to_room), ch, None, dir_name, merc.TO_ROOM)
    else:
        imm_in_room("IMM: $n sneaks $T.", ch, dir_name)
    if to_room.sector_type not in CAMOUFLAGE_SECTORS:
        un_camouflage(ch)
    if not ch.is_npc():
        state.char(ch).track_dir[in_room.vnum] = door + 1  # KBK 383-387: tracking stuff
        state.char(ch).empire_prev = in_room.vnum
    in_room.get(ch)
    to_room.put(ch)
    prog_triggers.fire_entry(to_room, ch)  # KBK handler.c char_to_room 2009: the room's entry prog
    arrives = not ch.is_affected(AffectFlag.SNEAK) and ch.invis_level < merc.LEVEL_HERO and not creeps
    if arrives and state.skill(ch, "shadowstep") <= 90:
        handler_game.act(_arriving(ch, in_room, to_room, dir_name), ch, None, dir_name, merc.TO_ROOM)
    else:
        imm_in_room("IMM: $n sneaks in.", ch)
    ch.do_look("auto")
    snared = _snare(ch, to_room, state)
    if _dragsnare(ch, in_room, to_room):
        return
    _greet(ch, to_room)
    if in_room is to_room:  # no circular follows
        return
    _followers(ch, in_room, door)
    if snared and _raffects().room_affected(to_room, "snare"):
        _raffects().affect_strip_room(to_room, "snare")
    if not ch.is_npc() and ch.in_room is not None:
        state.char(ch).track_dir[ch.in_room.vnum] = 0  # KBK 536-537
    murder_entry_trigger(ch)
    piranha_check(ch)
    _alarms(ch)
    if not ch.is_npc():
        move_prog_bones(ch)
        move_prog_hydra(ch)
    if ch.is_affected("parting blow"):
        ch.affect_strip("parting blow")
    if ch.is_affected("blackjack"):
        ch.affect_strip("blackjack")


def _area_file(room: Room) -> str:
    return room.in_area.file_name if room.in_area else ""


def _randomized(room: Room) -> bool:
    """KBK IS_ROOM_AFFECTED(room, AFF_ROOM_RANDOMIZER) (act_move.c 162): the
    randomizer's affect sets that bit (extra.c 321)."""
    raffects = _raffects()
    return bool(raffects.room_affected(room, raffects.AFF_ROOM_RANDOMIZER))


def _hurricane(ch: Living, room: Room, times: int) -> bool:
    """KBK act_move.c 107-135: a hurricane in the room one goes to (``times``
    2) or leaves (1) knocks one down. True: it did. The blow is its maker's
    (find_char_by_name, a player), else one's own."""
    raffects = _raffects()
    if not raffects.room_affected(room, "hurricane") or ch.is_immortal():
        return False
    raf = raffects.room_affect_find(room, "hurricane")
    fight_lib = api.pack_module("kbk/lib/fight.py")
    handler_game.act(
        "A billowing wind knocks you down, preventing you from heading that way!", ch, None, None, merc.TO_CHAR
    )
    handler_game.act("A billowing wind knocks $n down!", ch, None, None, merc.TO_ROOM)
    owner = _state().owner(raf)
    dam = raf.level * times + game_utils.number_range(1, 5)
    fight_lib.damage_newer(
        owner if owner is not None else ch,
        ch,
        dam,
        merc.TYPE_UNDEFINED,
        fight_lib.DAM_WIND,
        True,
        fight_lib.HIT_UNBLOCKABLE,
        fight_lib.HIT_NOADD,
        fight_lib.HIT_NOMULT,
        "fall",
        fight_lib.PLURAL,
        fight_lib.DAM_POSSESSIVE,
        None,
        False,
    )
    state_checks.WAIT_STATE(ch, 2 * merc.PULSE_VIOLENCE)
    return True


def _water(ch: Living, in_room: Room, to_room: Room) -> None:
    """KBK act_move.c 140-160: one who dives under water holds its breath
    (an unseen "drowning"), and gasps when it comes up."""
    state = _state()
    if (
        in_room.sector_type != SECT_UNDERWATER
        and to_room.sector_type == SECT_UNDERWATER
        and not ch.is_affected("water breathing")
        and not ch.is_affected("drowning")
        and not ch.is_immortal()
    ):
        ch.send("You take a deep breath and plunge below the water's surface.\n")
        handler_game.act("$n takes a deep breath and plunges below the water's surface.", ch, None, None, merc.TO_ROOM)
        af = handler_game.AFFECT_DATA()
        af.where, af.type, af.level, af.duration = merc.TO_AFFECTS, "drowning", 1, -1
        state.affect(af).aftype = state.AFT_INVIS
        ch.affect_add(af)
    if (
        in_room.sector_type == SECT_UNDERWATER
        and to_room.sector_type != SECT_UNDERWATER
        and ch.is_affected("drowning")
        and not ch.is_affected("water breathing")
    ):
        ch.send("You gasp for air as you surface.\n")
        ch.affect_strip("drowning")


def _centurions_block(ch: Living, door: int) -> bool:
    """KBK act_move.c 178-222: each Imperial Centurion in the room asks a
    player for the toll (morecabal.c pay_howmuch: 20 a level). True: the
    way is blocked."""
    cabals = api.pack_module("kbk/lib/cabals_helpers.py")
    state = _state()
    count = sum(1 for one in state.people(ch.in_room) if one.is_npc() and state.mob_vnum(one) == MOB_VNUM_CENTURION)
    if not count or ch.is_immortal() or state.is_newbie(ch) or ch.is_npc():
        return False
    held = state.char(ch)
    if held.ghost_timer > 0:  # KBK 183: no toll of a short ghost
        return False
    for _centurion in range(count):
        if held.empire == cabals.EMPIRE_ANATH:
            handler_game.act("An Imperial Centurion is infuriated and blocks your path!", ch, None, None, merc.TO_CHAR)
            handler_game.act("An Imperial Centurion is infuriated and blocks $n's path!", ch, None, None, merc.TO_ROOM)
            return True
        if held.empire >= cabals.EMPIRE_BLOOD or held.empire_pay >= ch.level * 20:
            handler_game.act("An Imperial Centurion steps aside and allows you to pass.", ch, None, None, merc.TO_CHAR)
            handler_game.act("An Imperial Centurion steps aside and allows $n to pass.", ch, None, None, merc.TO_ROOM)
            break
        if held.empire_prev:
            way = _room(ch).exit[door]
            if way is not None and way.to_room and instance.rooms[way.to_room].vnum == held.empire_prev:
                handler_game.act(
                    "You turn away from the Centurion and return the way you came.", ch, None, None, merc.TO_CHAR
                )
                handler_game.act(
                    "$n turns away from the Centurion and returns the way $e came.", ch, None, None, merc.TO_ROOM
                )
                break
            handler_game.act("An Imperial Centurion blocks the way.", ch, None, None, merc.TO_CHAR)
            return True
    held.empire_pay = 0
    return False


def _pays_the_way(ch: Living, door: int, in_room: Room, to_room: Room, state: Any) -> bool:  # noqa: ANN401 the module lib/state.py
    """KBK act_move.c 252-322: a player's flight, boat, move progs, and the
    cost in moves and in waiting. False: the player stays."""
    if in_room.sector_type == merc.SECT_AIR or to_room.sector_type == merc.SECT_AIR:
        if not ch.is_affected(AffectFlag.FLYING) and not ch.is_immortal():
            ch.send("You can't fly.\n")
            return False
    if (in_room.sector_type == merc.SECT_WATER_NOSWIM or to_room.sector_type == merc.SECT_WATER_NOSWIM) and not (
        ch.is_affected(AffectFlag.FLYING) or ch.is_affected(state.flag(AffectFlag, "waterbreathing"))
    ):
        boat = ch.is_immortal() or any(
            instance.items[i].item_type == merc.ITEM_BOAT for i in ch.inventory if i in instance.items
        )
        if not boat:
            ch.send("You need a boat to go there.\n")
            return False
    if prog_triggers.move_stopped(ch, in_room, door):
        return False
    move = (
        MOVEMENT_LOSS[min(SECT_MAX - 1, max(0, in_room.sector_type))]
        + MOVEMENT_LOSS[min(SECT_MAX - 1, max(0, to_room.sector_type))]
    )
    cabals = api.pack_module("kbk/lib/cabals_helpers.py")
    pathfinding = state.skill(ch, "pathfinding")
    if pathfinding > 0 and in_wilderness(ch) and not cabals.cabal_down(ch, "rager", False):
        move *= game_utils.c_div(100 - pathfinding, 100)
        state.improve(ch, "pathfinding", True, 1)
    move = game_utils.c_div(move, 2)
    if ch.is_affected(AffectFlag.FLYING) or ch.is_affected(AffectFlag.HASTE):
        move = int(move * 0.75)
    if ch.is_affected(AffectFlag.SLOW):
        move *= 2
    if ch.is_affected("hobble"):
        move *= 10
    if ch.is_affected("bloody shackles"):
        move *= 8
    if ch.move < move:
        ch.send("You are too exhausted.\n")
        return False
    wait = 1
    if pathfinding > 0 and in_wilderness(ch) and not cabals.cabal_down(ch, "sylvan", False):
        wait = game_utils.c_div(100 - pathfinding, 100)
        state.improve(ch, "pathfinding", True, 1)
    if ch.is_affected("hobble"):
        wait = 3
    state_checks.WAIT_STATE(ch, wait)
    ch.move -= move
    return True


def _leaving(ch: Living, in_room: Room, to_room: Room) -> str:
    """KBK act_move.c 357-371: how the room sees one go."""
    if ch.is_affected("door bash"):
        return "$n goes crashing through the door $T."
    if ch.is_affected(AffectFlag.FLYING) and _room(ch).sector_type != SECT_UNDERWATER:
        return "$n flies $T."
    under_from, under_to = in_room.sector_type == SECT_UNDERWATER, to_room.sector_type == SECT_UNDERWATER
    if not under_from and under_to:
        return "$n plunges into the water $Tward."
    if under_from and not under_to:
        return "$n disappears $Tward, beyond the water's surface."
    if under_from and under_to:
        return "$n swims $T."
    return "$n leaves $T."


def _arriving(ch: Living, in_room: Room, to_room: Room, dir_name: str) -> str:
    """KBK act_move.c 395-409: how the room sees one come."""
    if ch.is_affected("door bash"):
        return "The $T door bursts open and $n comes crashing in!"
    if ch.is_affected(AffectFlag.FLYING) and _room(ch).sector_type != SECT_UNDERWATER:
        return "$n flies into the room."
    under_from, under_to = in_room.sector_type == SECT_UNDERWATER, to_room.sector_type == SECT_UNDERWATER
    if not under_from and under_to:
        return "$n plunges into the water from above the surface."
    if under_from and not under_to:
        return "$n emerges from below the water's surface."
    if under_from and under_to:
        return "$n swims in."
    return "$n has arrived."


def _snare(ch: Living, to_room: Room, state: Any) -> bool:  # noqa: ANN401 the module lib/state.py
    """KBK act_move.c 418-448: a ranger's snare in the room holds a player
    who is not of the ranger's group or cabal. True: it caught one."""
    raffects = _raffects()
    if not raffects.room_affected(to_room, "snare") or ch.is_npc():
        return False
    maker = _state().owner(raffects.room_affect_find(to_room, "snare"))
    if (
        maker is None
        or maker is ch
        or fight.is_safe(ch, maker)
        or ch.is_same_group(maker)
        or api.pack_module("kbk/lib/cabals_helpers.py").same(ch, maker)
        or (ch.is_immortal() and not maker.is_immortal())
    ):
        return False
    handler_game.act(
        "A tangled mass of vines descends upon you, entangling you and rendering you immobile!",
        ch,
        None,
        None,
        merc.TO_CHAR,
    )
    handler_game.act(
        "A tangled mass of vines descends upon $n, entangling $m and rendering $m immobile!",
        ch,
        None,
        None,
        merc.TO_ROOM,
    )
    af = handler_game.AFFECT_DATA()
    af.where, af.type, af.level, af.duration = merc.TO_AFFECTS, "snare", ch.level, 1
    af.location, af.modifier, af.bitvector = merc.APPLY_NONE, 0, 0
    state.affect(af).aftype = state.AFT_SKILL
    ch.affect_add(af)
    maker.send("You hear a loud cracking noise as %s stumbles into your snares.\n" % ch.name)
    return True


def _dragsnare(ch: Living, in_room: Room, to_room: Room) -> bool:
    """KBK act_move.c 450-473: a ranger's drag snare pulls a player who does
    not fly to the ranger. True: it did, and the move ends there. KBK
    strips the snare from the room ``ch`` left (``in_room``), as here."""
    raffects = _raffects()
    if not raffects.room_affected(to_room, "drag snare") or ch.is_npc():
        return False
    owner = _state().owner(raffects.room_affect_find(to_room, "drag snare"))
    # KBK's C reads a maker not in the game (NULL) and would crash: nobody is pulled.
    if (
        owner is None
        or not owner.is_affected("drag snare")
        or ch.is_affected(AffectFlag.FLYING)
        or owner.in_room is None
    ):
        return False
    owner.send("You feel someone step into your snare and give it a sharp pull!\n")
    ch.send("You feel a pull on your foot and suddenly you're somewhere else!\n")
    to_room.get(ch)
    there = cast("Room", owner.in_room)
    there.put(ch)
    prog_triggers.fire_entry(there, ch)
    state_checks.WAIT_STATE(ch, merc.PULSE_VIOLENCE)
    raffects.affect_strip_room(in_room, "drag snare")
    owner.affect_strip("drag snare")
    handler_game.act("$N is dragged into the room on the end of your rope!", owner, None, ch, merc.TO_CHAR)
    ch.do_look("auto")
    return True


def _greet(ch: Living, to_room: Room) -> None:
    """KBK act_move.c 475-500: when a player is in the room (``ch`` counts),
    each mob's greet prog, then the entry progs of what ``ch`` carries. KBK
    has no object greet progs (iprog.c)."""
    here = _state().people(to_room)
    if not any(not one.is_npc() for one in here):
        return
    for fch in here:
        if fch.is_npc() and fch.in_room is to_room:
            prog_triggers.fire_greet(cast("Npc", fch), ch, to_room)  # Npc: is_npc() above
    prog_triggers.fire_object_entry(ch, to_room)


def _followers(ch: Living, in_room: Room, door: int) -> None:
    """KBK act_move.c 505-531: who follows ``ch`` comes along, unless ``ch``
    drives a mob before it."""
    for fch in _state().people(in_room):
        if fch.master != ch.instance_id:
            continue
        if fch.is_affected(AffectFlag.CHARM) and fch.position < merc.POS_STANDING:
            fch.do_stand("")
        if fch.position != merc.POS_STANDING or not fch.can_see_room(_room(ch).instance_id):
            continue
        if ch.is_affected("drive"):
            continue
        if _room(ch).room_flags & RoomFlag.LAW and fch.is_npc() and fch.act & ActFlag.AGGRESSIVE:
            handler_game.act("You can't bring $N into the city.", ch, None, fch, merc.TO_CHAR)
            handler_game.act("You aren't allowed in the city.", fch, None, None, merc.TO_CHAR)
            continue
        handler_game.act("You follow $N.", fch, None, ch, merc.TO_CHAR)
        api.hooks.char_moves(fch, door, True)


def _alarms(ch: Living) -> None:
    """KBK act_move.c 553-565: the alarm a caster laid on this room tells it
    who came, once. A mob sets none off."""
    if ch.is_npc():
        return
    state, room = _state(), _room(ch)
    for tch in reversed(list(instance.characters.values())):
        held = state.char(tch)
        if held.alarm and held.alarm == room.vnum:
            tch.send("%s has entered %s.\n" % (state_checks.PERS(ch, tch), room.name))
            held.alarm = 0


# --- what a move sets off ---------------------------------------------------------------------


def murder_entry_trigger(ch: Living) -> None:
    """KBK act_move.c murder_entry_trigger 2755-2786: a mob with the
    spam_murder flag falls on a player it sees, of no more than 5 levels
    above its own."""
    if ch.is_npc():
        return
    state = _state()
    fight_lib = api.pack_module("kbk/lib/fight.py")
    spam_murder = state.flag(OffFlag, "spam_murder")
    for rch in state.people(ch.in_room):
        if not rch.is_npc() or not cast("Npc", rch).off_flags & spam_murder or rch.fighting is not None:
            continue
        if not rch.can_see(ch) or state.char(rch).last_fought or fight.is_safe(rch, ch):
            continue
        if rch.level < ch.level - 5:
            continue
        api.pack_module("kbk/lib/extra_helpers.py").myell(ch, "Help! I'm being attacked by %s!" % rch.short_descr)
        fight_lib.multi_hit(rch, ch, merc.TYPE_UNDEFINED)


def piranha_check(ch: Living) -> None:
    """KBK act_move.c EsiraenPiranhaCheck 3472-3505: one in ten steps on the
    Esiraen River (rooms 27500-27515) brings a piranha, while there are no
    more than 12."""
    room = ch.in_room
    if ch.is_npc() or room is None or _state().is_newbie(ch) or ch.invis_level > 51:
        return
    area = room.in_area.name if room.in_area else ""
    if area.lower() != "esiraen river" or game_utils.number_percent() > 10:
        return
    if room.vnum > 27515 or room.vnum < 27500:
        return
    template = instance.npc_templates.get(MOB_VNUM_PIRANHA)
    if template is None or db.npc_count(MOB_VNUM_PIRANHA) > 12:
        return
    piranha = object_creator.create_mobile(template)
    room.put(piranha)
    handler_game.act("A vicious piranha appears out of nowhere and darts towards you!", ch, None, None, merc.TO_CHAR)
    api.pack_module("kbk/lib/fight.py").multi_hit(piranha, ch, merc.TYPE_UNDEFINED)


_BONE_WORDS = (
    "",  # KBK's case 0 leaves the buffer as it was: nothing sensible is said
    "Die, thou who invades out rest!",
    "%s, you shall pay for your desecration of our bones!",
    "Flesh...flesh for us at last...",
    "I feel the warmth of life...give me your body so i may live!",
    "I sense your warm blood...let me feed...",
)


def _one_of_the_group(ch: Living) -> Living:
    """KBK act_move.c 3054-3060: the first of ``ch``'s group in the room
    that wins number_bits(2) == 0; else ``ch``."""
    for vch in cast("list[Living]", _state().people(ch.in_room)):
        if vch.is_same_group(ch) and game_utils.number_bits(2) == 0:
            return vch
    return ch


def move_prog_bones(ch: Living) -> None:
    """KBK act_move.c move_prog_bones 3011-3106: in the boneyard (6 rooms),
    one step in five raises one to four skeletons."""
    room = _room(ch)
    if room.vnum not in BONE_ROOMS or game_utils.number_percent() > 20:
        return
    template = instance.npc_templates.get(MOB_VNUM_BONES)
    if template is None:
        return
    fight_lib = api.pack_module("kbk/lib/fight.py")
    bone1 = object_creator.create_mobile(template)
    handler_game.act("The bones around you suddenly stir and rise up!", ch, None, None, merc.TO_CHAR)
    handler_game.act("The bones around you suddenly stir and rise up!", ch, None, None, merc.TO_ROOM)
    words = _BONE_WORDS[game_utils.number_range(0, 5)]
    words = words % ch.name if "%s" in words else words
    targets = [_one_of_the_group(ch) for _vch in range(3)]
    num = game_utils.number_range(1, 4)
    room.put(bone1)
    if words:
        bone1.do_say(words)
    fight_lib.multi_hit(bone1, ch, merc.TYPE_UNDEFINED)
    for n, victim in enumerate(targets, start=2):
        if num < n:
            break
        bone = object_creator.create_mobile(template)
        room.put(bone)
        handler_game.act("$n rises up and attacks!", bone, None, None, merc.TO_ROOM)
        fight_lib.multi_hit(bone, victim, merc.TYPE_UNDEFINED)


def move_prog_hydra(ch: Living) -> None:
    """KBK act_move.c move_prog_hydra 3108-3148: a player in the wrecks
    (room 13874) wakes the hydra, if none is in the game."""
    if ch.is_npc() or _room(ch).vnum != HYDRA_ROOM:
        return
    if db.npc_count(MOB_VNUM_HYDRA):
        return
    template = instance.npc_templates.get(MOB_VNUM_HYDRA)
    if template is None:
        return
    hydra = object_creator.create_mobile(template)
    _room(ch).put(hydra)
    handler_game.act("The broken wood of the ships explodes as $n rises up in fury!", hydra, None, None, merc.TO_ROOM)
    vch = _one_of_the_group(ch)
    api.pack_module("kbk/lib/extra_helpers.py").myell(vch, "Help! %s is attacking me!" % state_checks.PERS(hydra, vch))
    api.pack_module("kbk/lib/fight.py").multi_hit(hydra, vch, merc.TYPE_UNDEFINED)


# --- the group --------------------------------------------------------------------------------


def is_same_group(ach: Living, bch: Living) -> bool:
    """KBK act_comm.c is_same_group 2448-2469: a mob that follows one who
    has a leader counts in that leader's group (a charmie of a grouped
    player)."""
    return _head(ach) is _head(bch)


def _head(ch: Living) -> Living:
    if ch.leader is None:
        return ch
    leader = instance.characters.get(ch.leader, ch)
    if ch.is_npc() and leader.leader is not None:
        return instance.characters.get(leader.leader, leader)
    return leader


def die_follower(ch: Living) -> None:
    """KBK act_comm.c die_follower 2060-2098: ``ch`` stops following; a
    charmed or animated mob that follows it fades away and leaves the game;
    the others stop following, and one it leads leads itself. KBK walks
    char_list, newest first (as the engine's die_follower). The engine's
    followers_at_extract (hooks/remainder_handler.py), KBK's nofollow and a
    permanent ghost (hooks/ghosts.py) ask it."""
    if ch.master:
        handler_ch.stop_follower(ch)
    ch.leader = None
    for fch in reversed(list(instance.characters.values())):
        if fch.instance_id not in instance.characters:
            continue  # gone with an earlier one
        if fch.is_npc() and (fch.is_affected("animate dead") or fch.is_affected(AffectFlag.CHARM)):
            if fch.master == ch.instance_id:
                fch.affected_by &= ~AffectFlag.CHARM
                fch.affect_strip("animate dead")
                handler_game.act("$n slowly fades away.", fch, None, None, merc.TO_ROOM)
                fch.extract(True)
        else:
            if fch.master == ch.instance_id:
                handler_ch.stop_follower(fch)
            if fch.leader == ch.instance_id:
                fch.leader = fch.instance_id


# --- the looking glass ------------------------------------------------------------------------


def reverse_txt(text: str) -> str:
    """KBK comm.c reverse_txt 3638-3680 and reverse_word 3682-3708: each word
    spelled backward, its capitals kept in place. A word is letters and
    digits, with a hyphen or an apostrophe between two of them; a colour
    code ("{x") is no part of one."""
    out: list[str] = []
    i, n = 0, len(text)
    while i < n:
        c = text[i]
        if c == "{" and i + 1 < n:
            out.append(text[i : i + 2])
            i += 2
            continue
        if not c.isalnum() or not c.isascii():
            out.append(c)
            i += 1
            continue
        start = i
        while i < n and (
            (text[i].isalnum() and text[i].isascii())
            or (text[i] in "-'" and i + 1 < n and text[i + 1].isalnum() and text[i + 1].isascii())
        ):
            i += 1
        # KBK swaps a word when the character after it ends it: a word that
        # ends the text stays as it is.
        out.append(_reverse_word(text[start:i]) if i < n else text[start:i])
    return "".join(out)


def _reverse_word(word: str) -> str:
    """KBK comm.c reverse_word: two letters swap places; when one is a
    capital and the other not, each changes case, so the capitals stay
    where they were. (KBK's C also shifts a digit paired with a capital by
    32, to a control character; a digit stays a digit here.)"""
    chars = list(word)
    last = len(chars) - 1
    for i in range(len(chars) // 2):
        left, right = chars[i], chars[last - i]
        if left.isupper() != right.isupper():
            left, right = left.swapcase(), right.swapcase()
        chars[i], chars[last - i] = right, left
    return "".join(chars)
