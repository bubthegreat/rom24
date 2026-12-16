from __future__ import annotations

import logging

from rom24 import api, game_utils, handler_game, merc
from rom24.flags import CommFlag, WizFlag

logger = logging.getLogger(__name__)


def do_notell(ctx: api.CommandCtx) -> None:
    """Stock act_wiz.c do_notell: toggle a character's ability to tell. Needs more trust than the target."""
    ch = ctx.ch
    argument = ctx.arg
    argument, arg = game_utils.read_word(argument)
    if not arg:
        ch.send("Notell whom?")
        return
    victim = ch.get_char_world(arg)
    if not victim:
        ch.send("They aren't here.\n")
        return
    if victim.trust >= ch.trust:
        ch.send("You failed.\n")
        return
    if victim.comm & CommFlag.NOTELL:
        victim.comm &= ~CommFlag.NOTELL
        victim.send("You can tell again.\n")
        ch.send("NOTELL removed.\n")
        handler_game.wiznet(
            "$N restores tells to %s." % victim.name,
            ch,
            None,
            WizFlag.PENALTIES,
            WizFlag.SECURE,
            0,
        )
    else:
        victim.comm |= CommFlag.NOTELL
        victim.send("You can't tell!\n")
        ch.send("NOTELL set.\n")
        handler_game.wiznet(
            "$N revokes %s's tells." % victim.name,
            ch,
            None,
            WizFlag.PENALTIES,
            WizFlag.SECURE,
            0,
        )
    return


api.register("notell", do_notell, pos=merc.POS_DEAD, level=merc.L5, log=merc.LOG_ALWAYS, show=1)
