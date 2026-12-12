from __future__ import annotations

import logging

logger = logging.getLogger(__name__)

from rom24 import merc
from rom24 import interp
from rom24 import api
from rom24.flags import PlrFlag


def do_autoassist(ctx: api.CommandCtx) -> None:
    ch = ctx.ch
    argument = ctx.arg
    if ch.is_npc():
        return

    if ch.act & PlrFlag.AUTOASSIST:
        ch.send("Autoassist removed.\n")
        ch.act &= ~PlrFlag.AUTOASSIST
    else:
        ch.send("You will now assist when needed.\n")
        ch.act |= PlrFlag.AUTOASSIST

api.register("autoassist", do_autoassist, pos=merc.POS_DEAD, level=0, log=merc.LOG_NORMAL, show=1)
