from __future__ import annotations

import logging


logger = logging.getLogger(__name__)

from rom24 import merc
from rom24 import interp
from rom24 import api
from rom24.flags import CommFlag

# RT quiet blocks out all communication
def do_quiet(ctx: api.CommandCtx) -> None:
    ch = ctx.ch
    argument = ctx.arg
    if ch.comm & CommFlag.QUIET:
        ch.send("Quiet mode removed.\n")
        ch.comm &= ~CommFlag.QUIET
    else:
        ch.send("From now on, you will only hear says and emotes.\n")
        ch.comm |= CommFlag.QUIET


api.register("quiet", do_quiet, pos=merc.POS_SLEEPING, level=0, log=merc.LOG_NORMAL, show=1)
