from __future__ import annotations

from typing import TYPE_CHECKING, cast

from rom24 import api, const, fight, merc

if TYPE_CHECKING:
    from rom24.living import Living


@api.spell(
    "heal",
    skill_level={"mage": 53, "cleric": 21, "thief": 33, "warrior": 30},
    rating={"mage": 1, "cleric": 1, "thief": 2, "warrior": 2},
    target=merc.TAR_CHAR_DEFENSIVE,
    min_pos=merc.POS_FIGHTING,
    slot=const.SLOT(28),
    min_mana=50,
    beats=12,
    noun_damage="",
    msg_off="!Heal!",
    msg_obj="",
)
def spell_heal(ctx: api.SpellCtx) -> None:
    """Stock magic.c spell_heal: heal the target 100 hp, up to max hp."""
    ch = ctx.ch
    victim = cast(
        "Living", ctx.target
    )  # Living: a TAR_CHAR_DEFENSIVE spell's target is a character (see SpellCtx.target)
    victim.hit = min(victim.hit + 100, victim.max_hit)
    fight.update_pos(victim)
    victim.send("A warm feeling fills your body.\n")
    if ch != victim:
        ch.send("Ok.\n")
    return
