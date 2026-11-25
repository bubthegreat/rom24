from __future__ import annotations

import logging

logger = logging.getLogger(__name__)

from rom24 import merc
from rom24 import interp
from rom24 import api
from rom24 import game_utils
from rom24 import handler_game


def do_incognito(ctx: api.CommandCtx) -> None:
    ch = ctx.ch
    argument = ctx.arg
    # RT code for taking a level argument
    argument, arg = game_utils.read_word(argument)
    if not arg:
        # take the default path
        if ch.incog_level:
            ch.incog_level = 0
            handler_game.act("$n is no longer cloaked.", ch, None, None, merc.TO_ROOM)
            ch.send("You are no longer cloaked.\n")
        else:
            ch.incog_level = ch.trust
            handler_game.act("$n cloaks $s presence.", ch, None, None, merc.TO_ROOM)
            ch.send("You cloak your presence.\n")
    else:
        # do the level thing
        # Stock act_wiz.c 4302: level = atoi(arg) ("5abc" is 5).
        level = game_utils.atoi(arg)
        if level < 2 or level > ch.trust:
            ch.send("Incog level must be between 2 and your level.\n")
            return
        else:
            ch.reply = None
            ch.incog_level = level
            handler_game.act("$n cloaks $s presence.", ch, None, None, merc.TO_ROOM)
            ch.send("You cloak your presence.\n")
    return


api.register("incognito", do_incognito, pos=merc.POS_DEAD, level=merc.IM, log=merc.LOG_NORMAL, show=1)
