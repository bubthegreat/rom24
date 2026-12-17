from __future__ import annotations

import logging

from rom24 import api, merc

logger = logging.getLogger(__name__)


def do_rent(ctx: api.CommandCtx) -> None:
    """Stock act_comm.c do_rent: say there is no rent, and tell the player to save and quit."""
    ch = ctx.ch
    ch.send("There is no rent here.  Just save and quit.\n")
    return


api.register("rent", do_rent, pos=merc.POS_DEAD, level=0, log=merc.LOG_NORMAL, show=0)
