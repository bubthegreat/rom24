from __future__ import annotations

import logging
from typing import TYPE_CHECKING, cast

from rom24 import api, comm, merc

if TYPE_CHECKING:
    from rom24.handler_pc import Pc

logger = logging.getLogger(__name__)


def do_replay(ctx: api.CommandCtx) -> None:
    """Stock act_comm.c do_replay: show the tells kept for you while you were away, then clear them.
    Players only.
    """
    ch = ctx.ch
    if ch.is_npc():
        ch.send("You can't replay.\n")
        return
    # Stock act_comm.c 258-265: pcdata->buffer is a BUFFER; clear_buf
    # empties it and keeps its size.
    if not cast("Pc", ch).buffer.string:  # Pc: the is_npc() test above returned for a mob (see Living.is_npc)
        ch.send("You have no tells to replay.\n")
        return
    comm.page_to_char(
        cast("Pc", ch).buffer.string, ch
    )  # Pc: the is_npc() test above returned for a mob (see Living.is_npc)
    cast("Pc", ch).buffer.clear()  # Pc: the is_npc() test above returned for a mob (see Living.is_npc)


api.register("replay", do_replay, pos=merc.POS_SLEEPING, level=0, log=merc.LOG_NORMAL, show=1)
