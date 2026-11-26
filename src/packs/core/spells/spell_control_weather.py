from __future__ import annotations

from rom24 import api
from rom24 import const
from rom24 import game_utils
from rom24 import handler_game
from rom24 import handler_magic
from rom24 import merc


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
    sn = ctx.sn
    level = ctx.level
    ch = ctx.ch
    victim = ctx.target
    target = ctx.target_type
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
