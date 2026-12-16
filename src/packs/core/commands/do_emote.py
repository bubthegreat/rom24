from __future__ import annotations

import logging

from rom24 import api, channels, hooks, merc
from rom24.flags import CommFlag

logger = logging.getLogger(__name__)


def do_emote(ctx: api.CommandCtx) -> None:
    """Stock act_comm.c do_emote: show an action to the room as "$n text". Refused with the noemote flag."""
    ch = ctx.ch
    argument = ctx.arg
    if not ch.is_npc() and ch.comm & CommFlag.NOEMOTE:
        ch.send("You can't show your emotions.\n")
        return
    if not argument:
        ch.send("Emote what?\n")
        return
    said = channels.words(ch, argument, "emote")
    if said is not None:
        channels.in_room(ch, said, "$n $t", "$n $T", "emote")
        hooks.spoke(ch, said, "emote")


api.register("emote", do_emote, pos=merc.POS_RESTING, level=0, log=merc.LOG_NORMAL, show=1)
api.register(",", do_emote, pos=merc.POS_RESTING, level=0, log=merc.LOG_NORMAL, show=0)
