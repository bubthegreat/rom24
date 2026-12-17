from __future__ import annotations

import logging
from typing import TYPE_CHECKING, cast

from rom24 import api, game_utils, merc
from rom24.miniboa import terminal

if TYPE_CHECKING:
    from rom24.handler_pc import Pc

logger = logging.getLogger(__name__)


def do_bamfout(ctx: api.CommandCtx) -> None:
    """Stock act_wiz.c do_bamfout: show or set the text others see when you poof out. The text must contain
    your name.
    """
    ch = ctx.ch
    argument = ctx.arg
    if not ch.is_npc():
        # Stock act_wiz.c 472: smash_tilde(argument).
        argument = game_utils.smash_tilde(argument)
        # Stock act_wiz.c 476 and 490 show the text as typed.
        if not argument:
            ch.send(
                "Your poofout is %s\n" % terminal.as_typed(cast("Pc", ch).bamfout)
            )  # Pc: the not is_npc() test above (see Living.is_npc)
            return
        if ch.name not in argument:
            ch.send("You must include your name.\n")
            return
        cast("Pc", ch).bamfout = argument  # Pc: the not is_npc() test above (see Living.is_npc)
        ch.send(
            "Your poofout is now %s\n" % terminal.as_typed(cast("Pc", ch).bamfout)
        )  # Pc: the not is_npc() test above (see Living.is_npc)
    return


api.register("poofout", do_bamfout, pos=merc.POS_DEAD, level=merc.L8, log=merc.LOG_NORMAL, show=1)
