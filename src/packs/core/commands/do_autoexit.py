from __future__ import annotations

import logging

from rom24 import api, merc
from rom24.flags import PlrFlag

logger = logging.getLogger(__name__)


def do_autoexit(ctx: api.CommandCtx) -> None:
    """Stock act_info.c do_autoexit: toggle showing the exits when you look at a room. Players only."""
    ch = ctx.ch
    if ch.is_npc():
        return

    if ch.act & PlrFlag.AUTOEXIT:
        ch.send("Exits will no longer be displayed.\n")
        ch.act &= ~PlrFlag.AUTOEXIT
    else:
        ch.send("Exits will now be displayed.\n")
        ch.act |= PlrFlag.AUTOEXIT


api.register("autoexit", do_autoexit, pos=merc.POS_DEAD, level=0, log=merc.LOG_NORMAL, show=1)
