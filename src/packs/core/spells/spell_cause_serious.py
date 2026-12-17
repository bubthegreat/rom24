from __future__ import annotations

from typing import TYPE_CHECKING, cast

from rom24 import api, const, fight, game_utils, merc

if TYPE_CHECKING:
    from rom24.living import Living


@api.spell(
    "cause serious",
    skill_level={"mage": 53, "cleric": 7, "thief": 53, "warrior": 10},
    rating={"mage": 1, "cleric": 1, "thief": 2, "warrior": 2},
    target=merc.TAR_CHAR_OFFENSIVE,
    min_pos=merc.POS_FIGHTING,
    slot=const.SLOT(64),
    min_mana=17,
    beats=12,
    noun_damage="spell",
    msg_off="!Cause Serious!",
    msg_obj="",
)
def spell_cause_serious(ctx: api.SpellCtx) -> None:
    """Stock magic.c spell_cause_serious: harm damage of 2d8 + level / 2 to the target."""
    sn = ctx.sn
    level = ctx.level
    ch = ctx.ch
    victim = cast(
        "Living", ctx.target
    )  # Living: a TAR_CHAR_OFFENSIVE spell's target is a character (see SpellCtx.target)
    fight.damage(
        ch,
        victim,
        ctx.roll_damage(victim, level, lambda: game_utils.dice(2, 8) + game_utils.c_div(level, 2)),
        sn,
        merc.DAM_HARM,
        True,
    )
    return
