from __future__ import annotations

import logging

from rom24 import api, merc
from rom24.flags import CommFlag

logger = logging.getLogger(__name__)


# RT quiet blocks out all communication
def do_quiet(ctx: api.CommandCtx) -> None:
    """Stock act_comm.c do_quiet: toggle quiet mode, which blocks all channels except says and emotes."""
    ch = ctx.ch
    if ch.comm & CommFlag.QUIET:
        ch.send("Quiet mode removed.\n")
        ch.comm &= ~CommFlag.QUIET
    else:
        ch.send("From now on, you will only hear says and emotes.\n")
        ch.comm |= CommFlag.QUIET


api.register("quiet", do_quiet, pos=merc.POS_SLEEPING, level=0, log=merc.LOG_NORMAL, show=1)
