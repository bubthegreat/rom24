"""KBK's affects of rooms at work (lib/room_affects_helpers.py has KBK's
functions): when they count down, the blizzard's cold (its tick_fun, in
spells/classes_tracerah.py), the owner's going, the tripwire, what a room's
affect does to one who walks (KBK act_move.c move_char), the alarm, and the
explosive that a thief plants (KBK update.c obj_update).

KBK's own messages when a room's affect ends: none. KBK's room_update shows
nothing, and affect_to_room clears the only end_fun (blizzard_end,
tracerah.c 2093 and handler.c 3996), so hooks.room_affect_ended has no
listener here.
"""

from __future__ import annotations

from typing import TYPE_CHECKING, Literal, cast

from rom24 import api, fight, game_utils, handler_game, instance, merc, state_checks
from rom24.flags import AffectFlag

if TYPE_CHECKING:
    import types

    from rom24.handler_game import AFFECT_DATA
    from rom24.handler_item import Items
    from rom24.handler_room import Room
    from rom24.living import Living

DAM_WIND = 22  # KBK merc.h 983: a damage type the engine lacks
OBJ_VNUM_THIEF_PLANT_EXPLOSIVE = 218  # KBK merc.h 1310
# Who sprang a snare in the walk now going on (KBK move_char's local
# snaretripped): the walker's id to the room. moved() takes it out.
_snared: dict[int, int] = {}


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


# --- a walk (KBK act_move.c move_char) -----------------------------------------------------------


def _hurricane(ch: Living, room: Room, times: int) -> bool:
    """KBK act_move.c 107-135: a hurricane in the room one heads to (level
    times 2) or stands in (level times 1) knocks one down, unless an immortal."""
    raffects = _raffects()
    if ch.is_immortal() or not raffects.is_affected_room(room, "hurricane"):
        return False
    hurr = cast("AFFECT_DATA", raffects.room_affect_find(room, "hurricane"))  # AFFECT_DATA: is_affected_room above
    handler_game.act("A billowing wind knocks you down, preventing you from heading that way!", ch, None, None, merc.TO_CHAR)
    handler_game.act("A billowing wind knocks $n down!", ch, None, None, merc.TO_ROOM)
    hurr_owner = raffects.owner(hurr)
    kbk_fight = _kbk_fight()
    kbk_fight.damage_newer(
        hurr_owner if hurr_owner is not None else ch, ch, hurr.level * times + game_utils.number_range(1, 5),
        merc.TYPE_UNDEFINED, DAM_WIND, True, kbk_fight.HIT_UNBLOCKABLE, kbk_fight.HIT_NOADD, kbk_fight.HIT_NOMULT,
        "fall", kbk_fight.PLURAL, kbk_fight.DAM_POSSESSIVE, None, False,
    )
    state_checks.WAIT_STATE(ch, 2 * merc.PULSE_VIOLENCE)
    return True


@api.hook(api.hooks.move_direction)
def move_direction(ch: Living, door: int, to_room: Room) -> int:
    """KBK act_move.c move_char 107-174: a hurricane where one goes or where
    one stands stops the walk; a randomized room sends one by a random exit
    that one can see (KBK's 1000 tries)."""
    in_room = cast("Room", ch.in_room)  # Room: one who walks stands somewhere
    if _hurricane(ch, to_room, 2) or _hurricane(ch, in_room, 1):
        return -1
    if _raffects().room_affected(in_room, _raffects().AFF_ROOM_RANDOMIZER):
        for _ in range(1000):
            d0 = game_utils.number_range(0, 5)
            pexit = in_room.exit[d0]
            if pexit is None or not pexit.to_room or not ch.can_see_room(pexit.to_room):
                continue
            return d0
    return door


def _springs_snare(ch: Living, to_room: Room) -> None:
    """KBK act_move.c 421-447: a snare holds a player who is not of its
    maker's group or cabal and whom its maker may harm. KBK's snare affect
    has where TO_CHAR (3, TO_RESIST) and no bits, which does nothing: it is
    TO_AFFECTS here."""
    raffects = _raffects()
    snareaffect = raffects.room_affect_find(to_room, "snare")
    snaremaker = raffects.owner(snareaffect) if snareaffect is not None else None
    if (
        snaremaker is None
        or snaremaker is ch
        or fight.is_safe(ch, snaremaker)
        or ch.is_same_group(snaremaker)
        or api.pack_module("kbk/lib/specials_helpers.py").same_cabal(ch, snaremaker)
        or (ch.is_immortal() and not snaremaker.is_immortal())
    ):
        return
    handler_game.act(
        "A tangled mass of vines descends upon you, entangling you and rendering you immobile!", ch, None, None, merc.TO_CHAR
    )
    handler_game.act(
        "A tangled mass of vines descends upon $n, entangling $m and rendering $m immobile!", ch, None, None, merc.TO_ROOM
    )
    snareaf = handler_game.AFFECT_DATA(
        where=merc.TO_AFFECTS, type="snare", level=ch.level, duration=1, location=merc.APPLY_NONE, modifier=0, bitvector=0
    )
    _state().affect(snareaf).aftype = _state().AFT_SKILL
    ch.affect_add(snareaf)
    _snared[cast("int", ch.instance_id)] = cast("int", to_room.instance_id)
    snaremaker.send("You hear a loud cracking noise as %s stumbles into your snares.\n" % ch.name)


def _dragged(ch: Living, from_room: Room, to_room: Room) -> bool:
    """KBK act_move.c 449-469: a drag snare pulls one who does not fly to
    its maker, while the maker waits for it. KBK takes the room's snare from
    the room one came from (in_room), so the one in to_room stays, of no use
    now that its maker's is gone. A maker not in the game (KBK's C would
    crash) pulls nobody."""
    raffects = _raffects()
    dragaf = raffects.room_affect_find(to_room, "drag snare")
    owner = raffects.owner(dragaf) if dragaf is not None else None
    if owner is None or not owner.is_affected("drag snare") or ch.is_affected(AffectFlag.FLYING):
        return False
    owner.send("You feel someone step into your snare and give it a sharp pull!\n")
    ch.send("You feel a pull on your foot and suddenly you're somewhere else!\n")
    to_room.get(ch)
    cast("Room", owner.in_room).put(ch)  # Room: one in the game stands somewhere
    state_checks.WAIT_STATE(ch, merc.PULSE_VIOLENCE)
    raffects.affect_strip_room(from_room, "drag snare")
    owner.affect_strip("drag snare")
    handler_game.act("$N is dragged into the room on the end of your rope!", owner, None, ch, merc.TO_CHAR)
    ch.do_look("auto")
    return True


@api.hook(api.hooks.arrived)
def arrived(ch: Living, from_room: Room, to_room: Room) -> bool | None:
    """KBK act_move.c move_char: one who walks lets go of one's own drag
    snare (311-312, before leaving); then, after the look (419-470), a snare
    may hold a player, and a drag snare may pull one away (the walk ends)."""
    raffects = _raffects()
    _snared.pop(cast("int", ch.instance_id), None)
    if ch.is_affected("drag snare"):
        ch.affect_strip("drag snare")
    if raffects.is_affected_room(to_room, "snare") and not ch.is_npc():
        _springs_snare(ch, to_room)
    if raffects.is_affected_room(to_room, "drag snare") and not ch.is_npc():
        return _dragged(ch, from_room, to_room) or None
    return None


@api.hook(api.hooks.moved)
def moved(ch: Living, from_room: Room, to_room: Room) -> None:
    """KBK act_move.c move_char 530-564: once the followers came, a sprung
    snare is gone from the room; then each alarm in the room one walked
    into tells its maker, once. A mob sets off no alarm."""
    raffects = _raffects()
    if _snared.pop(cast("int", ch.instance_id), None) == to_room.instance_id and raffects.is_affected_room(to_room, "snare"):
        raffects.affect_strip_room(to_room, "snare")
    if ch.is_npc() or ch.in_room is None:
        return
    here = ch.in_room
    state = _state()
    for tch in list(instance.characters.values()):
        held = state.char(tch)
        if not held.alarm or held.alarm != here.vnum:
            continue
        tch.send("%s has entered %s.\n" % (state_checks.PERS(ch, tch), here.name))
        held.alarm = 0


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
