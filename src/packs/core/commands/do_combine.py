from __future__ import annotations

import logging

logger = logging.getLogger(__name__)

from rom24 import merc
from rom24 import interp
from rom24 import api
from rom24.flags import CommFlag


def do_combine(ctx: api.CommandCtx) -> None:
    ch = ctx.ch
    argument = ctx.arg
    if ch.comm & CommFlag.COMBINE:
        ch.send("Long inventory selected.\n")
        ch.comm &= ~CommFlag.COMBINE
    else:
        ch.send("Combined inventory selected.\n")
        ch.comm |= CommFlag.COMBINE

api.register("combine", do_combine, pos=merc.POS_DEAD, level=0, log=merc.LOG_NORMAL, show=1)
