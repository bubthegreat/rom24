from __future__ import annotations

import logging

from rom24 import api, comm, merc

logger = logging.getLogger(__name__)


def do_reboot(ctx: api.CommandCtx) -> None:
    """Stock act_wiz.c do_reboot: tell the realm, save everyone and stop the game so it restarts."""
    ch = ctx.ch
    if ch.invis_level < merc.LEVEL_HERO:
        ch.do_echo("Reboot by %s." % ch.name)
    comm.done = True
    comm.shutdown_reason = "reboot by %s" % ch.name
    comm.save_and_close_all()


def do_reboo(ctx: api.CommandCtx) -> None:
    """Stock act_wiz.c do_reboo: refuse the short form, so reboot must be typed in full."""
    ch = ctx.ch
    ch.send("If you want to REBOOT, spell it out.\n")
    return


api.register("reboot", do_reboot, pos=merc.POS_DEAD, level=merc.L1, log=merc.LOG_ALWAYS, show=1)
api.register("reboo", do_reboo, pos=merc.POS_DEAD, level=merc.L1, log=merc.LOG_NORMAL, show=0)
