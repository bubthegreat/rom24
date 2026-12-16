from __future__ import annotations

import logging

from rom24 import api, interp, merc

logger = logging.getLogger(__name__)


def do_wizhelp(ctx: api.CommandCtx) -> None:
    """Stock interp.c do_wizhelp: list the immortal commands (level hero up) the caller's trust allows, six to a row."""
    ch = ctx.ch
    col = 0
    # Stock interp.c do_wizhelp (771-795) walks cmd_table in stock order.
    for key, cmd in interp.ordered_commands():
        if merc.LEVEL_HERO <= cmd.level <= ch.trust and cmd.show:
            ch.send("%-12s" % key)
            col += 1
            if col % 6 == 0:
                ch.send("\n")
    if col % 6 != 0:
        ch.send("\n")
    return


api.register("wizhelp", do_wizhelp, pos=merc.POS_DEAD, level=merc.IM, log=merc.LOG_NORMAL, show=1)
