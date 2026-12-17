from __future__ import annotations

import logging

from rom24 import api, fight, instance, merc
from rom24.flags import ActFlag

logger = logging.getLogger(__name__)


def do_peace(ctx: api.CommandCtx) -> None:
    """Stock act_wiz.c do_peace: stop every fight in the room and strip aggressive from each mob there."""
    ch = ctx.ch
    for rch_id in ch.in_room.people[:]:  # ty: ignore[missing-union-attribute] a character in no room raises AttributeError here, as before: stock do_peace (act_wiz.c 3109) walks the NULL in_room's people
        rch = instance.characters[rch_id]
        if rch.fighting:
            fight.stop_fighting(rch, True)
        if rch.is_npc() and rch.act & ActFlag.AGGRESSIVE:
            rch.act &= ~ActFlag.AGGRESSIVE
    ch.send("Ok.\n")
    return


api.register("peace", do_peace, pos=merc.POS_DEAD, level=merc.L5, log=merc.LOG_NORMAL, show=1)
