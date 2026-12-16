from __future__ import annotations

import logging

from rom24 import api, merc
from rom24.miniboa import terminal

logger = logging.getLogger(__name__)


def do_prefix(ctx: api.CommandCtx) -> None:
    """Stock act_wiz.c do_prefix: set the text put before each command you type, or clear it with no text."""
    ch = ctx.ch
    argument = ctx.arg
    # Stock new_char (recycle.c 320) gives every character, a mob too, an
    # empty prefix. The port's Npc has no prefix until one is set.
    prefix = getattr(ch, "prefix", "")
    if not argument:
        if not prefix:
            ch.send("You have no prefix to clear.\n")
            return
        ch.send("Prefix removed.\n")
        ch.prefix = ""  # ty: ignore[missing-attribute] Pc declares prefix; an Npc (an immortal switched into a mob) has none until this line sets one (the getattr above reads it with a default; stock new_char gives every character one, recycle.c 320)
        return
    # Stock act_wiz.c 4369 and 4374 show the prefix as typed.
    if prefix:
        ch.send("Prefix changed to %s.\n" % terminal.as_typed(argument))
        ch.prefix = ""  # ty: ignore[missing-attribute] Pc declares prefix; an Npc (an immortal switched into a mob) has none until this line sets one (the getattr above reads it with a default; stock new_char gives every character one, recycle.c 320)
    else:
        ch.send("Prefix set to %s.\n" % terminal.as_typed(argument))
    ch.prefix = argument  # ty: ignore[missing-attribute] Pc declares prefix; an Npc (an immortal switched into a mob) has none until this line sets one (the getattr above reads it with a default; stock new_char gives every character one, recycle.c 320)


def do_prefi(ctx: api.CommandCtx) -> None:
    """Stock act_wiz.c do_prefi: refuse the short form, so prefix must be typed in full."""
    ch = ctx.ch
    ch.send("You cannot abbreviate the prefix command.\n")
    return


api.register("prefix", do_prefix, pos=merc.POS_DEAD, level=merc.IM, log=merc.LOG_NORMAL, show=1)
api.register("prefi", do_prefi, pos=merc.POS_DEAD, level=merc.IM, log=merc.LOG_NORMAL, show=0)
