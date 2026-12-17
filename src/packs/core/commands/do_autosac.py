from __future__ import annotations

import logging

from rom24 import api, merc
from rom24.flags import PlrFlag

logger = logging.getLogger(__name__)


def do_autosac(ctx: api.CommandCtx) -> None:
    """Stock act_info.c do_autosac: toggle sacrificing the corpse of each kill for you. Players only."""
    ch = ctx.ch
    if ch.is_npc():
        return
    if ch.act & PlrFlag.AUTOSAC:
        ch.send("Autosacrificing removed.\n")
        ch.act &= ~PlrFlag.AUTOSAC
    else:
        ch.send("Automatic corpse sacrificing set.\n")
        ch.act |= PlrFlag.AUTOSAC


api.register("autosac", do_autosac, pos=merc.POS_DEAD, level=0, log=merc.LOG_NORMAL, show=1)
