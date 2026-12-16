from __future__ import annotations

import logging

from rom24 import api, merc
from rom24.flags import CommFlag

logger = logging.getLogger(__name__)


def do_brief(ctx: api.CommandCtx) -> None:
    ch = ctx.ch
    if ch.comm & CommFlag.BRIEF:
        ch.send("Full descriptions activated.\n")
        ch.comm &= ~CommFlag.BRIEF
    else:
        ch.send("Short descriptions activated.\n")
        ch.comm |= CommFlag.BRIEF

api.register("brief", do_brief, pos=merc.POS_DEAD, level=0, log=merc.LOG_NORMAL, show=1)
