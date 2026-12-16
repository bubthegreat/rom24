from __future__ import annotations

import logging

from rom24 import api, merc

logger = logging.getLogger(__name__)


# RT does socials
def do_socials(ctx: api.CommandCtx) -> None:
    ch = ctx.ch
    # Stock act_info.c 594-603: `if (++col % 6 == 0)` ends the line after
    # every sixth name, counting from one.
    col = 0
    for social in merc.social_list:
        ch.send("%-12s" % social.name)
        col += 1
        if col % 6 == 0:
            ch.send("\n")
    if col % 6 != 0:
        ch.send("\n")
    return


api.register("socials", do_socials, pos=merc.POS_DEAD, level=0, log=merc.LOG_NORMAL, show=1)
