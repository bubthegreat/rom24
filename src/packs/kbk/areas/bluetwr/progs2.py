"""The blue tower's crystal tiara and ring of wizardry (KBK iprog.c)."""

from __future__ import annotations

from typing import TYPE_CHECKING, cast

from rom24 import api, handler_game, merc

if TYPE_CHECKING:
    from rom24.living import Living
    from rom24.prog_context import Ctx

TIARA, RING = 23231, 23238


def _say(ctx: Ctx, room: str, you: str) -> None:
    """KBK act(room, ch, 0, 0, TO_ROOM), then send_to_char(you, ch)."""
    ch = cast("Living", ctx.actor)
    handler_game.act(room, ch, None, None, merc.TO_ROOM)
    ch.send(you + "\n")


@api.on_wear(TIARA)
def wear_prog_crystal_tiara(ctx: Ctx) -> None:
    """KBK iprog.c 531-535."""
    _say(ctx, "$n is surrounded by a blue aura.", "You are surrounded by a blue aura.")


@api.on_remove(TIARA)
def remove_prog_crystal_tiara(ctx: Ctx) -> None:
    """KBK iprog.c 537-541."""
    _say(ctx, "The blue aura around $n fades.", "The blue aura around you fades.")


@api.on_wear(RING)
def wear_prog_ring_wizardry(ctx: Ctx) -> None:
    """KBK iprog.c 570-574 (its words, "with to", are KBK's)."""
    _say(ctx, "$n looks more attuned with to forces of magic.", "You attuned to the forces of magic.")


@api.on_remove(RING)
def remove_prog_ring_wizardry(ctx: Ctx) -> None:
    """KBK iprog.c 576-580."""
    _say(ctx, "$n looks less attuned with to forces of magic.", "You feel less attuned to the forces of magic.")
