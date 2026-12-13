"""The statue of the deathwalk dragon (KBK iprog.c 825-864)."""

from __future__ import annotations

from types import ModuleType
from typing import TYPE_CHECKING, cast

from rom24 import api, game_utils, handler_game, merc

if TYPE_CHECKING:
    from rom24.handler_item import Items
    from rom24.living import Living
    from rom24.prog_context import Ctx

STATUE = 7667
DAM_REDUX_SANC = 50  # KBK magic.h 425


def _kbk() -> ModuleType:
    return api.pack_module("kbk/lib/progs_helpers.py")


def _affect(ch: Living, sn: str, **fields: object) -> None:
    """KBK init_affect and affect_to_char (lib/progs2_helpers.py affect)."""
    api.pack_module("kbk/lib/progs2_helpers.py").affect(ch, sn, **fields)


@api.on_invoke(STATUE)
def invoke_prog_deathwalk_statue(ctx: Ctx) -> None:
    """KBK iprog.c 825-864: `invoke statue protection` gives sanctuary; a
    quarter of the time the statue breaks."""
    ch, obj = cast("Living", ctx.actor), cast("Items", ctx.obj)
    if not _kbk().is_worn(obj) or ctx.arg.lower() != "protection" or ch.is_affected(api.AffectFlag.SANCTUARY):
        ch.send("Nothing happens.\n")
        return
    _affect(
        ch, "sanctuary", aftype=_kbk().AFT_COMMUNE, level=51, duration=8, bitvector=api.AffectFlag.SANCTUARY,
        shown="reduces damage taken by %d%%" % DAM_REDUX_SANC,
    )
    handler_game.act("$n is surrounded by a white aura.", ch, None, None, merc.TO_ROOM)
    ch.send("You are surrounded by a white aura.\n")
    if game_utils.number_percent() < 25:
        handler_game.act("$p explodes into fragments.", ch, obj, None, merc.TO_ROOM)
        handler_game.act("$p explodes into fragments.", ch, obj, None, merc.TO_CHAR)
        obj.extract()
