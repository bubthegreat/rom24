from __future__ import annotations

from typing import TYPE_CHECKING, cast

from rom24 import api, const, game_utils, handler_game, merc
from rom24.flags import AffectFlag

if TYPE_CHECKING:
    from rom24.living import Living


@api.spell(
    "pass door",
    skill_level={"mage": 24, "cleric": 32, "thief": 25, "warrior": 37},
    rating={"mage": 1, "cleric": 1, "thief": 2, "warrior": 2},
    target=merc.TAR_CHAR_SELF,
    min_pos=merc.POS_STANDING,
    slot=const.SLOT(74),
    min_mana=20,
    beats=12,
    noun_damage="",
    msg_off="You feel solid again.",
    msg_obj="",
)
def spell_pass_door(ctx: api.SpellCtx) -> None:
    """Stock magic.c spell_pass_door: the target can walk through closed doors for about level / 4 hours.
    Refused if already on.
    """
    sn = ctx.sn
    level = ctx.level
    ch = ctx.ch
    victim = cast("Living", ctx.target)  # Living: a TAR_CHAR_SELF spell's target is a character (see SpellCtx.target)
    if victim.is_affected(AffectFlag.PASS_DOOR):
        if victim == ch:
            ch.send("You are already out of phase.\n")
        else:
            handler_game.act(
                "$N is already shifted out of phase.", ch, None, victim, merc.TO_CHAR
            )
        return

    af = handler_game.AFFECT_DATA()
    af.where = merc.TO_AFFECTS
    af.type = sn
    af.level = level
    af.duration = game_utils.number_fuzzy(game_utils.c_div(level, 4))
    af.location = merc.APPLY_NONE
    af.modifier = 0
    af.bitvector = AffectFlag.PASS_DOOR
    ctx.put_affect(victim, af)
    handler_game.act("$n turns translucent.", victim, None, None, merc.TO_ROOM)
    victim.send("You turn translucent.\n")
