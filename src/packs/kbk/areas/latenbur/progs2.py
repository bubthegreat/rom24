"""Latenbur's relics: the beholder's shield, the jade orb and the
cockatrice's beak (KBK iprog.c 1686-1834)."""

from __future__ import annotations

from types import ModuleType
from typing import TYPE_CHECKING, cast

from rom24 import api, game_utils, handler_ch, handler_game, handler_magic, instance, merc, object_creator

if TYPE_CHECKING:
    from rom24.handler_item import Items
    from rom24.living import Living
    from rom24.prog_context import Ctx

JADE_ORB, BEAK, SHIELD = 127, 129, 134
MOB_VNUM_SPITTING_SNAKE = 113  # KBK merc.h 887

act = handler_game.act


def _kbk() -> ModuleType:
    return api.pack_module("kbk/lib/progs_helpers.py")


def _cabals() -> ModuleType:
    return api.pack_module("kbk/lib/cabals_helpers.py")


def _who(ctx: Ctx) -> tuple[Living, Items]:
    return cast("Living", ctx.actor), cast("Items", ctx.obj)


@api.on_fight(obj=SHIELD)
def fight_prog_dispel_shield(ctx: Ctx) -> None:
    """KBK iprog.c 1686-1715. The roll is drawn first, worn or not."""
    ch, obj = _who(ctx)
    victim = ch.fighting
    check = game_utils.number_percent()
    if not (_kbk().is_worn(obj) and check > 80 and victim is not None):
        return
    act("$p quivers slightly in your arms, drawn towards $N.", ch, obj, victim, merc.TO_CHAR)
    act("The world goes silent for a moment as the eyes on $p gaze towards $N.", ch, obj, victim, merc.TO_NOTVICT)
    act("You feel a deathly chill grip you as the eyes on $p glare deep into your soul.", ch, obj, victim, merc.TO_VICT)
    if check > 89:
        act("Despair clouds your mind and soul, leaving you vulnerable!", ch, obj, victim, merc.TO_VICT)
        act("$N's face is overcome with a look of painful despair.", ch, obj, victim, merc.TO_NOTVICT)
        act("$N's face is overcome with a look of painful despair!", ch, obj, victim, merc.TO_CHAR)
        handler_magic.obj_cast_spell("dispel magic", ch.level - 2, ch, victim, obj)
    else:
        act("You shake off the biting chill, resisting the eyes' ominous gaze.", ch, obj, victim, merc.TO_VICT)
        act("$N shakes off the biting chill, resisting the eyes' ominous gaze.", ch, obj, victim, merc.TO_CHAR)


@api.on_speech(obj=JADE_ORB)
def speech_prog_jade_orb(ctx: Ctx) -> None:
    """KBK iprog.c 1786-1808: "Come my silent killer" calls one spitting
    snake, charmed, to follow."""
    ch, obj = _who(ctx)
    if not _kbk().is_worn(obj) or ctx.arg.lower() != "come my silent killer":
        return
    if instance.instances_by_npc.get(MOB_VNUM_SPITTING_SNAKE):
        ch.send("The silent killer shall only serve one soul.\n")
        return
    snake = object_creator.create_mobile(instance.npc_templates[MOB_VNUM_SPITTING_SNAKE])
    room = ch.in_room
    if room is not None:
        room.put(snake)
    handler_ch.add_follower(snake, ch)
    snake.leader = ch.instance_id
    snake.affected_by |= api.AffectFlag.CHARM
    act("A soft hissing fills the room as $N blurs into existence before $n.", ch, None, snake, merc.TO_ROOM)
    act("A soft hissing fills the room as $N blurs into existence before you.", ch, None, snake, merc.TO_CHAR)
    snake.hit = snake.max_hit


@api.on_wear(BEAK)
def wear_prog_stone_skin(ctx: Ctx) -> None:
    """KBK iprog.c 1810-1819: the beak casts KBK's stone skin (magic.c
    5066-5093, at level -1: it lasts while worn). Stock's spell of that name
    is another (armor, not 20% less damage), so its body is here."""
    handler = api.pack_module("kbk/lib/sys_handler.py")
    ch, obj = _who(ctx)
    if _cabals().of(ch) == "rager":
        ch.send("The stench of this magical relic disgusts you and you ignore its effects.\n")
        return
    act("As you hold $p, you feel your skin harden into pure stone.", ch, obj, None, merc.TO_CHAR)
    if ch.is_affected("stone skin"):
        ch.send("Your skin is already as hard as a rock.\n")
        return
    ch.affect_add(
        handler.init_affect(
            "stone skin",
            -1,
            -1,
            aftype=api.pack_module("kbk/lib/state.py").spell_aftype(ch),
            msg="reduces damage taken by 20%",
        )
    )
    act("$n's skin turns to stone.", ch, None, None, merc.TO_ROOM)
    ch.send("Your skin turns to stone.\n")


@api.on_remove(BEAK)
def remove_prog_stone_skin(ctx: Ctx) -> None:
    """KBK iprog.c 1821-1834: each stone skin goes, with a word for each."""
    ch, obj = _who(ctx)
    for af in ch.affected[:]:
        if af.type == "stone skin":
            act(
                "As you remove $p, you feel your hardened skin soften and become more frail.",
                ch,
                obj,
                None,
                merc.TO_CHAR,
            )
            ch.affect_remove(af)
