from __future__ import annotations

import logging

from rom24 import api, channels, handler_game, hooks, merc
from rom24.flags import CommFlag

logger = logging.getLogger(__name__)


def do_yell(ctx: api.CommandCtx) -> None:
    """Stock act_comm.c do_yell: yell to everyone in your area who is not quiet. Refused with noshout."""
    ch = ctx.ch
    argument = ctx.arg
    if ch.comm & CommFlag.NOSHOUT:
        ch.send("You can't yell.\n")
        return
    if not argument:
        ch.send("Yell what?\n")
        return
    said = channels.words(ch, argument, "yell")
    if said is None:
        return
    handler_game.act("You yell '$t'", ch, said, None, merc.TO_CHAR)
    for listener, _player in channels.listeners(ch):
        if channels.same_area(ch, listener) and not listener.comm & CommFlag.QUIET:
            channels.hear(ch, listener, said, "$n yells '$t'", "yell")
    hooks.spoke(ch, said, "yell")


api.register("yell", do_yell, pos=merc.POS_RESTING, level=0, log=merc.LOG_NORMAL, show=1)
