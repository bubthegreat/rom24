"""The tower's etched dragonscale pendant (KBK iprog.c 696-708). Its black
hammer pendant heals as others do (progs/progs2_shared.py)."""

from __future__ import annotations

from types import ModuleType
from typing import TYPE_CHECKING, cast

from rom24 import api, game_utils, handler_game, merc

if TYPE_CHECKING:
    from rom24.handler_item import Items
    from rom24.living import Living
    from rom24.prog_context import Ctx

PENDANT = 11453


def _kbk() -> ModuleType:
    return api.pack_module("kbk/lib/progs_helpers.py")


@api.on_fight(obj=PENDANT)
def fight_prog_etched_pendant(ctx: Ctx) -> None:
    """KBK iprog.c 696-708."""
    ch, obj = cast("Living", ctx.actor), cast("Items", ctx.obj)
    if not _kbk().is_worn(obj):
        return
    if api.pack_module("kbk/lib/progs2_helpers.py").cabal(ch) == "rager":
        return
    if game_utils.number_percent() > 94:
        handler_game.act("$p writhes upon your chest.", ch, obj, None, merc.TO_CHAR)
        handler_game.act("$p writhes upon $n's chest.", ch, obj, None, merc.TO_ROOM)
        ch.hit = min(ch.hit + 100, ch.max_hit)
