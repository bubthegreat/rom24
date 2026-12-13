"""KBK's progs that objects of more than one area have (KBK iprog.c)."""

from __future__ import annotations

from types import ModuleType
from typing import TYPE_CHECKING, cast

from rom24 import api, game_utils, handler_game, handler_magic, merc


def _kbk() -> ModuleType:
    """KBK's prog helpers (lib/progs_helpers.py), as loaded now."""
    return api.pack_module("kbk/lib/progs_helpers.py")


if TYPE_CHECKING:
    from rom24.handler_item import Items
    from rom24.living import Living
    from rom24.prog_context import Ctx

# A dragonweapon (limbo), a Golden Sword and 'Phoenix Brand' (knightcastle).
GOLDEN_WEAPONS = (9, 4503, 4512)


def is_cabal_leader(ch: Living) -> bool:
    """KBK's ch->pcdata->induct == CABAL_LEADER (lib/cabals_helpers.py)."""
    return cast("bool", api.pack_module("kbk/lib/cabals_helpers.py").is_leader(ch))


def fight_prog_golden_weapon(ctx: Ctx) -> None:
    """KBK iprog.c 543-568."""
    ch, obj = cast("Living", ctx.actor), cast("Items", ctx.obj)
    if _kbk().is_worn(obj) and game_utils.number_percent() < 8:
        handler_game.act("$n's weapon glows brilliant gold.", ch, obj, None, merc.TO_ROOM)
        handler_game.act("Your body warms as your weapon heals you!", ch, obj, None, merc.TO_CHAR)
        ch.hit = min(ch.hit + 75, ch.max_hit)
        return
    victim = ch.fighting
    if not ch.is_npc() and is_cabal_leader(ch) and _kbk().wields(ch, obj) and game_utils.number_percent() < 4:
        handler_game.act("$n's eyes blaze with the divine power granted to $m!", ch, None, victim, merc.TO_NOTVICT)
        handler_game.act("$n's eyes blaze with the divine power granted to $m!", ch, None, victim, merc.TO_VICT)
        handler_game.act(
            "You feel a surge of power as your divine might pulses through your body!", ch, None, victim, merc.TO_CHAR
        )
        rnum = game_utils.number_range(0, 2)
        if rnum == 0:
            handler_magic.obj_cast_spell("wrath", 51, ch, victim, obj)
        if rnum == 1:
            handler_magic.obj_cast_spell("ray of truth", 51, ch, victim, obj)
        if rnum == 2:
            handler_magic.obj_cast_spell("divine aid", 40, ch, victim, obj)


for _vnum in GOLDEN_WEAPONS:
    api.on_fight(obj=_vnum)(fight_prog_golden_weapon)
