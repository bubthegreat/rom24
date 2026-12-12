from __future__ import annotations

import logging

logger = logging.getLogger(__name__)

from rom24 import api
from rom24 import merc
from rom24 import interp
from rom24 import handler_ch
from rom24.flags import PlrFlag


def do_nofollow(ctx: api.CommandCtx) -> None:
    ch = ctx.ch
    argument = ctx.arg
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
