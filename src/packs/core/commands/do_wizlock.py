from __future__ import annotations

import logging

from rom24 import api, handler_game, merc, settings

logger = logging.getLogger(__name__)


def do_wizlock(ctx: api.CommandCtx) -> None:
    """Stock act_wiz.c do_wizlock: toggle the lock that keeps mortals out of the game. Logs to wiznet."""
    ch = ctx.ch
    if not settings.WIZLOCK:
        handler_game.wiznet("$N has wizlocked the game.", ch, None, 0, 0, 0)
        ch.send("Game wizlocked.\n")
        settings.WIZLOCK = True
    else:
        handler_game.wiznet("$N removes wizlock.", ch, None, 0, 0, 0)
        ch.send("Game un-wizlocked.\n")
        settings.WIZLOCK = False
    return


api.register("wizlock", do_wizlock, pos=merc.POS_DEAD, level=merc.L2, log=merc.LOG_ALWAYS, show=1)
