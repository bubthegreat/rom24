"""The battlefield's soldiers, who murder the side they hate (KBK mprog.c
420-454). The paladin is shared (progs/progs2_shared.py)."""

from __future__ import annotations

from typing import TYPE_CHECKING, cast

from rom24 import api

if TYPE_CHECKING:
    from rom24.handler_npc import Npc
    from rom24.living import Living
    from rom24.prog_context import Ctx

SOLDIER, TROLL, GOBLIN = 23100, 23102, 23103


def _murder(ctx: Ctx, hated: bool) -> None:
    """KBK do_murder(mob, ch->name) when the newcomer is of the hated side."""
    if hated:
        api.pack_module("kbk/lib/progs_helpers.py").command(
            cast("Npc", ctx.mob), "murder", cast("Living", ctx.actor).name
        )


@api.on_greet(SOLDIER)
def greet_prog_battlefield_soldier(ctx: Ctx) -> None:
    """KBK mprog.c 420-427: the evil."""
    _murder(ctx, cast("Living", ctx.actor).alignment < 0)


@api.on_greet(TROLL)
def greet_prog_battlefield_troll(ctx: Ctx) -> None:
    """KBK mprog.c 438-445: the good."""
    _murder(ctx, cast("Living", ctx.actor).alignment > 0)


@api.on_greet(GOBLIN)
def greet_prog_battlefield_goblin(ctx: Ctx) -> None:
    """KBK mprog.c 447-454: any not evil."""
    _murder(ctx, cast("Living", ctx.actor).alignment > -1)
