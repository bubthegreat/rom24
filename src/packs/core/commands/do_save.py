from __future__ import annotations

import logging
from typing import TYPE_CHECKING, cast

from rom24 import api, merc, state_checks

if TYPE_CHECKING:
    from rom24.handler_pc import Pc

logger = logging.getLogger(__name__)


def do_save(ctx: api.CommandCtx) -> None:
    """Stock act_comm.c do_save: write the player file now. Costs lag. Players only."""
    ch = ctx.ch
    if ch.is_npc():
        return
    # Stock act_comm.c do_save: save_char_obj every time.
    cast("Pc", ch).save(force=True)  # Pc: the is_npc() test above returned for a mob (see Living.is_npc)
    ch.send("Saving. Remember that ROM has automatic saving now.\n")
    state_checks.WAIT_STATE(ch, 4 * merc.PULSE_VIOLENCE, "save")
    return


api.register("save", do_save, pos=merc.POS_DEAD, level=0, log=merc.LOG_NORMAL, show=1)
