from __future__ import annotations

from typing import TYPE_CHECKING, cast

from rom24 import api, const, handler_game, merc, state_checks

if TYPE_CHECKING:
    from rom24.living import Living


@api.spell(
    "shield",
    skill_level={"mage": 20, "cleric": 35, "thief": 35, "warrior": 40},
    rating={"mage": 1, "cleric": 1, "thief": 2, "warrior": 2},
    target=merc.TAR_CHAR_DEFENSIVE,
    min_pos=merc.POS_STANDING,
    slot=const.SLOT(67),
    min_mana=12,
    beats=18,
    noun_damage="",
    msg_off="Your force shield shimmers then fades away.",
    msg_obj="",
)
def spell_shield(ctx: api.SpellCtx) -> None:
    """Stock magic.c spell_shield: AC -20 on the target for 8 + level hours. Refused if already on."""
    sn = ctx.sn
    level = ctx.level
    ch = ctx.ch
    victim = cast("Living", ctx.target)  # Living: a TAR_CHAR_DEFENSIVE spell's target is a character (see SpellCtx.target)
    if state_checks.is_affected(victim, sn):
        if victim == ch:
            ch.send("You are already shielded from harm.\n")
        else:
            handler_game.act(
                "$N is already protected by a shield.", ch, None, victim, merc.TO_CHAR
            )
        return
    af = handler_game.AFFECT_DATA()
    af.where = merc.TO_AFFECTS
    af.type = sn
    af.level = level
    af.duration = 8 + level
    af.location = merc.APPLY_AC
    af.modifier = -20
    af.bitvector = 0
    ctx.put_affect(victim, af)
    handler_game.act(
        "$n is surrounded by a force shield.", victim, None, None, merc.TO_ROOM
    )
    victim.send("You are surrounded by a force shield.\n")
    return
