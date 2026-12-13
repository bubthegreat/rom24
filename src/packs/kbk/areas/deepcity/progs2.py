"""The deep city's cloaks (KBK iprog.c 3972-4022)."""

from __future__ import annotations

from types import ModuleType
from typing import TYPE_CHECKING, cast

from rom24 import api, game_utils, handler_game, merc

if TYPE_CHECKING:
    from rom24.handler_item import Items
    from rom24.living import Living
    from rom24.prog_context import Ctx

EMBRACE, DISPLACEMENT = 29911, 29919

act = handler_game.act


def _kbk() -> ModuleType:
    return api.pack_module("kbk/lib/progs_helpers.py")


def _affect(ch: Living, sn: str, **fields: object) -> None:
    """KBK init_affect and affect_to_char (lib/progs2_helpers.py affect)."""
    api.pack_module("kbk/lib/progs2_helpers.py").affect(ch, sn, **fields)


def _rager(ch: Living) -> bool:
    return bool(api.pack_module("kbk/lib/progs2_helpers.py").cabal(ch) == "rager")


@api.on_fight(obj=EMBRACE)
def fight_prog_cloak_embrace(ctx: Ctx) -> None:
    """KBK iprog.c 3972-3985."""
    ch, obj = cast("Living", ctx.actor), cast("Items", ctx.obj)
    if not _kbk().is_worn(obj) or _rager(ch):
        return
    if game_utils.number_percent() > 94:
        act("$p glows with amber light.", ch, obj, None, merc.TO_ALL)
        ch.hit = min(ch.hit + 150, ch.max_hit)


@api.on_wear(DISPLACEMENT)
def wear_prog_cloak_displacement(ctx: Ctx) -> None:
    """KBK iprog.c 3987-4012: displacement while it is worn."""
    ch = cast("Living", ctx.actor)
    if _rager(ch) or ch.is_affected("displacement"):
        return
    act("Your bodily form begins to flicker.", ch, None, None, merc.TO_CHAR)
    act("$n's bodily form begins to flicker.", ch, None, None, merc.TO_ROOM)
    _affect(ch, "displacement", duration=-1, level=ch.level, name="displacement")


@api.on_remove(DISPLACEMENT)
def remove_prog_cloak_displacement(ctx: Ctx) -> None:
    """KBK iprog.c 4014-4022."""
    ch = cast("Living", ctx.actor)
    if not ch.is_affected("displacement"):
        return
    act("You feel more solid.", ch, None, None, merc.TO_CHAR)
    act("$n looks more solid.", ch, None, None, merc.TO_ROOM)
    ch.affect_strip("displacement")
