import logging

logger = logging.getLogger(__name__)

from rom24 import merc
from rom24 import interp
from rom24 import api
from rom24 import nanny
from rom24.miniboa import terminal


def do_recho(ctx):
    ch = ctx.ch
    argument = ctx.arg
    if not argument:
        ch.send("Local echo what?\n")
        return
    for d in merc.descriptor_list:
        if d.is_connected(nanny.con_playing) and d.character.in_room == ch.in_room:  # ty: ignore[missing-union-attribute] a playing descriptor (con_playing, checked above) has a character, never a CharDummy (it lasts only until the password); a None raises AttributeError, as before
            if d.character.trust >= ch.trust:  # ty: ignore[missing-union-attribute] a playing descriptor (con_playing, checked above) has a character, never a CharDummy (it lasts only until the password); a None raises AttributeError, as before
                d.send("local> ")
            # Stock act_wiz.c 699 sends the text as typed.
            d.send(terminal.as_typed(argument) + "\n")

    return


api.register("echo", do_recho, pos=merc.POS_DEAD, level=merc.L6, log=merc.LOG_ALWAYS, show=1)
