from __future__ import annotations

import logging
from typing import TYPE_CHECKING, cast

logger = logging.getLogger(__name__)

from rom24 import merc
from rom24 import interp
from rom24 import api
from rom24.flags import CommFlag

if TYPE_CHECKING:
    from rom24.handler_npc import Npc
    from rom24.handler_pc import Pc

# RT code to display channel status
def do_channels(ctx: api.CommandCtx) -> None:
    ch = ctx.ch
    argument = ctx.arg
    # lists all channels and their status
    ch.send("   channel     status\n")
    ch.send("---------------------\n")
    ch.send("gossip         ")
    if not ch.comm & CommFlag.NOGOSSIP:
        ch.send("ON\n")
    else:
        ch.send("OFF\n")
    ch.send("auction        ")
    if not ch.comm & CommFlag.NOAUCTION:
        ch.send("ON\n")
    else:
        ch.send("OFF\n")
    ch.send("music          ")
    if not ch.comm & CommFlag.NOMUSIC:
        ch.send("ON\n")
    else:
        ch.send("OFF\n")
    ch.send("Q/A            ")
    if not ch.comm & CommFlag.NOQUESTION:
        ch.send("ON\n")
    else:
        ch.send("OFF\n")
    ch.send("Quote          ")
    if not ch.comm & CommFlag.NOQUOTE:
        ch.send("ON\n")
    else:
        ch.send("OFF\n")
    ch.send("grats          ")
    if not ch.comm & CommFlag.NOGRATS:
        ch.send("ON\n")
    else:
        ch.send("OFF\n")

    if ch.is_immortal():
        ch.send("god channel    ")
        if not ch.comm & CommFlag.NOWIZ:
            ch.send("ON\n")
        else:
            ch.send("OFF\n")
    ch.send("shouts         ")
    if not ch.comm & CommFlag.SHOUTSOFF:
        ch.send("ON\n")
    else:
        ch.send("OFF\n")
    ch.send("tells          ")
    if not ch.comm & CommFlag.DEAF:
        ch.send("ON\n")
    else:
        ch.send("OFF\n")
    ch.send("quiet mode     ")
    if ch.comm & CommFlag.QUIET:
        ch.send("ON\n")
    else:
        ch.send("OFF\n")
    if ch.comm & CommFlag.AFK:
        ch.send("You are AFK.\n")
    if ch.comm & CommFlag.SNOOP_PROOF:
        ch.send("You are immune to snooping.\n")
    if ch.lines != merc.PAGELEN:
        if ch.lines:
            ch.send("You display %d lines of scroll.\n" % (ch.lines + 2))
        else:
            ch.send("Scroll buffering is off.\n")
    if cast("Pc | Npc", ch).prompt:  # Pc | Npc: every Living is one of the two, and both declare prompt
        ch.send("Your current prompt is: %s\n" % cast("Pc | Npc", ch).prompt)  # Pc | Npc: every Living is one of the two, and both declare prompt
    if ch.comm & CommFlag.NOSHOUT:
        ch.send("You cannot shout.\n")
    if ch.comm & CommFlag.NOTELL:
        ch.send("You cannot use tell.\n")
    if ch.comm & CommFlag.NOCHANNELS:
        ch.send("You cannot use channels.\n")
    if ch.comm & CommFlag.NOEMOTE:
        ch.send("You cannot show emotions.\n")

api.register("channels", do_channels, pos=merc.POS_DEAD, level=0, log=merc.LOG_NORMAL, show=1)
