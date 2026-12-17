from __future__ import annotations

import logging

from rom24 import api, game_utils, merc

logger = logging.getLogger(__name__)


# RT to replace the two load commands
def do_load(ctx: api.CommandCtx) -> None:
    """Stock act_wiz.c do_load: send "load mob" to mload and "load obj" to oload. Any other word shows the
    syntax.
    """
    ch = ctx.ch
    argument = ctx.arg
    argument, arg = game_utils.read_word(argument)
    if not arg:
        ch.send("Syntax:\n")
        ch.send("  load mob <vnum>\n")
        ch.send("  load obj <vnum> <level>\n")
        return
    if arg == "mob" or arg == "char":
        ch.do_mload(argument)
        return
    if arg == "obj":
        ch.do_oload(argument)
        return
    # echo syntax
    ch.do_load("")


api.register("load", do_load, pos=merc.POS_DEAD, level=merc.L4, log=merc.LOG_ALWAYS, show=1)
