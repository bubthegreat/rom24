from __future__ import annotations

from rom24 import api, const, game_utils, handler_game, handler_magic, merc


@api.spell(
    "control weather",
    skill_level={"mage": 15, "cleric": 19, "thief": 28, "warrior": 22},
    rating={"mage": 1, "cleric": 1, "thief": 2, "warrior": 2},
    target=merc.TAR_IGNORE,
    min_pos=merc.POS_STANDING,
    slot=const.SLOT(11),
    min_mana=25,
    beats=12,
    noun_damage="",
    msg_off="!Control Weather!",
    msg_obj="",
)
def spell_control_weather(ctx: api.SpellCtx) -> None:
    """Stock magic.c spell_control_weather: with the word "better" or "worse", push the weather change up
    or down by (level / 3)d4.
    """
    level = ctx.level
    ch = ctx.ch
    # Stock: !str_cmp(target_name, "better") -- the TAR_IGNORE vo is NULL;
    # the argument lives in target_name (case-insensitive compare).
    if handler_magic.target_name.lower() == "better":
        handler_game.weather_info.change += game_utils.dice(game_utils.c_div(level, 3), 4)
    elif handler_magic.target_name.lower() == "worse":
        handler_game.weather_info.change -= game_utils.dice(game_utils.c_div(level, 3), 4)
    else:
        ch.send("Do you want it to get better or worse?\n")

    ch.send("Ok.\n")
    return
