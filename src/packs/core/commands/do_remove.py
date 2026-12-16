from __future__ import annotations

import logging
from typing import cast

logger = logging.getLogger(__name__)

from rom24 import merc
from rom24 import interp
from rom24 import api
from rom24 import hooks
from rom24 import game_utils
from rom24 import instance
from rom24 import settings


def do_remove(ctx: api.CommandCtx) -> None:
    ch = ctx.ch
    argument = ctx.arg
    argument, arg = game_utils.read_word(argument)
    if not arg:
        ch.send("Remove what?\n")
        return
    # Port extra, off by default (wave-4 backlog item 10): "remove all"
    # takes off everything in one command. Stock act_obj.c do_remove
    # (1713-1734) has no "all" keyword; "remove all" just looks for a worn
    # item literally named "all" and fails.
    if settings.REMOVE_ALL and arg == "all":
        for loc, item_id in ch.equipped.items():
            if item_id and not hooks.refused(ch, "remove", instance.items[item_id]):
                ch.unequip(loc, True)
        return
    item = ch.get_item_wear(arg)
    if not item:
        ch.send("You do not have that item.\n")  # stock act_obj.c do_remove 1728
        return
    if hooks.refused(ch, "remove", item):
        return
    ch.unequip(cast("str", item.equipped_to), True)  # str: get_item_wear gives only a worn item (its id is in ch.equipped), so equipped_to names its slot
    return


api.register("remove", do_remove, pos=merc.POS_RESTING, level=0, log=merc.LOG_NORMAL, show=1)
