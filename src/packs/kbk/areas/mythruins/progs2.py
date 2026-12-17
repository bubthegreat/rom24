"""The fallen angel's relics in the ruins (KBK iprog.c 745-823), and the horn
of Valere (act_obj.c 3688-3788)."""

from __future__ import annotations

from types import ModuleType
from typing import TYPE_CHECKING, cast

from rom24 import api, fight, game_utils, handler_game, instance, merc, object_creator, state_checks

if TYPE_CHECKING:
    from rom24.const import Guild
    from rom24.handler_item import Items
    from rom24.handler_room import Room
    from rom24.living import Living
    from rom24.prog_context import Ctx

WINGS, BLOOD_BRACELET, HAIR_BRACELET, HORN = 13711, 13720, 13725, 13739
BANE, DRANNOR_KNIGHT = 13718, 13730

act = handler_game.act


def _kbk() -> ModuleType:
    return api.pack_module("kbk/lib/progs_helpers.py")


def _who(ctx: Ctx) -> tuple[Living, Items]:
    return cast("Living", ctx.actor), cast("Items", ctx.obj)


def _bracelet(ctx: Ctx, side: str, spell: str, room: str, you: str) -> None:
    """KBK iprog.c 745-797: a player's bracelet dispels a foe of one side."""
    magic = api.pack_module("kbk/lib/magic.py")
    ch, obj = _who(ctx)
    victim = ch.fighting
    if not _kbk().is_worn(obj) or ch.is_npc() or victim is None:
        return
    if not (victim.is_good() if side == "good" else victim.is_evil()):
        return
    if game_utils.number_percent() < 10:
        act(room, ch, None, None, merc.TO_ROOM)
        act(you, ch, None, None, merc.TO_CHAR)
        magic.cast_spell(spell, 60, ch, victim, merc.TARGET_CHAR)


@api.on_fight(obj=BLOOD_BRACELET)
def fight_prog_blood_bracelet(ctx: Ctx) -> None:
    """KBK iprog.c 745-770."""
    _bracelet(
        ctx,
        "good",
        "dispel good",
        "The blood on $n's bracelet hisses and steams.",
        "The blood on your bracelet hisses and steams.",
    )


@api.on_fight(obj=HAIR_BRACELET)
def fight_prog_hair_bracelet(ctx: Ctx) -> None:
    """KBK iprog.c 772-797."""
    _bracelet(
        ctx,
        "evil",
        "dispel evil",
        "The hair on $n's bracelet shimmers softly.",
        "The hair on your bracelet shimmers softly.",
    )


@api.on_fight(obj=WINGS)
def fight_prog_shredded_wings(ctx: Ctx) -> None:
    """KBK iprog.c 799-823. The damage is rolled first, worn or not."""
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
            ch,
            victim,
            dam,
            merc.TYPE_UNDEFINED,
            wind,
            True,
            fight.HIT_UNBLOCKABLE,
            fight.HIT_NOADD,
            fight.HIT_NOMULT,
            "savage buffet",
        )
        if victim.check_immune(wind) != merc.IS_IMMUNE:
            state_checks.WAIT_STATE(victim, 1 * merc.PULSE_VIOLENCE)


def _horn_count(ch: Living) -> int:
    """KBK act_obj.c obj_brandish_horn_valere: how many knights answer each
    class."""
    name = cast("Guild", ch.guild).name if ch.guild else ""
    return {
        "warrior": 3,
        "paladin": 3,
        "ranger": 2,
        "healer": 2,
        "monk": 3,
        "anti-paladin": 0,
        "assassin": 0,
        "necromancer": 0,
    }.get(name, 1)


def _horn_used(ch: Living, horn: Items) -> bool:
    horn.value[1] = cast("int", horn.value[1]) - 1
    if horn.value[1] > 0:
        return True
    handler_game.act("$p crumbles to dust.", ch, horn, None, merc.TO_ROOM)
    handler_game.act("$p crumbles to dust.", ch, horn, None, merc.TO_CHAR)
    horn.extract()
    return True


@api.on_brandish(HORN)
def brandish_horn_valere(ctx: Ctx) -> bool:
    """KBK act_obj.c obj_brandish_horn_valere 3688-3788: against Bane, the
    knights of Drannor come."""
    ch, horn = _who(ctx)
    people = [
        instance.characters[number] for number in cast("Room", ch.in_room).people
    ]  # Room: one who does this is in a room, as in KBK's C
    bane = next(
        (
            mob
            for mob in people
            if mob.is_npc() and getattr(mob, "vnum", 0) == BANE and (mob.fighting is ch or ch.fighting is mob)
        ),
        None,
    )
    num = _horn_count(ch)
    if bane is None or ch.is_npc() or num == 0:
        handler_game.act("$n raises $p and blows a resounding call but nothing happens.", ch, horn, None, merc.TO_ROOM)
        handler_game.act("You raise $p and blow a resounding call but nothing happens.", ch, horn, None, merc.TO_CHAR)
        return _horn_used(ch, horn)
    handler_game.act("$n raises $p and blows a resounding battle call!", ch, horn, None, merc.TO_ROOM)
    handler_game.act("You raise $p and blow a resounding battle call!", ch, horn, None, merc.TO_CHAR)
    template = instance.npc_templates.get(DRANNOR_KNIGHT)
    if template is None:
        return _horn_used(ch, horn)
    warriors = []
    for _ in range(max(1, num)):
        warrior = object_creator.create_mobile(template)
        cast("Room", ch.in_room).put(warrior)
        warriors.append(warrior)
    for warrior in warriors:
        handler_game.act("$n appears in a burning halo of light!", warrior, None, None, merc.TO_ROOM)
        handler_game.act("$n screams and attacks!", warrior, None, None, merc.TO_ROOM)
        fight.multi_hit(warrior, bane, merc.TYPE_UNDEFINED)
    return _horn_used(ch, horn)
