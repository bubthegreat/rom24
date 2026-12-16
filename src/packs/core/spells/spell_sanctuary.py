from __future__ import annotations

from typing import TYPE_CHECKING, cast

from rom24 import api, const, game_utils, handler_game, merc
from rom24.flags import AffectFlag

if TYPE_CHECKING:
    from rom24.living import Living


@api.spell(
    "sanctuary",
    skill_level={"mage": 36, "cleric": 20, "thief": 42, "warrior": 30},
    rating={"mage": 1, "cleric": 1, "thief": 2, "warrior": 2},
    target=merc.TAR_CHAR_DEFENSIVE,
    min_pos=merc.POS_STANDING,
    slot=const.SLOT(36),
    min_mana=75,
    beats=12,
    noun_damage="",
    msg_off="The white aura around your body fades.",
    msg_obj="",
)
def spell_sanctuary(ctx: api.SpellCtx) -> None:
    """Stock magic.c spell_sanctuary: surround the target with a white aura that halves damage, for level/6 ticks."""
    sn = ctx.sn
    level = ctx.level
    ch = ctx.ch
    victim = cast("Living", ctx.target)  # Living: a TAR_CHAR_DEFENSIVE spell's target is a character (see SpellCtx.target)
    if victim.is_affected(AffectFlag.SANCTUARY):
        if victim == ch:
            ch.send("You are already in sanctuary.\n")
        else:
            handler_game.act(
                "$N is already in sanctuary.", ch, None, victim, merc.TO_CHAR
            )
        return

    af = handler_game.AFFECT_DATA()
    af.where = merc.TO_AFFECTS
    af.type = sn
    af.level = level
    af.duration = game_utils.c_div(level, 6)
    af.location = merc.APPLY_NONE
    af.modifier = 0
    af.bitvector = AffectFlag.SANCTUARY
    ctx.put_affect(victim, af)
    handler_game.act(
        "$n is surrounded by a white aura.", victim, None, None, merc.TO_ROOM
    )
    victim.send("You are surrounded by a white aura.\n")
