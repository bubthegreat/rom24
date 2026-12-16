from __future__ import annotations

from typing import TYPE_CHECKING, cast

from rom24 import api, const, game_utils, handler_game, handler_magic, merc, state_checks
from rom24.flags import AffectFlag, ImmFlag

if TYPE_CHECKING:
    from rom24.living import Living


@api.spell(
    "slow",
    skill_level={"mage": 23, "cleric": 30, "thief": 29, "warrior": 32},
    rating={"mage": 1, "cleric": 1, "thief": 2, "warrior": 2},
    target=merc.TAR_CHAR_OFFENSIVE,
    min_pos=merc.POS_FIGHTING,
    slot=const.SLOT(515),
    min_mana=30,
    beats=12,
    noun_damage="",
    msg_off="You feel yourself speed up.",
    msg_obj="",
)
def spell_slow(ctx: api.SpellCtx) -> None:
    """Stock magic.c spell_slow: slow the target, with dexterity -1 (-2 at level 18, -3 at 25, -4 at 32)
    for level / 2 hours. A save or magic immunity stops it. On a hasted target it tries to dispel haste
    instead.
    """
    sn = ctx.sn
    level = ctx.level
    ch = ctx.ch
    victim = cast("Living", ctx.target)  # Living: a TAR_CHAR_OFFENSIVE spell's target is a character (see SpellCtx.target)
    if state_checks.is_affected(victim, sn) or victim.is_affected(AffectFlag.SLOW):
        if victim == ch:
            ch.send("You can't move any slower!\n")
        else:
            handler_game.act(
                "$N can't get any slower than that.", ch, None, victim, merc.TO_CHAR
            )
        return

    if handler_magic.saves_spell(level, victim, merc.DAM_OTHER) or victim.imm_flags & ImmFlag.MAGIC:
        if victim != ch:
            ch.send("Nothing seemed to happen.\n")
        victim.send("You feel momentarily lethargic.\n")
        return

    if victim.is_affected(AffectFlag.HASTE):
        if not handler_magic.check_dispel(level, victim, "haste"):
            if victim != ch:
                ch.send("Spell failed.\n")
            victim.send("You feel momentarily slower.\n")
            return
        handler_game.act("$n is moving less quickly.", victim, None, None, merc.TO_ROOM)
        return

    af = handler_game.AFFECT_DATA()
    af.where = merc.TO_AFFECTS
    af.type = sn
    af.level = level
    af.duration = game_utils.c_div(level, 2)
    af.location = merc.APPLY_DEX
    af.modifier = -1 - (level >= 18) - (level >= 25) - (level >= 32)
    af.bitvector = AffectFlag.SLOW
    ctx.put_affect(victim, af)
    victim.send("You feel yourself slowing d o w n...\n")
    handler_game.act(
        "$n starts to move in slow motion.", victim, None, None, merc.TO_ROOM
    )
