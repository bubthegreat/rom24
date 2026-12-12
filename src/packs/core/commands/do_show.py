from __future__ import annotations

import logging

logger = logging.getLogger(__name__)

from rom24 import api
from rom24 import merc
from rom24 import interp
from rom24.flags import CommFlag


def do_show(ctx: api.CommandCtx) -> None:
    ch = ctx.ch
    argument = ctx.arg
    if ch.comm & CommFlag.SHOW_AFFECTS:
        ch.send("Affects will no longer be shown in score.\n")
        ch.comm &= ~CommFlag.SHOW_AFFECTS
    else:
        ch.send("Affects will now be shown in score.\n")
        ch.comm |= CommFlag.SHOW_AFFECTS


api.register("show", do_show, pos=merc.POS_DEAD, level=0, log=merc.LOG_NORMAL, show=1)
