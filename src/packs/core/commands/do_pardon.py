from __future__ import annotations

import logging

from rom24 import api, game_utils, merc
from rom24.flags import PlrFlag

logger = logging.getLogger(__name__)


def do_pardon(ctx: api.CommandCtx) -> None:
    """Stock act_wiz.c do_pardon: remove a player's killer or thief flag. Not on mobs."""
    ch = ctx.ch
    argument = ctx.arg
    argument, arg1 = game_utils.read_word(argument)
    argument, arg2 = game_utils.read_word(argument)
    if not arg1 or not arg2:
        ch.send("Syntax: pardon <character> <killer|thief>.\n")
        return
    victim = ch.get_char_world(arg1)
    if not victim:
        ch.send("They aren't here.\n")
        return
    if victim.is_npc():
        ch.send("Not on NPC's.\n")
        return
    if arg2 == "killer":
        if victim.act & PlrFlag.KILLER:
            victim.act &= ~PlrFlag.KILLER
            ch.send("Killer flag removed.\n")
            victim.send("You are no longer a KILLER.\n")
        return
    if arg2 == "thief":
        if victim.act & PlrFlag.THIEF:
            victim.act &= ~PlrFlag.THIEF
            ch.send("Thief flag removed.\n")
            victim.send("You are no longer a THIEF.\n")
        return
    ch.send("Syntax: pardon <character> <killer|thief>.\n")
    return


api.register("pardon", do_pardon, pos=merc.POS_DEAD, level=merc.L3, log=merc.LOG_ALWAYS, show=1)
