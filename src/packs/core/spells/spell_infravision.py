from __future__ import annotations

from typing import TYPE_CHECKING, cast

from rom24 import api, const, handler_game, merc
from rom24.flags import AffectFlag

if TYPE_CHECKING:
    from rom24.living import Living


@api.spell(
    "infravision",
    skill_level={"mage": 9, "cleric": 13, "thief": 10, "warrior": 16},
    rating={"mage": 1, "cleric": 1, "thief": 2, "warrior": 2},
    target=merc.TAR_CHAR_DEFENSIVE,
    min_pos=merc.POS_STANDING,
    slot=const.SLOT(77),
    min_mana=5,
    beats=18,
    noun_damage="",
    msg_off="You no longer see in the dark.",
    msg_obj="",
)
def spell_infravision(ctx: api.SpellCtx) -> None:
    """Stock magic.c spell_infravision: the target sees in the dark for 2 x level hours. Refused if already
    on.
    """
    sn = ctx.sn
    level = ctx.level
    ch = ctx.ch
    victim = cast("Living", ctx.target)  # Living: a TAR_CHAR_DEFENSIVE spell's target is a character (see SpellCtx.target)
    if victim.is_affected(AffectFlag.INFRARED):
        if victim == ch:
            ch.send("You can already see in the dark.\n")
        else:
            handler_game.act(
                "$N already has infravision.\n", ch, None, victim, merc.TO_CHAR
            )
        return

    handler_game.act("$n's eyes glow red.\n", ch, None, None, merc.TO_ROOM)
    af = handler_game.AFFECT_DATA()
    af.where = merc.TO_AFFECTS
    af.type = sn
    af.level = level
    af.duration = 2 * level
    af.location = merc.APPLY_NONE
    af.modifier = 0
    af.bitvector = AffectFlag.INFRARED
    ctx.put_affect(victim, af)
    victim.send("Your eyes glow red.\n")
    return
