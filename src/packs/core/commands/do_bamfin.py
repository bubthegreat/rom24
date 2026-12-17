from __future__ import annotations

import logging
from typing import TYPE_CHECKING, cast

from rom24 import api, game_utils, merc
from rom24.miniboa import terminal

if TYPE_CHECKING:
    from rom24.handler_pc import Pc

logger = logging.getLogger(__name__)


def do_bamfin(ctx: api.CommandCtx) -> None:
    """Stock act_wiz.c do_bamfin: show or set the poofin line. The text must contain the player's name."""
    ch = ctx.ch
    argument = ctx.arg
    if not ch.is_npc():
        # Stock act_wiz.c 442: smash_tilde(argument).
        argument = game_utils.smash_tilde(argument)
        # Stock act_wiz.c 446 and 460 show the text as typed.
        if not argument:
            ch.send(
                "Your poofin is %s\n" % terminal.as_typed(cast("Pc", ch).bamfin)
            )  # Pc: the not is_npc() test above (see Living.is_npc)
            return
        if ch.name not in argument:
            ch.send("You must include your name.\n")
            return
        cast("Pc", ch).bamfin = argument  # Pc: the not is_npc() test above (see Living.is_npc)
        ch.send(
            "Your poofin is now %s\n" % terminal.as_typed(cast("Pc", ch).bamfin)
        )  # Pc: the not is_npc() test above (see Living.is_npc)
    return


api.register("poofin", do_bamfin, pos=merc.POS_DEAD, level=merc.L8, log=merc.LOG_NORMAL, show=1)
