"""KBK magic.c spells, part spells_magicA (5 of 6): KBK's own versions of
stock's spells, from acid blast to curse. Each takes the place of core's
(override=True) because KBK's C differs from stock's.

Their saving throws are KBK's: handler_magic.saves_spell asks the decision
saving_throw, which hooks/sys_handler.py answers."""

from __future__ import annotations

from typing import TYPE_CHECKING, cast

from rom24 import (
    api,
    fight,
    game_utils,
    handler_ch,
    handler_game,
    handler_magic,
    hooks,
    instance,
    merc,
    state_checks,
)
from rom24.flags import ActFlag, AffectFlag, ExtraFlag, ImmFlag

if TYPE_CHECKING:
    from rom24.handler_item import Items
    from rom24.handler_npc import Npc
    from rom24.handler_room import Room
    from rom24.living import Living

# KBK merc.h 1244: the armor class that takes 1% off damage (a double, -75.0, put in an int).
AC_PER_ONE_PERCENT_DECREASE_DAMAGE = -75
# KBK merc.h 864-871: the cabals' mobs that calm leaves alone.
CABAL_MOBS = (5700, 5800, 4501, 3800, 4524, 8800, 9902)  # RAGER, ARCANA, KNIGHT, ANCIENT, ENFORCER, BOUNTY, OUTLAW
# The spells cancellation takes off, as KBK's skill_lookup finds each word
# (the first skill of KBK's table it begins): "chill" is chill touch,
# "invis" invisibility and "protection" protection evil.
CANCELLED = (
    "armor", "bless", "blindness", "calm", "change sex", "charm person", "chill touch", "curse", "detect evil",
    "detect good", "detect invis", "detect magic", "faerie fire", "fly", "frenzy", "giant strength", "haste",
    "infravision", "invisibility", "mass invis", "pass door", "protection evil", "sanctuary", "shield", "sleep",
    "slow", "stone skin", "weaken",
)  # fmt: skip
OBJ_VNUM_VEST = 14005  # the body armor that takes 20 levels off a curse (magic.c 2412)
POISON_DUST = "poisondust"  # KBK gsn_poison_dust: its skill's name
# KBK's dam_each of burning hands, chill touch and colour spray (index: level).
BURNING_HANDS = (
    0,
    0, 0, 0, 0, 14, 17, 20, 23, 26, 29,
    29, 29, 30, 30, 31, 31, 32, 32, 33, 33,
    34, 34, 35, 35, 36, 36, 37, 37, 38, 38,
    39, 39, 40, 40, 41, 41, 42, 42, 43, 43,
    44, 44, 45, 45, 46, 46, 47, 47, 48, 48,
)  # fmt: skip
CHILL_TOUCH = (
    0,
    0, 0, 6, 7, 8, 9, 12, 13, 13, 13,
    14, 14, 14, 15, 15, 15, 16, 16, 16, 17,
    17, 17, 18, 18, 18, 19, 19, 19, 20, 20,
    20, 21, 21, 21, 22, 22, 22, 23, 23, 23,
    24, 24, 24, 25, 25, 25, 26, 26, 26, 27,
)  # fmt: skip
COLOUR_SPRAY = (
    0,
    0, 0, 0, 0, 0, 0, 0, 0, 0, 0,
    30, 35, 40, 45, 50, 55, 55, 55, 56, 57,
    58, 58, 59, 60, 61, 61, 62, 63, 64, 64,
    65, 66, 67, 67, 68, 69, 70, 70, 71, 72,
    73, 73, 74, 75, 76, 76, 77, 78, 79, 79,
)  # fmt: skip


def _damage(ch: Living, victim: Living, dam: int, sn: str, dam_type: int) -> None:
    """KBK damage_old(ch, victim, dam, sn, dam_type, TRUE)."""
    api.pack_module("kbk/lib/fight.py").damage(ch, victim, dam, sn, dam_type, True)


def _is_monk(ch: Living) -> bool:
    """KBK's ``!str_cmp(class_table[ch->class].name, "monk")``. KBK has no
    such class, so it is never true; a mob's class is 0, the warrior."""
    return not ch.is_npc() and ch.guild is not None and ch.guild.name == "monk"


def _from_table(table: tuple[int, ...], level: int) -> tuple[int, int]:
    """KBK's dam_each spells: the level kept within the table (the spell goes
    on with it), and number_range(dam_each[level] / 2, dam_each[level] * 2)."""
    level = max(0, min(level, len(table) - 1))
    return level, game_utils.number_range(table[level] // 2, table[level] * 2)


@api.spell(
    "acid blast",
    skill_level={},
    rating={},
    target=merc.TAR_CHAR_OFFENSIVE,
    min_pos=merc.POS_FIGHTING,
    slot=70,
    min_mana=20,
    beats=24,
    noun_damage="acid blast",
    msg_off="!Acid Blast!",
    msg_obj="",
    override=True,
)
def spell_acid_blast(ctx: api.SpellCtx) -> None:
    """KBK magic.c 1158-1172. Stock: dice(level, 12); KBK: spellcraft, else dice(level, 8.5), which C rolls as
    d8s."""
    magic = api.pack_module("kbk/lib/spells_magicA_helpers.py")
    ch, level = ctx.ch, ctx.level
    victim = cast(
        "Living", ctx.target
    )  # Living: a TAR_CHAR_OFFENSIVE spell's target is a character (see SpellCtx.target)
    if magic.check_spellcraft(ch, ctx.sn):
        dam = magic.spellcraft_dam(level, 9)
    else:
        dam = game_utils.dice(level, 8)  # KBK's dice(level, 8.5): C makes the 8.5 an int
    if handler_magic.saves_spell(level, victim, merc.DAM_ACID):
        dam = game_utils.c_div(dam, 2)
    _damage(ch, victim, dam, ctx.sn, merc.DAM_ACID)


@api.spell(
    "armor",
    skill_level={},
    rating={},
    target=merc.TAR_CHAR_DEFENSIVE,
    min_pos=merc.POS_STANDING,
    slot=1,
    min_mana=5,
    beats=12,
    noun_damage="",
    msg_off="You feel less armored.",
    msg_obj="",
    override=True,
)
def spell_armor(ctx: api.SpellCtx) -> None:
    """KBK magic.c 1174-1201. Stock: -20 armor; KBK: -75 (AC_PER_ONE_PERCENT_DECREASE_DAMAGE), and the caster's
    aftype."""
    handler = api.pack_module("kbk/lib/sys_handler.py")
    ch = ctx.ch
    victim = cast(
        "Living", ctx.target
    )  # Living: a TAR_CHAR_DEFENSIVE spell's target is a character (see SpellCtx.target)
    if victim.is_affected(ctx.sn):
        if victim is ch:
            ch.send("You are already armored.\n")
        else:
            handler_game.act("$N is already armored.", ch, None, victim, merc.TO_CHAR)
        return
    magic = api.pack_module("kbk/lib/spells_magicA_helpers.py")
    af = handler.init_affect(
        ctx.sn, ctx.level, 24, merc.APPLY_AC, AC_PER_ONE_PERCENT_DECREASE_DAMAGE, aftype=magic.spell_aftype(ch)
    )
    victim.affect_add(af)
    victim.send("You feel someone protecting you.\n")
    if ch is not victim:
        handler_game.act("$N is protected by your magic.", ch, None, victim, merc.TO_CHAR)


@api.spell(
    "bless",
    skill_level={},
    rating={},
    target=merc.TAR_OBJ_CHAR_DEF,
    min_pos=merc.POS_STANDING,
    slot=3,
    min_mana=5,
    beats=12,
    noun_damage="",
    msg_off="You feel less righteous.",
    msg_obj="$p's holy aura fades.",
    override=True,
)
def spell_bless(ctx: api.SpellCtx) -> None:
    """KBK magic.c 1203-1249. Stock blesses an object; KBK refuses one, and the affect is a supplication's
    (AFT_COMMUNE)."""
    handler = api.pack_module("kbk/lib/sys_handler.py")
    ch, level = ctx.ch, ctx.level
    if ctx.target_type == merc.TARGET_ITEM:
        ch.send("Uh, what are you thinking?\n")
        return
    victim = cast("Living", ctx.target)  # Living: the TARGET_ITEM case returned above (see SpellCtx.target)
    if victim.position == merc.POS_FIGHTING or victim.is_affected(ctx.sn):
        if victim is ch:
            ch.send("You are already blessed.\n")
        else:
            handler_game.act("$N already has divine favor.", ch, None, victim, merc.TO_CHAR)
        return
    state = api.pack_module("kbk/lib/state.py")
    bonus = 1 if level < 8 else level // 8
    af = handler.init_affect(ctx.sn, level, 6 + level, merc.APPLY_HITROLL, bonus, aftype=state.AFT_COMMUNE)
    victim.affect_add(af)
    af.location, af.modifier = merc.APPLY_SAVING_SPELL, -bonus
    victim.affect_add(af)
    victim.send("You feel righteous.\n")
    if ch is not victim:
        handler_game.act("You grant $N the favor of your god.", ch, None, victim, merc.TO_CHAR)


@api.spell(
    "blindness",
    skill_level={},
    rating={},
    target=merc.TAR_CHAR_OFFENSIVE,
    min_pos=merc.POS_FIGHTING,
    slot=4,
    min_mana=5,
    beats=12,
    noun_damage="",
    msg_off="You can see again.",
    msg_obj="",
    override=True,
)
def spell_blindness(ctx: api.SpellCtx) -> None:
    """KBK magic.c 1251-1286. Stock: 1 + level hours, and the race may shrug it off; KBK: level / 3 hours, at
    most 9, and a lich always makes the caster fail."""
    handler = api.pack_module("kbk/lib/sys_handler.py")
    ch, level = ctx.ch, ctx.level
    victim = cast(
        "Living", ctx.target
    )  # Living: a TAR_CHAR_OFFENSIVE spell's target is a character (see SpellCtx.target)
    if victim.is_affected(AffectFlag.BLIND):
        handler_game.act("But $E is already blind!", ch, None, victim, merc.TO_CHAR)
        return
    if handler_magic.saves_spell(level, victim, merc.DAM_OTHER) or victim.race.name == "lich":
        handler_game.act("You failed to blind $N.", ch, None, victim, merc.TO_CHAR)
        return
    magic = api.pack_module("kbk/lib/spells_magicA_helpers.py")
    af = handler.init_affect(
        ctx.sn, level, min(level // 3, 9), merc.APPLY_HITROLL, -4, AffectFlag.BLIND, aftype=magic.spell_aftype(ch)
    )
    victim.affect_add(af)
    victim.send("You are blinded!\n")
    handler_game.act("$n appears to be blinded.", victim, None, None, merc.TO_ROOM)


@api.spell(
    "call lightning",
    skill_level={},
    rating={},
    target=merc.TAR_IGNORE,
    min_pos=merc.POS_FIGHTING,
    slot=6,
    min_mana=15,
    beats=12,
    noun_damage="lightning bolt",
    msg_off="!Call Lightning!",
    msg_obj="",
    override=True,
)
def spell_call_lightning(ctx: api.SpellCtx) -> None:
    """KBK magic.c 1310-1351. KBK's own words (stock names Mota)."""
    ch, level = ctx.ch, ctx.level
    if not state_checks.IS_OUTSIDE(ch):
        ch.send("You must be out of doors.\n")
        return
    if handler_game.weather_info.sky < merc.SKY_RAINING:
        ch.send("You need bad weather.\n")
        return
    dam = game_utils.dice(level // 2, 8)
    ch.send("Lightning from above strikes your foes!\n")
    handler_game.act("$n calls lightning from above to strike $s foes!", ch, None, None, merc.TO_ROOM)
    room = cast("Room", ch.in_room)  # Room: IS_OUTSIDE(ch) above read it
    for number in fight._char_list_ids():  # KBK's char_list, in its order
        vch = instance.characters.get(number)
        if vch is None or vch.in_room is None:
            continue
        if vch.in_room is room:
            if vch is not ch and (not vch.is_npc() if ch.is_npc() else vch.is_npc()):
                hit = game_utils.c_div(dam, 2) if handler_magic.saves_spell(level, vch, merc.DAM_LIGHTNING) else dam
                _damage(ch, vch, hit, ctx.sn, merc.DAM_LIGHTNING)
            continue
        if vch.in_room.area == room.area and state_checks.IS_OUTSIDE(vch) and vch.is_awake():
            vch.send("Lightning flashes in the sky.\n")


@api.spell(
    "calm",
    skill_level={},
    rating={},
    target=merc.TAR_IGNORE,
    min_pos=merc.POS_FIGHTING,
    slot=509,
    min_mana=30,
    beats=12,
    noun_damage="",
    msg_off="You have lost your peace of mind.",
    msg_obj="",
    override=True,
)
def spell_calm(ctx: api.SpellCtx) -> None:
    """KBK magic.c 1355-1436. Stock: a player's level counts half, and a calmed mob or player gets -2 or -5; KBK
    counts the whole level, skips the cabals' mobs, and a player's calm is 2 hours at -level / 10. The engine's
    refusal of a spell on another is kept, as core's calm keeps it."""
    handler = api.pack_module("kbk/lib/sys_handler.py")
    ch, level = ctx.ch, ctx.level
    state = api.pack_module("kbk/lib/state.py")
    magic = api.pack_module("kbk/lib/spells_magicA_helpers.py")
    room = ch.in_room
    count = mlevel = high_level = 0
    for vch in magic.people(room):
        if vch.position == merc.POS_FIGHTING:
            count += 1
            mlevel += vch.level  # KBK counts a player's whole level (stock: half)
            high_level = max(high_level, vch.level)
    chance = 4 * level - high_level + 2 * count
    if ch.is_immortal():  # always works
        mlevel = 0
    if game_utils.number_range(0, chance) < mlevel:  # hard to stop large fights
        return
    for vch in magic.people(room):
        if vch is not ch and hooks.refusal(ch, "cast", vch):
            continue  # the engine's rule for a spell on another (do_cast asks it of a target too)
        if vch.is_npc() and (vch.imm_flags & ImmFlag.MAGIC or vch.act & ActFlag.UNDEAD):
            continue
        if vch.is_affected(AffectFlag.CALM) or vch.is_affected(AffectFlag.BERSERK) or vch.is_affected("frenzy"):
            continue
        if vch.is_npc() and state.mob_vnum(vch) in CABAL_MOBS:
            continue
        vch.send("A wave of calmness passes over you.\n")
        if vch.fighting or vch.position == merc.POS_FIGHTING:
            vch.fighting = None
        fight.stop_fighting(vch, False)
        if vch.is_npc():
            duration, modifier = level // 4, -5
        else:
            duration, modifier = 2, game_utils.c_div(-1 * level, 10)
        af = handler.init_affect(
            ctx.sn, level, duration, merc.APPLY_HITROLL, modifier, AffectFlag.CALM, aftype=magic.spell_aftype(ch)
        )
        vch.affect_add(af)
        af.location = merc.APPLY_DAMROLL
        vch.affect_add(af)


@api.spell(
    "cancellation",
    skill_level={},
    rating={},
    target=merc.TAR_CHAR_DEFENSIVE,
    min_pos=merc.POS_FIGHTING,
    slot=507,
    min_mana=20,
    beats=12,
    noun_damage="",
    msg_off="!cancellation!",
    msg_obj="",
    override=True,
)
def spell_cancellation(ctx: api.SpellCtx) -> None:
    """KBK magic.c 1438-1551. Stock's list and check_dispel; KBK: check_dispel_cancellation (only a spell's
    affect, or a supplication's for a communer), at level + 2, and its own list."""
    ch, level = ctx.ch, ctx.level
    victim = cast(
        "Living", ctx.target
    )  # Living: a TAR_CHAR_DEFENSIVE spell's target is a character (see SpellCtx.target)
    magic = api.pack_module("kbk/lib/spells_magicA_helpers.py")
    commune = magic.class_kind(ch) == "communer"
    if victim is not ch and victim.master != ch.instance_id:
        ch.send("You can only cast cancel on followers.\n")
        return
    level += 2
    if (
        not ch.is_npc()
        and victim.is_npc()
        and not (ch.is_affected(AffectFlag.CHARM) and ch.master == victim.instance_id)
    ) or (ch.is_npc() and not victim.is_npc()):
        ch.send("You failed, try dispel magic.\n")
        return
    found = False
    for name in CANCELLED:
        if magic.check_dispel_cancellation(level, victim, ch, name, commune):
            found = True
    ch.send("Ok.\n" if found else "Spell failed.\n")


@api.spell(
    "chain lightning",
    skill_level={},
    rating={},
    target=merc.TAR_CHAR_OFFENSIVE,
    min_pos=merc.POS_FIGHTING,
    slot=500,
    min_mana=25,
    beats=12,
    noun_damage="lightning",
    msg_off="!Chain Lightning!",
    msg_obj="",
    override=True,
)
def spell_chain_lightning(ctx: api.SpellCtx) -> None:
    """KBK magic.c 1571-1663. KBK: grounding stops it, a wait of two rounds, and the bolt that arcs back to the
    caster does no harm (stock's hurts)."""
    ch, level, sn = ctx.ch, ctx.level, ctx.sn
    victim = cast(
        "Living", ctx.target
    )  # Living: a TAR_CHAR_OFFENSIVE spell's target is a character (see SpellCtx.target)
    magic = api.pack_module("kbk/lib/spells_magicA_helpers.py")
    if ch.is_affected("grounding"):
        ch.send("The electricity fizzles at your feet.\n")
        handler_game.act(
            "A lightning bolt leaps from $n's hand but fizzles into the ground.", ch, None, None, merc.TO_ROOM
        )
        return
    handler_game.act("A lightning bolt leaps from $n's hand and arcs to $N.", ch, None, victim, merc.TO_ROOM)
    handler_game.act("A lightning bolt leaps from your hand and arcs to $N.", ch, None, victim, merc.TO_CHAR)
    handler_game.act("A lightning bolt leaps from $n's hand and hits you!", ch, None, victim, merc.TO_VICT)
    state_checks.WAIT_STATE(ch, merc.PULSE_VIOLENCE * 2)
    dam = game_utils.dice(level, 6)
    if handler_magic.saves_spell(level, victim, merc.DAM_LIGHTNING):
        dam = game_utils.c_div(dam, 3)
    _damage(ch, victim, dam, sn, merc.DAM_LIGHTNING)
    last_vict = victim
    level -= 4  # decrement damage
    while level > 0:
        found = False
        room = ch.in_room
        for tmp_vict in magic.people(room):
            if not magic.still_here(tmp_vict, room):
                continue  # killed by an arc before it
            if fight.is_safe_spell(ch, tmp_vict, True) or tmp_vict is last_vict:
                continue
            found = True
            last_vict = tmp_vict
            if last_vict is ch:
                if game_utils.number_percent() >= ch.level:
                    handler_game.act("The bolt arcs back to $n, and it stabilizes!", tmp_vict, None, None, merc.TO_ROOM)
                    # KBK sends this one to the room too.
                    handler_game.act(
                        "The bolt arcs back to you and you stabilize its energy!", tmp_vict, None, None, merc.TO_ROOM
                    )
                    level += 7
                else:
                    handler_game.act("The bolt arcs back to $n!", tmp_vict, None, None, merc.TO_ROOM)
                    handler_game.act("The bolt arcs back to you!", tmp_vict, None, None, merc.TO_ROOM)
            else:
                handler_game.act("The bolt arcs to $n!", tmp_vict, None, None, merc.TO_ROOM)
                handler_game.act("The bolt hits you!", tmp_vict, None, None, merc.TO_CHAR)
                dam = game_utils.dice(level, 6)
                if handler_magic.saves_spell(level, tmp_vict, merc.DAM_LIGHTNING):
                    dam = game_utils.c_div(dam, 3)
                _damage(ch, tmp_vict, dam, sn, merc.DAM_LIGHTNING)
                level -= 4  # decrement damage
        if not found:  # no target found, hit the caster
            if ch.instance_id not in instance.characters:
                return
            if last_vict is ch:  # no double hits
                handler_game.act("The bolt seems to have fizzled out.", ch, None, None, merc.TO_ROOM)
                handler_game.act("The bolt grounds out harmlessly through your body.", ch, None, None, merc.TO_CHAR)
                return
            last_vict = ch
            handler_game.act("The bolt arcs back to $n!", ch, None, None, merc.TO_ROOM)
            ch.send("The bolt arcs harmlessly back to you.\n")
            level -= 4  # decrement damage


@api.spell(
    "change sex",
    skill_level={},
    rating={},
    target=merc.TAR_CHAR_DEFENSIVE,
    min_pos=merc.POS_FIGHTING,
    slot=82,
    min_mana=15,
    beats=12,
    noun_damage="",
    msg_off="Your body feels familiar again.",
    msg_obj="",
    override=True,
)
def spell_change_sex(ctx: api.SpellCtx) -> None:
    """KBK magic.c 1665-1697. KBK adds the aftype and the affect's words for `affects`."""
    handler = api.pack_module("kbk/lib/sys_handler.py")
    ch, level = ctx.ch, ctx.level
    victim = cast(
        "Living", ctx.target
    )  # Living: a TAR_CHAR_DEFENSIVE spell's target is a character (see SpellCtx.target)
    if victim.is_affected(ctx.sn):
        if victim is ch:
            ch.send("You've already been changed.\n")
        else:
            handler_game.act("$N has already had $s(?) sex changed.", ch, None, victim, merc.TO_CHAR)
        return
    if handler_magic.saves_spell(level, victim, merc.DAM_OTHER):
        return
    state = api.pack_module("kbk/lib/state.py")
    modifier = 0
    while modifier == 0:
        modifier = game_utils.number_range(0, 2) - victim.sex
    af = handler.init_affect(
        ctx.sn, level, 2 * level, merc.APPLY_SEX, modifier, aftype=state.AFT_SPELL, msg="modifies anatomy"
    )
    victim.affect_add(af)
    victim.send("You feel different.\n")
    handler_game.act("$n doesn't look like $mself anymore...", victim, None, None, merc.TO_ROOM)


@api.spell(
    "charm person",
    skill_level={},
    rating={},
    target=merc.TAR_CHAR_OFFENSIVE,
    min_pos=merc.POS_STANDING,
    slot=7,
    min_mana=80,
    beats=12,
    noun_damage="",
    msg_off="You feel more self-confident.",
    msg_obj="",
    override=True,
)
def spell_charm_person(ctx: api.SpellCtx) -> None:
    """KBK magic.c 1699-1786. KBK: only mobs; a shopkeeper kills the caster (raw_kill: here fight.slain, the
    engine's death, with the shopkeeper as the killer); a mob with a special, an aggressive one or a cabal guard
    ignores it; one charmed follower at most; and words for each refusal."""
    handler = api.pack_module("kbk/lib/sys_handler.py")
    ch, level = ctx.ch, ctx.level
    victim = cast(
        "Living", ctx.target
    )  # Living: a TAR_CHAR_OFFENSIVE spell's target is a character (see SpellCtx.target)
    state = api.pack_module("kbk/lib/state.py")
    if not victim.is_npc() and not ch.is_immortal():
        ch.send("You can only charm mobiles.\n")
        return
    if fight.is_safe(ch, victim):
        return
    if victim is ch:
        ch.send("You like yourself even better!\n")
        return
    if victim.is_npc() and instance.npc_templates[cast("Npc", victim).vnum].pShop is not None:  # Npc: is_npc()
        handler_game.act("$N suddenly becomes very angry and destroys $n!", ch, None, victim, merc.TO_ROOM)
        handler_game.act("$N suddenly becomes very angry and destroys you!", ch, None, victim, merc.TO_CHAR)
        fight.slain(victim, ch)  # KBK raw_kill(victim, ch): the shopkeeper kills the caster
        return
    if (
        victim.is_affected(AffectFlag.CHARM)
        or ch.is_affected(AffectFlag.CHARM)
        or level < victim.level
        or state.cabal_guard(victim)
        or victim.imm_flags & ImmFlag.CHARM
        or (victim.is_npc() and cast("Npc", victim).spec_fun is not None)  # Npc: is_npc()
        or (victim.is_npc() and victim.act & ActFlag.AGGRESSIVE)
    ):
        handler_game.act("$E completely ignores your charming spell.", ch, None, victim, merc.TO_CHAR)
        return
    if handler_magic.saves_spell(level - 3, victim, merc.DAM_CHARM):
        handler_game.act("$E resists your charming magic.", ch, None, victim, merc.TO_CHAR)
        handler_game.act("You resist $n's charming magic.", ch, None, victim, merc.TO_VICT)
        handler_game.act("$N resists $n's charming magic.", ch, None, victim, merc.TO_NOTVICT)
        return
    count = sum(
        1
        for check in instance.characters.values()
        if check.leader == ch.instance_id and check.is_affected(AffectFlag.CHARM)
    )
    if count > 0:
        ch.send("You already control as many charmies as you can.\n")
        return
    if victim.level > ch.level:
        ch.send("They are too powerful for you to charm.\n")
        return
    if victim.master:
        handler_ch.stop_follower(victim)
    handler_ch.add_follower(victim, ch)
    victim.leader = ch.instance_id
    af = handler.init_affect(
        ctx.sn,
        level,
        game_utils.number_fuzzy(level // 4),
        bitvector=AffectFlag.CHARM,
        aftype=state.AFT_SPELL,
        msg="under %s's command" % (ch.short_descr if ch.is_npc() else ch.name),
    )
    victim.affect_add(af)
    handler_game.act("Isn't $n just so nice?", ch, None, victim, merc.TO_VICT)
    if ch is not victim:
        handler_game.act("$N looks at you with adoring eyes.", ch, None, victim, merc.TO_CHAR)


@api.spell(
    "chill touch",
    skill_level={},
    rating={},
    target=merc.TAR_CHAR_OFFENSIVE,
    min_pos=merc.POS_FIGHTING,
    slot=8,
    min_mana=15,
    beats=12,
    noun_damage="chilling touch",
    msg_off="You feel less cold.",
    msg_obj="",
    override=True,
)
def spell_chill_touch(ctx: api.SpellCtx) -> None:
    """KBK magic.c 1788-1830. KBK's table differs, the damage is doubled, and spellcraft doubles it again."""
    handler = api.pack_module("kbk/lib/sys_handler.py")
    ch = ctx.ch
    victim = cast(
        "Living", ctx.target
    )  # Living: a TAR_CHAR_OFFENSIVE spell's target is a character (see SpellCtx.target)
    state = api.pack_module("kbk/lib/state.py")
    magic = api.pack_module("kbk/lib/spells_magicA_helpers.py")
    level, dam = _from_table(CHILL_TOUCH, ctx.level)
    dam *= 2
    if magic.check_spellcraft(ch, ctx.sn):
        dam *= 2
    if not handler_magic.saves_spell(level, victim, merc.DAM_COLD):
        handler_game.act("$n turns blue and shivers.", victim, None, None, merc.TO_ROOM)
        victim.affect_join(handler.init_affect(ctx.sn, level, 6, merc.APPLY_STR, -1, aftype=state.AFT_SPELL))
    else:
        dam = game_utils.c_div(dam, 2)
    _damage(ch, victim, dam, ctx.sn, merc.DAM_COLD)


@api.spell(
    "cure disease",
    skill_level={},
    rating={},
    target=merc.TAR_CHAR_DEFENSIVE,
    min_pos=merc.POS_STANDING,
    slot=501,
    min_mana=20,
    beats=12,
    noun_damage="",
    msg_off="!Cure Disease!",
    msg_obj="",
    override=True,
)
def spell_cure_disease(ctx: api.SpellCtx) -> None:
    """KBK magic.c 2263-2289. KBK's check_dispel (a permanent affect holds), and a monk (a class KBK does not
    have) cures only itself."""
    ch = ctx.ch
    victim = cast(
        "Living", ctx.target
    )  # Living: a TAR_CHAR_DEFENSIVE spell's target is a character (see SpellCtx.target)
    magic = api.pack_module("kbk/lib/spells_magicA_helpers.py")
    if _is_monk(ch) and victim is not ch:
        ch.send("You are only able to purge your own diseases.\n")
        return
    if not victim.is_affected("plague"):
        if victim is ch:
            ch.send("You aren't ill.\n")
        else:
            handler_game.act("$N doesn't appear to be diseased.", ch, None, victim, merc.TO_CHAR)
        return
    if magic.check_dispel(ctx.level, victim, "plague"):
        victim.send("Your sores vanish.\n")
        handler_game.act("$n looks relieved as $s sores vanish.", victim, None, None, merc.TO_ROOM)
    else:
        ch.send("Spell failed.\n")


@api.spell(
    "cure poison",
    skill_level={},
    rating={},
    target=merc.TAR_CHAR_DEFENSIVE,
    min_pos=merc.POS_STANDING,
    slot=43,
    min_mana=5,
    beats=12,
    noun_damage="",
    msg_off="!Cure Poison!",
    msg_obj="",
    override=True,
)
def spell_cure_poison(ctx: api.SpellCtx) -> None:
    """KBK magic.c 2305-2340. KBK's check_dispel, poison dust, and a monk (a class KBK does not have) cures only
    itself."""
    ch, level = ctx.ch, ctx.level
    victim = cast(
        "Living", ctx.target
    )  # Living: a TAR_CHAR_DEFENSIVE spell's target is a character (see SpellCtx.target)
    magic = api.pack_module("kbk/lib/spells_magicA_helpers.py")
    if _is_monk(ch) and victim is not ch:
        ch.send("You are only able to purge toxins from your own body.\n")
        return
    if not victim.is_affected("poison") and not victim.is_affected(POISON_DUST):
        if victim is ch:
            ch.send("You aren't poisoned.\n")
        else:
            handler_game.act("$N doesn't appear to be poisoned.", ch, None, victim, merc.TO_CHAR)
        return
    if victim.is_affected(POISON_DUST):
        if magic.check_dispel(level, victim, POISON_DUST):
            victim.send("A warm feelings runs through you as the poison dust vanishes.\n")
        handler_game.act("$n looks much better.", victim, None, None, merc.TO_ROOM)
        if not victim.is_affected("poison"):
            return
    if magic.check_dispel(level, victim, "poison"):
        victim.send("A warm feeling runs through your body.\n")
        handler_game.act("$n looks much better.", victim, None, None, merc.TO_ROOM)
    else:
        ch.send("Spell failed.\n")


@api.spell(
    "curse",
    skill_level={},
    rating={},
    target=merc.TAR_CHAR_OFFENSIVE,
    min_pos=merc.POS_FIGHTING,
    slot=17,
    min_mana=20,
    beats=12,
    noun_damage="curse",
    msg_off="The curse wears off.",
    msg_obj="$p is no longer impure.",
    override=True,
)
def spell_curse(ctx: api.SpellCtx) -> None:
    """KBK magic.c 2356-2465. KBK: a curse on an object adds 5 to saves (stock 1); on a character it lasts 2 +
    level / 5 (stock 2 * level), adds an affect that keeps one from recall, tells who resists, and the vest of
    vnum 14005 takes 20 levels off it."""
    handler = api.pack_module("kbk/lib/sys_handler.py")
    ch, level, sn = ctx.ch, ctx.level, ctx.sn
    state = api.pack_module("kbk/lib/state.py")
    magic = api.pack_module("kbk/lib/spells_magicA_helpers.py")
    if ctx.target_type == merc.TARGET_ITEM:  # an object: from obj_cast_spell or another spell
        obj = cast("Items", ctx.target)  # Items: target is TARGET_ITEM (see SpellCtx.target)
        if obj.extra_flags & ExtraFlag.EVIL:
            handler_game.act("$p is already filled with evil.", ch, obj, None, merc.TO_CHAR)
            return
        if obj.extra_flags & ExtraFlag.BLESS:
            paf = state_checks.affect_find(obj.affected, "bless")
            if not magic.saves_dispel(level, paf.level if paf is not None else obj.level, 0):
                if paf is not None:
                    obj.affect_remove(paf)
                handler_game.act("$p glows with a red aura.", ch, obj, None, merc.TO_ALL)
                obj.extra_flags &= ~ExtraFlag.BLESS
            else:
                handler_game.act(
                    "The holy aura of $p is too powerful for you to overcome.", ch, obj, None, merc.TO_CHAR
                )
            return
        af = handler.init_affect(
            sn, level, 2 * level, merc.APPLY_SAVES, 5, ExtraFlag.EVIL, merc.TO_OBJECT, aftype=magic.spell_aftype(ch)
        )
        obj.affect_add(af)
        handler_game.act("$p glows with a malevolent aura.", ch, obj, None, merc.TO_ALL)
        if obj.equipped_to is not None:
            ch.saving_throw += 1
        return
    victim = cast("Living", ctx.target)  # Living: the TARGET_ITEM case returned above (see SpellCtx.target)
    vest = victim.get_eq("body")
    if vest is not None and vest.vnum == OBJ_VNUM_VEST:
        level -= 20
    if victim.is_affected(AffectFlag.CURSE):
        victim.send("You are already cursed.\n")
        if ch is not victim:
            handler_game.act("$N is already cursed.", ch, None, victim, merc.TO_CHAR)
        return
    if handler_magic.saves_spell(level, victim, merc.DAM_NEGATIVE):
        if ch is victim:
            handler_game.act("You resist your curse.", ch, None, None, merc.TO_CHAR)
        else:
            handler_game.act("$N resists your curse.", ch, None, victim, merc.TO_CHAR)
            handler_game.act("You resist $n's curse.", ch, None, victim, merc.TO_VICT)
            handler_game.act("$N resists $n's curse.", ch, None, victim, merc.TO_ROOM)
        return
    af = handler.init_affect(
        sn,
        level,
        2 + game_utils.c_div(level, 5),
        merc.APPLY_HITROLL,
        -1 * game_utils.c_div(level, 8),
        AffectFlag.CURSE,
        aftype=magic.spell_aftype(ch),
    )
    victim.affect_add(af)
    af.location, af.modifier = merc.APPLY_SAVING_SPELL, game_utils.c_div(level, 8)
    victim.affect_add(af)
    state.affect(af).affect_list_msg = "unable to recall"
    af.location, af.modifier = merc.APPLY_NONE, 0
    victim.affect_add(af)
    victim.send("You feel unclean.\n")
    if ch is not victim:
        handler_game.act("$N looks very uncomfortable.", ch, None, victim, merc.TO_CHAR)
