from __future__ import annotations

from typing import TYPE_CHECKING, cast

from rom24 import api, const, merc

if TYPE_CHECKING:
    from rom24.living import Living


@api.spell(
    "refresh",
    skill_level={"mage": 8, "cleric": 5, "thief": 12, "warrior": 9},
    rating={"mage": 1, "cleric": 1, "thief": 2, "warrior": 2},
    target=merc.TAR_CHAR_DEFENSIVE,
    min_pos=merc.POS_STANDING,
    slot=const.SLOT(81),
    min_mana=12,
    beats=18,
    noun_damage="refresh",
    msg_off="!Refresh!",
    msg_obj="",
)
def spell_refresh(ctx: api.SpellCtx) -> None:
    """Stock magic.c spell_refresh: restore move points equal to the caster's level, up to the maximum."""
    level = ctx.level
    ch = ctx.ch
    victim = cast(
        "Living", ctx.target
    )  # Living: a TAR_CHAR_DEFENSIVE spell's target is a character (see SpellCtx.target)
    victim.move = min(victim.move + level, victim.max_move)
    if victim.max_move == victim.move:
        victim.send("You feel fully refreshed!\n")
    else:
        victim.send("You feel less tired.\n")
    if ch != victim:
        ch.send("Ok.\n")
    return
