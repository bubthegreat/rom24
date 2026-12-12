from __future__ import annotations

import logging

logger = logging.getLogger(__name__)

from rom24 import api
from rom24 import merc
from rom24 import interp
from rom24.flags import PlrFlag


def do_omni(ctx: api.CommandCtx) -> None:
    ch = ctx.ch
    argument = ctx.arg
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
