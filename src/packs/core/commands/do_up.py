from __future__ import annotations

import logging

from rom24 import api, handler_ch, merc

logger = logging.getLogger(__name__)


def do_up(ctx: api.CommandCtx) -> None:
    """Stock act_move.c do_up: walk up."""
    ch = ctx.ch
    handler_ch.move_char(ch, merc.DIR_UP, False)
    return


api.register("up", do_up, pos=merc.POS_STANDING, level=0, log=merc.LOG_NEVER, show=0)
