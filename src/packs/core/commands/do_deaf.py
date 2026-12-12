from __future__ import annotations

import logging

logger = logging.getLogger(__name__)

from rom24 import merc
from rom24 import interp
from rom24 import api
from rom24.flags import CommFlag


# RT deaf blocks out all shouts
def do_deaf(ctx: api.CommandCtx) -> None:
    ch = ctx.ch
    argument = ctx.arg
    if ch.comm & CommFlag.DEAF:
        ch.send("You can now hear tells again.\n")
        ch.comm &= ~CommFlag.DEAF
    else:
        ch.send("From now on, you won't hear tells.\n")
        ch.comm |= CommFlag.DEAF


api.register("deaf", do_deaf, pos=merc.POS_DEAD, level=0, log=merc.LOG_NORMAL, show=1)
