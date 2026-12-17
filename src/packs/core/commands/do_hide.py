from __future__ import annotations

import logging
from typing import TYPE_CHECKING, cast

from rom24 import api, game_utils, merc
from rom24.flags import AffectFlag

if TYPE_CHECKING:
    from rom24.handler_pc import Pc

logger = logging.getLogger(__name__)


def do_hide(ctx: api.CommandCtx) -> None:
    """Stock act_move.c do_hide: try to hide. The skill roll decides, and the hide flag is cleared first on
    a miss.
    """
    ch = ctx.ch
    ch.send("You attempt to hide.\n")

    if ch.is_affected(AffectFlag.HIDE):
        ch.affected_by &= ~AffectFlag.HIDE

    if game_utils.number_percent() < ch.get_skill("hide"):
        ch.affected_by |= AffectFlag.HIDE
        if ch.is_pc:
            cast("Pc", ch).check_improve("hide", True, 3)  # Pc: is_pc above (see Living.is_npc)
    else:
        if ch.is_pc:
            cast("Pc", ch).check_improve("hide", False, 3)  # Pc: is_pc above (see Living.is_npc)
    return


api.register("hide", do_hide, pos=merc.POS_RESTING, level=0, log=merc.LOG_NORMAL, show=1)
