from __future__ import annotations

import logging
from typing import cast

from rom24 import api, handler_game, hooks, instance, merc, prog_triggers
from rom24.flags import AffectFlag, FurnitureFlag

logger = logging.getLogger(__name__)


def do_rest(ctx: api.CommandCtx) -> None:
    """Stock act_move.c do_rest: sit down to rest, on the named furniture if given, and heal faster. Not
    while fighting."""
    self = ctx.ch
    argument = ctx.arg
    ch = self
    obj = None
    if ch.position == merc.POS_FIGHTING:
        ch.send("You are already fighting!\n")
        return
    if hooks.refused(ch, "rest", None):
        return
    # okay, now that we know we can rest, find an object to rest on
    if argument:
        obj = ch.get_item_list(argument, ch.in_room.items)  # ty: ignore[missing-union-attribute] a rester in no room raises AttributeError here, as before: stock do_rest (act_move.c 988) reads the NULL in_room's contents
        if not obj:
            ch.send("You don't see that here.\n")
            return
    else:
        obj = instance.items.get(ch.on) if ch.on else None

    if obj:
        if (
            obj.item_type != merc.ITEM_FURNITURE
            or (
                not cast("int", obj.value[2])
                & FurnitureFlag.REST_ON  # furniture (item type tested first on the line above): value[2] is its rest flags, a number
                and not cast("int", obj.value[2])
                & FurnitureFlag.REST_IN  # furniture (item type tested first, above): value[2] is its rest flags, a number
                and not cast("int", obj.value[2])
                & FurnitureFlag.REST_AT  # furniture (item type tested first, above): value[2] is its rest flags, a number
            )
        ):
            ch.send("You can't rest on that.\n")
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
        if hooks.refused(ch, "rest", obj) or prog_triggers.fire_object("sit", obj, ch, "rest"):
            return
        ch.on = obj.instance_id

    if ch.position == merc.POS_SLEEPING:
        if ch.is_affected(AffectFlag.SLEEP):
            ch.send("You can't wake up!\n")
            return
        if hooks.refused(ch, "wake", ch):
            return
        hooks.wakes(ch, merc.POS_RESTING, obj)
        if not obj:
            ch.send("You wake up and start resting.\n")
            handler_game.act("$n wakes up and starts resting.", ch, None, None, merc.TO_ROOM)
        elif (
            cast("int", obj.value[2]) & FurnitureFlag.REST_AT
        ):  # furniture (item type tested above): value[2] is its rest flags, a number
            handler_game.act(
                "You wake up and rest at $p.",
                ch,
                obj,
                None,
                merc.TO_CHAR,
                merc.POS_SLEEPING,
            )
            handler_game.act("$n wakes up and rests at $p.", ch, obj, None, merc.TO_ROOM)
        elif (
            cast("int", obj.value[2]) & FurnitureFlag.REST_ON
        ):  # furniture (item type tested above): value[2] is its rest flags, a number
            handler_game.act(
                "You wake up and rest on $p.",
                ch,
                obj,
                None,
                merc.TO_CHAR,
                merc.POS_SLEEPING,
            )
            handler_game.act("$n wakes up and rests on $p.", ch, obj, None, merc.TO_ROOM)
        else:
            handler_game.act(
                "You wake up and rest in $p.",
                ch,
                obj,
                None,
                merc.TO_CHAR,
                merc.POS_SLEEPING,
            )
            handler_game.act("$n wakes up and rests in $p.", ch, obj, None, merc.TO_ROOM)
        ch.position = merc.POS_RESTING
        return
    elif ch.position == merc.POS_RESTING:
        ch.send("You are already resting.\n")
        return
    elif ch.position == merc.POS_STANDING:
        if obj is None:
            ch.send("You rest.\n")
            handler_game.act("$n sits down and rests.", ch, None, None, merc.TO_ROOM)
        elif (
            cast("int", obj.value[2]) & FurnitureFlag.REST_AT
        ):  # furniture (item type tested above): value[2] is its rest flags, a number
            handler_game.act("You sit down at $p and rest.", ch, obj, None, merc.TO_CHAR)
            handler_game.act("$n sits down at $p and rests.", ch, obj, None, merc.TO_ROOM)
        elif (
            cast("int", obj.value[2]) & FurnitureFlag.REST_ON
        ):  # furniture (item type tested above): value[2] is its rest flags, a number
            handler_game.act("You sit on $p and rest.", ch, obj, None, merc.TO_CHAR)
            handler_game.act("$n sits on $p and rests.", ch, obj, None, merc.TO_ROOM)
        else:
            handler_game.act("You rest in $p.", ch, obj, None, merc.TO_CHAR)
            handler_game.act("$n rests in $p.", ch, obj, None, merc.TO_ROOM)
        ch.position = merc.POS_RESTING
        return
    elif ch.position == merc.POS_SITTING:
        if not obj:
            ch.send("You rest.\n")
            handler_game.act("$n rests.", ch, None, None, merc.TO_ROOM)
        elif (
            cast("int", obj.value[2]) & FurnitureFlag.REST_AT
        ):  # furniture (item type tested above): value[2] is its rest flags, a number
            handler_game.act("You rest at $p.", ch, obj, None, merc.TO_CHAR)
            handler_game.act("$n rests at $p.", ch, obj, None, merc.TO_ROOM)
        elif (
            cast("int", obj.value[2]) & FurnitureFlag.REST_ON
        ):  # furniture (item type tested above): value[2] is its rest flags, a number
            handler_game.act("You rest on $p.", ch, obj, None, merc.TO_CHAR)
            handler_game.act("$n rests on $p.", ch, obj, None, merc.TO_ROOM)
        else:
            handler_game.act("You rest in $p.", ch, obj, None, merc.TO_CHAR)
            handler_game.act("$n rests in $p.", ch, obj, None, merc.TO_ROOM)
        ch.position = merc.POS_RESTING
        return


api.register("rest", do_rest, pos=merc.POS_SLEEPING, level=0, log=merc.LOG_NORMAL, show=1)
