"""KBK commune.c supplications (part spells_more): blade barrier, healing
sleep and righteousness. Each is KBK's own; stock has none of them. KBK's
holy word (commune.c 678) keeps core's code for now."""

from __future__ import annotations

from typing import TYPE_CHECKING, cast

from rom24 import api, game_utils, handler_game, handler_magic, merc, state_checks
from rom24.flags import AffectFlag, ImmFlag

if TYPE_CHECKING:
    from rom24.living import Living


def _victim(ctx: api.SpellCtx) -> Living:
    """A TAR_CHAR_* spell's target is a character (see SpellCtx.target)."""
    return cast("Living", ctx.target)


@api.spell(
    "healing sleep",
    skill_level={},
    rating={},
    target=merc.TAR_CHAR_DEFENSIVE,
    min_pos=merc.POS_STANDING,
    slot=0,
    min_mana=400,
    beats=12,
    noun_damage="",
    msg_off="You awaken feeling refreshed, and cured of all ailments.",
    msg_obj="",
)
def spell_healing_sleep(ctx: api.SpellCtx) -> None:
    """KBK commune.c spell_healing_sleep 515-554: a groupmate (a player not
    fighting) sleeps 3 hours. What the sleep heals is KBK's update.c, not
    here yet: the sleep only lasts."""
    magic = api.pack_module("kbk/lib/spells_magicA_helpers.py")
    more = api.pack_module("kbk/lib/spells_more_helpers.py")
    state = api.pack_module("kbk/lib/state.py")
    ch = ctx.ch
    victim = cast("Living", ctx.target) if ctx.target is not None else ch  # Living: a TAR_CHAR spell's target
    if victim.is_npc():
        ch.send("You may only commune this supplication on real people.\n")
        return
    if not more.is_same_group(victim, ch):
        ch.send("You may only commune this supplication on group members.\n")
        return
    if victim.position == merc.POS_FIGHTING:
        ch.send("You may not commune this supplication on somebody while they are fighting.\n")
        return
    if victim.is_affected(AffectFlag.SLEEP) or not state_checks.IS_AWAKE(victim):
        handler_game.act("$N is already asleep.", ch, None, victim, merc.TO_CHAR)
        return
    af = magic.affect("healing sleep", ctx.level, 3, merc.APPLY_NONE, 0, bitvector=AffectFlag.SLEEP, aftype=state.AFT_COMMUNE)
    victim.affect_add(af)
    handler_game.act("You put $N into a deep healing sleep.", ch, None, victim, merc.TO_CHAR)
    handler_game.act("$n puts you into a deep healing sleep.", ch, None, victim, merc.TO_VICT)
    victim.position = merc.POS_SLEEPING


@api.spell(
    "righteousness",
    skill_level={},
    rating={},
    target=merc.TAR_CHAR_DEFENSIVE,
    min_pos=merc.POS_STANDING,
    slot=952,
    min_mana=75,
    beats=12,
    noun_damage="",
    msg_off="You feel less righteous.",
    msg_obj="",
)
def spell_righteousness(ctx: api.SpellCtx) -> None:
    """KBK commune.c spell_righteousness 556-585: immunity to holy harm for
    8 hours, on oneself only."""
    magic = api.pack_module("kbk/lib/spells_magicA_helpers.py")
    state = api.pack_module("kbk/lib/state.py")
    ch, victim = ctx.ch, _victim(ctx)
    if ch is not victim:
        ch.send("You cannot commune this supplication on another.\n")
        return
    if ch.is_affected(ctx.sn):
        ch.send("You're already feeling righteous.\n")
        return
    af = magic.affect(
        ctx.sn, ctx.level, 8, merc.APPLY_NONE, 0, bitvector=ImmFlag.HOLY, where=merc.TO_IMMUNE, aftype=state.AFT_COMMUNE
    )
    victim.affect_add(af)
    victim.send("You feel righteous.\n")


@api.spell(
    "blade barrier",
    skill_level={},
    rating={},
    target=merc.TAR_CHAR_OFFENSIVE,
    min_pos=merc.POS_FIGHTING,
    slot=0,
    min_mana=50,
    beats=12,
    noun_damage="blade barrier",
    msg_off="",
    msg_obj="",
)
def spell_blade_barrier(ctx: api.SpellCtx) -> None:
    """KBK commune.c spell_blade_barrier 587-676: a whirl of blades strikes,
    then spins four or five times more, each a bit weaker (KBK's weaker
    whirl, of two or three spins, is for a skill in blade mastery below 0,
    which none has). At oneself it strikes oneself, and each spin is
    stronger. KBK draws a percent against 100 first, which never fails.
    KBK stops when the one struck is a ghost; here also when it is gone
    from the room (dead)."""
    kbk_fight = api.pack_module("kbk/lib/fight.py")
    helpers = api.pack_module("kbk/lib/spells_magicB_helpers.py")
    magic = api.pack_module("kbk/lib/spells_magicA_helpers.py")
    state = api.pack_module("kbk/lib/state.py")
    ch, level, victim = ctx.ch, ctx.level, _victim(ctx)
    room = ch.in_room
    chance = 100
    mastery = state.skill(ch, "blade mastery")
    if mastery < 0:
        dam = game_utils.dice(level, 2)
        spins = game_utils.number_range(2, 3)
        dam = game_utils.c_div(dam * 9, 10)
    else:
        dam = game_utils.dice(level, 3)
        spins = game_utils.number_range(4, 5)
    if game_utils.number_percent() > chance or victim is ch:
        handler_game.act("$n creates a whirlwind of spinning blades which turn and strike $m down!", ch, None, None, merc.TO_ROOM)
        handler_game.act("Your blade barrier turns and strikes you down!", ch, None, None, merc.TO_CHAR)
        dam = game_utils.c_div(dam, 2)
        kbk_fight.damage(ch, ch, dam, ctx.sn, merc.DAM_SLASH, True)
        for _i in range(spins):
            if helpers.is_ghost(ch) or not magic.still_here(ch, room):
                return
            if handler_magic.saves_spell(level, ch, merc.DAM_SLASH):
                dam = game_utils.c_div(dam, 2)
            dam = game_utils.c_div(dam * 3, 2)
            handler_game.act("The blades spin and slice away at $n.", ch, None, None, merc.TO_ROOM)
            handler_game.act("The blades spin and slice away at you.", ch, None, None, merc.TO_CHAR)
            kbk_fight.damage(ch, ch, dam, ctx.sn, merc.DAM_SLASH, True)
    else:
        handler_game.act("You create a whirlwind of spinning blades to strike down $N!", ch, None, victim, merc.TO_CHAR)
        handler_game.act("$n creates a deadly blade barrier that tears into $N!", ch, None, victim, merc.TO_NOTVICT)
        handler_game.act("$n creates a deadly blade barrier that tears into you!", ch, None, victim, merc.TO_VICT)
        if mastery > 0:
            handler_game.act("Your blade mastery drives the blades to strike true!", ch, None, victim, merc.TO_CHAR)
            handler_game.act("$n's blade mastery drives the blades to strike true!", ch, None, victim, merc.TO_NOTVICT)
            handler_game.act("$n's blade mastery drives the blades to strike true!", ch, None, victim, merc.TO_VICT)
        kbk_fight.damage(ch, victim, dam, ctx.sn, merc.DAM_SLASH, True)
        for _i in range(spins):
            if helpers.is_ghost(victim) or not magic.still_here(victim, room) or ch.in_room is not room:
                return
            if handler_magic.saves_spell(level, victim, merc.DAM_SLASH):
                dam = game_utils.c_div(dam, 2)
            if mastery < 0:
                dam = game_utils.c_div(dam * 3, 4)
            else:
                dam = game_utils.c_div(dam * 17, 20)
            handler_game.act("The blades spin and slice away at $n.", victim, None, None, merc.TO_ROOM)
            handler_game.act("The blades spin and slice away at you.", victim, None, None, merc.TO_CHAR)
            if helpers.is_ghost(victim):
                return
            kbk_fight.damage(ch, victim, dam, ctx.sn, merc.DAM_SLASH, True)
    handler_game.act("The blade barrier fades away.", ch, None, None, merc.TO_ROOM)
    handler_game.act("Your blade barrier fades away.", ch, None, None, merc.TO_CHAR)
