"""KBK magic.c spells, part spells_magicA (1 of 6)."""

from __future__ import annotations

from typing import TYPE_CHECKING, cast

from rom24 import api, game_utils, handler_game, handler_magic, merc, state_checks

if TYPE_CHECKING:
    from rom24.living import Living

MOB_VNUM_DECOY = 2916  # KBK merc.h 851


@api.spell(
    "absorb",
    skill_level={},
    rating={},
    target=merc.TAR_CHAR_SELF,
    min_pos=merc.POS_STANDING,
    slot=551,
    min_mana=100,
    beats=12,
    noun_damage="",
    msg_off="The shimmering fields around you fades.",
    msg_obj="$p's shimmering field fades.",
)
def spell_absorb(ctx: api.SpellCtx) -> None:
    """KBK magic.c 1045-1070. The shield's work is lib/fight.py check_absorb
    (magic.c 862-900), which do_cast asks."""
    handler = api.pack_module("kbk/lib/sys_handler.py")
    state = api.pack_module("kbk/lib/state.py")
    victim = cast("Living", ctx.target)  # Living: a TAR_CHAR_SELF spell's target is a character (see SpellCtx.target)
    if victim.is_affected("absorb"):
        victim.send("You are already absorbing spells.\n")
        return
    af = handler.init_affect(
        "absorb", ctx.level, 3 + ctx.level // 5, aftype=state.AFT_SPELL, msg="grants a chance to absorb spells"
    )
    victim.affect_add(af)
    victim.send("A shimmering force field crackles around you.\n")
    handler_game.act("A sizzling force field shimmers into existence around $n.", victim, None, None, merc.TO_ROOM)


@api.spell(
    "trace",
    skill_level={},
    rating={},
    target=merc.TAR_IGNORE,
    min_pos=merc.POS_STANDING,
    slot=731,
    min_mana=60,
    beats=12,
    noun_damage="",
    msg_off="",
    msg_obj="",
)
def spell_trace(ctx: api.SpellCtx) -> None:
    """KBK magic.c 7878-7919: a look at a criminal's room, as if one stood
    there. Only KBK's decoy (a mob) or a player with the criminal flag (set
    by the Enforcers' ``wanted``) may be traced."""
    ch = ctx.ch
    name = handler_magic.target_name
    if not name:
        ch.send("Attempt to trace which criminal?\n")
        return
    victim = ch.get_char_world(name)
    if victim is None:
        ch.send("The enforcer patrols can't trace that person anywhere.\n")
        return
    state = api.pack_module("kbk/lib/state.py")
    if (victim.is_npc() and state.mob_vnum(victim) != MOB_VNUM_DECOY) or (
        not victim.is_npc() and not victim.act & state.flag(api.PlrFlag, "criminal")
    ):
        ch.send("That person is not wanted and has not been reported by enforcer patrols.\n")
        return
    # KBK sets ch->in_room for the look alone: the room's people do not change.
    home = ch.environment
    there = victim.in_room
    ch.environment = there.instance_id if there is not None else None
    try:
        ch.do_look("auto")
    finally:
        ch.environment = home.instance_id if home is not None else None


@api.spell(
    "soulbind",
    skill_level={},
    rating={},
    target=merc.TAR_CHAR_DEFENSIVE,
    min_pos=merc.POS_STANDING,
    slot=913,
    min_mana=100,
    beats=12,
    noun_damage="",
    msg_off="",
    msg_obj="",
)
def spell_soulbind(ctx: api.SpellCtx) -> None:
    """KBK magic.c 8790-8793: KBK's spell does nothing."""
    return


@api.spell(
    "electric storm",
    skill_level={},
    rating={},
    target=merc.TAR_IGNORE,
    min_pos=merc.POS_STANDING,
    slot=214,
    min_mana=200,
    beats=12,
    noun_damage="",
    msg_off="The storm is ready to obey your summons again.",
    msg_obj="",
)
def spell_electric_storm(ctx: api.SpellCtx) -> None:
    """KBK magic.c 2024-2074: a storm over the room (a room affect,
    AFF_ROOM_ELECTRIC_STORM, which nothing in KBK reads). A failed roll
    costs a wait, and KBK goes on and calls the storm all the same."""
    handler = api.pack_module("kbk/lib/sys_handler.py")
    ch, sn, level = ctx.ch, ctx.sn, ctx.level
    raffects = api.pack_module("kbk/lib/room_affects_helpers.py")
    state = api.pack_module("kbk/lib/state.py")
    if ch.is_affected(sn):
        ch.send("Your unable to call upon the storm again so soon.\n")
        return
    if raffects.room_affected(ch.in_room, sn):
        ch.send("The storm already obeys your will here.\n")
        return
    if game_utils.number_percent() > state.learned(ch, sn):
        ch.send("You call to the storm but it does not heed your summons.\n")
        state_checks.WAIT_STATE(ch, merc.PULSE_TICK // 2)
    ch.affect_add(
        handler.init_affect(sn, ch.level, 48, aftype=state.AFT_SPELL, msg="unable to summon an electrical storm")
    )
    raffects.affect_to_room(
        ch.in_room,
        raffects.new_affect(
            sn, ch.level, level // 10, aftype=state.AFT_SPELL, bitvector=raffects.AFF_ROOM_ELECTRIC_STORM
        ),
    )
    ch.send("The storm heads your summons as a massive electric storm begins to brew overhead!\n")
    handler_game.act(
        "$n raises their arms to the sky and a massive storm cloud begins to form overhead.",
        ch,
        None,
        None,
        merc.TO_ROOM,
    )
    state_checks.WAIT_STATE(ch, merc.PULSE_TICK)


@api.spell(
    "globe of darkness",
    skill_level={},
    rating={},
    target=merc.TAR_IGNORE,
    min_pos=merc.POS_STANDING,
    slot=780,
    min_mana=100,
    beats=12,
    noun_damage="",
    msg_off="Your power to call upon the darkness returns.",
    msg_obj="",
)
def spell_globe_of_darkness(ctx: api.SpellCtx) -> None:
    """KBK magic.c 8646-8698: darkness over the room (a room affect), which
    `look` reads (hooks/looks.py). KBK works out a chance from
    the room's flags and never uses it: no roll."""
    handler = api.pack_module("kbk/lib/sys_handler.py")
    ch, sn, level = ctx.ch, ctx.sn, ctx.level
    raffects = api.pack_module("kbk/lib/room_affects_helpers.py")
    state = api.pack_module("kbk/lib/state.py")
    if ch.is_affected(sn):
        ch.send("You are not yet able to call upon your power of the darkness.\n")
        return
    handler_game.act(
        "$n utters a word of drow power and the room becomes as black as darkest night.", ch, None, None, merc.TO_ROOM
    )
    ch.send("You utter a word of drow power and darkness enshrouds the room!\n")
    raffects.affect_to_room(ch.in_room, raffects.new_affect(sn, level, 6, aftype=state.AFT_SPELL))
    ch.affect_add(
        handler.init_affect(sn, level, 24, aftype=state.AFT_SPELL, msg="unable to call another globe of darkness")
    )
