"""The great axe 'Seraphim' (KBK iprog.c 866-873). Its paladin is shared
(progs/progs2_shared.py)."""

from __future__ import annotations

from types import ModuleType
from typing import TYPE_CHECKING, cast

from rom24 import api, game_utils, merc

if TYPE_CHECKING:
    from rom24.handler_item import Items
    from rom24.living import Living
    from rom24.prog_context import Ctx

SERAPHIM = 10127


def _kbk() -> ModuleType:
    return api.pack_module("kbk/lib/progs_helpers.py")


@api.on_fight(obj=SERAPHIM)
def fight_prog_seraphim_axe(ctx: Ctx) -> None:
    """KBK iprog.c 866-873: now and then, concatenate at the foe. KBK's
    concatenate has no code here yet; till it has, nothing comes of it."""
    magic = api.pack_module("kbk/lib/spells_magicA_helpers.py")
    ch, obj = cast("Living", ctx.actor), cast("Items", ctx.obj)
    if _kbk().is_worn(obj) and game_utils.number_percent() < 7 and ch.fighting is not None:
        magic.cast_spell("concatenate", 60, ch, ch.fighting, merc.TARGET_CHAR)
