from __future__ import annotations

import logging

logger = logging.getLogger(__name__)

from rom24 import merc
from rom24 import interp
from rom24 import api
from rom24.flags import PlrFlag


def do_holylight(ctx: api.CommandCtx) -> None:
    ch = ctx.ch
    argument = ctx.arg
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
