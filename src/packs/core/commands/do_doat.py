from __future__ import annotations

import logging
from typing import TYPE_CHECKING, cast

logger = logging.getLogger(__name__)

from rom24 import game_utils
from rom24 import merc
from rom24 import interp
from rom24 import instance
from rom24 import api

if TYPE_CHECKING:
    from rom24.handler_room import Room


def do_at(ctx: api.CommandCtx) -> None:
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
    original.get(ch)  # ty: ignore[missing-union-attribute] a character in no room raises AttributeError here, as before; stock char_from_room (handler.c 1329-1333) logs a bug for a NULL room and returns (backlog)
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
            cast("Room", original).put(ch)  # Room: original.get(ch) above raised AttributeError for None
            ch.on = on
            break


api.register("at", do_at, pos=merc.POS_DEAD, level=merc.L6, log=merc.LOG_NORMAL, show=1)
