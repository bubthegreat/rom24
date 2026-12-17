from __future__ import annotations

from rom24 import api, const, handler_magic, merc
from rom24.flags import AffectFlag


@api.spell(
    "farsight",
    skill_level={"mage": 14, "cleric": 16, "thief": 16, "warrior": 53},
    rating={"mage": 1, "cleric": 1, "thief": 2, "warrior": 2},
    target=merc.TAR_IGNORE,
    min_pos=merc.POS_STANDING,
    slot=const.SLOT(521),
    min_mana=36,
    beats=20,
    noun_damage="farsight",
    msg_off="!Farsight!",
    msg_obj="",
)
def spell_farsight(ctx: api.SpellCtx) -> None:
    """Stock magic2.c spell_farsight: scan from afar. The caster cannot be blind."""
    ch = ctx.ch
    if ch.is_affected(AffectFlag.BLIND):
        ch.send("Maybe it would help if you could see?\n")
        return

    ch.do_scan(handler_magic.target_name)
