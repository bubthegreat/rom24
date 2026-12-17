"""The orb of dominion (KBK iprog.c 899-920): it heals, and it hurts its
own wielder's mind."""

from __future__ import annotations

from types import ModuleType
from typing import TYPE_CHECKING, cast

from rom24 import api, game_utils, handler_game, handler_magic, merc, state_checks

if TYPE_CHECKING:
    from rom24.handler_item import Items
    from rom24.living import Living
    from rom24.prog_context import Ctx

ORB = 28534

act = handler_game.act


def _kbk() -> ModuleType:
    return api.pack_module("kbk/lib/progs_helpers.py")


@api.on_fight(obj=ORB)
def fight_prog_orb_dominion(ctx: Ctx) -> None:
    """KBK iprog.c 899-920."""
    ch, obj = cast("Living", ctx.actor), cast("Items", ctx.obj)
    if game_utils.number_percent() < 8 and _kbk().is_worn(obj):
        act("$n's $p glows bright blue!", ch, obj, None, merc.TO_ROOM)
        act("$p glows bright blue!", ch, obj, None, merc.TO_CHAR)
        handler_magic.obj_cast_spell("cure critical", obj.level, ch, ch, obj)
        return
    if _kbk().is_worn(obj) and game_utils.number_percent() < 30 and ch.fighting is not None:
        act("$n bows $s head in agony and screams as $s weapon assaults $s mind!", ch, None, None, merc.TO_ROOM)
        act("You bow your head in agony and scream as your weapon assaults your mind!", ch, None, None, merc.TO_CHAR)
        fight = api.pack_module("kbk/lib/fight.py")
        fight.damage_new(
            ch,
            ch,
            game_utils.number_range(10, 50),
            merc.TYPE_UNDEFINED,
            fight.DAM_TRUESTRIKE,
            True,
            fight.HIT_UNBLOCKABLE,
            fight.HIT_NOADD,
            fight.HIT_NOMULT,
            "mental assault",
        )
        state_checks.WAIT_STATE(ch, merc.PULSE_VIOLENCE)
