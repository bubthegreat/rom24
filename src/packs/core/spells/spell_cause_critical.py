from __future__ import annotations

from typing import TYPE_CHECKING, cast

from rom24 import api, const, fight, game_utils, merc

if TYPE_CHECKING:
    from rom24.living import Living


@api.spell(
    "cause critical",
    skill_level={"mage": 53, "cleric": 13, "thief": 53, "warrior": 19},
    rating={"mage": 1, "cleric": 1, "thief": 2, "warrior": 2},
    target=merc.TAR_CHAR_OFFENSIVE,
    min_pos=merc.POS_FIGHTING,
    slot=const.SLOT(63),
    min_mana=20,
    beats=12,
    noun_damage="spell",
    msg_off="!Cause Critical!",
    msg_obj="",
)
def spell_cause_critical(ctx: api.SpellCtx) -> None:
    """Stock magic.c spell_cause_critical: 3d8 + level - 6 harm damage to one target."""
    sn = ctx.sn
    level = ctx.level
    ch = ctx.ch
    victim = cast(
        "Living", ctx.target
    )  # Living: a TAR_CHAR_OFFENSIVE spell's target is a character (see SpellCtx.target)
    fight.damage(
        ch, victim, ctx.roll_damage(victim, level, lambda: game_utils.dice(3, 8) + level - 6), sn, merc.DAM_HARM, True
    )
    return
