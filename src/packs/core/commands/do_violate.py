from __future__ import annotations

import logging
from typing import TYPE_CHECKING, cast

from rom24 import api, fight, game_utils, handler_game, instance, merc

if TYPE_CHECKING:
    from rom24.handler_pc import Pc
    from rom24.handler_room import Room

logger = logging.getLogger(__name__)


def do_violate(ctx: api.CommandCtx) -> None:
    """Stock act_wiz.c do_violate: go to a private room, which goto will not enter. Others see your poofout
    and poofin.
    """
    ch = ctx.ch
    argument = ctx.arg
    if not argument:
        ch.send("Goto where?\n")
        return
    location = game_utils.find_location(ch, argument)
    if not location:
        ch.send("No such location.\n")
        return
    if not location.is_private():
        ch.send("That room isn't private, use goto.\n")
        return
    if ch.fighting:
        fight.stop_fighting(ch, True)

    for rch_id in ch.in_room.people[:]:  # ty: ignore[missing-union-attribute] a violator in no room raises AttributeError here, as before: stock do_violate (act_wiz.c 1006) walks the NULL in_room's people
        rch = instance.characters[rch_id]
        if rch.trust >= ch.invis_level:
            # Stock act_wiz.c tests ch->pcdata != NULL: a PC's own bamfout,
            # never an NPC's (NPCs have no pcdata). Same fix as do_goto.py.
            if not ch.is_npc() and cast("Pc", ch).bamfout:  # Pc: is_npc() on the line (see Living.is_npc)
                handler_game.act(
                    "$t", ch, cast("Pc", ch).bamfout, rch, merc.TO_VICT
                )  # Pc: not is_npc() above (see Living.is_npc)
            else:
                handler_game.act("$n leaves in a swirling mist.", ch, None, rch, merc.TO_VICT)
    location.put(
        cast("Room", ch.in_room).get(ch)
    )  # Room: the people loop above read ch.in_room, which raises AttributeError for None

    for rch_id in cast("Room", ch.in_room).people[:]:  # Room: location.put above moved ch into location, a Room
        rch = instance.characters[rch_id]
        if rch.trust >= ch.invis_level:
            if not ch.is_npc() and cast("Pc", ch).bamfin:  # Pc: is_npc() on the line (see Living.is_npc)
                handler_game.act(
                    "$t", ch, cast("Pc", ch).bamfin, rch, merc.TO_VICT
                )  # Pc: not is_npc() above (see Living.is_npc)
            else:
                handler_game.act("$n appears in a swirling mist.", ch, None, rch, merc.TO_VICT)
    ch.do_look("auto")
    return


api.register("violate", do_violate, pos=merc.POS_DEAD, level=merc.ML, log=merc.LOG_ALWAYS, show=1)
