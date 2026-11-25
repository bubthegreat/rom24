from __future__ import annotations

import logging
from typing import TYPE_CHECKING, cast

logger = logging.getLogger(__name__)

from rom24 import merc
from rom24 import interp
from rom24 import api
from rom24 import nanny
from rom24 import state_checks
from rom24 import handler_game

if TYPE_CHECKING:
    from rom24.living import Living


def do_immtalk(ctx: api.CommandCtx) -> None:
    ch = ctx.ch
    argument = ctx.arg
    if not argument:
        if ch.comm.is_set(merc.COMM_NOWIZ):
            ch.send("Immortal channel is now ON\n")
            ch.comm.rem_bit(merc.COMM_NOWIZ)
        else:
            ch.send("Immortal channel is now OFF\n")
            ch.comm.set_bit(merc.COMM_NOWIZ)
        return

    ch.comm.rem_bit(merc.COMM_NOWIZ)
    handler_game.act("$n: $t", ch, argument, None, merc.TO_CHAR, merc.POS_DEAD)
    for d in merc.descriptor_list:
        if (
            d.is_connected(nanny.con_playing)
            and state_checks.IS_IMMORTAL(cast("Living", d.character))  # Living: the con_playing test above (a playing descriptor holds its character; a nanny CharDummy lasts only until the password)
            and not state_checks.IS_SET(cast("Living", d.character).comm, merc.COMM_NOWIZ)  # Living: the con_playing test above (a playing descriptor holds its character; a nanny CharDummy lasts only until the password)
        ):
            handler_game.act(
                "$n: $t", ch, argument, cast("Living", d.character), merc.TO_VICT, merc.POS_DEAD  # Living: the con_playing test above (a playing descriptor holds its character; a nanny CharDummy lasts only until the password)
            )


api.register("immtalk", do_immtalk, pos=merc.POS_DEAD, level=merc.IM, log=merc.LOG_NORMAL, show=1)
api.register(":", do_immtalk, pos=merc.POS_DEAD, level=merc.IM, log=merc.LOG_NORMAL, show=0)
