from __future__ import annotations

import logging

from rom24 import api, merc
from rom24.flags import PlrFlag

logger = logging.getLogger(__name__)


def do_holylight(ctx: api.CommandCtx) -> None:
    """Stock act_wiz.c do_holylight: toggle seeing everything in any room. Players only."""
    ch = ctx.ch
    if ch.is_npc():
        return
    if ch.act & PlrFlag.HOLYLIGHT:
        ch.act &= ~PlrFlag.HOLYLIGHT
        ch.send("Holy light mode off.\n")
    else:
        ch.act |= PlrFlag.HOLYLIGHT
        ch.send("Holy light mode on.\n")
    return


api.register("holylight", do_holylight, pos=merc.POS_DEAD, level=merc.IM, log=merc.LOG_NORMAL, show=1)
