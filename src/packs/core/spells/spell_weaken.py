from __future__ import annotations

from typing import TYPE_CHECKING, cast

from rom24 import api, const, game_utils, handler_game, handler_magic, merc, state_checks
from rom24.flags import AffectFlag

if TYPE_CHECKING:
    from rom24.living import Living


@api.spell(
    "weaken",
    skill_level={"mage": 11, "cleric": 14, "thief": 16, "warrior": 17},
    rating={"mage": 1, "cleric": 1, "thief": 2, "warrior": 2},
    target=merc.TAR_CHAR_OFFENSIVE,
    min_pos=merc.POS_FIGHTING,
    slot=const.SLOT(68),
    min_mana=20,
    beats=12,
    noun_damage="spell",
    msg_off="You feel stronger.",
    msg_obj="",
)
def spell_weaken(ctx: api.SpellCtx) -> None:
    """Stock magic.c spell_weaken: -level / 5 strength on the target for level / 2 hours. A save, or being
    weakened already, stops it.
    """
    sn = ctx.sn
    level = ctx.level
    victim = cast("Living", ctx.target)  # Living: a TAR_CHAR_OFFENSIVE spell's target is a character (see SpellCtx.target)
    if state_checks.is_affected(victim, sn) or handler_magic.saves_spell(
        level, victim, merc.DAM_OTHER
    ):
        return
    af = handler_game.AFFECT_DATA()
    af.where = merc.TO_AFFECTS
    af.type = sn
    af.level = level
    af.duration = game_utils.c_div(level, 2)
    af.location = merc.APPLY_STR
    af.modifier = -1 * game_utils.c_div(level, 5)
    af.bitvector = AffectFlag.WEAKEN
    ctx.put_affect(victim, af)
    victim.send("You feel your strength slip away.\n")
    handler_game.act("$n looks tired and weak.", victim, None, None, merc.TO_ROOM)
