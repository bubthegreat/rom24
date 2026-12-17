from __future__ import annotations

import logging

from rom24 import api, db, merc

logger = logging.getLogger(__name__)


def do_freset(ctx: api.CommandCtx) -> None:
    """Port-only freset command: reset the area you stand in."""
    ch = ctx.ch
    if not ch.in_area:
        ch.send("You are not in an area. And that's really weird.\n")
        return
    db.reset_area(ch.in_area)
    ch.send("Area reset.\n")


api.register("freset", do_freset, pos=merc.POS_DEAD, level=merc.L4, log=merc.LOG_NORMAL, show=1)
