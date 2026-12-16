"""The fallen angel's relics in the ruins (KBK iprog.c 745-823)."""

from __future__ import annotations

from types import ModuleType
from typing import TYPE_CHECKING, cast

from rom24 import api, game_utils, handler_game, merc

if TYPE_CHECKING:
    from rom24.handler_item import Items
    from rom24.living import Living
    from rom24.prog_context import Ctx

WINGS, BLOOD_BRACELET, HAIR_BRACELET = 13711, 13720, 13725

act = handler_game.act


def _kbk() -> ModuleType:
    return api.pack_module("kbk/lib/progs_helpers.py")


def _who(ctx: Ctx) -> tuple[Living, Items]:
    return cast("Living", ctx.actor), cast("Items", ctx.obj)


def _bracelet(ctx: Ctx, side: str, spell: str, room: str, you: str) -> None:
    """KBK iprog.c 745-797: a player's bracelet dispels a foe of one side."""
    magic = api.pack_module("kbk/lib/spells_magicA_helpers.py")
    ch, obj = _who(ctx)
    victim = ch.fighting
    if not _kbk().is_worn(obj) or ch.is_npc() or victim is None:
        return
    state = api.pack_module("kbk/lib/state.py")
    if not (state.is_good(victim) if side == "good" else state.is_evil(victim)):
        return
    if game_utils.number_percent() < 10:
        act(room, ch, None, None, merc.TO_ROOM)
        act(you, ch, None, None, merc.TO_CHAR)
        magic.cast_spell(spell, 60, ch, victim, merc.TARGET_CHAR)


@api.on_fight(obj=BLOOD_BRACELET)
def fight_prog_blood_bracelet(ctx: Ctx) -> None:
    """KBK iprog.c 745-770."""
    _bracelet(
        ctx, "good", "dispel good", "The blood on $n's bracelet hisses and steams.",
        "The blood on your bracelet hisses and steams.",
    )


@api.on_fight(obj=HAIR_BRACELET)
def fight_prog_hair_bracelet(ctx: Ctx) -> None:
    """KBK iprog.c 772-797."""
    _bracelet(
        ctx, "evil", "dispel evil", "The hair on $n's bracelet shimmers softly.",
        "The hair on your bracelet shimmers softly.",
    )


@api.on_fight(obj=WINGS)
def fight_prog_shredded_wings(ctx: Ctx) -> None:
    """KBK iprog.c 799-823. The damage is rolled first, worn or not."""
    state = api.pack_module("kbk/lib/state.py")
    ch, obj = _who(ctx)
    victim = ch.fighting
    if victim is None:
        return
    dam = game_utils.dice(ch.level, 8)
    if api.pack_module("kbk/lib/cabals_helpers.py").of(ch) == "rager":
        return
    if _kbk().is_worn(obj) and game_utils.number_percent() < 8 and ch.fighting is not None:
        act("The shredded wings on $n's back begin to beat with a brutal fury!", ch, None, None, merc.TO_ROOM)
        act("The shredded wings on your back begin to beat with a brutal fury!", ch, None, None, merc.TO_CHAR)
        fight = api.pack_module("kbk/lib/fight.py")
        wind = api.pack_module("kbk/lib/fight.py").DAM_WIND
        fight.damage_new(
            ch, victim, dam, merc.TYPE_UNDEFINED, wind, True,
            fight.HIT_UNBLOCKABLE, fight.HIT_NOADD, fight.HIT_NOMULT, "savage buffet",
        )
        if victim.check_immune(wind) != merc.IS_IMMUNE:
            state.wait_state(victim, 1 * merc.PULSE_VIOLENCE)
