from __future__ import annotations

import logging

from rom24 import api, game_utils, handler_pc, merc

logger = logging.getLogger(__name__)


def do_debug(ctx: api.CommandCtx) -> None:
    """Run another command through the interpreter. Refuses a command that starts with 'debug'."""
    ch = ctx.ch
    argument = ctx.arg
    if not argument:
        ch.send(
            "Syntax: debug <command> "
            "<arguments>\n\n   "
            "Safely execute commands and "
            "get valuable debugging "
            "information.\n"
        )
        return
    safety, word = game_utils.read_word(argument)
    if word.startswith("debug"):
        ch.send("Nope.\n")
        return
    handler_pc.Pc.interpret(ch, argument)
    return


api.register("debug", do_debug, pos=merc.POS_DEAD, level=merc.ML, log=merc.LOG_NORMAL, show=1)
