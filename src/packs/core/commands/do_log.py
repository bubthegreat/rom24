from __future__ import annotations

import logging

from rom24 import api, game_utils, merc, settings
from rom24.flags import PlrFlag

logger = logging.getLogger(__name__)


def do_log(ctx: api.CommandCtx) -> None:
    """Stock act_wiz.c do_log: "all" toggles logging of every command; a player name toggles logging of
    that player. Not on mobs.
    """
    ch = ctx.ch
    argument = ctx.arg
    argument, arg = game_utils.read_word(argument)
    if not arg:
        ch.send("Log whom?\n")
        return
    if arg == "all":
        # Stock fLogAll is the flag interpret (interp.c 437-445) reads; the
        # port's interpret reads settings.LOGALL. A flag of do_log's own
        # was never read, so "log all" changed nothing.
        if settings.LOGALL:
            settings.LOGALL = False
            ch.send("Log ALL off.\n")
        else:
            settings.LOGALL = True
            ch.send("Log ALL on.\n")
        return
    victim = ch.get_char_world(arg)
    if not victim:
        ch.send("They aren't here.\n")
        return
    if victim.is_npc():
        ch.send("Not on NPC's.\n")
        return
    # No level check, gods can log anyone.
    if victim.act & PlrFlag.LOG:
        victim.act &= ~PlrFlag.LOG
        ch.send("LOG removed.\n")
    else:
        victim.act |= PlrFlag.LOG
        ch.send("LOG set.\n")
    return


api.register("log", do_log, pos=merc.POS_DEAD, level=merc.L1, log=merc.LOG_ALWAYS, show=1)
