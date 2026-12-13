from __future__ import annotations

import logging
from typing import TYPE_CHECKING, cast

logger = logging.getLogger(__name__)

from rom24 import merc
from rom24 import hooks
from rom24 import interp
from rom24 import api

if TYPE_CHECKING:
    from rom24.handler_pc import Pc


def do_worth(ctx: api.CommandCtx) -> None:
    ch = ctx.ch
    argument = ctx.arg
    if ch.is_npc():
        ch.send("You have %ld gold and %ld silver.\n" % (ch.gold, ch.silver))
        return
    ch.send(
        "You have %ld gold, %ld silver, and %d experience (%d exp to level).\n"
        % (
            ch.gold,
            ch.silver,
            ch.exp,
            hooks.exp_for_level(cast("Pc", ch), ch.level + 1) - ch.exp,  # Pc: the is_npc() test above returned for a mob (see Living.is_npc)
        )
    )


api.register("worth", do_worth, pos=merc.POS_SLEEPING, level=0, log=merc.LOG_NORMAL, show=1)
