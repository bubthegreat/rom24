from __future__ import annotations

import logging

from rom24 import api, merc
from rom24.flags import CommFlag

logger = logging.getLogger(__name__)


def do_show(ctx: api.CommandCtx) -> None:
    """Stock act_info.c do_show: toggle showing your affects in score."""
    ch = ctx.ch
    if ch.comm & CommFlag.SHOW_AFFECTS:
        ch.send("Affects will no longer be shown in score.\n")
        ch.comm &= ~CommFlag.SHOW_AFFECTS
    else:
        ch.send("Affects will now be shown in score.\n")
        ch.comm |= CommFlag.SHOW_AFFECTS


api.register("show", do_show, pos=merc.POS_DEAD, level=0, log=merc.LOG_NORMAL, show=1)
