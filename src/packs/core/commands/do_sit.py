from __future__ import annotations

import logging
from typing import cast

from rom24 import api, handler_game, hooks, instance, merc, prog_triggers
from rom24.flags import AffectFlag, FurnitureFlag

logger = logging.getLogger(__name__)


def do_sit(ctx: api.CommandCtx) -> None:
    """Stock act_move.c do_sit: sit on the floor or on furniture. Refused when fighting, when the furniture
    has no room, or when it cannot be sat on.
    """
    ch = ctx.ch
    argument = ctx.arg
    obj = None
    if ch.position == merc.POS_FIGHTING:
        ch.send("Maybe you should finish this fight first?\n")
        return
    if hooks.refused(ch, "sit", None):
        return
    # okay, now that we know we can sit, find an object to sit on
    if argument:
        obj = ch.get_item_list(argument, ch.in_room.items)  # ty: ignore[missing-union-attribute] a sitter in no room raises AttributeError here, as before: stock do_sit (act_move.c 1123) reads the NULL in_room's contents
        if obj is None:
            ch.send("You don't see that here.\n")
            return
    else:
        obj = instance.items.get(ch.on) if ch.on else None

    if obj:
        if (
            obj.item_type != merc.ITEM_FURNITURE
            or (
                not cast("int", obj.value[2])
                & FurnitureFlag.SIT_ON  # furniture (item type tested first on the line above): value[2] is its sit flags, a number
                and not cast("int", obj.value[2])
                & FurnitureFlag.SIT_IN  # furniture (item type tested above): value[2] is its sit flags, a number
                and not cast("int", obj.value[2])
                & FurnitureFlag.SIT_AT  # furniture (item type tested above): value[2] is its sit flags, a number
            )
        ):
            ch.send("You can't sit on that.\n")
            return
        if ch.on != obj.instance_id and obj.count_users() >= cast(
            "int", obj.value[0]
        ):  # furniture (item type tested above): value[0] is how many it holds, a number
            handler_game.act(
                "There's no more room on $p.",
                ch,
                obj,
                None,
                merc.TO_CHAR,
                merc.POS_DEAD,
            )
            return
        if hooks.refused(ch, "sit", obj) or prog_triggers.fire_object("sit", obj, ch, "sit"):
            return
        ch.on = obj.instance_id

    if ch.position == merc.POS_SLEEPING:
        if ch.is_affected(AffectFlag.SLEEP):
            ch.send("You can't wake up!\n")
            return
        if hooks.refused(ch, "wake", ch):
            return
        hooks.wakes(ch, merc.POS_SITTING, obj)

        if obj is None:
            ch.send("You wake and sit up.\n")
            handler_game.act("$n wakes and sits up.", ch, None, None, merc.TO_ROOM)
        elif (
            cast("int", obj.value[2]) & FurnitureFlag.SIT_AT
        ):  # furniture (item type tested above): value[2] is its sit flags, a number
            handler_game.act("You wake and sit at $p.", ch, obj, None, merc.TO_CHAR, merc.POS_DEAD)
            handler_game.act("$n wakes and sits at $p.", ch, obj, None, merc.TO_ROOM)
        elif (
            cast("int", obj.value[2]) & FurnitureFlag.SIT_ON
        ):  # furniture (item type tested above): value[2] is its sit flags, a number
            handler_game.act("You wake and sit on $p.", ch, obj, None, merc.TO_CHAR, merc.POS_DEAD)
            handler_game.act("$n wakes and sits at $p.", ch, obj, None, merc.TO_ROOM)
        else:
            handler_game.act("You wake and sit in $p.", ch, obj, None, merc.TO_CHAR, merc.POS_DEAD)
            handler_game.act("$n wakes and sits in $p.", ch, obj, None, merc.TO_ROOM)
        ch.position = merc.POS_SITTING
        return
    elif ch.position == merc.POS_RESTING:
        if obj is None:
            ch.send("You stop resting.\n")
        elif (
            cast("int", obj.value[2]) & FurnitureFlag.SIT_AT
        ):  # furniture (item type tested above): value[2] is its sit flags, a number
            handler_game.act("You sit at $p.", ch, obj, None, merc.TO_CHAR)
            handler_game.act("$n sits at $p.", ch, obj, None, merc.TO_ROOM)
        elif (
            cast("int", obj.value[2]) & FurnitureFlag.SIT_ON
        ):  # furniture (item type tested above): value[2] is its sit flags, a number
            handler_game.act("You sit on $p.", ch, obj, None, merc.TO_CHAR)
            handler_game.act("$n sits on $p.", ch, obj, None, merc.TO_ROOM)
        ch.position = merc.POS_SITTING
        return
    elif ch.position == merc.POS_SITTING:
        ch.send("You are already sitting down.\n")
        return
    elif ch.position == merc.POS_STANDING:
        if obj is None:
            ch.send("You sit down.\n")
            handler_game.act("$n sits down on the ground.", ch, None, None, merc.TO_ROOM)
        elif (
            cast("int", obj.value[2]) & FurnitureFlag.SIT_AT
        ):  # furniture (item type tested above): value[2] is its sit flags, a number
            handler_game.act("You sit down at $p.", ch, obj, None, merc.TO_CHAR)
            handler_game.act("$n sits down at $p.", ch, obj, None, merc.TO_ROOM)
        elif (
            cast("int", obj.value[2]) & FurnitureFlag.SIT_ON
        ):  # furniture (item type tested above): value[2] is its sit flags, a number
            handler_game.act("You sit on $p.", ch, obj, None, merc.TO_CHAR)
            handler_game.act("$n sits on $p.", ch, obj, None, merc.TO_ROOM)
        else:
            handler_game.act("You sit down in $p.", ch, obj, None, merc.TO_CHAR)
            handler_game.act("$n sits down in $p.", ch, obj, None, merc.TO_ROOM)
        ch.position = merc.POS_SITTING


api.register("sit", do_sit, pos=merc.POS_SLEEPING, level=0, log=merc.LOG_NORMAL, show=1)
