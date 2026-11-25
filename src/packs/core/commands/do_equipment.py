from __future__ import annotations

import logging

logger = logging.getLogger(__name__)

from rom24 import merc
from rom24 import interp
from rom24 import handler_item
from rom24 import api


def do_equipment(ctx: api.CommandCtx) -> None:
    ch = ctx.ch
    argument = ctx.arg
    ch.send("You are using:\n")
    found = False
    # Stock act_info.c 2123 walks iWear 0..MAX_WEAR; eq_slot_strings is that
    # order (the equipped dict puts the shield after the weapon).
    for slot in merc.eq_slot_strings:
        item = ch.get_eq(slot)
        if not item:
            continue
        ch.send(merc.eq_slot_strings[slot])
        if ch.can_see_item(item):
            ch.send(handler_item.format_item_to_char(item, ch, True) + "\n")
        else:
            ch.send("something.\n")
        found = True
    if not found:
        ch.send("Nothing.\n")


api.register("equipment", do_equipment, pos=merc.POS_DEAD, level=0, log=merc.LOG_NORMAL, show=1)
