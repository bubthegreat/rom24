from __future__ import annotations

import logging

from rom24 import api, game_utils, instance, merc

logger = logging.getLogger(__name__)


def do_wear(ctx: api.CommandCtx) -> None:
    """Stock act_obj.c do_wear: wear, wield or hold a carried item. 'wear all' tries every visible item not yet worn."""
    ch = ctx.ch
    argument = ctx.arg
    argument, arg = game_utils.read_word(argument)
    if not arg:
        ch.send("Wear, wield, or hold what?\n")
        return
    if arg == "all":
        for item_id in ch.items:
            item = instance.items[item_id]
            if not item.equipped_to and ch.can_see_item(item):
                ch.wear_obj(item, False)  # stock act_obj.c do_wear 1693
        return
    else:
        item = ch.get_item_carry(arg, ch)
        if not item:
            ch.send("You do not have that item.\n")
            return
        ch.wear_obj(item, True)  # stock act_obj.c do_wear 1705
    return


api.register("wield", do_wear, pos=merc.POS_RESTING, level=0, log=merc.LOG_NORMAL, show=1)
api.register("hold", do_wear, pos=merc.POS_RESTING, level=0, log=merc.LOG_NORMAL, show=1)
api.register("wear", do_wear, pos=merc.POS_RESTING, level=0, log=merc.LOG_NORMAL, show=1)
