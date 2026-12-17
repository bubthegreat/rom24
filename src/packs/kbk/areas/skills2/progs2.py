"""The quest rewards, the charms and the sequestered demons (KBK iprog.c
3695-4160, mprog.c 968-1054), and the lich quest's elixirs (act_obj.c)."""

from __future__ import annotations

from types import ModuleType
from typing import TYPE_CHECKING, cast

from rom24 import api, const, fight, game_utils, handler_game, handler_magic, instance, merc

if TYPE_CHECKING:
    from collections.abc import Callable

    from rom24.handler_item import Items
    from rom24.handler_npc import Npc
    from rom24.handler_pc import Pc
    from rom24.living import Living
    from rom24.prog_context import Ctx

act = handler_game.act

ROOM_VNUM_STATUE_SACRIFICE = 1224  # KBK merc.h 1768
MAX_SKILL = 640  # KBK merc.h 190

# Each quest reward: what it teaches while worn, and its words (KBK iprog.c
# 3735-3960): (vnum, skill, the words on wearing it, the words on taking it off).
TEACHERS = (
    (
        209,
        "mana conduit",
        "You feel a rush of insight into the Mana Conduit skill!",
        "You lose your Mana Conduit ability!",
    ),
    (
        210,
        "mental clarity",
        "You feel a rush of insight into the Mental Clarity skill!",
        "You lose your Mental Clarity ability!",
    ),
    (
        212,
        "mana disruption",
        "You feel a rush of insight into the Mana Disruption spell!",
        "You lose your Mana Disruption ability!",
    ),
    (
        214,
        "advanced tripwire",
        "You feel a rush of insight into Advanced Tripwire!",
        "You lose your Advanced Tripwire ability!",
    ),
    (215, "shadowstep", "You feel a rush of insight into Shadowstep!", "You lose your Shadowstep ability!"),
    (
        217,
        "plant explosive",
        "You feel a rush of insight into Plant Explosive!",
        "You lose your ability to Plant Explosives!",
    ),
    # KBK names "resurrection", which is no skill of its: the words come, and nothing is learned.
    (246, "resurrection", "You feel a rush of insight into Resurrect!", "You lose your ability to Resurrect!"),
    (
        247,
        "divine transferrance",
        "You feel a rush of insight into Divine Transferrance!",
        "You lose your Divine Transferrance ability!",
    ),
    (
        248,
        "greater regeneration",
        "You feel a rush of insight into Greater Regeneration!",
        "You lose your Greater Regeneration ability!",
    ),
    (250, "hurricane", "You feel a rush of insight into Hurricane!", "You lose your Hurricane ability!"),
    (251, "shatter armor", "You feel a rush of insight into Shatter Armor!", "You lose your Shatter Armor ability!"),
    (
        252,
        "elemental affinity",
        "You feel a rush of insight into Elemental Affinity!",
        "You lose your Elemental Affinity ability!",
    ),
)
ANKH, THIEF_ROBE, STATUE = 211, 215, 249
IVORY, EARTHEN, DRAGONBONE = 258, 259, 260
REVENANT, APPARITION, DEVIL = 200, 201, 202
RIGHT_ELIXIR, WRONG_ELIXIR = 200, 201  # KBK OBJ_VNUM_CORRECT_LICH_ELIXIR, OBJ_VNUM_INCORRECT_LICH_ELIXIR
APPLY_ENHANCED_MOD = 30  # KBK's own affect location


def _kbk() -> ModuleType:
    return api.pack_module("kbk/lib/progs_helpers.py")


def _who(ctx: Ctx) -> tuple[Living, Items]:
    return cast("Living", ctx.actor), cast("Items", ctx.obj)


def _teacher(skill: str, worn: str, taken_off: str) -> tuple[Callable[[Ctx], None], Callable[[Ctx], None]]:
    """KBK's wear_prog_quest_reward_* and remove_prog_quest_reward_*: the
    skill at 100 while it is worn, and -2 (not known) once it is off."""

    def wear(ctx: Ctx) -> None:
        ch = cast("Living", ctx.actor)
        act(worn, ch, None, None, merc.TO_CHAR)
        api.pack_module("kbk/lib/state.py").learn(ch, skill, 100)

    def remove(ctx: Ctx) -> None:
        ch = cast("Living", ctx.actor)
        act(taken_off, ch, None, None, merc.TO_CHAR)
        api.pack_module("kbk/lib/state.py").learn(ch, skill, -2)

    return wear, remove


for _vnum, _skill, _worn, _off in TEACHERS:
    _wear, _remove = _teacher(_skill, _worn, _off)
    api.on_wear(_vnum)(_wear)
    api.on_remove(_vnum)(_remove)


@api.on_invoke(ANKH)
def invoke_prog_quest_reward_channeler_ankh(ctx: Ctx) -> None:
    """KBK iprog.c 3777-3798: displacement for ten hours."""
    state = api.pack_module("kbk/lib/state.py")
    handler = api.pack_module("kbk/lib/sys_handler.py")
    ch, obj = _who(ctx)
    if ch.fighting is not None:
        ch.send("You are fighting, you can't invoke this now!\n")
        return
    if ch.is_affected("displacement"):
        ch.send("You are already masking your location.\n")
        return
    ch.affect_add(
        handler.init_affect(
            "displacement",
            55,
            10,
            aftype=state.AFT_POWER,
            msg="grants a chance to completely avoid attacks",
        )
    )
    act("You hold $p into the air and invoke its magic!", ch, obj, None, merc.TO_CHAR)
    act(
        "You feel a strange sensation as you pass between two dimensions, displacing yourself.",
        ch,
        None,
        None,
        merc.TO_CHAR,
    )
    act("$n holds $p into the air and invokes its magic!", ch, obj, None, merc.TO_ROOM)
    act("$n fades slightly out of existence.", ch, None, None, merc.TO_ROOM)


@api.on_pulse(obj=THIEF_ROBE)
def pulse_prog_quest_reward_thief_robe(ctx: Ctx) -> None:
    """KBK iprog.c 3695-3733: at each tick, the shroud eats faerie dust,
    and feeds its hidden wearer on the shadows."""
    state = api.pack_module("kbk/lib/state.py")
    handler = api.pack_module("kbk/lib/sys_handler.py")
    ch, obj = ctx.actor, cast("Items", ctx.obj)
    if ch is None or ch.is_npc() or not _kbk().is_worn(obj) or ctx.arg != "tick":
        return
    if (ch.is_affected("faerie fire") or ch.is_affected("faerie fog")) and game_utils.number_percent() < 33:
        act("The faerie dust on your body is slowly devoured by $p.", ch, obj, None, merc.TO_CHAR)
        ch.affect_strip("faerie fire")
        ch.affect_strip("faerie fog")
    if ch.is_affected(api.AffectFlag.HIDE) and not ch.is_affected("shadowfeed") and game_utils.number_percent() < 20:
        act("$p feeds upon the darkness of the shadows, strengthening you.", ch, obj, None, merc.TO_CHAR)
        for location, modifier in ((merc.APPLY_DAMROLL, 5), (merc.APPLY_HITROLL, 35)):
            ch.affect_add(
                handler.init_affect(
                    "shadowfeed",
                    duration=3,
                    location=location,
                    modifier=modifier,
                    aftype=state.AFT_POWER,
                )
            )
        if game_utils.number_percent() < 50 and ch.hit < ch.max_hit:
            ch.send("You feel healed as the shadows wash over you.\n")
            ch.hit += (ch.max_hit - ch.hit) // 4


@api.on_invoke(STATUE)
def invoke_prog_quest_reward_healer_statue(ctx: Ctx) -> None:
    """KBK iprog.c 3898-3932: a bolt takes its holder, stunned, to the gods'
    sanctum; not again for sixty hours."""
    state = api.pack_module("kbk/lib/state.py")
    handler = api.pack_module("kbk/lib/sys_handler.py")
    ch, obj = _who(ctx)
    if ch.is_affected("sacrifice"):
        ch.send("The gods will not yet grant you shelter.\n")
        return
    act("You invoke the power contained in $p!", ch, obj, None, merc.TO_CHAR)
    act("$n invokes the power contained in $p!", ch, obj, None, merc.TO_ROOM)
    act("A bolt of lightning strikes you down!", ch, obj, None, merc.TO_CHAR)
    act("$n is struck by a bolt of lightning and disappears in a puff of smoke!", ch, obj, None, merc.TO_ROOM)
    if ch.fighting is not None:
        fight.stop_fighting(ch, True)
    state.move(ch, state.room(ROOM_VNUM_STATUE_SACRIFICE))
    act(
        "Your sacrifice delivers you into the sanctum of the gods, but has taken its toll.",
        ch,
        None,
        None,
        merc.TO_CHAR,
    )
    act("$n arrives and collapses in shock.", ch, None, None, merc.TO_ROOM)
    ch.affect_add(
        handler.init_affect(
            "sacrifice",
            duration=60,
            aftype=state.AFT_POWER,
            msg="unable to invoke the power of Sacrifice",
        )
    )
    ch.hit, ch.mana, ch.move = -2, -100, -100
    ch.position = merc.POS_STUNNED


def _skills_by_number() -> list[str]:
    """KBK's skill numbers (skill_order.json), each to its name."""
    names = [""] * MAX_SKILL
    for name, number in const.skill_order.items():
        if 0 <= number < MAX_SKILL:
            names[number] = name
    return names


def _rand_skill(pc: Pc, names: list[str]) -> int:
    """KBK skills.c 1652-1670 get_rand_skill(ch, TRUE): a skill learned, not
    perfected, by number. KBK draws from 0 to MAX_SKILL; past its table
    nothing is learned."""
    while True:
        sn = game_utils.number_range(0, MAX_SKILL)
        learned = pc.learned.get(names[sn], 0) if sn < MAX_SKILL and names[sn] else 0
        if 1 < learned < 100:
            return sn


@api.on_invoke(IVORY)
def invoke_prog_charm_ivory_knowledge(ctx: Ctx) -> None:
    """KBK iprog.c 4062-4121: five skills not yet perfected gain 1 to 5
    each; the charm breaks."""
    ch, obj = _who(ctx)
    if ch.is_npc():
        return  # KBK reads a mob's pcdata, which it has not
    pc = cast("Pc", ch)
    names = _skills_by_number()
    if sum(1 for name in names if name and 1 < pc.learned.get(name, 0) < 100) < 5:
        ch.send("You are already too knowledgeable enough in your craft to make use of this charm.\n")
        return
    lsn = [-1, 0, 0, 0, 0]  # C's `int lsn[5] = {-1}`
    i = 0
    while i < 5:
        sn = _rand_skill(pc, names)
        if any(lsn[j] == sn for j in range(i + 1)):
            continue
        lsn[i] = sn
        i += 1
    for sn in lsn:
        name = names[sn]
        gain = game_utils.number_range(1, 5)
        if pc.learned[name] + gain > 100:
            gain = 100 - pc.learned[name]
        pc.learned[name] = min(pc.learned[name] + gain, 100)
        ch.send("You have learned %d%% of your %s ability.\n" % (gain, name))
    act("$p explodes into tiny fragments of ivory.", ch, obj, None, merc.TO_CHAR)
    obj.extract()


@api.on_invoke(EARTHEN)
def invoke_prog_charm_earthen_vitality(ctx: Ctx) -> None:
    """KBK iprog.c 4123-4142: 15% more hit points until death."""
    state = api.pack_module("kbk/lib/state.py")
    handler = api.pack_module("kbk/lib/sys_handler.py")
    ch, obj = _who(ctx)
    ch.affect_add(
        handler.init_affect(
            "vitality",
            ch.level,
            -1,
            location=merc.APPLY_HIT,
            modifier=int(ch.max_hit * 0.15),
            aftype=state.AFT_SKILL,
        )
    )
    ch.send("You will be more healthy until your next death.\n")
    act("$p explodes into tiny fragments of clay.", ch, obj, None, merc.TO_CHAR)
    obj.extract()


@api.on_invoke(DRAGONBONE)
def invoke_prog_charm_dragonbone_strength(ctx: Ctx) -> None:
    """KBK iprog.c 4144-4164: dragon might until death."""
    state = api.pack_module("kbk/lib/state.py")
    handler = api.pack_module("kbk/lib/sys_handler.py")
    ch, obj = _who(ctx)
    ch.affect_add(
        handler.init_affect("dragon might", ch.level, -1, aftype=state.AFT_SKILL, msg="grants invariable strength")
    )
    ch.send("The might of the dragon-kind strengthens your arms.\n")
    act("$p explodes into tiny fragments of dragonbone.", ch, obj, None, merc.TO_CHAR)
    obj.extract()


def _hunted(mob: Npc) -> Living | None:
    """KBK mob->hunting: whom the demon was sent after (Char.hunting, an id)."""
    number = cast("int", mob.packs["kbk"].hunting)
    return instance.characters.get(number) if number else None


def pulse_prog_sequestered(ctx: Ctx) -> None:
    """KBK mprog.c 968-1006: a sequestered demon follows its quarry and
    strikes; with none, or once its quarry is a ghost, it fades."""
    state = api.pack_module("kbk/lib/state.py")
    mob = cast("Npc", ctx.mob)
    victim = _hunted(mob)
    if victim is None or mob.in_room is None or victim.in_room is None:
        act("$n fades away into the gloom.", mob, None, None, merc.TO_ALL)
        mob.extract(True)
        return
    if mob.position < merc.POS_STANDING:
        mob.position = merc.POS_STANDING
    if state.is_ghost(victim):
        act("Having finished it's task, $n fades into the gloom.", mob, None, None, merc.TO_ALL)
        mob.extract(True)
        return
    if game_utils.number_percent() > 50:
        return
    if mob.fighting is not None and mob.fighting is not victim:
        fight.stop_fighting(mob, True)
    if victim.in_room.vnum != mob.in_room.vnum:
        act("$n disappears in a flash of black light.", mob, None, None, merc.TO_ALL)
        state.move(mob, victim.in_room)
        act("$n appears in a flash of black light.", mob, None, None, merc.TO_ALL)
    fight.multi_hit(mob, victim, merc.TYPE_UNDEFINED)


def fight_prog_sequestered(ctx: Ctx) -> None:
    """KBK mprog.c 1008-1054: each demon's own attack."""
    magic = api.pack_module("kbk/lib/magic.py")
    state = api.pack_module("kbk/lib/state.py")
    handler = api.pack_module("kbk/lib/sys_handler.py")
    mob = cast("Npc", ctx.mob)
    if game_utils.number_percent() > 50:
        return
    ch = mob.fighting
    if ch is None or (ch.fighting is not mob and mob.fighting is not ch):
        return
    if mob.vnum == REVENANT:
        act("$n rakes its bony claw across your face!", mob, None, ch, merc.TO_VICT)
        act("$n rakes its bony claw across $N's face!", mob, None, ch, merc.TO_NOTVICT)
        kbk_fight = api.pack_module("kbk/lib/fight.py")
        kbk_fight.one_hit_new(
            mob,
            ch,
            merc.TYPE_UNDEFINED,
            kbk_fight.HIT_NOSPECIALS,
            kbk_fight.HIT_UNBLOCKABLE,
            kbk_fight.HIT_NOADD,
            300,
            "savage clawing",
        )
    elif mob.vnum == APPARITION:
        magic.cast_spell("vampiric touch", 70, mob, ch, merc.TARGET_CHAR)
    elif mob.vnum == DEVIL:
        if not ch.is_affected("hold person") and not handler_magic.saves_spell(60, ch, merc.DAM_OTHER):
            ch.affect_add(handler.init_affect("hold person", ch.level, 0, aftype=state.AFT_MALADY))
            ch.send("Your muscles stop responding as the terror of the Abyss strikes you!\n")
            act("$n suddenly stiffens up, $s face the only sign of the terrors $e faces.", ch, None, None, merc.TO_ROOM)


for _vnum in (REVENANT, APPARITION, DEVIL):
    api.on_pulse(mob=_vnum)(pulse_prog_sequestered)
    api.on_fight(mob=_vnum)(fight_prog_sequestered)


@api.on_quaff(RIGHT_ELIXIR)
@api.on_quaff(WRONG_ELIXIR)
def quaff_lich_elixir(ctx: Ctx) -> bool:
    """KBK act_obj.c do_quaff 2207-2236. The lich quest reads the level of the
    affect: 59 is the right elixir, 60 the wrong."""
    state = api.pack_module("kbk/lib/state.py")
    obj = cast("Items", ctx.obj)
    cast("Living", ctx.actor).affect_add(
        api.pack_module("kbk/lib/sys_handler.py").init_affect(
            "lich elixir affect",
            59 if obj.vnum == RIGHT_ELIXIR else 60,
            -1,
            location=APPLY_ENHANCED_MOD,
            modifier=8,
            aftype=state.AFT_INVIS,
        )
    )
    obj.extract()
    return True
