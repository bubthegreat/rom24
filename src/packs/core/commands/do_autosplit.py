from __future__ import annotations

import logging

from rom24 import api, merc
from rom24.flags import PlrFlag

logger = logging.getLogger(__name__)


def do_autosplit(ctx: api.CommandCtx) -> None:
    """Stock act_info.c do_autosplit: toggle splitting looted coins with the group. Players only."""
    ch = ctx.ch
    if ch.is_npc():
        return

    if ch.act & PlrFlag.AUTOSPLIT:
        ch.send("Autosplitting removed.\n")
        ch.act &= ~PlrFlag.AUTOSPLIT
    else:
        ch.send("Automatic gold splitting set.\n")
        ch.act |= PlrFlag.AUTOSPLIT


api.register("autosplit", do_autosplit, pos=merc.POS_DEAD, level=0, log=merc.LOG_NORMAL, show=1)
