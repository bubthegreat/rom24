from __future__ import annotations

from typing import TYPE_CHECKING, cast

from rom24 import api, const, handler_game, merc
from rom24.flags import AffectFlag

if TYPE_CHECKING:
    from rom24.living import Living


@api.spell(
    "detect hidden",
    skill_level={"mage": 15, "cleric": 11, "thief": 12, "warrior": 53},
    rating={"mage": 1, "cleric": 1, "thief": 2, "warrior": 2},
    target=merc.TAR_CHAR_SELF,
    min_pos=merc.POS_STANDING,
    slot=const.SLOT(44),
    min_mana=5,
    beats=12,
    noun_damage="",
    msg_off="You feel less aware of your surroundings.",
    msg_obj="",
)
def spell_detect_hidden(ctx: api.SpellCtx) -> None:
    """Stock magic.c spell_detect_hidden: let the caster see hidden characters for level ticks."""
    sn = ctx.sn
    level = ctx.level
    ch = ctx.ch
    victim = cast("Living", ctx.target)  # Living: a TAR_CHAR_SELF spell's target is a character (see SpellCtx.target)
    if victim.is_affected(AffectFlag.DETECT_HIDDEN):
        if victim == ch:
            ch.send("You are already as alert as you can be. \n")
        else:
            handler_game.act(
                "$N can already sense hidden lifeforms.", ch, None, victim, merc.TO_CHAR
            )
        return
    af = handler_game.AFFECT_DATA()
    af.where = merc.TO_AFFECTS
    af.type = sn
    af.level = level
    af.duration = level
    af.location = merc.APPLY_NONE
    af.modifier = 0
    af.bitvector = AffectFlag.DETECT_HIDDEN
    ctx.put_affect(victim, af)
    victim.send("Your awareness improves.\n")
    if ch != victim:
        ch.send("Ok.\n")
