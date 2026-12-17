from __future__ import annotations

import logging

# changes your scroll
from rom24 import api, game_utils, merc

logger = logging.getLogger(__name__)


# Stock keeps the setting minus 2 in ch.lines (room for the "[Hit Return to
# continue]" line and the prompt); comm.page_to_char pages by ch.lines.
def do_scroll(ctx: api.CommandCtx) -> None:
    """Stock act_info.c do_scroll: show or set how many lines a page holds (10 to 100, or 0 for no paging).
    The setting is stored minus 2.
    """
    ch = ctx.ch
    argument = ctx.arg
    argument, arg = game_utils.read_word(argument)
    if not arg:
        if ch.lines == 0:
            ch.send("You do not page long messages.\n")
        else:
            ch.send("You currently display %d lines per page.\n" % (ch.lines + 2))
        return
    # Stock 559-565: is_number allows a leading + or -, then atoi.
    if not game_utils.is_number(arg):
        ch.send("You must provide a number.\n")
        return
    lines = game_utils.atoi(arg)
    if lines == 0:
        ch.send("Paging disabled.\n")
        ch.lines = 0
        return
    if lines < 10 or lines > 100:
        ch.send("You must provide a reasonable number.\n")
        return
    ch.send("Scroll set to %d lines.\n" % lines)
    ch.lines = lines - 2


api.register("scroll", do_scroll, pos=merc.POS_DEAD, level=0, log=merc.LOG_NORMAL, show=1)
