import logging

logger = logging.getLogger(__name__)

from rom24 import game_utils
from rom24 import merc
from rom24 import interp
from rom24 import instance
from rom24 import api


def do_at(ctx):
    ch = ctx.ch
    argument = ctx.arg
    argument, arg = game_utils.read_word(argument)
    if not arg or not argument:
        ch.send("At where what?\n")
        return
    location = game_utils.find_location(ch, arg)
    if not location:
        ch.send("No such location.\n")
        return
    if (
        not ch.is_room_owner(location)
        and location.is_private()
        and ch.trust < merc.MAX_LEVEL
    ):
        ch.send("That room is private right now.\n")
        return
    original = ch.in_room
    on = ch.on
    original.get(ch)
    location.put(ch)
    ch.interpret(argument)

    # See if 'ch' still exists before continuing!
    # Handles 'at XXXX quit' case.
    for wch in instance.characters.values():
        if wch == ch:
            # Stock act_wiz.c 902-911: char_from_room(ch) takes ch out of
            # the room it is in now. The command may have moved it out of
            # `location` ("at 3001 north"), or left it in no room.
            if ch.in_room is not None:
                ch.in_room.get(ch)
            original.put(ch)
            ch.on = on
            break


api.register("at", do_at, pos=merc.POS_DEAD, level=merc.L6, log=merc.LOG_NORMAL, show=1)
