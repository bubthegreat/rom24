from __future__ import annotations

import logging

from rom24 import api, merc
from rom24.flags import CommFlag

logger = logging.getLogger(__name__)


def do_combine(ctx: api.CommandCtx) -> None:
    """Stock act_info.c do_combine: toggle combined or long inventory lists."""
    ch = ctx.ch
    if ch.comm & CommFlag.COMBINE:
        ch.send("Long inventory selected.\n")
        ch.comm &= ~CommFlag.COMBINE
    else:
        ch.send("Combined inventory selected.\n")
        ch.comm |= CommFlag.COMBINE


api.register("combine", do_combine, pos=merc.POS_DEAD, level=0, log=merc.LOG_NORMAL, show=1)
