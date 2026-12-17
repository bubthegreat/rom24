from __future__ import annotations

import logging

from rom24 import api, game_utils, merc, settings

logger = logging.getLogger(__name__)


def do_bug(ctx: api.CommandCtx) -> None:
    """Stock act_comm.c do_bug: append your text to the bug file."""
    ch = ctx.ch
    argument = ctx.arg
    game_utils.append_file(ch, settings.BUG_FILE, argument)
    ch.send("Bug logged.\n")
    return


api.register("bug", do_bug, pos=merc.POS_DEAD, level=0, log=merc.LOG_NORMAL, show=1)
