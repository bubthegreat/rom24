from __future__ import annotations

import logging

logger = logging.getLogger(__name__)

from rom24 import merc
from rom24 import interp
from rom24 import channels
from rom24 import hooks
from rom24 import handler_game
from rom24 import api
from rom24.flags import CommFlag


def do_yell(ctx: api.CommandCtx) -> None:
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
