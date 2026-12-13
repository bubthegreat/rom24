"""The glade's progs: what its mobs and objects do when something happens near
them. Each is a function with the decorator of its trigger (rom24.api: on_greet,
on_speech, on_give, on_death, on_random, on_entry, on_wear, ...) and the vnum
of its mob, object or room."""

from __future__ import annotations

from typing import TYPE_CHECKING

from rom24 import api

if TYPE_CHECKING:
    from rom24.prog_context import Ctx

SPRITE = 60000


@api.on_greet(SPRITE)
def greet(ctx: Ctx) -> None:
    """Someone comes to the pool: the sprite says hello."""
    if ctx.actor is not None and not ctx.actor.is_npc():
        ctx.say("Welcome to the glade, %s." % ctx.actor.name)
