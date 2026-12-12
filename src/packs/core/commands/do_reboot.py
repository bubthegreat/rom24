from __future__ import annotations

import logging

logger = logging.getLogger(__name__)

from rom24 import merc
from rom24 import interp
from rom24 import api
from rom24 import comm


def do_reboot(ctx: api.CommandCtx) -> None:
    ch = ctx.ch
    argument = ctx.arg
    if ch.invis_level < merc.LEVEL_HERO:
        ch.do_echo("Reboot by %s." % ch.name)
    comm.done = True
    comm.shutdown_reason = "reboot by %s" % ch.name
    comm.save_and_close_all()


def do_reboo(ctx: api.CommandCtx) -> None:
    ch = ctx.ch
    argument = ctx.arg
    ch.send("If you want to REBOOT, spell it out.\n")
    return


api.register("reboot", do_reboot, pos=merc.POS_DEAD, level=merc.L1, log=merc.LOG_ALWAYS, show=1)
api.register("reboo", do_reboo, pos=merc.POS_DEAD, level=merc.L1, log=merc.LOG_NORMAL, show=0)
