from __future__ import annotations

import logging

logger = logging.getLogger(__name__)

from rom24 import api
from rom24 import merc
from rom24 import fight
from rom24 import interp
from rom24 import state_checks
from rom24 import instance


def do_peace(ctx: api.CommandCtx) -> None:
    ch = ctx.ch
    argument = ctx.arg
    for rch_id in ch.in_room.people[:]:  # ty: ignore[missing-union-attribute] a character in no room raises AttributeError here, as before: stock do_peace (act_wiz.c 3109) walks the NULL in_room's people
        rch = instance.characters[rch_id]
        if rch.fighting:
            fight.stop_fighting(rch, True)
        if rch.is_npc() and rch.act.is_set(merc.ACT_AGGRESSIVE):
            rch.act = state_checks.REMOVE_BIT(rch.act, merc.ACT_AGGRESSIVE)
    ch.send("Ok.\n")
    return


api.register("peace", do_peace, pos=merc.POS_DEAD, level=merc.L5, log=merc.LOG_NORMAL, show=1)
