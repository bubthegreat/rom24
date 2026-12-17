from __future__ import annotations

from typing import TYPE_CHECKING, cast

from rom24 import api, const, fight, game_utils, handler_magic, merc

if TYPE_CHECKING:
    from rom24.living import Living


@api.spell(
    "acid blast",
    skill_level={"mage": 28, "cleric": 53, "thief": 35, "warrior": 32},
    rating={"mage": 1, "cleric": 1, "thief": 2, "warrior": 2},
    target=merc.TAR_CHAR_OFFENSIVE,
    min_pos=merc.POS_FIGHTING,
    slot=const.SLOT(70),
    min_mana=20,
    beats=12,
    noun_damage="acid blast",
    msg_off="!Acid Blast!",
    msg_obj="",
)
def spell_acid_blast(ctx: api.SpellCtx) -> None:
    """Stock magic.c spell_acid_blast: acid damage of level d12 to one target. A save halves it."""
    sn = ctx.sn
    level = ctx.level
    ch = ctx.ch
    victim = cast(
        "Living", ctx.target
    )  # Living: a TAR_CHAR_OFFENSIVE spell's target is a character (see SpellCtx.target)
    dam = ctx.roll_damage(victim, level, lambda: game_utils.dice(level, 12))
    if handler_magic.saves_spell(level, victim, merc.DAM_ACID):
        dam = game_utils.c_div(dam, 2)
    fight.damage(ch, victim, dam, sn, merc.DAM_ACID, True)
