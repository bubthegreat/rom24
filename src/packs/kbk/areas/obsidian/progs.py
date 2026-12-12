"""The holy sword Infinity (KBK iprog.c 1464-1605). Its fight, pulse and entry
progs wait: they need KBK's wrath and hold person, and triggers nothing else
uses yet."""

from __future__ import annotations

from typing import TYPE_CHECKING, cast

from rom24 import api, fight, handler_game, instance, merc, state_checks

if TYPE_CHECKING:
    from rom24.handler_item import Items
    from rom24.handler_room import Room
    from rom24.living import Living
    from rom24.prog_context import Ctx

INFINITY = 28025
ANCESTORS = 110  # KBK limbo


def _who(ctx: Ctx) -> tuple[Living, Items, Room]:
    """Who does it, the sword, and where. An object's prog has all three."""
    ch = cast("Living", ctx.actor)
    return ch, cast("Items", ctx.obj), cast("Room", ch.in_room)


@api.on_wear(INFINITY)
def wear(ctx: Ctx) -> None:
    ch, sword, _room = _who(ctx)
    handler_game.act(
        "$p glows blazing white as the memories of those who have fought evil for centuries surge through you!",
        ch, sword, None, merc.TO_CHAR,
    )
    handler_game.act("$p begins to glow blazing white!", ch, sword, None, merc.TO_ROOM)


@api.on_remove(INFINITY)
def remove(ctx: Ctx) -> None:
    _who(ctx)[0].affect_strip("divine intervention")


@api.on_get(INFINITY)
def get(ctx: Ctx) -> None:
    ch, sword, room = _who(ctx)
    if state_checks.IS_GOOD(ch):
        return
    handler_game.act(
        "Sensing your impurity, a holy sword named 'Infinity' rejects you!", ch, None, None, merc.TO_CHAR
    )
    handler_game.act("Sensing $n's impurity, a holy sword named 'Infinity' rejects $m!", ch, None, None, merc.TO_ROOM)
    fight.damage(ch, ch, 1000, "zealotism", merc.DAM_OTHER, True)
    if sword.in_living is ch:  # it may have killed them, and lie in the corpse
        ch.get(sword)
        room.put(sword)


@api.on_sacrifice(INFINITY)
def sacrifice(ctx: Ctx) -> bool:
    ch, sword, _room = _who(ctx)
    ch.send("YOU DARE?!?!?!\n")
    handler_game.act(
        "$p glows blinding white and unleashes its heavenly wrath upon you!", ch, sword, None, merc.TO_CHAR
    )
    handler_game.act(
        "$p glows blinding white and unleashes its heavenly wrath upon $n!", ch, sword, None, merc.TO_ROOM
    )
    fight.damage(ch, ch, 1000, "zealotism", merc.DAM_OTHER, True)
    return True


@api.on_death(obj=INFINITY)
def death(ctx: Ctx) -> bool:
    ch, sword, room = _who(ctx)
    if not sword.equipped_to or ch.is_npc():
        return False
    for text, to in (
        ("As $n's lifeless body falls to the ground, $p begins to glow with a soft white light that gradually envelops him.", merc.TO_ROOM),
        ("As your body dies, $p begins to glow with a soft white light that gradually envelops you.", merc.TO_CHAR),
        ("$n vanishes in a blinding flash of light, leaving only the ashes of $p remaining!", merc.TO_ROOM),
        ("You feel yourself transported, as $p slips from your grasp.", merc.TO_CHAR),
    ):
        handler_game.act(text, ch, sword, None, to)
    fight.stop_fighting(ch, False)
    room.get(ch)
    _room(merc.ROOM_VNUM_TEMPLE).put(ch)
    ch.hit = ch.max_hit // 3
    sword.extract()
    return True


@api.on_speech(obj=INFINITY)
def speech(ctx: Ctx) -> None:
    ch, sword, room = _who(ctx)
    if not sword.equipped_to or ctx.arg.lower() != "take me to the home of my ancestors!":
        return
    handler_game.act(
        "$p glows blinding white, enveloping $n. When your eyes recover, $e is gone!", ch, sword, None, merc.TO_ROOM
    )
    handler_game.act(
        "You feel yourself transported to the ancestral home of those who forged Infinity.", ch, sword, None, merc.TO_CHAR
    )
    room.get(ch)
    _room(ANCESTORS).put(ch)
    handler_game.act(
        "Your journey causes you to contemplate on the lives of your ancestors for some time.", ch, None, None, merc.TO_CHAR
    )
    handler_game.act("$n arrives in a blaze of light, $p burning brightly!", ch, sword, None, merc.TO_ROOM)
    ch.hit //= 2
    ch.mana //= 10
    state_checks.WAIT_STATE(ch, merc.PULSE_VIOLENCE * 8)
    ch.do_look("auto")


def _room(vnum: int) -> Room:
    return instance.rooms[instance.instances_by_room[vnum][0]]
