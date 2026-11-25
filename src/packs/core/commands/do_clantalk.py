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
from rom24.miniboa import terminal

if TYPE_CHECKING:
    from rom24.living import Living


# clan channels
def do_clantalk(ctx: api.CommandCtx) -> None:
    ch = ctx.ch
    argument = ctx.arg
    if not ch.is_clan() or ch.clan.independent:
        ch.send("You aren't in a clan.\n")
        return
    if not argument:
        if state_checks.IS_SET(ch.comm, merc.COMM_NOCLAN):
            ch.send("Clan channel is now ON\n")
            ch.comm = state_checks.REMOVE_BIT(ch.comm, merc.COMM_NOCLAN)
        else:
            ch.send("Clan channel is now OFF\n")
            ch.comm = state_checks.SET_BIT(ch.comm, merc.COMM_NOCLAN)
        return
    if state_checks.IS_SET(ch.comm, merc.COMM_NOCHANNELS):
        ch.send("The gods have revoked your channel priviliges.\n")
        return
    ch.comm = state_checks.REMOVE_BIT(ch.comm, merc.COMM_NOCLAN)

    ch.send("You clan '%s'\n" % terminal.as_typed(argument))
    for d in merc.descriptor_list:
        if (
            d.is_connected(nanny.con_playing)
            and d.character != ch
            and ch.is_same_clan(cast("Living", d.character))  # Living: the con_playing test above (a playing descriptor holds its character; a nanny CharDummy lasts only until the password)
            and not state_checks.IS_SET(cast("Living", d.character).comm, merc.COMM_NOCLAN)  # Living: the con_playing test above (a playing descriptor holds its character; a nanny CharDummy lasts only until the password)
            and not state_checks.IS_SET(cast("Living", d.character).comm, merc.COMM_QUIET)  # Living: the con_playing test above (a playing descriptor holds its character; a nanny CharDummy lasts only until the password)
        ):
            # merc has no `act` function -- it lives in handler_game and
            # always has (this crashed with AttributeError whenever another
            # clan member was online to receive the message).
            handler_game.act(
                "$n clans '$t'", ch, argument, cast("Living", d.character), merc.TO_VICT, merc.POS_DEAD  # Living: the con_playing test above (a playing descriptor holds its character; a nanny CharDummy lasts only until the password)
            )

api.register("clan", do_clantalk, pos=merc.POS_SLEEPING, level=0, log=merc.LOG_NORMAL, show=1)
