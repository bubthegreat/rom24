"""KBK magic.c spells that stock also has, whose KBK body differs
(protection evil to lightning breath). Each takes the place of core's
(override=True); with the pack off, core's is back. Each comment at
``override`` says how KBK's differs from core's."""

from __future__ import annotations

from typing import TYPE_CHECKING, cast

from rom24 import (
    api,
    const,
    effects,
    fight,
    game_utils,
    handler_game,
    handler_magic,
    hooks,
    instance,
    merc,
    nanny,
    state_checks,
)
from rom24.flags import ActFlag, AffectFlag, CommFlag, ExtraFlag, ImmFlag, PlrFlag, RoomFlag

if TYPE_CHECKING:
    from collections.abc import Callable

    from rom24.const import SpellFun
    from rom24.effects import Target
    from rom24.handler_item import Items
    from rom24.handler_npc import Npc
    from rom24.handler_room import Room
    from rom24.living import Living

ROOM_VNUM_TEMPLE = 3001  # KBK merc.h 1763
HOMETOWN_RECALL = (0, 3054, 9609, 768, 20463, 1213)  # KBK tables.c hometown_table 136-146: each town's recall
DAM_REDUX_SANC, DAM_REDUX_BLACK_SANC = 50, 65  # KBK magic.h 425-426


def _room_cabal(room: Room) -> str:
    """KBK room->cabal: the cabal a room belongs to ("": none)."""
    return cast("str", room.packs["kbk"].cabal)


def _explore(room: Room) -> bool:
    """KBK merc.h IS_EXPLORE 3245: the room's area counts for exploration."""
    area = room.in_area
    return bool(area is not None and area.packs["kbk"].explore)


def _is_ghost(ch: Living) -> bool:
    """KBK's ch->ghost > 0: this pack's permanent ghost (hooks/ghosts.py)."""
    return bool(ch.is_pc and api.pack_module("kbk/lib/state.py").char(ch).ghost)


def _garble(ch: Living, text: str) -> str:
    """KBK act_comm.c garble 799-823: one under garble says random letters
    (a copy of commands/cmds_world_skills.py's)."""
    if not ch.is_affected("garble"):
        return text
    out = []
    for letter in text:
        if "A" <= letter <= "Z":
            out.append(chr(game_utils.number_range(65, 90)))
        elif "a" <= letter <= "z":
            out.append(chr(game_utils.number_range(97, 122)))
        else:
            out.append(letter)
    return "".join(out)


def _myell(ch: Living, argument: str) -> None:
    """KBK act_comm.c do_myell 1358-1413: the yell of a victim, made by the
    game (a copy of commands/cmds_world_skills.py's). Nobody is in a cabal
    here yet, so all hear the plain yell."""
    if ch.invis_level >= merc.LEVEL_HERO:
        return
    if ch.comm & CommFlag.NOSHOUT:
        ch.send("You can't yell.\n")
        return
    if not argument:
        ch.send("Yell what?\n")
        return
    if ch.is_affected("tigerclaw"):
        ch.send("Your throat constricts too painfully.\n")
        return
    if ch.is_affected("gag"):
        ch.send("You find difficultly talking.\n")
        return
    argument = _garble(ch, argument)
    if ch.is_affected("deafen"):
        argument = argument.upper()
    handler_game.act("You yell '$t'", ch, argument, None, merc.TO_CHAR)
    for d in merc.descriptor_list:
        other = cast("Living", d.character)  # Living: the con_playing test first (a playing descriptor holds its character)
        if (
            d.is_connected(nanny.con_playing)
            and other is not ch
            and other.in_room is not None
            and other.in_room.area == cast("Room", ch.in_room).area  # Room: the yeller is somewhere
            and not other.comm & CommFlag.QUIET
        ):
            argument = _garble(ch, argument)
            handler_game.act("$n yells '$t'", ch, argument, other, merc.TO_VICT)


def _random_room(ch: Living) -> Room:
    """KBK act_enter.c get_random_room 37-50: stock's, and never a room
    without gates."""
    no_gate = api.pack_module("kbk/lib/state.py").flag(RoomFlag, "no_gate")
    while True:
        ids = instance.instances_by_room.get(game_utils.number_range(0, 65535))
        if not ids:
            continue
        room = instance.rooms[ids[0]]
        if (
            ch.can_see_room(room.instance_id)
            and not room.is_private()
            and not room.room_flags & (RoomFlag.PRIVATE | RoomFlag.SOLITARY | RoomFlag.SAFE | no_gate)
            and (ch.is_npc() or ch.act & ActFlag.AGGRESSIVE or not room.room_flags & RoomFlag.LAW)
        ):
            return room


def _room_of(vnum: int) -> Room | None:
    ids = instance.instances_by_room.get(vnum)
    return instance.rooms[ids[0]] if ids else None


# --- protection -------------------------------------------------------------------------


def _protection(ctx: api.SpellCtx, bit: AffectFlag, rejected: bool, refusal: str, msg: str, felt: str, told: str) -> None:
    """KBK magic.c spell_protection_evil 4581-4619 and spell_protection_good
    4621-4659: two affects, one of saves and one that says what it does."""
    helpers = api.pack_module("kbk/lib/spells_magicB_helpers.py")
    ch = ctx.ch
    victim = cast("Living", ctx.target)  # Living: a TAR_CHAR_SELF spell's target is a character
    if rejected:
        victim.send(refusal)
        return
    if victim.is_affected(AffectFlag.PROTECT_EVIL) or victim.is_affected(AffectFlag.PROTECT_GOOD):
        if victim is ch:
            ch.send("You are already protected.\n")
        else:
            handler_game.act("$N is already protected.", ch, None, victim, merc.TO_CHAR)
        return
    aftype = helpers.spell_aftype(ch)
    victim.affect_add(
        helpers.affect(ctx.sn, ctx.level, 24, location=merc.APPLY_SAVING_SPELL, modifier=-1, bitvector=bit, aftype=aftype)
    )
    if bit == AffectFlag.PROTECT_EVIL:  # KBK tells the victim before the second affect for evil, after it for good
        victim.send(felt)
    victim.affect_add(helpers.affect(ctx.sn, ctx.level, 24, bitvector=bit, aftype=aftype, msg=msg))
    if bit == AffectFlag.PROTECT_GOOD:
        victim.send(felt)
    if ch is not victim:
        handler_game.act(told, ch, None, victim, merc.TO_CHAR)


@api.spell(
    "protection evil",
    skill_level={},
    rating={},
    target=merc.TAR_CHAR_SELF,
    min_pos=merc.POS_STANDING,
    slot=34,
    min_mana=5,
    beats=12,
    noun_damage="",
    msg_off="You feel less protected.",
    msg_obj="",
    override=True,  # KBK: the evil cannot have it, and a second affect tells of the 25% less damage
)
def spell_protection_evil(ctx: api.SpellCtx) -> None:
    """KBK magic.c spell_protection_evil 4581-4619."""
    state = api.pack_module("kbk/lib/state.py")
    victim = cast("Living", ctx.target)  # Living: as above
    _protection(
        ctx, AffectFlag.PROTECT_EVIL, state.is_evil(victim), "Your soul rejects the purity.\n",
        "reduces damage from evil opponents by 25%", "You feel holy and pure.\n", "$N is protected from evil.",
    )


@api.spell(
    "protection good",
    skill_level={},
    rating={},
    target=merc.TAR_CHAR_SELF,
    min_pos=merc.POS_STANDING,
    slot=514,
    min_mana=5,
    beats=12,
    noun_damage="",
    msg_off="You feel less protected.",
    msg_obj="",
    override=True,  # KBK: the good cannot have it, and a second affect tells of the 25% less damage
)
def spell_protection_good(ctx: api.SpellCtx) -> None:
    """KBK magic.c spell_protection_good 4621-4659."""
    state = api.pack_module("kbk/lib/state.py")
    victim = cast("Living", ctx.target)  # Living: as above
    _protection(
        ctx, AffectFlag.PROTECT_GOOD, state.is_good(victim), "Your soul rejects the corruption.\n",
        "reduces damage from good opponents by 25%", "You feel aligned with darkness.\n", "$N is protected from good.",
    )


# --- ray of truth, remove curse ---------------------------------------------------------


@api.spell(
    "ray of truth",
    skill_level={},
    rating={},
    target=merc.TAR_CHAR_OFFENSIVE,
    min_pos=merc.POS_FIGHTING,
    slot=518,
    min_mana=20,
    beats=12,
    noun_damage="ray of truth",
    msg_off="!Ray of Truth!",
    msg_obj="",
    override=True,  # KBK: dice(level, 5) + 20, halved for one not evil; stock weighs it by the alignment
)
def spell_ray_of_truth(ctx: api.SpellCtx) -> None:
    """KBK magic.c spell_ray_of_truth 4661-4691."""
    state = api.pack_module("kbk/lib/state.py")
    kbk_fight = api.pack_module("kbk/lib/fight.py")
    ch, level = ctx.ch, ctx.level
    victim = cast("Living", ctx.target)  # Living: a TAR_CHAR_OFFENSIVE spell's target is a character
    if state.is_evil(ch):
        victim = ch
        ch.send("The energy explodes inside you!\n")
    if victim is not ch:
        handler_game.act("$n raises $s hand, and a blinding ray of light shoots forth!", ch, None, None, merc.TO_ROOM)
        ch.send("You raise your hand and a blinding ray of light shoots forth!\n")
    if state.is_good(victim):
        handler_game.act("$n seems unharmed by the light.", victim, None, victim, merc.TO_ROOM)
        victim.send("The light seems powerless to affect you.\n")
        return
    dam = game_utils.dice(level, 5) + 20
    if handler_magic.saves_spell(level, victim, merc.DAM_HOLY):
        dam //= 2
    if not state.is_evil(victim):
        dam //= 2
    kbk_fight.damage(ch, victim, dam, ctx.sn, merc.DAM_HOLY, True)
    blindness = cast("SpellFun", const.skill_table["blindness"].spell_fun)  # SpellFun: blindness has code (core's or KBK's)
    blindness("blindness", 3 * level // 4, ch, victim, merc.TARGET_CHAR)


@api.spell(
    "remove curse",
    skill_level={},
    rating={},
    target=merc.TAR_OBJ_CHAR_DEF,
    min_pos=merc.POS_STANDING,
    slot=35,
    min_mana=5,
    beats=12,
    noun_damage="",
    msg_off="!Remove Curse!",
    msg_obj="",
    override=True,  # KBK: no object is beyond it (no NO_UNCURSE), and KBK's saves_dispel and check_dispel
)
def spell_remove_curse(ctx: api.SpellCtx) -> None:
    """KBK magic.c spell_remove_curse 4784-4835."""
    helpers = api.pack_module("kbk/lib/spells_magicB_helpers.py")
    ch, level = ctx.ch, ctx.level
    cursed = ExtraFlag.NO_DROP | ExtraFlag.NO_REMOVE
    if ctx.target_type == merc.TARGET_ITEM:
        obj = cast("Items", ctx.target)  # Items: TARGET_ITEM's target is an object
        if obj.extra_flags & cursed:
            if not helpers.saves_dispel(level + 2, obj.level, 0):
                obj.extra_flags &= ~cursed
                handler_game.act("$p glows blue.", ch, obj, None, merc.TO_ALL)
                return
            handler_game.act("The curse on $p is beyond your power.", ch, obj, None, merc.TO_CHAR)
            return
        handler_game.act("There doesn't seem to be a curse on $p.", ch, obj, None, merc.TO_CHAR)
        return
    victim = cast("Living", ctx.target)  # Living: the object case returned
    if helpers.check_dispel(level, victim, "curse"):
        victim.send("You feel better.\n")
        handler_game.act("$n looks more relaxed.", victim, None, None, merc.TO_ROOM)
    # KBK walks ch->carrying, worn things too: the port's victim.items (core's remove curse).
    for item_id in victim.items:
        obj = instance.items[item_id]
        if obj.extra_flags & cursed and not helpers.saves_dispel(level, obj.level, 0):
            obj.extra_flags &= ~cursed
            handler_game.act("Your $p glows blue.", victim, obj, None, merc.TO_CHAR)
            handler_game.act("$n's $p glows blue.", victim, obj, None, merc.TO_ROOM)
            break


# --- sanctuary, shield, stone skin ------------------------------------------------------


@api.spell(
    "sanctuary",
    skill_level={},
    rating={},
    target=merc.TAR_CHAR_DEFENSIVE,
    min_pos=merc.POS_STANDING,
    slot=36,
    min_mana=75,
    beats=12,
    noun_damage="",
    msg_off="The white aura around your body fades.",
    msg_obj="",
    override=True,  # KBK: zealots and paladins grant it only to themselves; one evil with shroud makes it black
)
def spell_sanctuary(ctx: api.SpellCtx) -> None:
    """KBK magic.c spell_sanctuary 4837-4901."""
    helpers = api.pack_module("kbk/lib/spells_magicB_helpers.py")
    state = api.pack_module("kbk/lib/state.py")
    ch, level = ctx.ch, ctx.level
    victim = cast("Living", ctx.target)  # Living: a TAR_CHAR_DEFENSIVE spell's target is a character
    if victim.is_affected(AffectFlag.SANCTUARY):
        if victim is ch:
            ch.send("You are already in sanctuary.\n")
        else:
            handler_game.act("$N is already in sanctuary.", ch, None, victim, merc.TO_CHAR)
        return
    # KBK's ch->class: CLASS_ZEALOT 2, CLASS_PALADIN 3 (a mob's is 0).
    guild = ch.guild.name if ch.is_pc and ch.guild else ""
    if ch is not victim and guild in ("zealot", "paladin"):
        ch.send("You can only grant this supplications on yourself.\n")
        return
    if 50 < state.skill(ch, "shroud") and not state.cabal_down(ch, "empire", True) and state.is_evil(ch):
        af = helpers.affect(
            "shroud", level, level // 6, bitvector=AffectFlag.SANCTUARY, aftype=state.AFT_POWER,
            msg="reduces damage taken by %d%%" % DAM_REDUX_BLACK_SANC,
        )
        victim.affect_add(af)
        ch.send("You reverse the polarity of your sanctuary to negative energy.\n")
        handler_game.act("$n is surrounded by a black aura.", victim, None, None, merc.TO_ROOM)
        victim.send("You are surrounded by a black aura.\n")
        return
    af = helpers.affect(
        ctx.sn, level, level // 6, bitvector=AffectFlag.SANCTUARY, aftype=helpers.spell_aftype(ch),
        msg="reduces damage taken by %d%%" % DAM_REDUX_SANC,
    )
    victim.affect_add(af)
    handler_game.act("$n is surrounded by a white aura.", victim, None, None, merc.TO_ROOM)
    victim.send("You are surrounded by a white aura.\n")


@api.spell(
    "shield",
    skill_level={},
    rating={},
    target=merc.TAR_CHAR_DEFENSIVE,
    min_pos=merc.POS_STANDING,
    slot=67,
    min_mana=12,
    beats=12,
    noun_damage="",
    msg_off="Your force shield shimmers then fades away.",
    msg_obj="",
    override=True,  # KBK: 5% less damage, no armor; 14 + level hours (stock: -20 armor, 8 + level)
)
def spell_shield(ctx: api.SpellCtx) -> None:
    """KBK magic.c spell_shield 4903-4928."""
    helpers = api.pack_module("kbk/lib/spells_magicB_helpers.py")
    ch = ctx.ch
    victim = cast("Living", ctx.target)  # Living: as above
    if victim.is_affected(ctx.sn):
        if victim is ch:
            ch.send("You are already shielded from harm.\n")
        else:
            handler_game.act("$N is already protected by a shield.", ch, None, victim, merc.TO_CHAR)
        return
    victim.affect_add(
        helpers.affect(ctx.sn, ctx.level, 14 + ctx.level, aftype=helpers.spell_aftype(ch), msg="reduces damage taken by 5%")
    )
    handler_game.act("$n is surrounded by a force shield.", victim, None, None, merc.TO_ROOM)
    victim.send("You are surrounded by a force shield.\n")


@api.spell(
    "stone skin",
    skill_level={},
    rating={},
    target=merc.TAR_CHAR_SELF,
    min_pos=merc.POS_STANDING,
    slot=66,
    min_mana=50,
    beats=12,
    noun_damage="",
    msg_off="Your skin feels soft again.",
    msg_obj="",
    override=True,  # KBK: 20% less damage, no armor (stock: -40 armor)
)
def spell_stone_skin(ctx: api.SpellCtx) -> None:
    """KBK magic.c spell_stone_skin 5066-5093. As KBK, the caster's own
    affect is the one that stops it."""
    helpers = api.pack_module("kbk/lib/spells_magicB_helpers.py")
    ch = ctx.ch
    victim = cast("Living", ctx.target)  # Living: as above
    if ch.is_affected(ctx.sn):
        if victim is ch:
            ch.send("Your skin is already as hard as a rock.\n")
        else:
            handler_game.act("$N is already as hard as can be.", ch, None, victim, merc.TO_CHAR)
        return
    victim.affect_add(
        helpers.affect(ctx.sn, ctx.level, ctx.level, aftype=helpers.spell_aftype(ch), msg="reduces damage taken by 20%")
    )
    handler_game.act("$n's skin turns to stone.", victim, None, None, merc.TO_ROOM)
    victim.send("Your skin turns to stone.\n")


# --- shocking grasp, sleep, slow, weaken ------------------------------------------------

# KBK magic.c spell_shocking_grasp 4933-4941 (stock has 0 below level 7).
_GRASP = (
    0,
    0, 0, 0, 16, 18, 20, 20, 25, 29, 33,
    36, 39, 39, 39, 40, 40, 41, 41, 42, 42,
    43, 43, 44, 44, 45, 45, 46, 46, 47, 47,
    48, 48, 49, 49, 50, 50, 51, 51, 52, 52,
    53, 53, 54, 54, 55, 55, 56, 56, 57, 57,
)


@api.spell(
    "shocking grasp",
    skill_level={},
    rating={},
    target=merc.TAR_CHAR_OFFENSIVE,
    min_pos=merc.POS_FIGHTING,
    slot=53,
    min_mana=15,
    beats=12,
    noun_damage="shocking grasp",
    msg_off="!Shocking Grasp!",
    msg_obj="",
    override=True,  # KBK: its table hurts from level 4 (stock's from 7)
)
def spell_shocking_grasp(ctx: api.SpellCtx) -> None:
    """KBK magic.c spell_shocking_grasp 4930-4950."""
    kbk_fight = api.pack_module("kbk/lib/fight.py")
    victim = cast("Living", ctx.target)  # Living: a TAR_CHAR_OFFENSIVE spell's target is a character
    level = max(0, min(ctx.level, len(_GRASP) - 1))
    dam = game_utils.number_range(_GRASP[level] // 2, _GRASP[level] * 2)
    if handler_magic.saves_spell(level, victim, merc.DAM_LIGHTNING):
        dam //= 2
    kbk_fight.damage(ctx.ch, victim, dam, ctx.sn, merc.DAM_LIGHTNING, True)


@api.spell(
    "sleep",
    skill_level={},
    rating={},
    target=merc.TAR_CHAR_OFFENSIVE,
    min_pos=merc.POS_STANDING,
    slot=38,
    min_mana=15,
    beats=12,
    noun_damage="",
    msg_off="You feel less tired.",
    msg_obj="",
    override=True,  # KBK: saves at level - 1, lasts 5 hours, a lich and a cabal's outer guard resist, and the caster is told
)
def spell_sleep(ctx: api.SpellCtx) -> None:
    """KBK magic.c spell_sleep 4952-4988."""
    helpers = api.pack_module("kbk/lib/spells_magicB_helpers.py")
    state = api.pack_module("kbk/lib/state.py")
    ch, level = ctx.ch, ctx.level
    victim = cast("Living", ctx.target)  # Living: as above
    if (
        victim.is_affected(AffectFlag.SLEEP)
        or (victim.is_npc() and victim.act & ActFlag.UNDEAD)
        or level + 2 < victim.level
        or handler_magic.saves_spell(level - 1, victim, merc.DAM_CHARM)
        or victim.race.name == "lich"
    ):
        handler_game.act("$N resisted your sleep spell.", ch, None, victim, merc.TO_CHAR)
        return
    if state.cabal_outer_guard(victim):
        handler_game.act("$N resisted your sleep spell.", ch, None, victim, merc.TO_CHAR)
        return
    af = helpers.affect(ctx.sn, level, 5, bitvector=AffectFlag.SLEEP, aftype=state.AFT_SPELL, msg="afflicts sleep")
    victim.affect_join(af)
    if state_checks.IS_AWAKE(victim):
        victim.send("You feel very sleepy ..... zzzzzz.\n")
        handler_game.act("$n goes to sleep.", victim, None, None, merc.TO_ROOM)
        victim.position = merc.POS_SLEEPING


@api.spell(
    "slow",
    skill_level={},
    rating={},
    target=merc.TAR_CHAR_DEFENSIVE,
    min_pos=merc.POS_FIGHTING,
    slot=515,
    min_mana=30,
    beats=12,
    noun_damage="",
    msg_off="You feel yourself speed up.",
    msg_obj="",
    override=True,  # KBK: one's foe is the target in a fight, and the victim yells and attacks; haste is stripped, not dispelled
)
def spell_slow(ctx: api.SpellCtx) -> None:
    """KBK magic.c spell_slow 4990-5064."""
    helpers = api.pack_module("kbk/lib/spells_magicB_helpers.py")
    state = api.pack_module("kbk/lib/state.py")
    kbk_fight = api.pack_module("kbk/lib/fight.py")
    ch, level = ctx.ch, ctx.level
    victim = cast("Living", ctx.target)  # Living: a TAR_CHAR_DEFENSIVE spell's target is a character
    if not helpers.trusts(ch, victim) and _is_ghost(ch):
        ch.send("You cannot cast that aggressively as a ghost!")
        return
    if not helpers.trusts(ch, victim) and _is_ghost(victim):
        ch.send("You cannot cast that aggressively at a ghost!")
        return
    if ch.fighting is not None:
        victim = ch.fighting
    # KBK: victim != ch && (victim != ch->fighting || !trusts(ch, victim)); trusts is false for another.
    if victim is not ch:
        _myell(victim, "Die, %s, you sorcerous dog!" % ch.name)
        kbk_fight.multi_hit(victim, ch, merc.TYPE_UNDEFINED)
    if victim.is_affected(ctx.sn) or victim.is_affected(AffectFlag.SLOW):
        if victim is ch:
            ch.send("You can't move any slower!\n")
        else:
            handler_game.act("$N can't get any slower than that.", ch, None, victim, merc.TO_CHAR)
        return
    if victim is not ch and (handler_magic.saves_spell(level, victim, merc.DAM_OTHER) or victim.imm_flags & ImmFlag.MAGIC):
        ch.send("Nothing seemed to happen.\n")
        victim.send("You feel momentarily lethargic.\n")
        return
    if victim.is_affected(AffectFlag.HASTE):
        victim.affect_strip("haste")
        victim.affected_by &= ~AffectFlag.HASTE
        victim.send("You start moving at normal speed again.\n")
        handler_game.act("$n starts moving at normal speed again.", victim, None, None, merc.TO_ROOM)
        return
    modifier = -1 - (level >= 18) - (level >= 25) - (level >= 32)
    af = helpers.affect(
        ctx.sn, level, level // 4, location=merc.APPLY_DEX, modifier=modifier, bitvector=AffectFlag.SLOW,
        aftype=state.AFT_SPELL, msg="reduces likelihood of attacks and decreases dexterity by %d" % modifier,
    )
    victim.affect_add(af)
    victim.send("You feel yourself moving more slowly.\n")
    handler_game.act("$n is moving more slowly.", victim, None, None, merc.TO_ROOM)
    # KBK: if (!trusts(ch, victim)) multi_hit(victim, ch). A mob slowing itself
    # would strike itself there; it is left out (victim is ch).
    if not helpers.trusts(ch, victim) and victim is not ch:
        kbk_fight.multi_hit(victim, ch, merc.TYPE_UNDEFINED)


@api.spell(
    "weaken",
    skill_level={},
    rating={},
    target=merc.TAR_CHAR_OFFENSIVE,
    min_pos=merc.POS_FIGHTING,
    slot=68,
    min_mana=20,
    beats=12,
    noun_damage="spell",
    msg_off="You feel stronger.",
    msg_obj="",
    override=True,  # KBK: -level/8 strength (stock -level/5), and the caster is told of a failure
)
def spell_weaken(ctx: api.SpellCtx) -> None:
    """KBK magic.c spell_weaken 5267-5290."""
    helpers = api.pack_module("kbk/lib/spells_magicB_helpers.py")
    ch, level = ctx.ch, ctx.level
    victim = cast("Living", ctx.target)  # Living: as above
    if victim.is_affected(ctx.sn) or handler_magic.saves_spell(level, victim, merc.DAM_OTHER):
        ch.send("You failed to weaken them.\n")
        return
    af = helpers.affect(
        ctx.sn, level, level // 2, location=merc.APPLY_STR, modifier=-1 * (level // 8), bitvector=AffectFlag.WEAKEN,
        aftype=helpers.spell_aftype(ch),
    )
    victim.affect_add(af)
    victim.send("You feel your strength slip away.\n")
    handler_game.act("$n looks tired and weak.", victim, None, None, merc.TO_ROOM)


# --- summon, teleport, word of recall ---------------------------------------------------


@api.spell(
    "summon",
    skill_level={},
    rating={},
    target=merc.TAR_IGNORE,
    min_pos=merc.POS_STANDING,
    slot=40,
    min_mana=100,
    beats=12,
    noun_damage="",
    msg_off="!Summon!",
    msg_obj="",
    override=True,  # KBK: only within the area, never from or to an area to explore, a shopkeeper or a mob with a special; all may save
)
def spell_summon(ctx: api.SpellCtx) -> None:
    """KBK magic.c spell_summon 5095-5112."""
    helpers = api.pack_module("kbk/lib/spells_magicB_helpers.py")
    state = api.pack_module("kbk/lib/state.py")
    ch, level = ctx.ch, ctx.level
    here = cast("Room", ch.in_room)  # Room: a caster stands somewhere
    no_summon = state.flag(RoomFlag, "no_summon")
    victim = ch.get_char_world(handler_magic.target_name)
    there = victim.in_room if victim is not None else None
    if (
        victim is None
        or victim is ch
        or there is None
        or (not victim.is_npc() and there.in_area is not here.in_area)
        or here.room_flags & RoomFlag.SAFE
        or (victim.is_npc() and victim.is_affected(AffectFlag.CHARM) and there.in_area is not here.in_area)
        or there.room_flags & RoomFlag.SAFE
        or here.room_flags & no_summon
        or there.room_flags & no_summon
        or (victim.is_npc() and victim.act & ActFlag.AGGRESSIVE)
        or victim.level >= level + 5
        or (not victim.is_npc() and victim.level >= merc.LEVEL_IMMORTAL)
        or victim.fighting is not None
        or _explore(here)
        or _explore(there)
        or (victim.is_npc() and victim.imm_flags & ImmFlag.SUMMON)
        or (victim.is_npc() and cast("Npc", victim).pShop is not None)  # Npc: is_npc() on the line
        or (victim.is_npc() and cast("Npc", victim).spec_fun is not None)  # Npc: as above
        or (not victim.is_npc() and not helpers.can_pk(ch, victim) and victim.act & PlrFlag.NOSUMMON)
        or handler_magic.saves_spell(level, victim, merc.DAM_OTHER)
    ):
        ch.send("You failed.\n")
        return
    if hooks.refused(ch, "cast", victim):  # the engine's question (a ghost's, hooks/ghosts.py), as core's summon
        return
    handler_game.act("$n disappears suddenly.", victim, None, None, merc.TO_ROOM)
    there.get(victim)
    here.put(victim)
    handler_game.act("$n arrives suddenly.", victim, None, None, merc.TO_ROOM)
    handler_game.act("$n has summoned you!", ch, None, victim, merc.TO_VICT)
    victim.do_look("auto")


@api.spell(
    "teleport",
    skill_level={},
    rating={},
    target=merc.TAR_CHAR_SELF,
    min_pos=merc.POS_FIGHTING,
    slot=2,
    min_mana=50,
    beats=12,
    noun_damage="",
    msg_off="!Teleport!",
    msg_obj="",
    override=True,  # KBK: only oneself, no save; never to a room of no recall, an area to explore or a cabal's
)
def spell_teleport(ctx: api.SpellCtx) -> None:
    """KBK magic.c spell_teleport 5114-5139."""
    ch = ctx.ch
    victim = cast("Living", ctx.target)  # Living: a TAR_CHAR_SELF spell's target is a character
    room = victim.in_room
    if (
        room is None
        or (not ch.is_npc() and room.room_flags & RoomFlag.NO_RECALL)
        or (victim is not ch and victim.imm_flags & ImmFlag.SUMMON)
        or (not ch.is_npc() and victim.fighting is not None)
        or victim is not ch
    ):
        ch.send("You failed.\n")
        return
    while True:
        destination = _random_room(victim)
        if not destination.room_flags & RoomFlag.NO_RECALL and not _explore(destination) and not _room_cabal(destination):
            break
    if victim is not ch:
        victim.send("You have been teleported!\n")
    handler_game.act("$n vanishes!", victim, None, None, merc.TO_ROOM)
    room.get(victim)
    destination.put(victim)
    handler_game.act("$n slowly fades into existence.", victim, None, None, merc.TO_ROOM)
    victim.do_look("auto")


@api.spell(
    "word of recall",
    skill_level={},
    rating={},
    target=merc.TAR_CHAR_DEFENSIVE,
    min_pos=merc.POS_FIGHTING,
    slot=42,
    min_mana=5,
    beats=12,
    noun_damage="",
    msg_off="!Word of Recall!",
    msg_obj="",
    override=True,  # KBK: to the victim's hometown, only one's group, not from a cabal's room or under insects or aristaeia
)
def spell_word_of_recall(ctx: api.SpellCtx) -> None:
    """KBK magic.c spell_word_of_recall 5295-5355."""
    state = api.pack_module("kbk/lib/state.py")
    ch = ctx.ch
    victim = cast("Living", ctx.target)  # Living: a TAR_CHAR_DEFENSIVE spell's target is a character
    if victim.is_npc():
        return
    if not ch.is_same_group(victim):
        ch.send("You can only recall those in your own group.\n")
        return
    if ch.is_affected("insect swarm"):
        ch.send(
            "You attempt to transport yourself to safety but loose your concentration as you are bitten by yet another insect.\n"
        )
        return
    hometown = cast("int", state.char(victim).hometown)
    location = _room_of(HOMETOWN_RECALL[hometown]) if 0 <= hometown < len(HOMETOWN_RECALL) else None
    if location is None:
        location = _room_of(ROOM_VNUM_TEMPLE)
        if location is None:
            victim.send("You are completely lost.\n")
            return
    room = cast("Room", victim.in_room)  # Room: the target stands somewhere
    consecrated = state.flag(RoomFlag, "consecrated")
    if (
        (room.room_flags & RoomFlag.NO_RECALL and not room.room_flags & consecrated)
        or victim.is_affected(AffectFlag.CURSE)
        or victim.is_affected("aristaeia")
    ):
        victim.send("Spell failed.\n")
        return
    if _room_cabal(room) and _room_cabal(room) != state.char(victim).cabal:
        victim.send("Spell failed.\n")
        return
    if victim.fighting is not None:
        fight.stop_fighting(victim, True)
    ch.move //= 2
    if ch.is_affected("camouflage"):
        ch.affect_strip("camouflage")
        handler_game.act("$n steps out from $s cover.", ch, None, None, merc.TO_ROOM)
        ch.send("You step out from your cover.\n")
    handler_game.act("$n disappears.", victim, None, None, merc.TO_ROOM)
    room.get(victim)
    location.put(victim)
    handler_game.act("$n appears in the room.", victim, None, None, merc.TO_ROOM)
    victim.do_look("auto")


# --- the breaths ------------------------------------------------------------------------


@api.spell(
    "acid breath",
    skill_level={},
    rating={},
    target=merc.TAR_CHAR_OFFENSIVE,
    min_pos=merc.POS_FIGHTING,
    slot=200,
    min_mana=100,
    beats=24,
    noun_damage="blast of acid",
    msg_off="!Acid Breath!",
    msg_obj="",
    override=True,  # KBK: hit/9 + dice(level, 4), at most one's hit points (stock: from hp and dice(level, 16))
)
def spell_acid_breath(ctx: api.SpellCtx) -> None:
    """KBK magic.c spell_acid_breath 5362-5395."""
    kbk_fight = api.pack_module("kbk/lib/fight.py")
    ch, level, sn = ctx.ch, ctx.level, ctx.sn
    victim = cast("Living", ctx.target)  # Living: a TAR_CHAR_OFFENSIVE spell's target is a character
    handler_game.act("$n spits acid at $N.", ch, None, victim, merc.TO_NOTVICT)
    handler_game.act("$n spits a stream of corrosive acid at you.", ch, None, victim, merc.TO_VICT)
    handler_game.act("You spit acid at $N.", ch, None, victim, merc.TO_CHAR)
    dam = min(ch.hit // 9 + game_utils.dice(level, 4), ch.hit)
    if handler_magic.saves_spell(level, victim, merc.DAM_ACID):
        effects.acid_effect(victim, level // 2, dam // 4, merc.TARGET_CHAR)
        kbk_fight.damage(ch, victim, dam // 2, sn, merc.DAM_ACID, True)
    else:
        effects.acid_effect(victim, level, dam, merc.TARGET_CHAR)
        kbk_fight.damage(ch, victim, dam, sn, merc.DAM_ACID, True)


def _cone(
    ctx: api.SpellCtx, dam: int, dam_type: int, effect: Callable[[Target, int, int, int], None], skip: Callable[[Living], bool]
) -> None:
    """KBK magic.c spell_fire_breath 5428-5465 and spell_frost_breath
    5495-5532: the victim takes it all, each other one in its room a half
    (a quarter on a save at level - 2)."""
    kbk_fight = api.pack_module("kbk/lib/fight.py")
    ch, level, sn = ctx.ch, ctx.level, ctx.sn
    victim = cast("Living", ctx.target)  # Living: a TAR_CHAR_OFFENSIVE spell's target is a character
    room = cast("Room", victim.in_room)  # Room: the victim stands somewhere
    for vch_id in room.people[:]:
        vch = instance.characters.get(vch_id)
        if vch is None or vch.in_room is not room or skip(vch):  # gone or fled since the last blow
            continue
        if vch is victim:
            if handler_magic.saves_spell(level, vch, dam_type):
                effect(vch, level // 2, dam // 4, merc.TARGET_CHAR)
                kbk_fight.damage(ch, vch, dam // 2, sn, dam_type, True)
            else:
                effect(vch, level, dam, merc.TARGET_CHAR)
                kbk_fight.damage(ch, vch, dam, sn, dam_type, True)
        elif handler_magic.saves_spell(level - 2, vch, dam_type):
            effect(vch, level // 4, dam // 8, merc.TARGET_CHAR)
            kbk_fight.damage(ch, vch, dam // 4, sn, dam_type, True)
        else:
            effect(vch, level // 2, dam // 4, merc.TARGET_CHAR)
            kbk_fight.damage(ch, vch, dam // 2, sn, dam_type, True)


@api.spell(
    "fire breath",
    skill_level={},
    rating={},
    target=merc.TAR_CHAR_OFFENSIVE,
    min_pos=merc.POS_FIGHTING,
    slot=201,
    min_mana=200,
    beats=24,
    noun_damage="blast of flame",
    msg_off="The smoke leaves your eyes.",
    msg_obj="",
    override=True,  # KBK: hit/9 + dice(level, 5), at most one's hit points; it spares one's group and immortals
)
def spell_fire_breath(ctx: api.SpellCtx) -> None:
    """KBK magic.c spell_fire_breath 5397-5465."""
    ch, level = ctx.ch, ctx.level
    victim = cast("Living", ctx.target)  # Living: as above
    handler_game.act("$n breathes forth a cone of fire.", ch, None, victim, merc.TO_NOTVICT)
    handler_game.act("$n breathes a cone of hot fire over you!", ch, None, victim, merc.TO_VICT)
    handler_game.act("You breath forth a cone of fire.", ch, None, None, merc.TO_CHAR)
    hpch = ch.hit // 9
    dam = min(hpch + game_utils.dice(level, 5), ch.hit)
    game_utils.number_range(hpch // 9 + 1, hpch // 5)  # KBK's hp_dam: drawn, then never used
    effects.fire_effect(cast("Room", victim.in_room), level, dam // 2, merc.TARGET_ROOM)  # Room: the victim stands somewhere
    _cone(ctx, dam, merc.DAM_FIRE, effects.fire_effect, lambda vch: vch.is_same_group(ch) or state_checks.IS_IMMORTAL(vch))


@api.spell(
    "frost breath",
    skill_level={},
    rating={},
    target=merc.TAR_CHAR_OFFENSIVE,
    min_pos=merc.POS_FIGHTING,
    slot=202,
    min_mana=125,
    beats=24,
    noun_damage="blast of frost",
    msg_off="!Frost Breath!",
    msg_obj="",
    override=True,  # KBK: hit/9 + dice(level, 5), at most one's hit points; it spares only the safe and the breather
)
def spell_frost_breath(ctx: api.SpellCtx) -> None:
    """KBK magic.c spell_frost_breath 5467-5532."""
    ch, level = ctx.ch, ctx.level
    victim = cast("Living", ctx.target)  # Living: as above
    handler_game.act("$n breathes out a freezing cone of frost!", ch, None, victim, merc.TO_NOTVICT)
    handler_game.act("$n breathes a freezing cone of frost over you!", ch, None, victim, merc.TO_VICT)
    handler_game.act("You breath out a cone of frost.", ch, None, None, merc.TO_CHAR)
    dam = min(ch.hit // 9 + game_utils.dice(level, 5), ch.hit)
    effects.cold_effect(cast("Room", victim.in_room), level, dam // 2, merc.TARGET_ROOM)  # Room: as above
    _cone(ctx, dam, merc.DAM_COLD, effects.cold_effect, lambda vch: fight.is_safe(ch, vch) or vch is ch)


@api.spell(
    "gas breath",
    skill_level={},
    rating={},
    target=merc.TAR_IGNORE,
    min_pos=merc.POS_FIGHTING,
    slot=203,
    min_mana=175,
    beats=24,
    noun_damage="blast of gas",
    msg_off="!Gas Breath!",
    msg_obj="",
    override=True,  # KBK: hit/9 + dice(level, 5), at most one's hit points; it spares one's group
)
def spell_gas_breath(ctx: api.SpellCtx) -> None:
    """KBK magic.c spell_gas_breath 5534-5578."""
    kbk_fight = api.pack_module("kbk/lib/fight.py")
    ch, level, sn = ctx.ch, ctx.level, ctx.sn
    room = cast("Room", ch.in_room)  # Room: the breather stands somewhere
    handler_game.act("$n breathes out a cloud of poisonous gas!", ch, None, None, merc.TO_ROOM)
    handler_game.act("You breath out a cloud of poisonous gas.", ch, None, None, merc.TO_CHAR)
    dam = min(ch.hit // 9 + game_utils.dice(level, 5), ch.hit)
    effects.poison_effect(room, level, dam, merc.TARGET_ROOM)
    for vch_id in room.people[:]:
        vch = instance.characters.get(vch_id)
        if vch is None or vch.in_room is not room:  # gone or fled since the last blow
            continue
        if ch.is_same_group(vch):
            continue
        if fight.is_safe(vch, ch):  # KBK's order: is_safe(vch, ch)
            continue
        if handler_magic.saves_spell(level, vch, merc.DAM_POISON):
            effects.poison_effect(vch, level // 2, dam // 4, merc.TARGET_CHAR)
            kbk_fight.damage(ch, vch, dam // 2, sn, merc.DAM_POISON, True)
        else:
            effects.poison_effect(vch, level, dam, merc.TARGET_CHAR)
            kbk_fight.damage(ch, vch, dam, sn, merc.DAM_POISON, True)


@api.spell(
    "lightning breath",
    skill_level={},
    rating={},
    target=merc.TAR_CHAR_OFFENSIVE,
    min_pos=merc.POS_FIGHTING,
    slot=204,
    min_mana=150,
    beats=24,
    noun_damage="blast of lightning",
    msg_off="!Lightning Breath!",
    msg_obj="",
    override=True,  # KBK: hit/9 + dice(level, 5), at most one's hit points (stock: from hp and dice(level, 20))
)
def spell_lightning_breath(ctx: api.SpellCtx) -> None:
    """KBK magic.c spell_lightning_breath 5580-5605."""
    kbk_fight = api.pack_module("kbk/lib/fight.py")
    ch, level, sn = ctx.ch, ctx.level, ctx.sn
    victim = cast("Living", ctx.target)  # Living: as above
    handler_game.act("$n breathes a bolt of lightning at $N.", ch, None, victim, merc.TO_NOTVICT)
    handler_game.act("$n breathes a bolt of lightning at you!", ch, None, victim, merc.TO_VICT)
    handler_game.act("You breathe a bolt of lightning at $N.", ch, None, victim, merc.TO_CHAR)
    dam = min(ch.hit // 9 + game_utils.dice(level, 5), ch.hit)
    if handler_magic.saves_spell(level, victim, merc.DAM_LIGHTNING):
        effects.shock_effect(victim, level // 2, dam // 4, merc.TARGET_CHAR)
        kbk_fight.damage(ch, victim, dam // 2, sn, merc.DAM_LIGHTNING, True)
    else:
        effects.shock_effect(victim, level, dam, merc.TARGET_CHAR)
        kbk_fight.damage(ch, victim, dam, sn, merc.DAM_LIGHTNING, True)
