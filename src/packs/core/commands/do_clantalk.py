from __future__ import annotations

import logging

logger = logging.getLogger(__name__)

from rom24 import merc
from rom24 import interp
from rom24 import api
from rom24 import channels
from rom24 import hooks
from rom24.miniboa import terminal
from rom24.flags import CommFlag


# clan channels
def do_clantalk(ctx: api.CommandCtx) -> None:
    ch = ctx.ch
    argument = ctx.arg
    if not ch.is_clan() or ch.clan.independent:
        ch.send("You aren't in a clan.\n")
        return
    if not argument:
        if ch.comm & CommFlag.NOCLAN:
            ch.send("Clan channel is now ON\n")
            ch.comm &= ~CommFlag.NOCLAN
        else:
            ch.send("Clan channel is now OFF\n")
            ch.comm |= CommFlag.NOCLAN
        return
    if ch.comm & CommFlag.NOCHANNELS:
        ch.send("The gods have revoked your channel priviliges.\n")
        return
    said = channels.words(ch, argument, "clan")
    if said is None:
        return
    ch.comm &= ~CommFlag.NOCLAN

    ch.send("You clan '%s'\n" % terminal.as_typed(said))
    for listener, _player in channels.listeners(ch):
        if ch.is_same_clan(listener) and not listener.comm & (CommFlag.NOCLAN | CommFlag.QUIET):
            channels.hear(ch, listener, said, "$n clans '$t'", "clan", merc.POS_DEAD)
    hooks.spoke(ch, said, "clan")


api.register("clan", do_clantalk, pos=merc.POS_SLEEPING, level=0, log=merc.LOG_NORMAL, show=1)
