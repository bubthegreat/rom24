"""An example command: `hello` greets the one who types it, and the room sees
a wave. A command file imports only rom24.api (and what it needs to type)."""

from __future__ import annotations

from rom24 import api


@api.command("hello", pos=api.POS_RESTING)
def do_hello(ctx: api.CommandCtx) -> None:
    """Greet the one who typed it (or "everyone" when there is no name), and wave to the room."""
    who = ctx.rest.strip() or "everyone"
    ctx.send("Hello, %s! This is the __PACK__ pack." % who)
    ctx.to_room("$n waves hello.")
