from __future__ import annotations

import logging

logger = logging.getLogger(__name__)

from rom24 import merc
from rom24 import interp
from rom24 import api
from rom24 import handler_game
from rom24 import instance
from rom24.flags import CommFlag


def do_gtell(ctx: api.CommandCtx) -> None:
    ch = ctx.ch
    argument = ctx.arg
    if not argument:
        ch.send("Tell your group what?\n")
        return
    if ch.comm & CommFlag.NOTELL:
        ch.send("Your message didn't get through!\n")
        return
    # Stock act_comm.c do_gtell: only the TO_VICT loop over is_same_group.
    # No TO_CHAR echo and no "You do not have a group." for a solo sender.
    for gch in instance.characters.values():
        if gch.is_same_group(ch):
            handler_game.act(
                "$n tells the group '$t'",
                ch,
                argument,
                gch,
                merc.TO_VICT,
                merc.POS_SLEEPING,
            )
    return


api.register("gtell", do_gtell, pos=merc.POS_DEAD, level=0, log=merc.LOG_NORMAL, show=1)
api.register(";", do_gtell, pos=merc.POS_DEAD, level=0, log=merc.LOG_NORMAL, show=0)
