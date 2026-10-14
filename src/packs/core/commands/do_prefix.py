import logging

logger = logging.getLogger(__name__)

from rom24 import merc
from rom24 import interp
from rom24 import api
from rom24.miniboa import terminal


def do_prefix(ctx):
    ch = ctx.ch
    argument = ctx.arg
    # Stock new_char (recycle.c 320) gives every character, a mob too, an
    # empty prefix. The port's Npc has no prefix until one is set.
    prefix = getattr(ch, "prefix", "")
    if not argument:
        if not prefix:
            ch.send("You have no prefix to clear.\n")
            return
        ch.send("Prefix removed.\n")
        ch.prefix = ""
        return
    # Stock act_wiz.c 4369 and 4374 show the prefix as typed.
    if prefix:
        ch.send("Prefix changed to %s.\n" % terminal.as_typed(argument))
        ch.prefix = ""
    else:
        ch.send("Prefix set to %s.\n" % terminal.as_typed(argument))
    ch.prefix = argument


def do_prefi(ctx):
    ch = ctx.ch
    argument = ctx.arg
    ch.send("You cannot abbreviate the prefix command.\n")
    return


api.register("prefix", do_prefix, pos=merc.POS_DEAD, level=merc.IM, log=merc.LOG_NORMAL, show=1)
api.register("prefi", do_prefi, pos=merc.POS_DEAD, level=merc.IM, log=merc.LOG_NORMAL, show=0)
