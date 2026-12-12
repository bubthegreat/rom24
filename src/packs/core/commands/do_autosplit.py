from __future__ import annotations

import logging

logger = logging.getLogger(__name__)

from rom24 import merc
from rom24 import interp
from rom24 import api
from rom24.flags import PlrFlag


def do_autosplit(ctx: api.CommandCtx) -> None:
    ch = ctx.ch
    argument = ctx.arg
    if ch.is_npc():
        return

    if ch.act & PlrFlag.AUTOSPLIT:
        ch.send("Autosplitting removed.\n")
        ch.act &= ~PlrFlag.AUTOSPLIT
    else:
        ch.send("Automatic gold splitting set.\n")
        ch.act |= PlrFlag.AUTOSPLIT

api.register("autosplit", do_autosplit, pos=merc.POS_DEAD, level=0, log=merc.LOG_NORMAL, show=1)
