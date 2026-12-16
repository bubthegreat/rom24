from __future__ import annotations

import logging


logger = logging.getLogger(__name__)

from rom24 import api
from rom24 import merc
from rom24 import interp
from rom24 import channels
from rom24 import hooks
from rom24 import handler_game
from rom24 import state_checks
from rom24.flags import CommFlag


def do_shout(ctx: api.CommandCtx) -> None:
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
