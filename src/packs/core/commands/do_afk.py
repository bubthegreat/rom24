from __future__ import annotations

import logging

logger = logging.getLogger(__name__)

from rom24 import merc
from rom24 import interp
from rom24 import api
from rom24.flags import CommFlag


# afk command
def do_afk(ctx: api.CommandCtx) -> None:
    ch = ctx.ch
    argument = ctx.arg
    if ch.comm & CommFlag.AFK:
        ch.send("AFK mode removed. Type 'replay' to see tells.\n")
        ch.comm &= ~CommFlag.AFK
    else:
        ch.send("You are now in AFK mode.\n")
        ch.comm |= CommFlag.AFK

api.register("afk", do_afk, pos=merc.POS_SLEEPING, level=0, log=merc.LOG_NORMAL, show=1)
