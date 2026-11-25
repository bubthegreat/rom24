import logging

logger = logging.getLogger(__name__)

from rom24 import api
from rom24 import handler_game
from rom24 import instance
from rom24 import interp
from rom24 import merc
from rom24 import state_checks


def do_sit(ctx):
    ch = ctx.ch
    argument = ctx.arg
    obj = None
    if ch.position == merc.POS_FIGHTING:
        ch.send("Maybe you should finish this fight first?\n")
        return
    # okay, now that we know we can sit, find an object to sit on
    if argument:
        obj = ch.get_item_list(argument, ch.in_room.items)
        if obj is None:
            ch.send("You don't see that here.\n")
            return
    else:
        obj = instance.items.get(ch.on) if ch.on else None

    if obj:
        if obj.item_type != merc.ITEM_FURNITURE or (
            not state_checks.IS_SET(obj.value[2], merc.SIT_ON)
            and not state_checks.IS_SET(obj.value[2], merc.SIT_IN)
            and not state_checks.IS_SET(obj.value[2], merc.SIT_AT)
        ):
            ch.send("You can't sit on that.\n")
            return
        if ch.on != obj.instance_id and obj.count_users() >= obj.value[0]:  # ty: ignore[unsupported-operator] furniture's value[0] is how many it holds, a number; a name raises TypeError, as before
            handler_game.act(
                "There's no more room on $p.",
                ch,
                obj,
                None,
                merc.TO_CHAR,
                merc.POS_DEAD,
            )
            return
        ch.on = obj.instance_id

    if ch.position == merc.POS_SLEEPING:
        if ch.is_affected(merc.AFF_SLEEP):
            ch.send("You can't wake up!\n")
            return

        if obj is None:
            ch.send("You wake and sit up.\n")
            handler_game.act("$n wakes and sits up.", ch, None, None, merc.TO_ROOM)
        elif state_checks.IS_SET(obj.value[2], merc.SIT_AT):
            handler_game.act(
                "You wake and sit at $p.", ch, obj, None, merc.TO_CHAR, merc.POS_DEAD
            )
            handler_game.act("$n wakes and sits at $p.", ch, obj, None, merc.TO_ROOM)
        elif state_checks.IS_SET(obj.value[2], merc.SIT_ON):
            handler_game.act(
                "You wake and sit on $p.", ch, obj, None, merc.TO_CHAR, merc.POS_DEAD
            )
            handler_game.act("$n wakes and sits at $p.", ch, obj, None, merc.TO_ROOM)
        else:
            handler_game.act(
                "You wake and sit in $p.", ch, obj, None, merc.TO_CHAR, merc.POS_DEAD
            )
            handler_game.act("$n wakes and sits in $p.", ch, obj, None, merc.TO_ROOM)
        ch.position = merc.POS_SITTING
        return
    elif ch.position == merc.POS_RESTING:
        if obj is None:
            ch.send("You stop resting.\n")
        elif state_checks.IS_SET(obj.value[2], merc.SIT_AT):
            handler_game.act("You sit at $p.", ch, obj, None, merc.TO_CHAR)
            handler_game.act("$n sits at $p.", ch, obj, None, merc.TO_ROOM)
        elif state_checks.IS_SET(obj.value[2], merc.SIT_ON):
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
            handler_game.act(
                "$n sits down on the ground.", ch, None, None, merc.TO_ROOM
            )
        elif state_checks.IS_SET(obj.value[2], merc.SIT_AT):
            handler_game.act("You sit down at $p.", ch, obj, None, merc.TO_CHAR)
            handler_game.act("$n sits down at $p.", ch, obj, None, merc.TO_ROOM)
        elif state_checks.IS_SET(obj.value[2], merc.SIT_ON):
            handler_game.act("You sit on $p.", ch, obj, None, merc.TO_CHAR)
            handler_game.act("$n sits on $p.", ch, obj, None, merc.TO_ROOM)
        else:
            handler_game.act("You sit down in $p.", ch, obj, None, merc.TO_CHAR)
            handler_game.act("$n sits down in $p.", ch, obj, None, merc.TO_ROOM)
        ch.position = merc.POS_SITTING


api.register("sit", do_sit, pos=merc.POS_SLEEPING, level=0, log=merc.LOG_NORMAL, show=1)
