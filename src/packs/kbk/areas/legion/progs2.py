"""The legion's gauntlets of striking (KBK iprog.c 653-694)."""

from __future__ import annotations

from types import ModuleType
from typing import TYPE_CHECKING, cast

from rom24 import api, game_utils, handler_game, merc

if TYPE_CHECKING:
    from rom24.handler_item import Items
    from rom24.living import Living
    from rom24.prog_context import Ctx

GAUNTLETS = 29711


def _fight() -> ModuleType:
    """KBK's damage (lib/fight.py), as loaded now."""
    return api.pack_module("kbk/lib/fight.py")


def _cabals() -> ModuleType:
    return api.pack_module("kbk/lib/progs2_helpers.py")


@api.on_fight(obj=GAUNTLETS)
def fight_prog_gauntlets_striking(ctx: Ctx) -> None:
    """KBK iprog.c 653-682. The number of blows is drawn first, worn or not."""
    ch, obj = cast("Living", ctx.actor), cast("Items", ctx.obj)
    numhits = game_utils.number_range(2, 6)
    victim = ch.fighting
    if victim is None or _cabals().cabal(ch) == "rager":
        return
    if game_utils.number_percent() < 5:
        ch.send("Your hands seem to take on a life of their own unleashing a series of deadly blows!\n")
        handler_game.act("$n's hands seem to come to life, unleashing a series of deadly blows!", ch, obj, None, merc.TO_ROOM)
        fight = _fight()
        for _blow in range(numhits):
            if ch.in_room is not victim.in_room:
                break
            fight.damage_new(
                ch, victim, game_utils.number_range(40, 70), merc.TYPE_UNDEFINED, merc.DAM_BASH, True,
                fight.HIT_UNBLOCKABLE, fight.HIT_NOADD, fight.HIT_NOMULT, "brutal assault",
            )


@api.on_wear(GAUNTLETS)
def wear_prog_gauntlets_striking(ctx: Ctx) -> None:
    """KBK iprog.c 684-688."""
    ch = cast("Living", ctx.actor)
    handler_game.act("$n looks a lot meaner.", ch, None, None, merc.TO_ROOM)
    ch.send("You feel as if you can strike with far deadlier power than before!\n")


@api.on_remove(GAUNTLETS)
def remove_prog_gauntlets_striking(ctx: Ctx) -> None:
    """KBK iprog.c 690-694."""
    ch = cast("Living", ctx.actor)
    handler_game.act("$n doesn't look quite so mean anymore.", ch, None, None, merc.TO_ROOM)
    ch.send("Your hands don't feel quite so powerful anymore.\n")
