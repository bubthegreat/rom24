import logging

logger = logging.getLogger(__name__)

from rom24 import merc
from rom24 import interp
from rom24 import api
from rom24 import game_utils
from rom24.miniboa import terminal


def do_bamfout(ctx):
    ch = ctx.ch
    argument = ctx.arg
    if not ch.is_npc():
        # Stock act_wiz.c 472: smash_tilde(argument).
        argument = game_utils.smash_tilde(argument)
        # Stock act_wiz.c 476 and 490 show the text as typed.
        if not argument:
            ch.send("Your poofout is %s\n" % terminal.as_typed(ch.bamfout))
            return
        if ch.name not in argument:
            ch.send("You must include your name.\n")
            return
        ch.bamfout = argument
        ch.send("Your poofout is now %s\n" % terminal.as_typed(ch.bamfout))
    return

api.register("poofout", do_bamfout, pos=merc.POS_DEAD, level=merc.L8, log=merc.LOG_NORMAL, show=1)
