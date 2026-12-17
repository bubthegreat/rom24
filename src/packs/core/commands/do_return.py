from __future__ import annotations

import logging
from typing import TYPE_CHECKING, cast

from rom24 import api, handler_game, merc
from rom24.flags import WizFlag
from rom24.miniboa import terminal

if TYPE_CHECKING:
    from rom24.handler_npc import Npc
    from rom24.handler_pc import Pc
    from rom24.living import Living

logger = logging.getLogger(__name__)


def do_return(ctx: api.CommandCtx) -> None:
    """Stock act_wiz.c do_return: leave a mob you switched into and go back to your own body. Tells wiznet."""
    ch = ctx.ch
    if not ch.desc:
        return
    if not ch.desc.original:
        ch.send("You aren't switched.\n")
        return
    ch.send("You return to your original body. Type replay to see any missed tells.\n")
    # Stock: every CHAR_DATA has a prompt field (usually NULL on a mob) --
    # ch is the switched-into mob here, which the port never gives a
    # `.prompt` attribute unless do_switch copied one onto it.
    if getattr(ch, "prompt", None):
        cast(
            "Pc | Npc", ch
        ).prompt = ""  # Pc | Npc: every Living is a Pc or an Npc (the only two subclasses), and both declare prompt
    handler_game.wiznet(
        # Stock act_wiz.c 2271: the short description as typed.
        "$N returns from %s." % terminal.as_typed(ch.short_descr),
        ch.desc.original,
        None,
        WizFlag.SWITCHES,
        WizFlag.SECURE,
        ch.trust,
    )
    d = ch.desc
    original = cast(
        "Living", d.original
    )  # Living: the `not ch.desc.original` test above returned when ch is not switched, and d is ch.desc
    d.character = original
    d.original = None
    original.desc = d
    ch.desc = None
    # Link-dead convention (Task 15): the released mob has no desc, so it
    # drops output through the no-op Living.send; the original regains the
    # descriptor's send so output reaches it again.
    vars(ch).pop("send", None)
    original.send = d.send  # ty: ignore[invalid-assignment] the original regains its connection's output (comm.check_reconnect does the same); the two send methods differ only in their parameter's name
    return


api.register("return", do_return, pos=merc.POS_DEAD, level=merc.L6, log=merc.LOG_NORMAL, show=1)
