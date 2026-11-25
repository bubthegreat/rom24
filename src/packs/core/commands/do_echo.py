from __future__ import annotations

import logging
from typing import TYPE_CHECKING, cast

logger = logging.getLogger(__name__)

from rom24 import merc
from rom24 import interp
from rom24 import nanny
from rom24 import api
from rom24.miniboa import terminal

if TYPE_CHECKING:
    from rom24.living import Living


def do_echo(ctx: api.CommandCtx) -> None:
    ch = ctx.ch
    argument = ctx.arg
    if not argument:
        ch.send("Global echo what?\n")
        return
    # Stock act_wiz.c 671 sends the text as typed.
    for d in merc.descriptor_list:
        if d.is_connected(nanny.con_playing):
            if cast("Living", d.character).trust >= ch.trust:  # Living: the con_playing test above (a playing descriptor holds its character; a nanny CharDummy lasts only until the password)
                d.send("global> ")
            d.send(terminal.as_typed(argument) + "\n")
    return


api.register("gecho", do_echo, pos=merc.POS_DEAD, level=merc.L4, log=merc.LOG_ALWAYS, show=1)
