from __future__ import annotations

import logging

from rom24 import api, merc
from rom24.flags import PlrFlag

logger = logging.getLogger(__name__)


def do_autogold(ctx: api.CommandCtx) -> None:
    """Stock act_info.c do_autogold: toggle taking coins from corpses on a kill. Players only."""
    ch = ctx.ch
    if ch.is_npc():
        return

    if ch.act & PlrFlag.AUTOGOLD:
        ch.send("Autogold removed.\n")
        ch.act &= ~PlrFlag.AUTOGOLD
    else:
        ch.send("Automatic gold looting set.\n")
        ch.act |= PlrFlag.AUTOGOLD


api.register("autogold", do_autogold, pos=merc.POS_DEAD, level=0, log=merc.LOG_NORMAL, show=1)
