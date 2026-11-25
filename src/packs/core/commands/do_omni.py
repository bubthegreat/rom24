from __future__ import annotations

import logging

logger = logging.getLogger(__name__)

from rom24 import api
from rom24 import merc
from rom24 import interp


def do_omni(ctx: api.CommandCtx) -> None:
    ch = ctx.ch
    argument = ctx.arg
    # PLR_OMNI is ACT_GAIN's bit. Like stock do_holylight (act_wiz.c:
    # `if (IS_NPC(ch)) return;`), a mob (a switched immortal) does nothing.
    if ch.is_npc():
        return
    if ch.act.is_set(merc.PLR_OMNI):
        ch.send("Omnimode removed\n")
        ch.act.rem_bit(merc.PLR_OMNI)
    else:
        ch.send("Omnimode enabled.\n")
        ch.act.set_bit(merc.PLR_OMNI)


api.register("omni", do_omni, pos=merc.POS_DEAD, level=merc.IM, log=merc.LOG_NORMAL, show=1)
