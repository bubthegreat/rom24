from __future__ import annotations

import logging

from rom24 import api, handler_game, merc
from rom24.flags import CommFlag

logger = logging.getLogger(__name__)


def do_protect(ctx: api.CommandCtx) -> None:
    """Stock act_wiz.c do_protect: toggle a character's immunity to snoop."""
    ch = ctx.ch
    argument = ctx.arg
    if not argument:
        ch.send("Protect whom from snooping?\n")
        return
    victim = ch.get_char_world(argument)
    if not victim:
        ch.send("You can't find them.\n")
        return
    if victim.comm & CommFlag.SNOOP_PROOF:
        handler_game.act(
            "$N is no longer snoop-proof.",
            ch,
            None,
            victim,
            merc.TO_CHAR,
            merc.POS_DEAD,
        )
        victim.send("Your snoop-proofing was just removed.\n")
        victim.comm &= ~CommFlag.SNOOP_PROOF
    else:
        handler_game.act(
            "$N is now snoop-proof.", ch, None, victim, merc.TO_CHAR, merc.POS_DEAD
        )
        victim.send("You are now immune to snooping.\n")
        victim.comm |= CommFlag.SNOOP_PROOF


api.register("protect", do_protect, pos=merc.POS_DEAD, level=merc.L1, log=merc.LOG_ALWAYS, show=1)
