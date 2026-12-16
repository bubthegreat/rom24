from __future__ import annotations

import logging

from rom24 import api, merc
from rom24.flags import CommFlag

logger = logging.getLogger(__name__)


def do_compact(ctx: api.CommandCtx) -> None:
    """Stock act_info.c do_compact: toggle compact mode (no blank line before the prompt)."""
    ch = ctx.ch
    if ch.comm & CommFlag.COMPACT:
        ch.send("Compact mode removed.\n")
        ch.comm &= ~CommFlag.COMPACT
    else:
        ch.send("Compact mode set.\n")
        ch.comm |= CommFlag.COMPACT


api.register("compact", do_compact, pos=merc.POS_DEAD, level=0, log=merc.LOG_NORMAL, show=1)
