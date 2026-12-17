from __future__ import annotations

import logging
from typing import TYPE_CHECKING, cast

from rom24 import api, game_utils, handler_game, handler_room, instance, merc
from rom24.flags import ContainerFlag, ExitFlag

if TYPE_CHECKING:
    from rom24.handler_room import Room
    from rom24.world_classes import Exit

logger = logging.getLogger(__name__)


def do_lock(ctx: api.CommandCtx) -> None:
    """Stock act_move.c do_lock: lock a portal, a container or a door the player has the key to.
    The door or item must be closed and lockable."""
    ch = ctx.ch
    argument = ctx.arg
    argument, arg = game_utils.read_word(argument)
    if not arg:
        ch.send("Lock what?\n")
        return
    obj = ch.get_item_here(arg)
    if obj:
        # portal stuff
        if obj.item_type == merc.ITEM_PORTAL:
            if (
                not cast("int", obj.value[1]) & ExitFlag.ISDOOR or cast("int", obj.value[1]) & ExitFlag.NOCLOSE
            ):  # a portal (item type tested above): value[1] is its exit flags, a number
                ch.send("You can't do that.\n")
                return
            if (
                not cast("int", obj.value[1]) & ExitFlag.CLOSED
            ):  # a portal (item type tested above): value[1] is its exit flags, a number
                ch.send("It's not closed.\n")
                return
            if (
                cast("int", obj.value[4]) < 0 or cast("int", obj.value[1]) & ExitFlag.NOLOCK
            ):  # a portal (item type tested above): value[4] is its key vnum, value[1] its exit flags, numbers
                ch.send("It can't be locked.\n")
                return
            if not ch.has_key(
                cast("int", obj.value[4])
            ):  # a portal (item type tested above): value[4] is its key vnum, a number
                ch.send("You lack the key.\n")
                return
            if (
                cast("int", obj.value[1]) & ExitFlag.LOCKED
            ):  # a portal (item type tested above): value[1] is its exit flags, a number
                ch.send("It's already locked.\n")
                return
            obj.value[1] = (
                cast("int", obj.value[1]) | ExitFlag.LOCKED.value
            )  # a portal (item type tested above): value[1] is its exit flags, a number
            handler_game.act("You lock $p.", ch, obj, None, merc.TO_CHAR)
            handler_game.act("$n locks $p.", ch, obj, None, merc.TO_ROOM)
            return
        # 'lock object'
        if obj.item_type != merc.ITEM_CONTAINER:
            ch.send("That's not a container.\n")
            return
        if (
            not cast("int", obj.value[1]) & ContainerFlag.CLOSED
        ):  # a container (item type tested above): value[1] is its flags, a number
            ch.send("It's not closed.\n")
            return
        if cast("int", obj.value[2]) < 0:  # a container (item type tested above): value[2] is its key vnum, a number
            ch.send("It can't be locked.\n")
            return
        if not ch.has_key(
            cast("int", obj.value[2])
        ):  # a container (item type tested above): value[2] is its key vnum, a number
            ch.send("You lack the key.\n")
            return
        if (
            cast("int", obj.value[1]) & ContainerFlag.LOCKED
        ):  # a container (item type tested above): value[1] is its flags, a number
            ch.send("It's already locked.\n")
            return

        obj.value[1] = (
            cast("int", obj.value[1]) | ContainerFlag.LOCKED.value
        )  # a container (item type tested above): value[1] is its flags, a number
        handler_game.act("You lock $p.", ch, obj, None, merc.TO_CHAR)
        handler_game.act("$n locks $p.", ch, obj, None, merc.TO_ROOM)
        return
    door = handler_room.find_door(ch, arg)
    if door >= 0:
        # 'lock door'
        pexit = cast(
            "Exit", cast("Room", ch.in_room).exit[door]
        )  # find_door gives a door only after it read ch.in_room.exit[door] and found an exit there
        if not pexit.exit_info & ExitFlag.CLOSED:
            ch.send("It's not closed.\n")
            return
        # An exit built with no key has None; stock's is a number.
        key = -1 if pexit.key is None else pexit.key
        if key < 0:
            ch.send("It can't be locked.\n")
            return
        if not ch.has_key(key):
            ch.send("You lack the key.\n")
            return
        if pexit.exit_info & ExitFlag.LOCKED:
            ch.send("It's already locked.\n")
            return

        pexit.exit_info |= ExitFlag.LOCKED
        ch.send("*Click*\n")
        handler_game.act("$n locks the $d.", ch, None, pexit.keyword, merc.TO_ROOM)
        # lock the other side. pexit.to_room is a room instance id in the
        # port; stock compares pexit_rev->u1.to_room with ch->in_room.
        to_room = instance.rooms.get(pexit.to_room) if pexit.to_room else None
        pexit_rev = to_room.exit[merc.rev_dir[door]] if to_room else None
        if (
            pexit_rev and pexit_rev.to_room == cast("Room", ch.in_room).instance_id
        ):  # Room: find_door read ch.in_room above, which raises AttributeError for None
            pexit_rev.exit_info |= ExitFlag.LOCKED


api.register("lock", do_lock, pos=merc.POS_RESTING, level=0, log=merc.LOG_NORMAL, show=1)
