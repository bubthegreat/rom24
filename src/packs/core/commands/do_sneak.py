from __future__ import annotations

import logging
from typing import TYPE_CHECKING, cast


logger = logging.getLogger(__name__)

from rom24 import api
from rom24 import handler_game
from rom24 import merc
from rom24 import interp
from rom24 import game_utils
from rom24.flags import AffectFlag

if TYPE_CHECKING:
    from rom24.handler_pc import Pc


def do_sneak(ctx: api.CommandCtx) -> None:
    ch = ctx.ch
    argument = ctx.arg
    ch.send("You attempt to move silently.\n")
    ch.affect_strip("sneak")

    if ch.is_affected(AffectFlag.SNEAK):
        return

    if game_utils.number_percent() < ch.get_skill("sneak"):
        if ch.is_pc:
            cast("Pc", ch).check_improve("sneak", True, 3)  # Pc: is_pc above (see Living.is_npc)
        af = handler_game.AFFECT_DATA()
        af.where = merc.TO_AFFECTS
        af.type = "sneak"
        af.level = ch.level
        af.duration = ch.level
        af.location = merc.APPLY_NONE
        af.modifier = 0
        af.bitvector = AffectFlag.SNEAK
        ch.affect_add(af)
    else:
        if ch.is_pc:
            cast("Pc", ch).check_improve("sneak", False, 3)  # Pc: is_pc above (see Living.is_npc)
    return


api.register("sneak", do_sneak, pos=merc.POS_STANDING, level=0, log=merc.LOG_NORMAL, show=1)
