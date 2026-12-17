from __future__ import annotations

import logging
from typing import cast

from rom24 import api, handler_game, hooks, instance, merc, prog_triggers
from rom24.flags import FurnitureFlag

logger = logging.getLogger(__name__)


def do_sleep(ctx: api.CommandCtx) -> None:
    """Stock act_move.c do_sleep: go to sleep on the floor or on named furniture. Refused when fighting or
    already asleep.
    """
    ch = ctx.ch
    argument = ctx.arg
    obj = None
    if ch.position == merc.POS_SLEEPING:
        ch.send("You are already sleeping.\n")
        return
    elif ch.position == merc.POS_RESTING or ch.position == merc.POS_SITTING or ch.position == merc.POS_STANDING:
        if hooks.refused(ch, "sleep", None):
            return
        on_obj = instance.items.get(ch.on) if ch.on else None
        if not argument and not on_obj:
            ch.send("You go to sleep.\n")
            handler_game.act("$n goes to sleep.", ch, None, None, merc.TO_ROOM)
            ch.position = merc.POS_SLEEPING
        else:  # find an object and sleep on it
            if not argument:
                obj = on_obj
            else:
                obj = ch.get_item_list(argument, ch.in_room.items)  # ty: ignore[missing-union-attribute] a sleeper in no room raises AttributeError here, as before: stock do_sleep (act_move.c 1254) reads the NULL in_room's contents

            if obj is None:
                ch.send("You don't see that here.\n")
                return
            if hooks.refused(ch, "sleep", obj) or prog_triggers.fire_object("sit", obj, ch, "sleep"):
                return
            if (
                obj.item_type != merc.ITEM_FURNITURE
                or (
                    not cast("int", obj.value[2])
                    & FurnitureFlag.SLEEP_ON  # furniture (item type tested first on the line above): value[2] is its sleep flags, a number
                    and not cast("int", obj.value[2])
                    & FurnitureFlag.SLEEP_IN  # furniture (item type tested above): value[2] is its sleep flags, a number
                    and not cast("int", obj.value[2])
                    & FurnitureFlag.SLEEP_AT  # furniture (item type tested above): value[2] is its sleep flags, a number
                )
            ):
                ch.send("You can't sleep on that!\n")
                return
            if ch.on != obj.instance_id and obj.count_users() >= cast(
                "int", obj.value[0]
            ):  # furniture (item type tested above): value[0] is how many it holds, a number
                handler_game.act(
                    "There is no room on $p for you.",
                    ch,
                    obj,
                    None,
                    merc.TO_CHAR,
                    merc.POS_DEAD,
                )
                return
            ch.on = obj.instance_id
            if (
                cast("int", obj.value[2]) & FurnitureFlag.SLEEP_AT
            ):  # furniture (item type tested above): value[2] is its sleep flags, a number
                handler_game.act("You go to sleep at $p.", ch, obj, None, merc.TO_CHAR)
                handler_game.act("$n goes to sleep at $p.", ch, obj, None, merc.TO_ROOM)
            elif (
                cast("int", obj.value[2]) & FurnitureFlag.SLEEP_ON
            ):  # furniture (item type tested above): value[2] is its sleep flags, a number
                handler_game.act("You go to sleep on $p.", ch, obj, None, merc.TO_CHAR)
                handler_game.act("$n goes to sleep on $p.", ch, obj, None, merc.TO_ROOM)
            else:
                handler_game.act("You go to sleep in $p.", ch, obj, None, merc.TO_CHAR)
                handler_game.act("$n goes to sleep in $p.", ch, obj, None, merc.TO_ROOM)
            ch.position = merc.POS_SLEEPING
        return
    elif ch.position == merc.POS_FIGHTING:
        ch.send("You are already fighting!\n")
        return


api.register("sleep", do_sleep, pos=merc.POS_SLEEPING, level=0, log=merc.LOG_NORMAL, show=1)
