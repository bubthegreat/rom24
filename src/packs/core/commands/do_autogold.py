from __future__ import annotations

import logging

logger = logging.getLogger(__name__)

from rom24 import merc
from rom24 import interp
from rom24 import api
from rom24.flags import PlrFlag


def do_autogold(ctx: api.CommandCtx) -> None:
    ch = ctx.ch
    argument = ctx.arg
    if ch.is_npc():
        return

    if ch.act & PlrFlag.AUTOGOLD:
        ch.send("Autogold removed.\n")
        ch.act &= ~PlrFlag.AUTOGOLD
    else:
        ch.send("Automatic gold looting set.\n")
        ch.act |= PlrFlag.AUTOGOLD

api.register("autogold", do_autogold, pos=merc.POS_DEAD, level=0, log=merc.LOG_NORMAL, show=1)
