from __future__ import annotations

import logging

from rom24 import api, handler_ch, merc

logger = logging.getLogger(__name__)


def do_inventory(ctx: api.CommandCtx) -> None:
    ch = ctx.ch
    ch.send("You are carrying:\n")
    handler_ch.show_list_to_char(ch.inventory, ch, True, True)
    return


api.register("inventory", do_inventory, pos=merc.POS_DEAD, level=0, log=merc.LOG_NORMAL, show=1)
