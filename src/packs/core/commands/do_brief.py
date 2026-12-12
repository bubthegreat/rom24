from __future__ import annotations

import logging

logger = logging.getLogger(__name__)

from rom24 import merc
from rom24 import interp
from rom24 import api
from rom24.flags import CommFlag


def do_brief(ctx: api.CommandCtx) -> None:
    ch = ctx.ch
    argument = ctx.arg
    if ch.comm & CommFlag.BRIEF:
        ch.send("Full descriptions activated.\n")
        ch.comm &= ~CommFlag.BRIEF
    else:
        ch.send("Short descriptions activated.\n")
        ch.comm |= CommFlag.BRIEF

api.register("brief", do_brief, pos=merc.POS_DEAD, level=0, log=merc.LOG_NORMAL, show=1)
