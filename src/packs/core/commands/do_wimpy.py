from __future__ import annotations

import logging

from rom24 import api, game_utils, merc

logger = logging.getLogger(__name__)


# 'Wimpy' originally by Dionysos.
def do_wimpy(ctx: api.CommandCtx) -> None:
    """Stock act_info.c do_wimpy: set the hp below which you flee on your own. Default is one fifth of max
    hp, and at most half.
    """
    ch = ctx.ch
    argument = ctx.arg
    argument, arg = game_utils.read_word(argument)
    # Stock act_info.c 2637-2640: atoi(arg), so a word reads as 0.
    if not arg:
        wimpy = game_utils.c_div(ch.max_hit, 5)
    else:
        wimpy = game_utils.atoi(arg)
    if wimpy < 0:
        ch.send("Your courage exceeds your wisdom.\n")
        return
    if wimpy > game_utils.c_div(ch.max_hit, 2):
        ch.send("Such cowardice ill becomes you.\n")
        return
    ch.wimpy = wimpy
    ch.send("Wimpy set to %d hit points.\n" % wimpy)
    return


api.register("wimpy", do_wimpy, pos=merc.POS_DEAD, level=0, log=merc.LOG_NORMAL, show=1)
