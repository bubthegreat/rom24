from __future__ import annotations

import logging
from typing import TYPE_CHECKING, cast

from rom24 import api, const, game_utils, handler_game, handler_room, instance, merc, state_checks
from rom24.flags import ContainerFlag, ExitFlag

if TYPE_CHECKING:
    from rom24.handler_pc import Pc
    from rom24.handler_room import Room
    from rom24.world_classes import Exit

logger = logging.getLogger(__name__)


def do_pick(ctx: api.CommandCtx) -> None:
    """Stock act_move.c do_pick: try to pick a lock on a portal, a container or a door.
    Costs lag. An awake mob in the room more than 5 levels above the picker stops it."""
    self = ctx.ch
    argument = ctx.arg
    ch = self
    argument, arg = game_utils.read_word(argument)

    if not arg:
        ch.send("Pick what?\n")
        return

    state_checks.WAIT_STATE(ch, const.skill_table["pick lock"].beats, "pick lock")

    # look for guards. Stock act_move.c do_pick (757-766) checks every
    # person in the room first; only then does it roll the skill (once)
    # and try the lock. The port had the rest of the command inside this
    # loop, so only the first person was checked and the roll ran again
    # for each person.
    for gch_id in ch.in_room.people[:]:  # ty: ignore[missing-union-attribute] a picker in no room raises AttributeError here, as before: stock do_pick (act_move.c 758) walks the NULL in_room's people
        gch = instance.characters.get(gch_id)
        if gch is None:
            continue
        if state_checks.IS_NPC(gch) and state_checks.IS_AWAKE(gch) and ch.level + 5 < gch.level:
            handler_game.act("$N is standing too close to the lock.", ch, None, gch, merc.TO_CHAR)
            return

    if not ch.is_npc() and game_utils.number_percent() > ch.get_skill("pick lock"):
        ch.send("You failed.\n")
        if ch.is_pc:
            cast("Pc", ch).check_improve("pick lock", False, 2)  # Pc: is_pc above (see Living.is_npc)
        return

    obj = ch.get_item_here(arg)
    if obj:
        # portal stuff
        if obj.item_type == merc.ITEM_PORTAL:
            if (
                not cast("int", obj.value[1]) & ExitFlag.ISDOOR
            ):  # a portal (item type tested above): value[1] is its exit flags, a number
                ch.send("You can't do that.\n")
                return
            if (
                not cast("int", obj.value[1]) & ExitFlag.CLOSED
            ):  # a portal (item type tested above): value[1] is its exit flags, a number
                ch.send("It's not closed.\n")
                return
            if cast("int", obj.value[4]) < 0:  # a portal (item type tested above): value[4] is its key vnum, a number
                ch.send("It can't be unlocked.\n")
                return
            if (
                cast("int", obj.value[1]) & ExitFlag.PICKPROOF
            ):  # a portal (item type tested above): value[1] is its exit flags, a number
                ch.send("You failed.\n")
                return
            obj.value[1] = (
                cast("int", obj.value[1]) & ~ExitFlag.LOCKED.value
            )  # a portal (item type tested above): value[1] is its exit flags, a number
            handler_game.act("You pick the lock on $p.", ch, obj, None, merc.TO_CHAR)
            handler_game.act("$n picks the lock on $p.", ch, obj, None, merc.TO_ROOM)
            if ch.is_pc:
                cast("Pc", ch).check_improve("pick lock", True, 2)  # Pc: is_pc above (see Living.is_npc)
            return

        # 'pick object'
        if obj.item_type != merc.ITEM_CONTAINER:
            ch.send("That's not a container.\n")
            return
        if (
            not cast("int", obj.value[1]) & ContainerFlag.CLOSED
        ):  # a container (item type tested above): value[1] is its flags, a number
            ch.send("It's not closed.\n")
            return
        if cast("int", obj.value[2]) < 0:  # a container (item type tested above): value[2] is its key vnum, a number
            ch.send("It can't be unlocked.\n")
            return
        if (
            not cast("int", obj.value[1]) & ContainerFlag.LOCKED
        ):  # a container (item type tested above): value[1] is its flags, a number
            ch.send("It's already unlocked.\n")
            return
        if (
            cast("int", obj.value[1]) & ContainerFlag.PICKPROOF
        ):  # a container (item type tested above): value[1] is its flags, a number
            ch.send("You failed.\n")
            return

        obj.value[1] = (
            cast("int", obj.value[1]) & ~ContainerFlag.LOCKED.value
        )  # a container (item type tested above): value[1] is its flags, a number
        handler_game.act("You pick the lock on $p.", ch, obj, None, merc.TO_CHAR)
        handler_game.act("$n picks the lock on $p.", ch, obj, None, merc.TO_ROOM)
        if ch.is_pc:
            cast("Pc", ch).check_improve("pick lock", True, 2)  # Pc: is_pc above (see Living.is_npc)
        return

    door = handler_room.find_door(ch, arg)
    if door >= 0:
        # 'pick door'
        pexit = cast(
            "Exit", cast("Room", ch.in_room).exit[door]
        )  # find_door gives a door only after it read ch.in_room.exit[door] and found an exit there
        if not pexit.exit_info & ExitFlag.CLOSED and not ch.is_immortal():
            ch.send("It's not closed.\n")
            return
        # An exit built with no key has None; stock's is a number.
        key = -1 if pexit.key is None else pexit.key
        if key < 0 and not ch.is_immortal():
            ch.send("It can't be picked.\n")
            return
        if not pexit.exit_info & ExitFlag.LOCKED:
            ch.send("It's already unlocked.\n")
            return
        if pexit.exit_info & ExitFlag.PICKPROOF and not ch.is_immortal():
            ch.send("You failed.\n")
            return
        pexit.exit_info &= ~ExitFlag.LOCKED
        ch.send("*Click*\n")
        handler_game.act("$n picks the $d.", ch, None, pexit.keyword, merc.TO_ROOM)
        if ch.is_pc:
            cast("Pc", ch).check_improve("pick lock", True, 2)  # Pc: is_pc above (see Living.is_npc)

        # pick the other side. pexit.to_room is a room instance id in the
        # port; stock compares pexit_rev->u1.to_room with ch->in_room.
        to_room = instance.rooms.get(pexit.to_room) if pexit.to_room else None
        pexit_rev = to_room.exit[merc.rev_dir[door]] if to_room else None
        if (
            pexit_rev and pexit_rev.to_room == cast("Room", ch.in_room).instance_id
        ):  # Room: find_door read ch.in_room above, which raises AttributeError for None
            pexit_rev.exit_info &= ~ExitFlag.LOCKED


api.register("pick", do_pick, pos=merc.POS_RESTING, level=0, log=merc.LOG_NORMAL, show=1)
