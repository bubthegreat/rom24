from __future__ import annotations

import logging
from typing import TYPE_CHECKING, cast

from rom24 import api, merc, nanny
from rom24.miniboa import terminal

if TYPE_CHECKING:
    from rom24.handler_room import Room
    from rom24.living import Living

logger = logging.getLogger(__name__)


def do_zecho(ctx: api.CommandCtx) -> None:
    """Stock act_wiz.c do_zecho: send a line to every player in your area. Immortals of your trust or
    higher see a "zone>" tag first.
    """
    ch = ctx.ch
    argument = ctx.arg
    if not argument:
        ch.send("Zone echo what?\n")
        return
    for d in merc.descriptor_list:
        if (
            d.is_connected(nanny.con_playing)
            and cast(
                "Living", d.character
            ).in_room  # Living: the con_playing test above (a playing descriptor holds its character; a nanny CharDummy lasts only until the password)
            and ch.in_room
            and cast("Room", cast("Living", d.character).in_room).area
            == ch.in_room.area  # Living: as above; Room: the in_room test above
        ):
            if cast("Living", d.character).trust >= ch.trust:  # Living: as above
                d.send("zone> ")
            # Stock act_wiz.c 725 sends the text as typed.
            d.send(terminal.as_typed(argument) + "\n")


api.register("zecho", do_zecho, pos=merc.POS_DEAD, level=merc.L4, log=merc.LOG_ALWAYS, show=1)
