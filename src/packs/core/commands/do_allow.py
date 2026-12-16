"""Lift a site ban: stock ban.c's do_allow."""
from __future__ import annotations

from rom24 import api, ban, merc


def do_allow(ctx: api.CommandCtx) -> None:
    ban.allow(ctx.ch, ctx.arg)


api.register("allow", do_allow, pos=merc.POS_DEAD, level=merc.L2, log=merc.LOG_ALWAYS, show=1)
