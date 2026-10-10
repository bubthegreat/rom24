import logging

logger = logging.getLogger(__name__)

from rom24 import merc
from rom24 import interp
from rom24 import game_utils
from rom24 import api


def do_unalias(ctx):
    ch = ctx.ch
    argument = ctx.arg
    if not ch.desc:
        rch = ch
    else:
        rch = ch.desc.original if ch.desc.original else ch

    if rch.is_npc():
        return

    argument, arg = game_utils.read_word(argument)

    if not arg:
        ch.send("Unalias what?\n\r")
        return

    # Stock alias.c 229-251: rch's aliases (the original while switched).
    if arg not in rch.alias:
        ch.send("No alias of that name to remove.\n\r")
        return
    del rch.alias[arg]
    ch.send("Alias removed.\n")
    return


api.register("unalias", do_unalias, pos=merc.POS_DEAD, level=0, log=merc.LOG_NORMAL, show=1)
