from __future__ import annotations

from typing import TYPE_CHECKING, cast

from rom24 import api, const, handler_game, handler_magic, merc
from rom24.flags import AffectFlag

if TYPE_CHECKING:
    from rom24.living import Living


@api.spell(
    "blindness",
    skill_level={"mage": 12, "cleric": 8, "thief": 17, "warrior": 15},
    rating={"mage": 1, "cleric": 1, "thief": 2, "warrior": 2},
    target=merc.TAR_CHAR_OFFENSIVE,
    min_pos=merc.POS_FIGHTING,
    slot=const.SLOT(4),
    min_mana=5,
    beats=12,
    noun_damage="",
    msg_off="You can see again.",
    msg_obj="",
)
def spell_blindness(ctx: api.SpellCtx) -> None:
    """Stock magic.c spell_blindness: blind the target for 1 + level hours with -4 hitroll. A save, a race
    that shrugs it off, or being blind already stops it.
    """
    sn = ctx.sn
    level = ctx.level
    victim = cast(
        "Living", ctx.target
    )  # Living: a TAR_CHAR_OFFENSIVE spell's target is a character (see SpellCtx.target)
    if (
        victim.is_affected(AffectFlag.BLIND)
        or handler_magic.saves_spell(level, victim, merc.DAM_OTHER)
        or victim.race.shrugs_off(victim, sn)
    ):
        return

    af = handler_game.AFFECT_DATA()
    af.where = merc.TO_AFFECTS
    af.type = sn
    af.level = level
    af.location = merc.APPLY_HITROLL
    af.modifier = -4
    af.duration = 1 + level
    af.bitvector = AffectFlag.BLIND
    ctx.put_affect(victim, af)
    victim.send("You are blinded!\n")
    handler_game.act("$n appears to be blinded.", victim, send_to=merc.TO_ROOM)
