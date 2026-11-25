from __future__ import annotations

import logging
from typing import TYPE_CHECKING, cast

logger = logging.getLogger(__name__)

from rom24 import merc
from rom24 import interp
from rom24 import api
from rom24 import nanny
from rom24 import handler_ch
from rom24 import handler_game
from rom24.miniboa import terminal

if TYPE_CHECKING:
    from rom24.living import Living


# RT chat replaced with ROM gossip
def do_gossip(ctx: api.CommandCtx) -> None:
    ch = ctx.ch
    argument = ctx.arg
    if not argument:
        if ch.comm.is_set(merc.COMM_NOGOSSIP):
            ch.send("Gossip channel is now ON.\n")
            ch.comm.rem_bit(merc.COMM_NOGOSSIP)
        else:
            ch.send("Gossip channel is now OFF.\n")
            ch.comm.set_bit(merc.COMM_NOGOSSIP)
    else:  # gossip message sent, turn gossip on if it isn't already
        if ch.comm.is_set(merc.COMM_QUIET):
            ch.send("You must turn off quiet mode first.\n")
            return
        if ch.comm.is_set(merc.COMM_NOCHANNELS):
            ch.send("The gods have revoked your channel priviliges.\n")
            return
        ch.comm.rem_bit(merc.COMM_NOGOSSIP)
        ch.send("You gossip '%s'\n" % terminal.as_typed(argument))
        for d in merc.descriptor_list:
            victim = handler_ch.CH(d)
            if (
                d.is_connected(nanny.con_playing)
                and d.character != ch
                and not cast("Living", victim).comm.is_set(merc.COMM_NOGOSSIP)  # Living: a playing descriptor (is_connected(con_playing) comes first) holds its character; handler_ch.CH gives None or a nanny CharDummy only before then
                and not cast("Living", victim).comm.is_set(merc.COMM_QUIET)  # Living: a playing descriptor (is_connected(con_playing) comes first) holds its character; handler_ch.CH gives None or a nanny CharDummy only before then
            ):
                handler_game.act(
                    "$n gossips '$t'",
                    ch,
                    argument,
                    cast("Living", d.character),  # Living: the con_playing test above (a playing descriptor holds its character)
                    merc.TO_VICT,
                    merc.POS_SLEEPING,
                )


api.register(".", do_gossip, pos=merc.POS_SLEEPING, level=0, log=merc.LOG_NORMAL, show=0)
api.register("gossip", do_gossip, pos=merc.POS_SLEEPING, level=0, log=merc.LOG_NORMAL, show=1)
