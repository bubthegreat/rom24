from __future__ import annotations

import logging

from rom24 import api, game_utils, handler_room, instance, merc

logger = logging.getLogger(__name__)


def do_at(ctx: api.CommandCtx) -> None:
    """Stock act_wiz.c do_at: run a command as if you stood in another room, then move back. Refused for a
    private room unless top trust.
    """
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
    if original is None:
        # Stock char_from_room (handler.c 1329-1333) logs this and returns.
        logger.error("Char_from_room: NULL.")  # stock bug(), handler.c 1331
    else:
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
            if original is None:
                # Stock char_to_room (handler.c 1380-1390) with the NULL
                # original room: log it, then use the temple if it exists.
                logger.error("Char_to_room: NULL.")  # stock bug(), handler.c 1384
                if merc.ROOM_VNUM_TEMPLE in instance.instances_by_room:
                    handler_room.get_room_by_vnum(merc.ROOM_VNUM_TEMPLE).put(ch)
            else:
                original.put(ch)
            ch.on = on
            break


api.register("at", do_at, pos=merc.POS_DEAD, level=merc.L6, log=merc.LOG_NORMAL, show=1)
