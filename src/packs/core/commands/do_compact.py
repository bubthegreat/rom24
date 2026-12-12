from __future__ import annotations

import logging

logger = logging.getLogger(__name__)

from rom24 import merc
from rom24 import interp
from rom24 import api
from rom24.flags import CommFlag


def do_compact(ctx: api.CommandCtx) -> None:
    ch = ctx.ch
    argument = ctx.arg
    if ch.comm & CommFlag.COMPACT:
        ch.send("Compact mode removed.\n")
        ch.comm &= ~CommFlag.COMPACT
    else:
        ch.send("Compact mode set.\n")
        ch.comm |= CommFlag.COMPACT


api.register("compact", do_compact, pos=merc.POS_DEAD, level=0, log=merc.LOG_NORMAL, show=1)
