from __future__ import annotations

import logging

from rom24 import api, merc
from rom24.flags import PlrFlag

logger = logging.getLogger(__name__)


def do_autoassist(ctx: api.CommandCtx) -> None:
    """Stock act_info.c do_autoassist: toggle helping group members who are fighting. Players only."""
    ch = ctx.ch
    if ch.is_npc():
        return

    if ch.act & PlrFlag.AUTOASSIST:
        ch.send("Autoassist removed.\n")
        ch.act &= ~PlrFlag.AUTOASSIST
    else:
        ch.send("You will now assist when needed.\n")
        ch.act |= PlrFlag.AUTOASSIST


api.register("autoassist", do_autoassist, pos=merc.POS_DEAD, level=0, log=merc.LOG_NORMAL, show=1)
