"""ctx-style pilot: the say command.

Demonstrates output (act) plus the ctx.engine escape hatch (prog firing +
room-people iteration are not yet first-class ctx helpers).
"""
from __future__ import annotations

from typing import TYPE_CHECKING, cast

from rom24 import api

if TYPE_CHECKING:
    from rom24.handler_npc import Npc


@api.command("say", pos=api.POS_RESTING, level=0, aliases=("'",))
def do_say(ctx: api.CommandCtx) -> None:
    if not ctx.arg:
        ctx.send("Say what?")
        return

    ctx.act("$n says '$T'", None, ctx.arg, to=api.TO_ROOM)
    ctx.act("You say '$T'", None, ctx.arg, to=api.TO_CHAR)

    # Fire speech progs for each mob that heard it (escape hatch).
    room = ctx.room
    if room is not None:
        for vch_id in room.people[:]:
            vch = ctx.engine.instance.characters.get(vch_id)
            if vch is not None and vch is not ctx.ch and vch.is_npc():
                ctx.engine.prog_triggers.fire_speech(cast("Npc", vch), ctx.ch, ctx.arg, room)  # Npc: is_npc() above (see Living.is_npc)
        for number in (*ctx.ch.inventory, *room.items):
            item = ctx.engine.instance.items.get(number)
            if item is not None:
                ctx.engine.prog_triggers.fire_object("speech", item, ctx.ch, ctx.arg)
