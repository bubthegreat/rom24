from __future__ import annotations

import logging

logger = logging.getLogger(__name__)

from rom24 import merc
from rom24 import interp
from rom24 import api
from rom24.flags import PlrFlag


def do_autoloot(ctx: api.CommandCtx) -> None:
    ch = ctx.ch
    argument = ctx.arg
    if ch.is_npc():
        return

    if ch.act & PlrFlag.AUTOLOOT:
        ch.send("Autolooting removed.\n")
        ch.act &= ~PlrFlag.AUTOLOOT
    else:
        ch.send("Automatic corpse looting set.\n")
        ch.act |= PlrFlag.AUTOLOOT

api.register("autoloot", do_autoloot, pos=merc.POS_DEAD, level=0, log=merc.LOG_NORMAL, show=1)
