from __future__ import annotations

import logging
from typing import TYPE_CHECKING, cast

from rom24 import api, fight, game_utils, handler_game, hooks, merc, nanny

if TYPE_CHECKING:
    from rom24.living import Living

logger = logging.getLogger(__name__)


def do_transfer(ctx: api.CommandCtx) -> None:
    """Stock act_wiz.c do_transfer: send a character, or 'all', to a room. The default is the caller's room.
    A private room refuses unless the caller owns it or has top trust."""
    ch = ctx.ch
    argument = ctx.arg
    argument, arg1 = game_utils.read_word(argument)
    argument, arg2 = game_utils.read_word(argument)
    if not arg1:
        ch.send("Transfer whom (and where)?\n")
        return
    if arg1 == "all":
        for d in merc.descriptor_list:
            if (
                d.is_connected(nanny.con_playing)
                and d.character != ch
                and cast("Living", d.character).in_room  # Living: the con_playing test above (a playing descriptor holds its character; a nanny CharDummy lasts only until the password)
                and ch.can_see(cast("Living", d.character))  # Living: as above
            ):
                # Stock: sprintf(buf,"%s %s",name,arg2);
                # do_function(ch,&do_transfer,buf) -- ONE combined argument
                # string, re-split by the recursive call itself. The old
                # code fed a 1-tuple to a 2-placeholder format (TypeError:
                # not enough arguments for format string) and passed two
                # separate args to a command that takes one.
                ch.do_transfer("%s %s" % (cast("Living", d.character).name, arg2))  # Living: as above
        return
    # Thanks to Grodyn for the optional location parameter.
    if not arg2:
        location = ch.in_room
    else:
        location = game_utils.find_location(ch, arg2)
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
    victim = ch.get_char_world(arg1)
    if not victim:
        ch.send("They aren't here.\n")
        return
    if victim.in_room is None:
        ch.send("They are in limbo.\n")
        return
    if hooks.refused(ch, "transfer", victim):
        return

    if victim.fighting:
        fight.stop_fighting(victim, True)
    handler_game.act(
        "$n disappears in a mushroom cloud.", victim, None, None, merc.TO_ROOM
    )
    victim.in_room.get(victim)
    location.put(victim)  # ty: ignore[missing-union-attribute] location is ch.in_room when no room is named; a transferrer in no room raises AttributeError here, as before; stock char_to_room (act_wiz.c 853, handler.c 1380-1388) logs a bug for the NULL room and puts the victim in the temple (backlog)
    handler_game.act(
        "$n arrives from a puff of smoke.", victim, None, None, merc.TO_ROOM
    )
    if ch != victim:
        handler_game.act("$n has transferred you.", ch, None, victim, merc.TO_VICT)
    victim.do_look("auto")
    ch.send("Ok.\n")


api.register("teleport", do_transfer, pos=merc.POS_DEAD, level=merc.L5, log=merc.LOG_ALWAYS, show=1)
api.register("transfer", do_transfer, pos=merc.POS_DEAD, level=merc.L5, log=merc.LOG_ALWAYS, show=1)
