from __future__ import annotations

from typing import TYPE_CHECKING, cast

from rom24 import api, const, fight, game_utils, handler_magic, merc

if TYPE_CHECKING:
    from rom24.living import Living


@api.spell(
    "high explosive",
    skill_level={"mage": 53, "cleric": 53, "thief": 53, "warrior": 53},
    rating={"mage": 0, "cleric": 0, "thief": 0, "warrior": 0},
    target=merc.TAR_CHAR_OFFENSIVE,
    min_pos=merc.POS_FIGHTING,
    slot=const.SLOT(402),
    min_mana=0,
    beats=12,
    noun_damage="high explosive ammo",
    msg_off="!High Explosive Ammo!",
    msg_obj="",
)
def spell_high_explosive(ctx: api.SpellCtx) -> None:
    """Stock magic.c spell_high_explosive: pierce damage of 30 to 120 to the target; a save halves it."""
    sn = ctx.sn
    level = ctx.level
    ch = ctx.ch
    victim = cast(
        "Living", ctx.target
    )  # Living: a TAR_CHAR_OFFENSIVE spell's target is a character (see SpellCtx.target)
    dam = ctx.roll_damage(victim, level, lambda: game_utils.number_range(30, 120))
    if handler_magic.saves_spell(level, victim, merc.DAM_PIERCE):
        dam = game_utils.c_div(dam, 2)
    fight.damage(ch, victim, dam, sn, merc.DAM_PIERCE, True)
