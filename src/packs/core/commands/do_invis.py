from __future__ import annotations

import logging

from rom24 import api, game_utils, handler_game, merc

logger = logging.getLogger(__name__)

# New routines by Dionysos.
def do_invis(ctx: api.CommandCtx) -> None:
    """Stock act_wiz.c do_invis: toggle wizinvis, or set it to a level from 2 up to your trust. Others see
    "fades" messages.
    """
    ch = ctx.ch
    argument = ctx.arg
    # RT code for taking a level argument
    argument, arg = game_utils.read_word(argument)
    if not arg:
        # take the default path
        if ch.invis_level:
            ch.invis_level = 0
            handler_game.act(
                "$n slowly fades into existence.", ch, None, None, merc.TO_ROOM
            )
            ch.send("You slowly fade back into existence.\n")
        else:
            ch.invis_level = ch.trust
            handler_game.act(
                "$n slowly fades into thin air.", ch, None, None, merc.TO_ROOM
            )
            ch.send("You slowly vanish into thin air.\n")
    else:
        # do the level thing
        # Stock act_wiz.c 4257: level = atoi(arg) ("5abc" is 5).
        level = game_utils.atoi(arg)
        if level < 2 or level > ch.trust:
            ch.send("Invis level must be between 2 and your level.\n")
            return
        else:
            ch.reply = None
            ch.invis_level = level
            handler_game.act(
                "$n slowly fades into thin air.", ch, None, None, merc.TO_ROOM
            )
            ch.send("You slowly vanish into thin air.\n")
            return


api.register("invis", do_invis, pos=merc.POS_DEAD, level=merc.IM, log=merc.LOG_NORMAL, show=0)
api.register("wizinvis", do_invis, pos=merc.POS_DEAD, level=merc.IM, log=merc.LOG_NORMAL, show=1)
