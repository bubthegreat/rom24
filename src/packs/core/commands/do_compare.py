from __future__ import annotations

import logging
from typing import TYPE_CHECKING, cast

logger = logging.getLogger(__name__)

from rom24 import game_utils
from rom24 import merc
from rom24 import interp
from rom24 import handler_game
from rom24 import instance
from rom24 import api

if TYPE_CHECKING:
    from rom24.handler_item import Items


def _share_wear_flag(obj1: Items, obj2: Items) -> bool:
    """Stock act_info.c 2180: (wear_flags & wear_flags & ~ITEM_TAKE) != 0.
    The port keeps wear flags as slot names plus a no_sac restriction (stock
    ITEM_NO_SAC is a wear flag). A light's "light" slot is not a stock wear
    flag: stock wears a light by its item type."""
    if (obj1.equips_to & obj2.equips_to) - {"light"}:
        return True
    return bool(obj1.flags.no_sac and obj2.flags.no_sac)


def do_compare(ctx: api.CommandCtx) -> None:
    ch = ctx.ch
    argument = ctx.arg
    argument, arg1 = game_utils.read_word(argument)
    argument, arg2 = game_utils.read_word(argument)

    if not arg1:
        ch.send("Compare what to what?\n")
        return
    obj1 = ch.get_item_carry(arg1, ch)
    if not obj1:
        ch.send("You do not have that item.\n")
        return
    obj2 = None
    if not arg2:
        for obj2_id in ch.inventory[:]:
            obj2 = instance.items[obj2_id]
            if (
                obj2.equipped_to
                and ch.can_see_item(obj2)
                and obj1.item_type == obj2.item_type
                and _share_wear_flag(obj1, obj2)
            ):
                break
        else:
            obj2 = None

        if not obj2:
            ch.send("You aren't wearing anything comparable.\n")
            return
    else:
        obj2 = ch.get_item_carry(arg2, ch)
        if not obj2:
            ch.send("You do not have that item.\n")
            return

    msg = None
    value1 = 0
    value2 = 0

    if obj1 is obj2:
        msg = "You compare $p to itself.  It looks about the same."
    elif obj1.item_type != obj2.item_type:
        msg = "You can't compare $p and $P."
    else:
        if obj1.item_type == merc.ITEM_ARMOR:
            value1 = cast("int", obj1.value[0]) + cast("int", obj1.value[1]) + cast("int", obj1.value[2])  # armor (item types tested above, obj2's equal to obj1's): value[0..2] are its AC numbers
            value2 = cast("int", obj2.value[0]) + cast("int", obj2.value[1]) + cast("int", obj2.value[2])  # armor (item types tested above, obj2's equal to obj1's): value[0..2] are its AC numbers
        elif obj1.item_type == merc.ITEM_WEAPON:
            value1 = (1 + cast("int", obj1.value[2])) * cast("int", obj1.value[1])  # a weapon (item types tested above, obj2's equal to obj1's): value[1] and value[2] are its dice numbers
            value2 = (1 + cast("int", obj2.value[2])) * cast("int", obj2.value[1])  # a weapon (item types tested above, obj2's equal to obj1's): value[1] and value[2] are its dice numbers
        else:
            msg = "You can't compare $p and $P."
    if msg is None:
        if value1 == value2:
            msg = "$p and $P look about the same."
        elif value1 > value2:
            msg = "$p looks better than $P."
        else:
            msg = "$p looks worse than $P."
    handler_game.act(msg, ch, obj1, obj2, merc.TO_CHAR)
    return


api.register("compare", do_compare, pos=merc.POS_RESTING, level=0, log=merc.LOG_NORMAL, show=1)
