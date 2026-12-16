from __future__ import annotations

import logging

from rom24 import api, game_utils, handler_game, merc
from rom24.flags import CommFlag, WizFlag

logger = logging.getLogger(__name__)


def do_noshout(ctx: api.CommandCtx) -> None:
    """Stock act_wiz.c do_noshout: toggle a player's ban from shouting. Not on mobs or an equal or higher trust."""
    ch = ctx.ch
    argument = ctx.arg
    argument, arg = game_utils.read_word(argument)
    if not arg:
        ch.send("Noshout whom?\n")
        return
    victim = ch.get_char_world(arg)
    if not victim:
        ch.send("They aren't here.\n")
        return
    if victim.is_npc():
        ch.send("Not on NPC's.\n")
        return
    if victim.trust >= ch.trust:
        ch.send("You failed.\n")
        return
    if victim.comm & CommFlag.NOSHOUT:
        victim.comm &= ~CommFlag.NOSHOUT
        victim.send("You can shout again.\n")
        ch.send("NOSHOUT removed.\n")
        handler_game.wiznet(
            "$N restores shouts to %s." % victim.name,
            ch,
            None,
            WizFlag.PENALTIES,
            WizFlag.SECURE,
            0,
        )
    else:
        victim.comm |= CommFlag.NOSHOUT
        victim.send("You can't shout!\n")
        ch.send("NOSHOUT set.\n")
        handler_game.wiznet(
            "$N revokes %s's shouts." % victim.name,
            ch,
            None,
            WizFlag.PENALTIES,
            WizFlag.SECURE,
            0,
        )
    return


api.register("noshout", do_noshout, pos=merc.POS_DEAD, level=merc.L5, log=merc.LOG_ALWAYS, show=1)
