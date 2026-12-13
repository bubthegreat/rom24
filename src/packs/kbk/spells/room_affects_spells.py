"""KBK's spells that put an affect on a room: ice slick and create vacume
(moremagic.c), wall of thorns and hallow cry (morecabal.c), blizzard
(tracerah.c) and hurricane (moremagic.c). Their rows (levels, mana,
messages) are KBK's const.c rows, as tools/convert_tables.py reads them.

What the affects do later: the ice and the thorns stop a walk
(commands/cmds_world_move1.py), the hurricane too and the blizzard's cold
strikes (hooks/room_affects.py), hallow cry takes the room's mana rate
(the engine's Room.affect_modify). The vacume's bit is read nowhere in KBK.
"""

from __future__ import annotations

from typing import TYPE_CHECKING, cast

from rom24 import api, game_utils, handler_game, merc, state_checks
from rom24.flags import ExitFlag

if TYPE_CHECKING:
    import types

    from rom24.handler_room import Room
    from rom24.living import Living

DAM_WIND = 22  # KBK merc.h 983: a damage type the engine lacks
DIRECTIONS = ("north", "east", "south", "west", "up", "down")  # KBK's do_north to do_down


def _raffects() -> types.ModuleType:
    return api.pack_module("kbk/lib/room_affects_helpers.py")


def _magic() -> types.ModuleType:
    return api.pack_module("kbk/lib/spells_magicA_helpers.py")


def _state() -> types.ModuleType:
    return api.pack_module("kbk/lib/state.py")


def _room(ch: Living) -> Room:
    return cast("Room", ch.in_room)  # Room: a caster stands somewhere


@api.spell(
    "ice slick",
    skill_level={},
    rating={},
    target=merc.TAR_IGNORE,
    min_pos=merc.POS_STANDING,
    slot=235,
    min_mana=150,
    beats=48,
    noun_damage="fall",
    msg_off="You feel ready to create another ice slick.",
    msg_obj="",
)
def spell_ice_slick(ctx: api.SpellCtx) -> None:
    """KBK moremagic.c spell_ice_slick 575-621."""
    ch, sn = ctx.ch, ctx.sn
    raffects, state = _raffects(), _state()
    if ch.is_affected(sn):
        ch.send("You cannot make another ice slick so soon.\n")
        return
    if raffects.is_affected_room(ch.in_room, sn):
        ch.send("The ground is already frozen.\n")
        return
    if game_utils.number_range(1, 100) > _magic().learned(ch, sn):
        ch.send("You attempt to freeze the ground but fail.\n")
        return
    ch.affect_add(_magic().affect(sn, ch.level, 48, aftype=state.AFT_SPELL, msg="restricts casting of Ice Slick"))
    raffects.affect_to_room(
        ch.in_room,
        raffects.new_affect(sn, ch.level, ch.level // 5, aftype=state.AFT_SPELL, bitvector=raffects.AFF_ROOM_ICE_SLICK),
    )
    ch.send("You freeze the ground around you!\n")
    handler_game.act("The ground becomes frozen and slick!", ch, None, None, merc.TO_ROOM)


@api.spell(
    "create vacume",
    skill_level={},
    rating={},
    target=merc.TAR_IGNORE,
    min_pos=merc.POS_STANDING,
    slot=236,
    min_mana=300,
    beats=merc.PULSE_TICK,
    noun_damage="asphyxiation",
    msg_off="You can create another vacume now.",
    msg_obj="",
)
def spell_create_vacume(ctx: api.SpellCtx) -> None:
    """KBK moremagic.c spell_create_vacume 623-668. A failed roll costs a
    wait, and KBK goes on and makes the vacume all the same."""
    ch, sn = ctx.ch, ctx.sn
    raffects, state = _raffects(), _state()
    if ch.is_affected(sn):
        ch.send("You cannot create another vacume yet.\n")
        return
    if raffects.is_affected_room(ch.in_room, sn):
        ch.send("There already is a vacume here.\n")
        return
    if game_utils.number_range(1, 100) > _magic().learned(ch, sn):
        ch.send("You attempt to pull all the air out of the room but fail.\n")
        state_checks.WAIT_STATE(ch, merc.PULSE_TICK // 2)
    ch.affect_add(_magic().affect(sn, ch.level, 60, aftype=state.AFT_SPELL))
    raffects.affect_to_room(
        ch.in_room, raffects.new_affect(sn, ch.level, 4, aftype=state.AFT_SPELL, bitvector=raffects.AFF_ROOM_VACUME)
    )
    ch.send("You suck all the air out of this place and make a vacume!\n")
    handler_game.act(
        "You feel a slight breeze and relize that there is no longer any air around you!", ch, None, None, merc.TO_ROOM
    )
    state_checks.WAIT_STATE(ch, merc.PULSE_TICK)


@api.spell(
    "wall of thorns",
    skill_level={},
    rating={},
    target=merc.TAR_IGNORE,
    min_pos=merc.POS_STANDING,
    slot=600,
    min_mana=150,
    beats=48,
    noun_damage="A wall of thorns's thorns",
    msg_off="You feel ready to create another wall of thorns.",
    msg_obj="",
)
def spell_wall_of_thorns(ctx: api.SpellCtx) -> None:
    """KBK morecabal.c spell_wall_of_thorns 2497-2551 (Sylvan's)."""
    ch, sn = ctx.ch, ctx.sn
    raffects, state = _raffects(), _state()
    if state.cabal_down(ch, "sylvan", True) and not ch.is_immortal():
        return
    if ch.is_affected(sn):
        ch.send("It's too soon to make another wall of thorns.\n")
        return
    if not api.pack_module("kbk/lib/fight.py").in_wilderness(ch):
        ch.send("There isn't enough foliage here to call a wall of thorns.\n")
        return
    if raffects.is_affected_room(ch.in_room, sn):
        ch.send("There is already a wall of thorns constructed here.\n")
        return
    if game_utils.number_range(1, 100) > _magic().learned(ch, sn):
        ch.send("You attempt to create a wall of thorns but fail.\n")
        return
    ch.affect_add(_magic().affect(sn, ch.level, 48, aftype=state.AFT_POWER, msg="prevents usage of wall of thorns"))
    raffects.affect_to_room(
        ch.in_room,
        raffects.new_affect(sn, ch.level, ch.level // 5, aftype=state.AFT_POWER, bitvector=raffects.AFF_ROOM_WALL_THORNS),
    )
    ch.send("Using the nearby foliage, you craft a makeshift wall of thorns here to attack intruders.\n")
    handler_game.act(
        "Using the nearby foliage, $n crafts a makeshift wall of thorns here to attack intruders.", ch, None, None, merc.TO_ROOM
    )


@api.spell(
    "hallow cry",
    skill_level={},
    rating={},
    target=merc.TAR_IGNORE,
    min_pos=merc.POS_STANDING,
    slot=0,
    min_mana=250,
    beats=24,
    noun_damage="",
    msg_off="You are ready to cry out again.",
    msg_obj="",
)
def spell_hallow_cry(ctx: api.SpellCtx) -> None:
    """KBK morecabal.c spell_hallow_cry 2665-2709 (Rager's): no mana comes
    back in the room (its mana rate less 100) for 8 to 16 area pulses."""
    ch, sn, level = ctx.ch, ctx.sn, ctx.level
    raffects, state = _raffects(), _state()
    if state.cabal_down(ch, "rager", True):
        return
    if raffects.is_affected_room(ch.in_room, sn):
        ch.send("This ground is already halllowed.\n")
        return
    if ch.is_affected(sn):
        ch.send("You aren't ready to call upon this sacred power again.\n")
        return
    dur = game_utils.number_range(8, 16)
    raffects.affect_to_room(
        ch.in_room,
        raffects.new_affect(
            sn, level, dur, aftype=state.AFT_POWER, location=merc.APPLY_ROOM_MANA, modifier=-100,
            owner=state.original_name(ch),
        ),
    )
    ch.affect_add(_magic().affect(sn, level, dur + 2, aftype=state.AFT_POWER))
    handler_game.act("You cry out with an ancestral war cry, hallowing the ground you stand upon!", ch, None, None, merc.TO_CHAR)
    handler_game.act("$n cries out with an ancestral war cry, hallowing this ground!", ch, None, None, merc.TO_ROOM)


@api.spell(
    "blizzard",
    skill_level={},
    rating={},
    target=merc.TAR_IGNORE,
    min_pos=merc.POS_STANDING,
    slot=1001,
    min_mana=200,
    beats=48,
    noun_damage="",
    msg_off="",
    msg_obj="",
)
def spell_blizzard(ctx: api.SpellCtx) -> None:
    """KBK tracerah.c spell_blizzard 2059-2101. Its cold at each area pulse
    is hooks/room_affects.py blizzard_update."""
    ch, sn, level = ctx.ch, ctx.sn, ctx.level
    raffects, state = _raffects(), _state()
    if not state_checks.IS_OUTSIDE(ch):
        ch.send("You can't cast this spell outside.\n")
        return
    if ch.is_affected(sn):
        ch.send("You can't cast this spell again so soon.\n")
        return
    if raffects.is_affected_room(ch.in_room, sn):
        ch.send("This room is already affected by a blizzard.\n")
        return
    name = state.original_name(ch)
    ch.affect_add(_magic().affect(sn, level, level // 5, aftype=state.AFT_INVIS, owner=name))
    raffects.affect_to_room(ch.in_room, raffects.new_affect(sn, level, level // 5, aftype=state.AFT_SPELL, owner=name))
    ch.send("You intone a word of magic, and with that create a fierce blizzard!\n")
    handler_game.act("$n intones a word of magic, and with that creates a fierce blizzard!", ch, None, None, merc.TO_ROOM)


@api.spell(
    "hurricane",
    skill_level={},
    rating={},
    target=merc.TAR_CHAR_OFFENSIVE,
    min_pos=merc.POS_FIGHTING,
    slot=0,
    min_mana=500,
    beats=24,
    noun_damage="",
    msg_off="You feel able to summon another hurricane.",
    msg_obj="",
)
def spell_hurricane(ctx: api.SpellCtx) -> None:
    """KBK moremagic.c spell_hurricane 2876-3021: the wind strikes the
    victim, blows each other player out by a random open exit, and stays
    (no owner: its blow later is the walker's own). KBK gives the caster no
    wait affect.

    KBK never counts its tries to throw one out (throw_attempts stays 0), so
    one who cannot leave would hold the game in that loop for ever. Here
    each try counts, up to KBK's 10 for the whole cast; past them, one is
    thrown to the ground, and that blow, as in KBK, hurts the victim."""
    ch = ctx.ch
    victim = cast("Living", ctx.target)  # Living: a TAR_CHAR_OFFENSIVE spell's target is a character
    raffects = _raffects()
    kbk_fight = api.pack_module("kbk/lib/fight.py")
    if victim.is_npc():
        ch.send("Their movements are too erratic for you to summon a hurricane around.\n")
        return
    if ch is victim:
        ch.send("Something tells you that would be a bad idea.\n")
        return
    if ch.is_affected("hurricane"):
        ch.send("You aren't ready to summon another hurricane.\n")
        return
    room = _room(ch)
    if raffects.is_affected_room(room, "hurricane"):
        ch.send("There is already a hurricane here.\n")
        return
    if not any(ex is not None and not ex.exit_info & ExitFlag.CLOSED for ex in room.exit):
        ch.send("You have no room to form a hurricane here.\n")
        return
    handler_game.act("Focusing intently on the wind, $n conjures a powerful hurricane!", ch, None, None, merc.TO_ROOM)
    handler_game.act("Focusing intently on the wind, you conjure a powerful hurricane!", ch, None, None, merc.TO_CHAR)
    kbk_fight.damage_newer(
        ch, victim, ch.level * game_utils.number_range(2, 3), merc.TYPE_UNDEFINED, DAM_WIND, True,
        kbk_fight.HIT_UNBLOCKABLE, kbk_fight.HIT_NOADD, kbk_fight.HIT_NOMULT, "hurricane", kbk_fight.PLURAL,
        kbk_fight.DAM_POSSESSIVE, None, False,
    )
    throw_attempts, throw_attempts_max = 0, 10
    for rch in _magic().people(room):
        if rch.is_npc() or rch is ch or rch is victim or rch.is_immortal():
            continue
        thrown_out = False
        while not thrown_out:
            exits = game_utils.number_range(0, 5)
            while not thrown_out and throw_attempts < throw_attempts_max:
                ex = _room(ch).exit[exits]
                if ex is not None and not ex.exit_info & ExitFlag.CLOSED:
                    was_in = _room(rch).vnum
                    getattr(rch, "do_" + DIRECTIONS[exits])("")
                    if _room(rch).vnum != was_in:
                        thrown_out = True
                        handler_game.act("$N is violently blown out of the room by the billowing winds!", ch, None, rch, merc.TO_ROOM)
                        handler_game.act("$N is violently blown out of the room by the billowing winds!", ch, None, rch, merc.TO_CHAR)
                        handler_game.act("You are violently blown out of the room by the billowing winds!", rch, None, None, merc.TO_CHAR)
                throw_attempts += 1
                exits = game_utils.number_range(0, 5)
            if throw_attempts >= throw_attempts_max and not thrown_out:
                handler_game.act("$N is thrown against the ground by the billowing winds!", ch, None, rch, merc.TO_CHAR)
                handler_game.act("$N is thrown against the ground by the billowing winds!", ch, None, rch, merc.TO_NOTVICT)
                handler_game.act("You are thrown against the ground by the billowing winds!", ch, None, rch, merc.TO_VICT)
                kbk_fight.damage_newer(
                    ch, victim, game_utils.number_range(212, 335), merc.TYPE_UNDEFINED, DAM_WIND, True,
                    kbk_fight.HIT_UNBLOCKABLE, kbk_fight.HIT_NOADD, kbk_fight.HIT_NOMULT, "the billowing winds",
                    kbk_fight.SINGULAR, kbk_fight.DAM_NOT_POSSESSIVE, None, False,
                )
                thrown_out = True
    raffects.affect_to_room(room, raffects.new_affect("hurricane", ch.level, 3))
