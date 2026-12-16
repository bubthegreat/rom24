from __future__ import annotations

from typing import TYPE_CHECKING, cast

from rom24 import api, const, handler_game, merc
from rom24.flags import AffectFlag

if TYPE_CHECKING:
    from rom24.living import Living


@api.spell(
    "protection good",
    skill_level={"mage": 12, "cleric": 9, "thief": 17, "warrior": 11},
    rating={"mage": 1, "cleric": 1, "thief": 2, "warrior": 2},
    target=merc.TAR_CHAR_SELF,
    min_pos=merc.POS_STANDING,
    slot=const.SLOT(514),
    min_mana=5,
    beats=12,
    noun_damage="",
    msg_off="You feel less protected.",
    msg_obj="",
)
def spell_protection_good(ctx: api.SpellCtx) -> None:
    """Stock magic.c spell_protection_good: protect against good, and better saves, for 24 ticks."""
    sn = ctx.sn
    level = ctx.level
    ch = ctx.ch
    victim = cast("Living", ctx.target)  # Living: a TAR_CHAR_SELF spell's target is a character (see SpellCtx.target)
    if victim.is_affected(AffectFlag.PROTECT_GOOD) or victim.is_affected(
        AffectFlag.PROTECT_EVIL
    ):
        if victim == ch:
            ch.send("You are already protected.\n")
        else:
            handler_game.act("$N is already protected.", ch, None, victim, merc.TO_CHAR)
        return
    af = handler_game.AFFECT_DATA()
    af.where = merc.TO_AFFECTS
    af.type = sn
    af.level = level
    af.duration = 24
    af.location = merc.APPLY_SAVING_SPELL
    af.modifier = -1
    af.bitvector = AffectFlag.PROTECT_GOOD
    ctx.put_affect(victim, af)
    victim.send("You feel aligned with darkness.\n")
    if ch != victim:
        handler_game.act("$N is protected from good.", ch, None, victim, merc.TO_CHAR)
