from __future__ import annotations

import logging

from rom24 import api, merc
from rom24.flags import CommFlag

logger = logging.getLogger(__name__)


# afk command
def do_afk(ctx: api.CommandCtx) -> None:
    """Toggle AFK mode. Turning it off reminds the player to type 'replay' for missed tells."""
    ch = ctx.ch
    if ch.comm & CommFlag.AFK:
        ch.send("AFK mode removed. Type 'replay' to see tells.\n")
        ch.comm &= ~CommFlag.AFK
    else:
        ch.send("You are now in AFK mode.\n")
        ch.comm |= CommFlag.AFK


api.register("afk", do_afk, pos=merc.POS_SLEEPING, level=0, log=merc.LOG_NORMAL, show=1)
