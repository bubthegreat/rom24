from __future__ import annotations

import logging
from typing import TYPE_CHECKING, cast

from rom24 import api, fight, game_utils, handler_game, instance, merc

if TYPE_CHECKING:
    from rom24.handler_pc import Pc
    from rom24.handler_room import Room

logger = logging.getLogger(__name__)


def do_goto(ctx: api.CommandCtx) -> None:
    """Stock act_wiz.c do_goto: move an immortal to a room, mob or object.
    Shows the bamfout and bamfin lines to those whose trust allows. A private room can refuse."""
    ch = ctx.ch
    argument = ctx.arg
    if not argument:
        ch.send("Goto where?\n")
        return
    location = game_utils.find_location(ch, argument)
    if not location:
        ch.send("No such location.\n")
        return
    count = len(location.people)
    if (
        not ch.is_room_owner(location)
        and location.is_private()
        and (count > 1 or ch.trust < merc.MAX_LEVEL)
    ):
        ch.send("That room is private right now.\n")
        return
    if ch.fighting:
        fight.stop_fighting(ch, True)
    for rch_id in ch.in_room.people[:]:  # ty: ignore[missing-union-attribute] a character in no room raises AttributeError here, as before: stock do_goto (act_wiz.c 950) walks the NULL in_room's people
        rch = instance.characters[rch_id]
        if rch.trust >= ch.invis_level:
            # Stock act_wiz.c tests ch->pcdata != NULL: a PC's own bamfout,
            # never an NPC's (NPCs have no pcdata). ch.is_npc() was inverted.
            if not ch.is_npc() and cast("Pc", ch).bamfout:  # Pc: not is_npc() on the line (see Living.is_npc)
                handler_game.act("$t", ch, cast("Pc", ch).bamfout, rch, merc.TO_VICT)  # Pc: the not is_npc() test above (see Living.is_npc)
            else:
                handler_game.act(
                    "$n leaves in a swirling mist.", ch, None, rch, merc.TO_VICT
                )
    location.put(cast("Room", ch.in_room).get(ch))  # Room: the loop above read ch.in_room's people, which raises AttributeError for None

    for rch_id in cast("Room", ch.in_room).people[:]:  # Room: location.put above put ch in location
        rch = instance.characters[rch_id]
        if rch.trust >= ch.invis_level:
            if not ch.is_npc() and cast("Pc", ch).bamfin:  # Pc: not is_npc() on the line (see Living.is_npc)
                handler_game.act("$t", ch, cast("Pc", ch).bamfin, rch, merc.TO_VICT)  # Pc: the not is_npc() test above (see Living.is_npc)
            else:
                handler_game.act(
                    "$n appears in a swirling mist.", ch, None, rch, merc.TO_VICT
                )
    ch.do_look("auto")
    return


api.register("goto", do_goto, pos=merc.POS_DEAD, level=merc.L8, log=merc.LOG_NORMAL, show=1)
