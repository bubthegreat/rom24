import logging

from rom24 import handler_game


logger = logging.getLogger(__name__)

from rom24 import merc
from rom24 import interp
from rom24 import fight
from rom24 import game_utils
from rom24 import instance
from rom24 import api


def do_violate(ctx):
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

    for rch_id in ch.in_room.people[:]:
        rch = instance.characters[rch_id]
        if rch.trust >= ch.invis_level:
            # Stock act_wiz.c tests ch->pcdata != NULL: a PC's own bamfout,
            # never an NPC's (NPCs have no pcdata). Same fix as do_goto.py.
            if not ch.is_npc() and ch.bamfout:
                handler_game.act("$t", ch, ch.bamfout, rch, merc.TO_VICT)
            else:
                handler_game.act(
                    "$n leaves in a swirling mist.", ch, None, rch, merc.TO_VICT
                )
    location.put(ch.in_room.get(ch))

    for rch_id in ch.in_room.people[:]:
        rch = instance.characters[rch_id]
        if rch.trust >= ch.invis_level:
            if not ch.is_npc() and ch.bamfin:
                handler_game.act("$t", ch, ch.bamfin, rch, merc.TO_VICT)
            else:
                handler_game.act(
                    "$n appears in a swirling mist.", ch, None, rch, merc.TO_VICT
                )
    ch.do_look("auto")
    return


api.register("violate", do_violate, pos=merc.POS_DEAD, level=merc.ML, log=merc.LOG_ALWAYS, show=1)
