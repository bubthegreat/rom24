from __future__ import annotations

import logging
from typing import TYPE_CHECKING, cast

from rom24 import api, game_utils, merc

if TYPE_CHECKING:
    from rom24.handler_pc import Pc

logger = logging.getLogger(__name__)


def do_unalias(ctx: api.CommandCtx) -> None:
    """Stock alias.c do_unalias: remove one of your aliases. Players only."""
    ch = ctx.ch
    argument = ctx.arg
    if not ch.desc:
        rch = ch
    else:
        rch = ch.desc.original if ch.desc.original else ch

    if rch.is_npc():
        return

    argument, arg = game_utils.read_word(argument)

    if not arg:
        ch.send("Unalias what?\n\r")
        return

    # Stock alias.c 229-251: rch's aliases (the original while switched).
    if arg not in cast("Pc", rch).alias:  # Pc: the is_npc() test above returned for a mob (see Living.is_npc)
        ch.send("No alias of that name to remove.\n\r")
        return
    del cast("Pc", rch).alias[arg]  # Pc: the is_npc() test above returned for a mob (see Living.is_npc)
    ch.send("Alias removed.\n")
    return


api.register("unalias", do_unalias, pos=merc.POS_DEAD, level=0, log=merc.LOG_NORMAL, show=1)
