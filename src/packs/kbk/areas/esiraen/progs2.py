"""The rune-covered dagger (KBK iprog.c 3962-3970)."""

from __future__ import annotations

from typing import TYPE_CHECKING, cast

from rom24 import api

if TYPE_CHECKING:
    from rom24.living import Living
    from rom24.prog_context import Ctx

RUNE_DAGGER = 27500


@api.on_wear(RUNE_DAGGER)
def wear_prog_rune_dagger(ctx: Ctx) -> None:
    """KBK iprog.c 3962-3965."""
    cast("Living", ctx.actor).send("You feel the power of your magic strengthen.\n")


@api.on_remove(RUNE_DAGGER)
def remove_prog_rune_dagger(ctx: Ctx) -> None:
    """KBK iprog.c 3967-3970."""
    cast("Living", ctx.actor).send("Your feeling of mental fortitude fades away.\n")
