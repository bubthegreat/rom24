import logging

logger = logging.getLogger(__name__)

from rom24 import merc
from rom24 import interp
from rom24 import api
from rom24 import handler_game
from rom24.miniboa import terminal

def do_return(ctx):
    ch = ctx.ch
    argument = ctx.arg
    if not ch.desc:
        return
    if not ch.desc.original:
        ch.send("You aren't switched.\n")
        return
    ch.send("You return to your original body. Type replay to see any missed tells.\n")
    # Stock: every CHAR_DATA has a prompt field (usually NULL on a mob) --
    # ch is the switched-into mob here, which the port never gives a
    # `.prompt` attribute unless do_switch copied one onto it.
    if getattr(ch, "prompt", None):
        ch.prompt = ""
    handler_game.wiznet(
        # Stock act_wiz.c 2271: the short description as typed.
        "$N returns from %s." % terminal.as_typed(ch.short_descr),
        ch.desc.original,
        None,
        merc.WIZ_SWITCHES,
        merc.WIZ_SECURE,
        ch.trust,
    )
    d = ch.desc
    original = d.original
    d.character = original
    d.original = None
    original.desc = d
    ch.desc = None
    # Link-dead convention (Task 15): the released mob has no desc, so it
    # drops output through the no-op Living.send; the original regains the
    # descriptor's send so output reaches it again.
    vars(ch).pop("send", None)
    original.send = d.send
    return


api.register("return", do_return, pos=merc.POS_DEAD, level=merc.L6, log=merc.LOG_NORMAL, show=1)
