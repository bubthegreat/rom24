from __future__ import annotations

from typing import TYPE_CHECKING, cast

from rom24 import api, const, fight, game_utils, handler_magic, merc

if TYPE_CHECKING:
    from rom24.living import Living


@api.spell(
    "general purpose",
    skill_level={"mage": 53, "cleric": 53, "thief": 53, "warrior": 53},
    rating={"mage": 0, "cleric": 0, "thief": 0, "warrior": 0},
    target=merc.TAR_CHAR_OFFENSIVE,
    min_pos=merc.POS_FIGHTING,
    slot=const.SLOT(401),
    min_mana=0,
    beats=12,
    noun_damage="general purpose ammo",
    msg_off="!General Purpose Ammo!",
    msg_obj="",
)
def spell_general_purpose(ctx: api.SpellCtx) -> None:
    """Stock magic.c spell_general_purpose: 25 to 100 piercing damage to one target. A save halves it."""
    sn = ctx.sn
    level = ctx.level
    ch = ctx.ch
    victim = cast(
        "Living", ctx.target
    )  # Living: a TAR_CHAR_OFFENSIVE spell's target is a character (see SpellCtx.target)
    dam = ctx.roll_damage(victim, level, lambda: game_utils.number_range(25, 100))
    if handler_magic.saves_spell(level, victim, merc.DAM_PIERCE):
        dam = game_utils.c_div(dam, 2)
    fight.damage(ch, victim, dam, sn, merc.DAM_PIERCE, True)
    return
