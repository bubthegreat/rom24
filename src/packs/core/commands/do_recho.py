from __future__ import annotations

import logging
from typing import TYPE_CHECKING, cast

from rom24 import api, merc, nanny
from rom24.miniboa import terminal

if TYPE_CHECKING:
    from rom24.living import Living

logger = logging.getLogger(__name__)


def do_recho(ctx: api.CommandCtx) -> None:
    """Stock act_wiz.c do_recho: send text to everyone in the caller's room. One of equal or higher trust
    sees 'local> ' first."""
    ch = ctx.ch
    argument = ctx.arg
    if not argument:
        ch.send("Local echo what?\n")
        return
    for d in merc.descriptor_list:
        if (
            d.is_connected(nanny.con_playing) and cast("Living", d.character).in_room == ch.in_room
        ):  # Living: the con_playing test on the line (a playing descriptor holds its character; a nanny CharDummy lasts only until the password)
            if (
                cast("Living", d.character).trust >= ch.trust
            ):  # Living: the con_playing test above (a playing descriptor holds its character; a nanny CharDummy lasts only until the password)
                d.send("local> ")
            # Stock act_wiz.c 699 sends the text as typed.
            d.send(terminal.as_typed(argument) + "\n")

    return


api.register("echo", do_recho, pos=merc.POS_DEAD, level=merc.L6, log=merc.LOG_ALWAYS, show=1)
