from __future__ import annotations

import logging

from rom24 import api, handler_game, merc, settings

logger = logging.getLogger(__name__)


# RT anti-newbie code
def do_newlock(ctx: api.CommandCtx) -> None:
    """Stock act_wiz.c do_newlock: toggle the lock that keeps new characters out. Logs to wiznet."""
    ch = ctx.ch
    if not settings.NEWLOCK:
        handler_game.wiznet("$N locks out new characters.", ch, None, 0, 0, 0)
        ch.send("New characters have been locked out.\n")
        settings.NEWLOCK = True
    else:
        handler_game.wiznet("$N allows new characters back in.", ch, None, 0, 0, 0)
        ch.send("Newlock removed.\n")
        settings.NEWLOCK = False
    return


api.register("newlock", do_newlock, pos=merc.POS_DEAD, level=merc.L4, log=merc.LOG_ALWAYS, show=1)
