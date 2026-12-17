from __future__ import annotations

from typing import TYPE_CHECKING, cast

from rom24 import api, const, fight, game_utils, handler_magic, merc

if TYPE_CHECKING:
    from rom24.living import Living


@api.spell(
    "flamestrike",
    skill_level={"mage": 53, "cleric": 20, "thief": 53, "warrior": 27},
    rating={"mage": 1, "cleric": 1, "thief": 2, "warrior": 2},
    target=merc.TAR_CHAR_OFFENSIVE,
    min_pos=merc.POS_FIGHTING,
    slot=const.SLOT(65),
    min_mana=20,
    beats=12,
    noun_damage="flamestrike",
    msg_off="!Flamestrike!",
    msg_obj="",
)
def spell_flamestrike(ctx: api.SpellCtx) -> None:
    """Stock magic.c spell_flamestrike: fire damage of (6 + level / 2)d8 to the target; a save halves it."""
    sn = ctx.sn
    level = ctx.level
    ch = ctx.ch
    victim = cast(
        "Living", ctx.target
    )  # Living: a TAR_CHAR_OFFENSIVE spell's target is a character (see SpellCtx.target)
    dam = ctx.roll_damage(victim, level, lambda: game_utils.dice(6 + game_utils.c_div(level, 2), 8))
    if handler_magic.saves_spell(level, victim, merc.DAM_FIRE):
        dam = game_utils.c_div(dam, 2)
    fight.damage(ch, victim, dam, sn, merc.DAM_FIRE, True)
