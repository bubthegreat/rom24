from __future__ import annotations

import logging

logger = logging.getLogger(__name__)

from rom24 import merc
from rom24 import interp
from rom24 import api
from rom24 import channels
from rom24 import handler_game
from rom24 import hooks
from rom24.flags import CommFlag


def do_immtalk(ctx: api.CommandCtx) -> None:
    ch = ctx.ch
    argument = ctx.arg
    if not argument:
        if ch.comm & CommFlag.NOWIZ:
            ch.send("Immortal channel is now ON\n")
            ch.comm &= ~CommFlag.NOWIZ
        else:
            ch.send("Immortal channel is now OFF\n")
            ch.comm |= CommFlag.NOWIZ
        return

    said = channels.words(ch, argument, "immtalk")
    if said is None:
        return
    ch.comm &= ~CommFlag.NOWIZ
    handler_game.act("$n: $t", ch, said, None, merc.TO_CHAR, merc.POS_DEAD)
    for listener, _player in channels.listeners(ch):
        if listener.is_immortal() and not listener.comm & CommFlag.NOWIZ:
            channels.hear(ch, listener, said, "$n: $t", "immtalk", merc.POS_DEAD)
    hooks.spoke(ch, said, "immtalk")


api.register("immtalk", do_immtalk, pos=merc.POS_DEAD, level=merc.IM, log=merc.LOG_NORMAL, show=1)
api.register(":", do_immtalk, pos=merc.POS_DEAD, level=merc.IM, log=merc.LOG_NORMAL, show=0)
