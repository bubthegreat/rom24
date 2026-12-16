from __future__ import annotations

import logging

from rom24 import api, channels, handler_game, hooks, merc, state_checks
from rom24.flags import CommFlag

logger = logging.getLogger(__name__)


def do_shout(ctx: api.CommandCtx) -> None:
    """Stock act_comm.c do_shout: shout to everyone in the game, but for those in quiet mode or with shouts
    off. Costs 12 pulses of lag. No text toggles hearing shouts. Refused with noshout.
    """
    ch = ctx.ch
    argument = ctx.arg
    if not argument:
        if ch.comm & CommFlag.SHOUTSOFF:
            ch.send("You can hear shouts again.\n")
            ch.comm &= ~CommFlag.SHOUTSOFF
        else:
            ch.send("You will no longer hear shouts.\n")
            ch.comm |= CommFlag.SHOUTSOFF
        return
    if ch.comm & CommFlag.NOSHOUT:
        ch.send("You can't shout.\n")
        return
    said = channels.words(ch, argument, "shout")
    if said is None:
        return
    ch.comm &= ~CommFlag.SHOUTSOFF
    state_checks.WAIT_STATE(ch, 12, "shout")
    handler_game.act("You shout '$T'", ch, None, said, merc.TO_CHAR)
    for listener, player in channels.listeners(ch):
        if not player.comm & (CommFlag.SHOUTSOFF | CommFlag.QUIET):
            channels.hear(ch, listener, said, "$n shouts '$t'", "shout")
    hooks.spoke(ch, said, "shout")


api.register("shout", do_shout, pos=merc.POS_RESTING, level=3, log=merc.LOG_NORMAL, show=1)
