from __future__ import annotations

import logging

logger = logging.getLogger(__name__)

from rom24 import api
from rom24 import merc
from rom24 import interp
from rom24 import game_utils


def do_pardon(ctx: api.CommandCtx) -> None:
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
        if victim.act.is_set(merc.PLR_KILLER):
            victim.act.rem_bit(merc.PLR_KILLER)
            ch.send("Killer flag removed.\n")
            victim.send("You are no longer a KILLER.\n")
        return
    if arg2 == "thief":
        if victim.act.is_set(merc.PLR_THIEF):
            victim.act.rem_bit(merc.PLR_THIEF)
            ch.send("Thief flag removed.\n")
            victim.send("You are no longer a THIEF.\n")
        return
    ch.send("Syntax: pardon <character> <killer|thief>.\n")
    return


api.register("pardon", do_pardon, pos=merc.POS_DEAD, level=merc.L3, log=merc.LOG_ALWAYS, show=1)
