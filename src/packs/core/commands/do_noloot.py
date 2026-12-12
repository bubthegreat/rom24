from __future__ import annotations

import logging

logger = logging.getLogger(__name__)

from rom24 import api
from rom24 import merc
from rom24 import interp
from rom24.flags import PlrFlag


def do_noloot(ctx: api.CommandCtx) -> None:
    ch = ctx.ch
    argument = ctx.arg
    if ch.is_npc():
        return
    if ch.act & PlrFlag.CAN_LOOT:
        ch.send("Your corpse is now safe from thieves.\n")
        ch.act &= ~PlrFlag.CAN_LOOT
    else:
        ch.send("Your corpse may now be looted.\n")
        ch.act |= PlrFlag.CAN_LOOT


api.register("noloot", do_noloot, pos=merc.POS_DEAD, level=0, log=merc.LOG_NORMAL, show=1)
