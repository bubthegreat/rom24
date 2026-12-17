from __future__ import annotations

import logging
from typing import TYPE_CHECKING, cast

from rom24 import api, hooks, merc

if TYPE_CHECKING:
    from rom24.handler_pc import Pc

logger = logging.getLogger(__name__)


def do_worth(ctx: api.CommandCtx) -> None:
    """Stock act_info.c do_worth: show your gold and silver. A player also sees experience and how much is
    left to the next level.
    """
    ch = ctx.ch
    if ch.is_npc():
        ch.send("You have %ld gold and %ld silver.\n" % (ch.gold, ch.silver))
        return
    ch.send(
        "You have %ld gold, %ld silver, and %d experience (%d exp to level).\n"
        % (
            ch.gold,
            ch.silver,
            ch.exp,
            hooks.exp_for_level(cast("Pc", ch), ch.level + 1)
            - ch.exp,  # Pc: the is_npc() test above returned for a mob (see Living.is_npc)
        )
    )


api.register("worth", do_worth, pos=merc.POS_SLEEPING, level=0, log=merc.LOG_NORMAL, show=1)
