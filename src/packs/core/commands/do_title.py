from __future__ import annotations

import logging
from typing import TYPE_CHECKING, cast

from rom24 import api, game_utils, merc

if TYPE_CHECKING:
    from rom24.handler_pc import Pc

logger = logging.getLogger(__name__)


def do_title(ctx: api.CommandCtx) -> None:
    """Stock act_info.c do_title: set the player's title, cut to 45 characters. Players only."""
    ch = ctx.ch
    argument = ctx.arg
    if ch.is_npc():
        return
    if not argument:
        ch.send("Change your title to what?\n")
        return
    # Stock act_info.c 2402-2406: cut at 45 characters and smash_tilde; the
    # text is not stripped.
    if len(argument) > 45:
        argument = argument[:45]
    argument = game_utils.smash_tilde(argument)
    game_utils.set_title(cast("Pc", ch), argument)  # Pc: the is_npc() test above returned for a mob (see Living.is_npc)
    ch.send("Ok.\n")


api.register("title", do_title, pos=merc.POS_DEAD, level=0, log=merc.LOG_NORMAL, show=1)
