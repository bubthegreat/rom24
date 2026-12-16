"""The masters' Flaming Scimitar of Dis (KBK iprog.c 735-743)."""

from __future__ import annotations

from types import ModuleType
from typing import TYPE_CHECKING, cast

from rom24 import api, game_utils, merc

if TYPE_CHECKING:
    from rom24.handler_item import Items
    from rom24.living import Living
    from rom24.prog_context import Ctx

SCIMITAR = 5857


def _kbk() -> ModuleType:
    return api.pack_module("kbk/lib/progs_helpers.py")


@api.on_fight(obj=SCIMITAR)
def fight_prog_arcana_sword(ctx: Ctx) -> None:
    """KBK iprog.c 735-743: now and then, faerie fire at the foe."""
    magic = api.pack_module("kbk/lib/spells_magicA_helpers.py")
    ch, obj = cast("Living", ctx.actor), cast("Items", ctx.obj)
    if _kbk().is_worn(obj) and game_utils.number_percent() < 7 and ch.fighting is not None:
        magic.cast_spell("faerie fire", 56, ch, ch.fighting, merc.TARGET_CHAR)
