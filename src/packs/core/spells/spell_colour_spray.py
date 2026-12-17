from __future__ import annotations

from typing import TYPE_CHECKING, cast

from rom24 import api, const, fight, game_utils, handler_magic, merc

if TYPE_CHECKING:
    from rom24.const import SpellFun
    from rom24.living import Living


@api.spell(
    "colour spray",
    skill_level={"mage": 16, "cleric": 53, "thief": 22, "warrior": 20},
    rating={"mage": 1, "cleric": 1, "thief": 2, "warrior": 2},
    target=merc.TAR_CHAR_OFFENSIVE,
    min_pos=merc.POS_FIGHTING,
    slot=const.SLOT(10),
    min_mana=15,
    beats=12,
    noun_damage="colour spray",
    msg_off="!Colour Spray!",
    msg_obj="",
)
def spell_colour_spray(ctx: api.SpellCtx) -> None:
    """Stock magic.c spell_colour_spray: light damage from a table by level, rolled between half and double.
    A save halves the damage. A failed save also blinds the target."""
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
        0,
        0,
        0,
        0,
        0,
        0,
        30,
        35,
        40,
        45,
        50,
        55,
        55,
        55,
        56,
        57,
        58,
        58,
        59,
        60,
        61,
        61,
        62,
        63,
        64,
        64,
        65,
        66,
        67,
        67,
        68,
        69,
        70,
        70,
        71,
        72,
        73,
        73,
        74,
        75,
        76,
        76,
        77,
        78,
        79,
        79,
    ]

    level = min(level, len(dam_each) - 1)
    level = max(0, level)
    dam = ctx.roll_damage(
        victim, level, lambda: game_utils.number_range(game_utils.c_div(dam_each[level], 2), dam_each[level] * 2)
    )
    if handler_magic.saves_spell(level, victim, merc.DAM_LIGHT):
        dam = game_utils.c_div(dam, 2)
    else:
        cast(
            "SpellFun", const.skill_table["blindness"].spell_fun
        )(  # SpellFun: blindness is a core spell, so its spell_fun is its shim (never None or SPELL_FUN_NULL)
            "blindness", game_utils.c_div(level, 2), ch, victim, merc.TARGET_CHAR
        )

    fight.damage(ch, victim, dam, sn, merc.DAM_LIGHT, True)
