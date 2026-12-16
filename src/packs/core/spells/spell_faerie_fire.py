from __future__ import annotations

from typing import TYPE_CHECKING, cast

from rom24 import api, const, handler_game, merc
from rom24.flags import AffectFlag

if TYPE_CHECKING:
    from rom24.living import Living


@api.spell(
    "faerie fire",
    skill_level={"mage": 6, "cleric": 3, "thief": 5, "warrior": 8},
    rating={"mage": 1, "cleric": 1, "thief": 2, "warrior": 2},
    target=merc.TAR_CHAR_OFFENSIVE,
    min_pos=merc.POS_FIGHTING,
    slot=const.SLOT(72),
    min_mana=5,
    beats=12,
    noun_damage="faerie fire",
    msg_off="The pink aura around you fades away.",
    msg_obj="",
)
def spell_faerie_fire(ctx: api.SpellCtx) -> None:
    """Stock magic.c spell_faerie_fire: worsen the target's armor class by 2 x level for level ticks."""
    sn = ctx.sn
    level = ctx.level
    victim = cast("Living", ctx.target)  # Living: a TAR_CHAR_OFFENSIVE spell's target is a character (see SpellCtx.target)
    if victim.is_affected(AffectFlag.FAERIE_FIRE):
        return
    af = handler_game.AFFECT_DATA()
    af.where = merc.TO_AFFECTS
    af.type = sn
    af.level = level
    af.duration = level
    af.location = merc.APPLY_AC
    af.modifier = 2 * level
    af.bitvector = AffectFlag.FAERIE_FIRE
    ctx.put_affect(victim, af)
    victim.send("You are surrounded by a pink outline.\n")
    handler_game.act(
        "$n is surrounded by a pink outline.", victim, None, None, merc.TO_ROOM
    )
