from __future__ import annotations

import logging

from rom24 import api, comm, game_utils, merc, settings

logger = logging.getLogger(__name__)


def do_shutdown(ctx: api.CommandCtx) -> None:
    """Stock act_wiz.c do_shutdown: log it, tell everyone, save all players and stop the game."""
    ch = ctx.ch
    # Stock act_wiz.c 2044-2051: the line goes to SHUTDOWN_FILE, then
    # "\n\r" is added and it is echoed, so do_echo's own newline leaves a
    # blank line. (Stock fills buf only when invis_level < LEVEL_HERO and
    # writes whatever buf holds either way; the port writes the line.)
    buf = "Shutdown by %s." % ch.name
    game_utils.append_file(ch, settings.SHUTDOWN_FILE, buf)
    buf += "\n"
    if ch.invis_level < merc.LEVEL_HERO:
        ch.do_echo(buf)
    comm.done = True
    comm.shutdown_reason = "shutdown by %s" % ch.name
    comm.save_and_close_all()


def do_shutdow(ctx: api.CommandCtx) -> None:
    """Stock act_wiz.c do_shutdow: tell the player to spell out 'shutdown'."""
    ch = ctx.ch
    ch.send("If you want to SHUTDOWN, spell it out.\n")
    return


api.register("shutdown", do_shutdown, pos=merc.POS_DEAD, level=merc.L1, log=merc.LOG_ALWAYS, show=1)
api.register("shutdow", do_shutdow, pos=merc.POS_DEAD, level=merc.L1, log=merc.LOG_NORMAL, show=0)
