from __future__ import annotations

import logging

from rom24 import api, handler_ch, merc
from rom24.flags import PlrFlag

logger = logging.getLogger(__name__)


def do_nofollow(ctx: api.CommandCtx) -> None:
    """Stock act_info.c do_nofollow: toggle refusing followers. Turning it on drops current followers. Players only."""
    ch = ctx.ch
    if ch.is_npc():
        return
    if ch.act & PlrFlag.NOFOLLOW:
        ch.send("You now accept followers.\n")
        ch.act &= ~PlrFlag.NOFOLLOW
    else:
        ch.send("You no longer accept followers.\n")
        ch.act |= PlrFlag.NOFOLLOW
        handler_ch.die_follower(ch)


api.register("nofollow", do_nofollow, pos=merc.POS_DEAD, level=0, log=merc.LOG_NORMAL, show=1)
