from __future__ import annotations

import logging

from rom24 import api, merc
from rom24.flags import AffectFlag

logger = logging.getLogger(__name__)


# Contributed by Alander.
def do_visible(ctx: api.CommandCtx) -> None:
    """Stock act_move.c do_visible: drop invisibility, mass invisibility, sneak and hide."""
    ch = ctx.ch
    ch.affect_strip("invisibility")
    ch.affect_strip("mass invis")
    ch.affect_strip("sneak")
    ch.affected_by &= ~AffectFlag.HIDE
    ch.affected_by &= ~AffectFlag.INVISIBLE
    ch.affected_by &= ~AffectFlag.SNEAK
    ch.send("Ok.\n")


api.register("visible", do_visible, pos=merc.POS_SLEEPING, level=0, log=merc.LOG_NORMAL, show=1)
