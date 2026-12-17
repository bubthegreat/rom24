""" "The Earthsplitter" (KBK iprog.c 1646-1684)."""

from __future__ import annotations

from types import ModuleType
from typing import TYPE_CHECKING, cast

from rom24 import api, game_utils, handler_game, merc

if TYPE_CHECKING:
    from rom24.handler_item import Items
    from rom24.living import Living
    from rom24.prog_context import Ctx

EARTHSPLITTER = 8450

act = handler_game.act

# The good or neutral's words and blow, then the evil's (KBK 1652-1664, 1667-1680).
SIDES = (
    (
        "You feel your arm pulse with energy as $p begins shimmering with power!",
        "$n's $p begins shining with energy.",
        "The energy travels up your arm and into your body, taking control and overpowering it with strength!",
        (120, 175),
        "$p returns to your hand and the glow fades away.",
        "$p returns to $n's hand and the glow fades away.",
    ),
    (
        "You feel your arm pulse with energy as $p is wrapped in a black light!",
        "$n's $p becomes enveloped in a dark aura.",
        "The energy travels up your arm and into your body, taking control and overpowering it with dark energy!",
        (125, 170),
        "$p returns to your hand and the dark aura fades away.",
        "$p returns to $n's hand and the dark aura fades away.",
    ),
)


def _kbk() -> ModuleType:
    return api.pack_module("kbk/lib/progs_helpers.py")


@api.on_fight(obj=EARTHSPLITTER)
def fight_prog_earthsplitter(ctx: Ctx) -> None:
    """KBK iprog.c 1646-1684."""
    ch, obj = cast("Living", ctx.actor), cast("Items", ctx.obj)
    victim = ch.fighting
    if not (_kbk().is_worn(obj) and game_utils.number_percent() > 94 and victim is not None):
        return
    you, room, power, (low, high), back, back_room = SIDES[0 if ch.alignment > -1 else 1]
    act(you, ch, obj, victim, merc.TO_CHAR)
    act(room, ch, obj, victim, merc.TO_ROOM)
    act(power, ch, obj, victim, merc.TO_CHAR)
    act("$n suddenly begins pulsing with newfound energy and strength.", ch, obj, victim, merc.TO_ROOM)
    act(
        "With a grunt, $n hurls $p powerfully into the ground at $N's feet, splitting the earth around $M!",
        ch,
        obj,
        victim,
        merc.TO_NOTVICT,
    )
    act(
        "You hurl $p into the ground near $N with incredible force, splitting the earth around $M!",
        ch,
        obj,
        victim,
        merc.TO_CHAR,
    )
    act(
        "You feel engulfed in pain as $n hurls $p into the ground at your feet, splitting the very earth beneath you"
        " with terrifying might!",
        ch,
        obj,
        victim,
        merc.TO_VICT,
    )
    fight = api.pack_module("kbk/lib/fight.py")
    fight.damage_new(
        ch,
        victim,
        game_utils.number_range(low, high),
        merc.TYPE_UNDEFINED,
        merc.DAM_BASH,
        True,
        fight.HIT_UNBLOCKABLE,
        fight.HIT_NOADD,
        fight.HIT_NOMULT,
        "earthshattering blow",
    )
    act(back, ch, obj, victim, merc.TO_CHAR)
    act(back_room, ch, obj, victim, merc.TO_ROOM)
