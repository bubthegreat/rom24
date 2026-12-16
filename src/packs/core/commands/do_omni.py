from __future__ import annotations

import logging

from rom24 import api, merc
from rom24.flags import PlrFlag

logger = logging.getLogger(__name__)


def do_omni(ctx: api.CommandCtx) -> None:
    """Toggle omni mode, a flag on the player. Players only."""
    ch = ctx.ch
    # PLR_OMNI is ACT_GAIN's bit. Like stock do_holylight (act_wiz.c:
    # `if (IS_NPC(ch)) return;`), a mob (a switched immortal) does nothing.
    if ch.is_npc():
        return
    if ch.act & PlrFlag.OMNI:
        ch.send("Omnimode removed\n")
        ch.act &= ~PlrFlag.OMNI
    else:
        ch.send("Omnimode enabled.\n")
        ch.act |= PlrFlag.OMNI


api.register("omni", do_omni, pos=merc.POS_DEAD, level=merc.IM, log=merc.LOG_NORMAL, show=1)
