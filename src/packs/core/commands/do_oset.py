from __future__ import annotations

import logging

logger = logging.getLogger(__name__)

from rom24 import api
from rom24.flags import ExtraFlag, WearFlag
from rom24 import merc
from rom24 import interp
from rom24 import game_utils
from rom24 import handler_item


def do_oset(ctx: api.CommandCtx) -> None:
    """Stock act_wiz.c do_oset (3864-3972)."""
    ch = ctx.ch
    argument = game_utils.smash_tilde(ctx.arg)
    argument, arg1 = game_utils.read_word(argument)
    argument, arg2 = game_utils.read_word(argument)
    arg3 = argument

    if not arg1 or not arg2 or not arg3:
        ch.send("Syntax:\n")
        ch.send("  set obj <object> <field> <value>\n")
        ch.send("  Field being one of:\n")
        ch.send("    value0 value1 value2 value3 value4 (v1-v4)\n")
        ch.send("    extra wear level weight cost timer\n")
        return
    obj = ch.get_item_world(arg1)
    if not obj:
        ch.send("Nothing like that in heaven or earth.\n")
        return
    # Snarf the value (which need not be numeric).
    value = game_utils.atoi(arg3)
    # Set something. The values, extra flags and wear flags are stock's
    # numbers; handler_item stores them in the port's named form.
    if arg2 == "value0" or arg2 == "v0":
        handler_item.set_stock_value(obj, 0, min(50, value))
        return
    if arg2 == "value1" or arg2 == "v1":
        handler_item.set_stock_value(obj, 1, value)
        return
    if arg2 == "value2" or arg2 == "v2":
        handler_item.set_stock_value(obj, 2, value)
        return
    if arg2 == "value3" or arg2 == "v3":
        handler_item.set_stock_value(obj, 3, value)
        return
    if arg2 == "value4" or arg2 == "v4":
        handler_item.set_stock_value(obj, 4, value)
        return
    if "extra".startswith(arg2):
        obj.extra_flags = ExtraFlag(value)
        return
    if "wear".startswith(arg2):
        obj.wear_flags = WearFlag(value)
        return
    if "level".startswith(arg2):
        obj.level = value
        return
    if "weight".startswith(arg2):
        obj.weight = value
        return
    if "cost".startswith(arg2):
        obj.cost = value
        return
    if "timer".startswith(arg2):
        obj.timer = value
        return

    # Generate usage message.
    ch.do_oset("")
    return


api.register("oset", do_oset, pos=merc.POS_DEAD, level=merc.L2, log=merc.LOG_ALWAYS, show=1)
