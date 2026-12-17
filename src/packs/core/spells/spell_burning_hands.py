from __future__ import annotations

from typing import TYPE_CHECKING, cast

from rom24 import api, const, fight, game_utils, handler_magic, merc

if TYPE_CHECKING:
    from rom24.living import Living


@api.spell(
    "burning hands",
    skill_level={"mage": 7, "cleric": 53, "thief": 10, "warrior": 9},
    rating={"mage": 1, "cleric": 1, "thief": 2, "warrior": 2},
    target=merc.TAR_CHAR_OFFENSIVE,
    min_pos=merc.POS_FIGHTING,
    slot=const.SLOT(5),
    min_mana=15,
    beats=12,
    noun_damage="burning hands",
    msg_off="!Burning Hands!",
    msg_obj="",
)
def spell_burning_hands(ctx: api.SpellCtx) -> None:
    """Stock magic.c spell_burning_hands: fire damage taken from a table by level,
    rolled between half and double that number. A save halves it."""
    sn = ctx.sn
    level = ctx.level
    ch = ctx.ch
    victim = cast(
        "Living", ctx.target
    )  # Living: a TAR_CHAR_OFFENSIVE spell's target is a character (see SpellCtx.target)
    dam_each = [
        0,
        0,
        0,
        0,
        0,
        14,
        17,
        20,
        23,
        26,
        29,
        29,
        29,
        30,
        30,
        31,
        31,
        32,
        32,
        33,
        33,
        34,
        34,
        35,
        35,
        36,
        36,
        37,
        37,
        38,
        38,
        39,
        39,
        40,
        40,
        41,
        41,
        42,
        42,
        43,
        43,
        44,
        44,
        45,
        45,
        46,
        46,
        47,
        47,
        48,
        48,
    ]

    level = min(level, len(dam_each) - 1)
    level = max(0, level)
    dam = ctx.roll_damage(
        victim, level, lambda: game_utils.number_range(game_utils.c_div(dam_each[level], 2), dam_each[level] * 2)
    )
    if handler_magic.saves_spell(level, victim, merc.DAM_FIRE):
        dam = game_utils.c_div(dam, 2)
    fight.damage(ch, victim, dam, sn, merc.DAM_FIRE, True)
