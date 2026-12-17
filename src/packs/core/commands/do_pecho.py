from __future__ import annotations

import logging

from rom24 import api, game_utils, merc
from rom24.miniboa import terminal

logger = logging.getLogger(__name__)


def do_pecho(ctx: api.CommandCtx) -> None:
    """Stock act_wiz.c do_pecho: send text to one character anywhere in the world.
    The target sees a 'personal> ' tag when its trust is at least the sender's."""
    ch = ctx.ch
    argument = ctx.arg
    argument, arg = game_utils.read_word(argument)
    if not argument or not arg:
        ch.send("Personal echo what?\n")
        return
    victim = ch.get_char_world(arg)
    if not victim:
        ch.send("Target not found.\n")
        return
    if victim.trust >= ch.trust != merc.MAX_LEVEL:
        victim.send("personal> ")

    # Stock act_wiz.c 753 and 756 send the text as typed.
    argument = terminal.as_typed(argument.strip())
    victim.send(argument)
    victim.send("\n")
    ch.send("personal> ")
    ch.send(argument)
    ch.send("\n")


api.register("pecho", do_pecho, pos=merc.POS_DEAD, level=merc.L4, log=merc.LOG_ALWAYS, show=1)
