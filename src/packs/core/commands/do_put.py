from __future__ import annotations

import logging
from typing import cast

from rom24 import api, game_utils, handler_game, hooks, instance, merc, state_checks
from rom24.flags import ContainerFlag, ExtraFlag, WearFlag

logger = logging.getLogger(__name__)


def do_put(ctx: api.CommandCtx) -> None:
    """Stock act_obj.c do_put: put one or more carried items into a container, or "all" of them. The
    container cannot be "all" or closed.
    """
    ch = ctx.ch
    argument = ctx.arg
    argument, arg1 = game_utils.read_word(argument)
    argument, arg2 = game_utils.read_word(argument)

    if arg2 == "in" or arg2 == "on":
        argument, arg2 = game_utils.read_word(argument)
    if not arg1 or not arg2:
        ch.send("Put what in what?\n")
        return
    # Stock act_obj.c do_put 364: `!str_cmp(arg2,"all") ||
    # !str_prefix("all.",arg2)`. A container named "allsorts" is a name.
    if arg2 == "all" or arg2.startswith("all."):
        ch.send("You can't do that.\n")
        return
    container = ch.get_item_here(arg2)
    if not container:
        handler_game.act("I see no $T here.", ch, None, arg2, merc.TO_CHAR)
        return
    if container.item_type != merc.ITEM_CONTAINER:
        ch.send("That's not a container.\n")
        return
    if (
        cast("int", container.value[1]) & ContainerFlag.CLOSED
    ):  # a container (item type tested above): value[1] is its flags, a number
        handler_game.act("The $d is closed.", ch, None, container.name, merc.TO_CHAR)
        return
    if arg1 != "all" and not arg1.startswith("all."):
        # 'put obj container'
        item = ch.get_item_carry(arg1, ch)
        if not item:
            ch.send("You do not have that item.\n")
            return
        if item == container:
            ch.send("You can't fold it into itself.\n")
            return
        if not ch.can_drop_item(item):
            ch.send("You can't let go of it.\n")
            return
        if hooks.refused(ch, "put", item):
            return
        if state_checks.WEIGHT_MULT(item) != 100:
            ch.send("You have a feeling that would be a bad idea.\n")
            return
        if item.get_weight() + container.true_weight() > (
            cast("int", container.value[0])
            * 10  # a container (item type tested above): value[0] is its capacity, a number
        ) or item.get_weight() > (
            cast("int", container.value[3]) * 10
        ):  # a container (item type tested above): value[3] is its largest item's weight, a number
            ch.send("It won't fit.\n")
            return
        if container.vnum == merc.OBJ_VNUM_PIT and not container.wear_flags & WearFlag.TAKE:
            if item.timer:
                item.extra_flags |= ExtraFlag.HAD_TIMER
            else:
                item.timer = game_utils.number_range(100, 200)
        ch.get(item)
        container.put(item)

        if (
            cast("int", container.value[1]) & ContainerFlag.PUT_ON
        ):  # a container (item type tested above): value[1] is its flags, a number
            handler_game.act("$n puts $p on $P.", ch, item, container, merc.TO_ROOM)
            handler_game.act("You put $p on $P.", ch, item, container, merc.TO_CHAR)
        else:
            handler_game.act("$n puts $p in $P.", ch, item, container, merc.TO_ROOM)
            handler_game.act("You put $p in $P.", ch, item, container, merc.TO_CHAR)
    else:
        # 'put all container' or 'put all.obj container'
        for item_id in ch.inventory[:]:
            item = instance.items[item_id]
            if (
                # Stock act_obj.c do_put 451: is_name, not a substring.
                (len(arg1) == 3 or game_utils.is_name(arg1[4:], item.name))
                and ch.can_see_item(item)
                and state_checks.WEIGHT_MULT(item) == 100
                and not item.equipped_to
                and item != container
                and ch.can_drop_item(item)
                and item.get_weight() + container.true_weight()
                <= (
                    cast("int", container.value[0]) * 10
                )  # a container (item type tested above): value[0] is its capacity, a number
                and item.get_weight()
                < (
                    cast("int", container.value[3]) * 10
                )  # a container (item type tested above): value[3] is its largest item's weight, a number
                and not hooks.refusal(ch, "put", item)
            ):
                if container.vnum == merc.OBJ_VNUM_PIT and not item.wear_flags & WearFlag.TAKE:
                    if item.timer:
                        item.extra_flags |= ExtraFlag.HAD_TIMER
                    else:
                        item.timer = game_utils.number_range(100, 200)
                ch.get(item)
                container.put(item)
                if (
                    cast("int", container.value[1]) & ContainerFlag.PUT_ON
                ):  # a container (item type tested above): value[1] is its flags, a number
                    handler_game.act("$n puts $p on $P.", ch, item, container, merc.TO_ROOM)
                    handler_game.act("You put $p on $P.", ch, item, container, merc.TO_CHAR)
                else:
                    handler_game.act("$n puts $p in $P.", ch, item, container, merc.TO_ROOM)
                    handler_game.act("You put $p in $P.", ch, item, container, merc.TO_CHAR)


api.register("put", do_put, pos=merc.POS_RESTING, level=0, log=merc.LOG_NORMAL, show=1)
