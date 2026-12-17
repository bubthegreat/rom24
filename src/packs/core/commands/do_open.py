from __future__ import annotations

import logging
from typing import TYPE_CHECKING, cast

from rom24 import api, game_utils, handler_game, handler_room, instance, merc
from rom24.flags import ContainerFlag, ExitFlag

if TYPE_CHECKING:
    from rom24.handler_room import Room
    from rom24.world_classes import Exit

logger = logging.getLogger(__name__)


def do_open(ctx: api.CommandCtx) -> None:
    """Stock act_move.c do_open: open a container, a portal item or a door. Refused if it is locked,
    already open or cannot be opened.
    """
    ch = ctx.ch
    argument = ctx.arg
    argument, arg = game_utils.read_word(argument)
    if not arg:
        ch.send("Open what?\n")
        return

    item = ch.get_item_here(arg)
    if item:
        # open portal
        if item.item_type == merc.ITEM_PORTAL:
            if (
                not cast("int", item.value[1]) & ExitFlag.ISDOOR
            ):  # a portal (item type tested above): value[1] is its exit flags, a number
                ch.send("You can't do that.\n")
                return
            if (
                not cast("int", item.value[1]) & ExitFlag.CLOSED
            ):  # a portal (item type tested above): value[1] is its exit flags, a number
                ch.send("It's already open.\n")
                return
            if (
                cast("int", item.value[1]) & ExitFlag.LOCKED
            ):  # a portal (item type tested above): value[1] is its exit flags, a number
                ch.send("It's locked.\n")
                return
            item.value[1] = (
                cast("int", item.value[1]) & ~ExitFlag.CLOSED.value
            )  # a portal (item type tested above): value[1] is its exit flags, a number
            handler_game.act("You open $p.", ch, item, None, merc.TO_CHAR)
            handler_game.act("$n opens $p.", ch, item, None, merc.TO_ROOM)
            return
            # 'open object'
        if item.item_type != merc.ITEM_CONTAINER:
            ch.send("That's not a container.\n")
            return
        if (
            not cast("int", item.value[1]) & ContainerFlag.CLOSED
        ):  # a container (item type tested above): value[1] is its flags, a number
            ch.send("It's already open.\n")
            return
        if (
            not cast("int", item.value[1]) & ContainerFlag.CLOSEABLE
        ):  # a container (item type tested above): value[1] is its flags, a number
            ch.send("You can't do that.\n")
            return
        if (
            cast("int", item.value[1]) & ContainerFlag.LOCKED
        ):  # a container (item type tested above): value[1] is its flags, a number
            ch.send("It's locked.\n")
            return
        item.value[1] = (
            cast("int", item.value[1]) & ~ContainerFlag.CLOSED.value
        )  # a container (item type tested above): value[1] is its flags, a number
        handler_game.act("You open $p.", ch, item, None, merc.TO_CHAR)
        handler_game.act("$n opens $p.", ch, item, None, merc.TO_ROOM)
        return

    door = handler_room.find_door(ch, arg)
    if door >= 0:
        # 'open door'
        pexit = cast(
            "Exit", cast("Room", ch.in_room).exit[door]
        )  # find_door gives a door only after it read ch.in_room.exit[door] and found an exit there
        if not pexit.exit_info & ExitFlag.CLOSED:
            ch.send("It's already open.\n")
            return
        if pexit.exit_info & ExitFlag.LOCKED:
            ch.send("It's locked.\n")
            return
        pexit.exit_info &= ~ExitFlag.CLOSED
        handler_game.act("$n opens the $d.", ch, None, pexit.keyword, merc.TO_ROOM)
        ch.send("Ok.\n")

        # open the other side
        # Stock: the other side only when pexit->u1.to_room is not NULL.
        to_room = instance.rooms.get(pexit.to_room) if pexit.to_room else None
        pexit_rev = to_room.exit[merc.rev_dir[door]] if to_room else None
        if (
            to_room and pexit_rev and pexit_rev.to_room == cast("Room", ch.in_room).instance_id
        ):  # Room: find_door read ch.in_room above, which raises AttributeError for None
            pexit_rev.exit_info &= ~ExitFlag.CLOSED
            for rch_id in to_room.people[:]:
                rch = instance.characters[rch_id]
                handler_game.act("The $d opens.", rch, None, pexit_rev.keyword, merc.TO_CHAR)


api.register("open", do_open, pos=merc.POS_RESTING, level=0, log=merc.LOG_NORMAL, show=1)
