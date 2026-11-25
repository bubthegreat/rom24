from __future__ import annotations

import logging

logger = logging.getLogger(__name__)

from rom24 import merc
from rom24 import interp
from rom24 import game_utils
from rom24 import api


def do_trust(ctx: api.CommandCtx) -> None:
    ch = ctx.ch
    argument = ctx.arg
    argument, arg1 = game_utils.read_word(argument)
    argument, arg2 = game_utils.read_word(argument)

    # Stock is_number allows a sign, and atoi reads it (act_wiz.c 2725-2741).
    if not arg1 or not arg2 or not game_utils.is_number(arg2):
        ch.send("Syntax: trust <char> <level>.\n")
        return
    victim = ch.get_char_world(arg1)
    if not victim:
        ch.send("That player is not here.\n")
        return
    level = game_utils.atoi(arg2)
    if level < 0 or level > merc.MAX_LEVEL:
        ch.send("Level must be 0 (reset) or 1 to %d.\n" % merc.MAX_LEVEL)
        return
    if level > ch.trust:
        ch.send("Limited to your trust.\n")
        return
    victim.trust = level
    return


api.register("trust", do_trust, pos=merc.POS_DEAD, level=merc.ML, log=merc.LOG_ALWAYS, show=1)
