from __future__ import annotations

import logging
from typing import cast

from rom24 import api, handler_game, hooks, merc, prog_triggers
from rom24.flags import AffectFlag, FurnitureFlag

logger = logging.getLogger(__name__)


def do_stand(ctx: api.CommandCtx) -> None:
    """Stock act_move.c do_stand: get up from sleeping, resting or sitting, or stand on named furniture.
    Furniture with no room left refuses."""
    ch = ctx.ch
    argument = ctx.arg
    obj = None
    if ch.position in (merc.POS_SLEEPING, merc.POS_RESTING, merc.POS_SITTING) and hooks.refused(ch, "stand", None):
        return
    if argument:
        if ch.position == merc.POS_FIGHTING:
            ch.send("Maybe you should finish fighting first?\n")
            return
        obj = ch.get_item_list(argument, ch.in_room.items)  # ty: ignore[missing-union-attribute] a stander in no room raises AttributeError here, as before: stock do_stand (act_move.c 882) reads the NULL in_room's contents
        if not obj:
            ch.send("You don't see that here.\n")
            return
        if (
            obj.item_type != merc.ITEM_FURNITURE
            or (
                not cast("int", obj.value[2])
                & FurnitureFlag.STAND_AT  # furniture (item type tested first on the line above): value[2] is its stand flags, a number
                and not cast("int", obj.value[2])
                & FurnitureFlag.STAND_ON  # furniture (item type tested above): value[2] is its stand flags, a number
                and not cast("int", obj.value[2])
                & FurnitureFlag.STAND_IN  # furniture (item type tested above): value[2] is its stand flags, a number
            )
        ):
            ch.send("You can't seem to find a place to stand.\n")
            return
        if ch.on != obj.instance_id and obj.count_users() >= cast(
            "int", obj.value[0]
        ):  # furniture (item type tested above): value[0] is how many it holds, a number
            handler_game.act(
                "There's no room to stand on $p.",
                ch,
                obj,
                None,
                merc.TO_CHAR,
                merc.POS_DEAD,
            )
            return
        if hooks.refused(ch, "stand", obj) or prog_triggers.fire_object("sit", obj, ch, "stand"):
            return
        ch.on = obj.instance_id

    if ch.position == merc.POS_SLEEPING:
        if ch.is_affected(AffectFlag.SLEEP):
            ch.send("You can't wake up!\n")
            return
        if hooks.refused(ch, "wake", ch):
            return
        hooks.wakes(ch, merc.POS_STANDING, obj)
        if not obj:
            ch.send("You wake and stand up.\n")
            handler_game.act("$n wakes and stands up.", ch, None, None, merc.TO_ROOM)
            ch.on = None
        elif (
            cast("int", obj.value[2]) & FurnitureFlag.STAND_AT
        ):  # furniture (item type tested above): value[2] is its stand flags, a number
            handler_game.act("You wake and stand at $p.", ch, obj, None, merc.TO_CHAR, merc.POS_DEAD)
            handler_game.act("$n wakes and stands at $p.", ch, obj, None, merc.TO_ROOM)
        elif (
            cast("int", obj.value[2]) & FurnitureFlag.STAND_ON
        ):  # furniture (item type tested above): value[2] is its stand flags, a number
            handler_game.act("You wake and stand on $p.", ch, obj, None, merc.TO_CHAR, merc.POS_DEAD)
            handler_game.act("$n wakes and stands on $p.", ch, obj, None, merc.TO_ROOM)
        else:
            handler_game.act("You wake and stand in $p.", ch, obj, None, merc.TO_CHAR, merc.POS_DEAD)
            handler_game.act("$n wakes and stands in $p.", ch, obj, None, merc.TO_ROOM)
        ch.position = merc.POS_STANDING
        if hooks.looks_on_waking(ch):
            ch.do_look("auto")
        return
    elif ch.position == merc.POS_RESTING or ch.position == merc.POS_SITTING:
        if not obj:
            ch.send("You stand up.\n")
            handler_game.act("$n stands up.", ch, None, None, merc.TO_ROOM)
            ch.on = None
        elif (
            cast("int", obj.value[2]) & FurnitureFlag.STAND_AT
        ):  # furniture (item type tested above): value[2] is its stand flags, a number
            handler_game.act("You stand at $p.", ch, obj, None, merc.TO_CHAR)
            handler_game.act("$n stands at $p.", ch, obj, None, merc.TO_ROOM)
        elif (
            cast("int", obj.value[2]) & FurnitureFlag.STAND_ON
        ):  # furniture (item type tested above): value[2] is its stand flags, a number
            handler_game.act("You stand on $p.", ch, obj, None, merc.TO_CHAR)
            handler_game.act("$n stands on $p.", ch, obj, None, merc.TO_ROOM)
        else:
            handler_game.act("You stand in $p.", ch, obj, None, merc.TO_CHAR)
            handler_game.act("$n stands on $p.", ch, obj, None, merc.TO_ROOM)
        ch.position = merc.POS_STANDING
        return
    elif ch.position == merc.POS_STANDING:
        ch.send("You are already standing.\n")
        return
    elif ch.position == merc.POS_FIGHTING:
        ch.send("You are already fighting!\n")
        return


api.register("stand", do_stand, pos=merc.POS_SLEEPING, level=0, log=merc.LOG_NORMAL, show=1)
