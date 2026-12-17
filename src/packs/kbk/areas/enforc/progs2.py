"""The Enforcer, who takes his own to the cities (KBK mprog.c 1056-1100)."""

from __future__ import annotations

from typing import TYPE_CHECKING, cast

from rom24 import api, handler_game, merc, state_checks

if TYPE_CHECKING:
    from rom24.handler_npc import Npc
    from rom24.living import Living
    from rom24.prog_context import Ctx

ENFORCER = 4521
# KBK mprog.c 1081-1090: a city's words and its room; a later match wins.
CITIES = (("midgaard", 3054), ("arkham", 768), ("tar valon", 1856), ("new thalos", 9506), ("ofcol", 601))


@api.on_speech(ENFORCER)
def speech_prog_enforcer(ctx: Ctx) -> None:
    """KBK mprog.c 1056-1100: "take me to <city>"."""
    cabals = api.pack_module("kbk/lib/cabals_helpers.py")
    mob, ch = cast("Npc", ctx.mob), cast("Living", ctx.actor)
    if ch.is_npc() or cabals.of(ch) != "enforcer" or cabals.of(ch) != cabals.of(mob):
        return
    state = api.pack_module("kbk/lib/state.py")
    if state.char(ch).pause > 5 or ch.position != merc.POS_STANDING:
        return
    speech = ctx.arg.lower()
    vnum = 0
    for city, room in CITIES:
        if "take me to" in speech and city in speech:
            vnum = room
    if vnum == 0:
        return
    handler_game.act(
        "A portal of pure gray energy opens on the western wall, and $n steps through.", ch, None, None, merc.TO_ROOM
    )
    handler_game.act(
        "A portal of pure gray energy opens on the western wall, and you step through it.", ch, None, None, merc.TO_CHAR
    )
    state.move(ch, state.room(vnum))
    handler_game.act("$n appears.", ch, None, None, merc.TO_ROOM)
    state_checks.WAIT_STATE(ch, merc.PULSE_VIOLENCE)
    ch.do_look("auto")
