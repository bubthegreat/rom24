from __future__ import annotations

import logging

from rom24 import api, merc
from rom24.flags import PlrFlag

logger = logging.getLogger(__name__)


def do_noloot(ctx: api.CommandCtx) -> None:
    """Stock act_info.c do_noloot: toggle whether others may loot your corpse. Players only."""
    ch = ctx.ch
    if ch.is_npc():
        return
    if ch.act & PlrFlag.CAN_LOOT:
        ch.send("Your corpse is now safe from thieves.\n")
        ch.act &= ~PlrFlag.CAN_LOOT
    else:
        ch.send("Your corpse may now be looted.\n")
        ch.act |= PlrFlag.CAN_LOOT


api.register("noloot", do_noloot, pos=merc.POS_DEAD, level=0, log=merc.LOG_NORMAL, show=1)
