from __future__ import annotations

import logging

from rom24 import api, merc
from rom24.flags import PlrFlag

logger = logging.getLogger(__name__)


def do_autoloot(ctx: api.CommandCtx) -> None:
    """Stock act_info.c do_autoloot: toggle taking items from corpses on a kill. Players only."""
    ch = ctx.ch
    if ch.is_npc():
        return

    if ch.act & PlrFlag.AUTOLOOT:
        ch.send("Autolooting removed.\n")
        ch.act &= ~PlrFlag.AUTOLOOT
    else:
        ch.send("Automatic corpse looting set.\n")
        ch.act |= PlrFlag.AUTOLOOT


api.register("autoloot", do_autoloot, pos=merc.POS_DEAD, level=0, log=merc.LOG_NORMAL, show=1)
