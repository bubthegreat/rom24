from __future__ import annotations

import logging
from typing import TYPE_CHECKING, cast

logger = logging.getLogger(__name__)

from rom24 import merc
from rom24 import interp
from rom24 import nanny
from rom24 import handler_game
from rom24 import state_checks
from rom24 import api

if TYPE_CHECKING:
    from rom24.handler_room import Room
    from rom24.living import Living


def do_yell(ctx: api.CommandCtx) -> None:
    ch = ctx.ch
    argument = ctx.arg
    if ch.comm.is_set(merc.COMM_NOSHOUT):
        ch.send("You can't yell.\n")
        return
    if not argument:
        ch.send("Yell what?\n")
        return
    handler_game.act("You yell '$t'", ch, argument, None, merc.TO_CHAR)
    for d in merc.descriptor_list:
        if (
            d.is_connected(nanny.con_playing)
            and d.character != ch
            and cast("Living", d.character).in_room is not None  # Living: the con_playing test above (a playing descriptor holds its character; a nanny CharDummy lasts only until the password)
            and cast("Room", cast("Living", d.character).in_room).area == ch.in_room.area  # ty: ignore[missing-union-attribute] a yeller in no room raises AttributeError here, as before: stock do_yell (act_comm.c 996) reads the NULL in_room's area; Living: as above; Room: the in_room test above
            and not state_checks.IS_SET(cast("Living", d.character).comm, merc.COMM_QUIET)  # Living: as above
        ):
            handler_game.act("$n yells '$t'", ch, argument, cast("Living", d.character), merc.TO_VICT)  # Living: as above


api.register("yell", do_yell, pos=merc.POS_RESTING, level=0, log=merc.LOG_NORMAL, show=1)
