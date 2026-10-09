import logging

logger = logging.getLogger(__name__)

from rom24 import game_utils
from rom24 import instance
from rom24 import handler_game
from rom24 import handler_room
from rom24 import interp
from rom24 import api
from rom24 import merc
from rom24 import state_checks


def do_lock(ctx):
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
            if not state_checks.IS_SET(
                obj.value[1], merc.EX_ISDOOR
            ) or state_checks.IS_SET(obj.value[1], merc.EX_NOCLOSE):
                ch.send("You can't do that.\n")
                return
            if not state_checks.IS_SET(obj.value[1], merc.EX_CLOSED):
                ch.send("It's not closed.\n")
                return
            if obj.value[4] < 0 or state_checks.IS_SET(obj.value[1], merc.EX_NOLOCK):
                ch.send("It can't be locked.\n")
                return
            if not ch.has_key(obj.value[4]):
                ch.send("You lack the key.\n")
                return
            if state_checks.IS_SET(obj.value[1], merc.EX_LOCKED):
                ch.send("It's already locked.\n")
                return
            # Stock SET_BIT changes value[1] in place; the port's returns it.
            obj.value[1] = state_checks.SET_BIT(obj.value[1], merc.EX_LOCKED)
            handler_game.act("You lock $p.", ch, obj, None, merc.TO_CHAR)
            handler_game.act("$n locks $p.", ch, obj, None, merc.TO_ROOM)
            return
        # 'lock object'
        if obj.item_type != merc.ITEM_CONTAINER:
            ch.send("That's not a container.\n")
            return
        if not state_checks.IS_SET(obj.value[1], merc.CONT_CLOSED):
            ch.send("It's not closed.\n")
            return
        if obj.value[2] < 0:
            ch.send("It can't be locked.\n")
            return
        if not ch.has_key(obj.value[2]):
            ch.send("You lack the key.\n")
            return
        if state_checks.IS_SET(obj.value[1], merc.CONT_LOCKED):
            ch.send("It's already locked.\n")
            return

        obj.value[1] = state_checks.SET_BIT(obj.value[1], merc.CONT_LOCKED)
        handler_game.act("You lock $p.", ch, obj, None, merc.TO_CHAR)
        handler_game.act("$n locks $p.", ch, obj, None, merc.TO_ROOM)
        return
    door = handler_room.find_door(ch, arg)
    if door >= 0:
        # 'lock door'
        pexit = ch.in_room.exit[door]
        if not pexit.exit_info.is_set(merc.EX_CLOSED):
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
        if pexit.exit_info.is_set(merc.EX_LOCKED):
            ch.send("It's already locked.\n")
            return

        pexit.exit_info.set_bit(merc.EX_LOCKED)
        ch.send("*Click*\n")
        handler_game.act("$n locks the $d.", ch, None, pexit.keyword, merc.TO_ROOM)
        # lock the other side. pexit.to_room is a room instance id in the
        # port; stock compares pexit_rev->u1.to_room with ch->in_room.
        to_room = instance.rooms.get(pexit.to_room) if pexit.to_room else None
        pexit_rev = to_room.exit[merc.rev_dir[door]] if to_room else None
        if pexit_rev and pexit_rev.to_room == ch.in_room.instance_id:
            pexit_rev.exit_info.set_bit(merc.EX_LOCKED)


api.register("lock", do_lock, pos=merc.POS_RESTING, level=0, log=merc.LOG_NORMAL, show=1)
