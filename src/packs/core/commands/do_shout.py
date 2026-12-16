from __future__ import annotations

import logging
from typing import TYPE_CHECKING, cast


logger = logging.getLogger(__name__)

from rom24 import api
from rom24 import merc
from rom24 import interp
from rom24 import nanny
from rom24 import handler_ch
from rom24 import handler_game
from rom24 import state_checks
from rom24.flags import CommFlag

if TYPE_CHECKING:
    from rom24.living import Living


def do_shout(ctx: api.CommandCtx) -> None:
    ch = ctx.ch
    argument = ctx.arg
    if not argument:
        if ch.comm & CommFlag.SHOUTSOFF:
            ch.send("You can hear shouts again.\n")
            ch.comm &= ~CommFlag.SHOUTSOFF
        else:
            ch.send("You will no longer hear shouts.\n")
            ch.comm |= CommFlag.SHOUTSOFF
        return
    if ch.comm & CommFlag.NOSHOUT:
        ch.send("You can't shout.\n")
        return
    ch.comm &= ~CommFlag.SHOUTSOFF
    state_checks.WAIT_STATE(ch, 12, "shout")
    handler_game.act("You shout '$T'", ch, None, argument, merc.TO_CHAR)
    for d in merc.descriptor_list:
        victim = handler_ch.CH(d)
        if (
            d.is_connected(nanny.con_playing)
            and d.character != ch
            and not cast("Living", victim).comm & CommFlag.SHOUTSOFF  # Living: a playing descriptor (is_connected(con_playing) comes first) holds its character; handler_ch.CH gives None or a nanny CharDummy only before then
            and not cast("Living", victim).comm & CommFlag.QUIET  # Living: a playing descriptor (is_connected(con_playing) comes first) holds its character; handler_ch.CH gives None or a nanny CharDummy only before then
        ):
            handler_game.act("$n shouts '$t'", ch, argument, cast("Living", d.character), merc.TO_VICT)  # Living: the con_playing test above (a playing descriptor holds its character)


api.register("shout", do_shout, pos=merc.POS_RESTING, level=3, log=merc.LOG_NORMAL, show=1)
