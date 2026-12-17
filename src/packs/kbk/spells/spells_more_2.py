"""KBK moremagic.c spells, part 2 (part spells_more): the cures, the
resistances and the spells of moremagic.c 812-2188, with spell_soften of
extra.c (moremagic.c's own is commented out). Each is KBK's own; stock has
none of them."""

from __future__ import annotations

import logging
from typing import TYPE_CHECKING, cast

from rom24 import (
    api,
    fight,
    game_utils,
    handler_game,
    handler_magic,
    handler_room,
    instance,
    merc,
    object_creator,
    state_checks,
)
from rom24.flags import AffectFlag, ContainerFlag, ExitFlag, ExtraFlag, ImmFlag

if TYPE_CHECKING:
    from rom24.handler_item import Items
    from rom24.handler_room import Room
    from rom24.living import Living
    from rom24.world_classes import Exit

logger = logging.getLogger(__name__)

MOB_VNUM_FIRE_ELEMENTAL = 28025  # KBK moremagic.c 2089
AC_PER_ONE_PERCENT_DECREASE_DAMAGE = -75.0  # KBK merc.h 1244


def _victim(ctx: api.SpellCtx) -> Living:
    """A TAR_CHAR_* spell's target is a character (see SpellCtx.target)."""
    return cast("Living", ctx.target)


def _room(ch: Living) -> Room:
    """A caster stands somewhere."""
    return cast("Room", ch.in_room)


# --- the cures ---------------------------------------------------------------------------


@api.spell(
    "cleanse",
    skill_level={},
    rating={},
    target=merc.TAR_CHAR_DEFENSIVE,
    min_pos=merc.POS_STANDING,
    slot=0,
    min_mana=75,
    beats=12,
    noun_damage="",
    msg_off="",
    msg_obj="",
)
def spell_cleanse(ctx: api.SpellCtx) -> None:
    """KBK moremagic.c spell_cleanse 812-948: half the time (a roll under 40
    to 60), each malady may be cured, the harder the less likely
    (cleansed). The caster always learns from it. C leaves the order of
    the two draws of the first test to the compiler; this draws
    number_percent first."""
    magic = api.pack_module("kbk/lib/magic.py")
    state = api.pack_module("kbk/lib/state.py")
    ch, victim = ctx.ch, _victim(ctx)
    roll = game_utils.number_percent()
    if roll < game_utils.number_range(40, 60):
        for sn, hard, seen in CLEANSED:
            if victim.is_affected(sn) and magic.cleansed(ch, victim, hard, sn):
                if victim is not ch:
                    handler_game.act(seen, victim, None, ch, merc.TO_ROOM)
                victim.send(state.msg_off(sn))
                victim.send("\n")
                victim.affect_strip(sn)
    state.improve(ch, "cleanse", True, 1)


# KBK moremagic.c 818-945: what cleanse cures, how hard (1 easy to 4 very
# hard), and what the room sees.
CLEANSED = (
    ("blindness", 1, "$n is no longer blinded."),
    ("poison", 2, "$n looks less ill."),
    ("weaken", 1, "$n looks stronger."),
    ("plague", 2, "$n looks less diseased."),
    ("slow", 2, "$n starts moving at normal speed again."),
    ("forget", 4, "$n looks like $e's just had a rush of memory."),
    ("rot", 3, "$n's body stops wasting away."),
    ("garble", 3, "$n's tongue uncontorts."),
    ("confuse", 3, "$n looks less confused."),
    ("curse", 2, "$n's curse wears off."),
    ("incinerate", 4, "$n stops burning."),
    ("impale", 4, "$n stops bleeding."),
    ("hellfire", 4, "$n's helfire subsides."),
    ("haunting", 4, "$n looks less frightened."),
)


def _dispel_cure(ctx: api.SpellCtx, sn: str, none_self: str, none_other: str, back: str, seen: str) -> None:
    """KBK moremagic.c spell_cure_deafness 1007-1030 and
    spell_remove_paralysis 1032-1055: a dispel of one malady."""
    handler = api.pack_module("kbk/lib/sys_handler.py")
    ch, victim = ctx.ch, _victim(ctx)
    if not victim.is_affected(sn):
        if victim is ch:
            ch.send(none_self)
        else:
            handler_game.act(none_other, ch, None, victim, merc.TO_CHAR)
        return
    if handler.check_dispel(ctx.level, victim, sn):
        victim.send(back)
        handler_game.act(seen, victim, None, None, merc.TO_ROOM)
    else:
        ch.send("You failed.\n")


@api.spell(
    "cure deafness",
    skill_level={},
    rating={},
    target=merc.TAR_CHAR_DEFENSIVE,
    min_pos=merc.POS_STANDING,
    slot=0,
    min_mana=10,
    beats=12,
    noun_damage="",
    msg_off="",
    msg_obj="",
)
def spell_cure_deafness(ctx: api.SpellCtx) -> None:
    """KBK moremagic.c spell_cure_deafness 1007-1030."""
    _dispel_cure(
        ctx,
        "deafen",
        "You aren't deaf.\n",
        "$N doesn't appear to be deafened.",
        "Your hearing returns!\n",
        "$n is no longer deafened.",
    )


@api.spell(
    "remove paralysis",
    skill_level={},
    rating={},
    target=merc.TAR_CHAR_DEFENSIVE,
    min_pos=merc.POS_STANDING,
    slot=0,
    min_mana=70,
    beats=12,
    noun_damage="",
    msg_off="",
    msg_obj="",
)
def spell_remove_paralysis(ctx: api.SpellCtx) -> None:
    """KBK moremagic.c spell_remove_paralysis 1032-1055."""
    _dispel_cure(
        ctx,
        "hold person",
        "You aren't paralyzed.\n",
        "$N doesn't appear to be paralyzed.",
        "The feeling in your body returns!\n",
        "$n is no longer paraylzed.",
    )


# KBK moremagic.c 1066-1146: the deep sleeps awaken undoes, in its order.
# KBK tests choke twice; the second never runs.
DEEP_SLEEPS = ("sleep", "garrotte", "blackjack", "choke", "stun")


@api.spell(
    "awaken",
    skill_level={},
    rating={},
    target=merc.TAR_CHAR_DEFENSIVE,
    min_pos=merc.POS_STANDING,
    slot=0,
    min_mana=40,
    beats=24,
    noun_damage="",
    msg_off="",
    msg_obj="",
)
def spell_awaken(ctx: api.SpellCtx) -> None:
    """KBK moremagic.c spell_awaken 1057-1157: the first deep sleep may be
    dispelled, and the sleeper stands."""
    handler = api.pack_module("kbk/lib/sys_handler.py")
    ch, victim = ctx.ch, _victim(ctx)
    if state_checks.IS_AWAKE(victim):
        handler_game.act("$N is already awake.", ch, None, victim, merc.TO_CHAR)
        return
    for sn in DEEP_SLEEPS:
        if not victim.is_affected(sn):
            continue
        if handler.check_dispel(ctx.level, victim, sn):
            victim.send("You suddenly awaken.\n")
            handler_game.act("$n suddenly awakens.", victim, None, None, merc.TO_ROOM)
            victim.do_stand("")
        else:
            ch.send("You failed.\n")
        return
    ch.send("They don't seem to be in deep sleep.\n")


# --- the resistances ----------------------------------------------------------------------

# KBK moremagic.c 1159-1391, each resist spell: the words and the bits it grants.
RESISTS = {
    "resist heat": ("heat", ImmFlag.FIRE),
    "resist cold": ("cold", ImmFlag.COLD),
    "resist lightning": ("lightning", ImmFlag.LIGHTNING),
    "resist mental": ("mental attacks", ImmFlag.MENTAL),
    "resist acid": ("acid", ImmFlag.ACID),
    "resist negative": ("negative damage", ImmFlag.NEGATIVE),
    "resist paralysis": ("paralysis", ImmFlag.MAGIC),
    "resist weapon": (
        "weapons",
        ImmFlag.WEAPON | ImmFlag.BASH | ImmFlag.SLASH | ImmFlag.PIERCE,
    ),
}


def _resist(ctx: api.SpellCtx) -> None:
    """KBK moremagic.c spell_resist_* 1159-1391: a supplication's
    resistance for 4 hours and a fifth of the caster's level."""
    handler = api.pack_module("kbk/lib/sys_handler.py")
    state = api.pack_module("kbk/lib/state.py")
    ch, victim, sn = ctx.ch, _victim(ctx), ctx.sn
    word, bits = RESISTS[sn]
    if victim.is_affected(sn):
        if victim is ch:
            ch.send("You are already resisting %s.\n" % word)
        else:
            handler_game.act("$E is already resisting %s." % word, ch, None, victim, merc.TO_CHAR)
        return
    victim.send("You feel resistant to %s.\n" % word)
    handler_game.act("$n is resistant to %s." % word, victim, None, None, merc.TO_ROOM)
    af = handler.init_affect(
        sn,
        ctx.level,
        4 + game_utils.c_div(ch.level, 5),
        location=0,
        bitvector=bits,
        where=merc.TO_RESIST,
        aftype=state.AFT_COMMUNE,
    )
    victim.affect_add(af)


@api.spell(
    "resist heat",
    skill_level={},
    rating={},
    target=merc.TAR_CHAR_DEFENSIVE,
    min_pos=merc.POS_STANDING,
    slot=0,
    min_mana=50,
    beats=12,
    noun_damage="",
    msg_off="You are no longer resistant to heat.",
    msg_obj="",
)
def spell_resist_heat(ctx: api.SpellCtx) -> None:
    """KBK moremagic.c spell_resist_heat 1159-1186."""
    _resist(ctx)


@api.spell(
    "resist cold",
    skill_level={},
    rating={},
    target=merc.TAR_CHAR_DEFENSIVE,
    min_pos=merc.POS_STANDING,
    slot=0,
    min_mana=50,
    beats=12,
    noun_damage="",
    msg_off="You are no longer resistant to cold.",
    msg_obj="",
)
def spell_resist_cold(ctx: api.SpellCtx) -> None:
    """KBK moremagic.c spell_resist_cold 1188-1215."""
    _resist(ctx)


@api.spell(
    "resist lightning",
    skill_level={},
    rating={},
    target=merc.TAR_CHAR_DEFENSIVE,
    min_pos=merc.POS_STANDING,
    slot=0,
    min_mana=50,
    beats=12,
    noun_damage="",
    msg_off="You are no longer resistant to lightning.",
    msg_obj="",
)
def spell_resist_lightning(ctx: api.SpellCtx) -> None:
    """KBK moremagic.c spell_resist_lightning 1217-1244."""
    _resist(ctx)


@api.spell(
    "resist mental",
    skill_level={},
    rating={},
    target=merc.TAR_CHAR_DEFENSIVE,
    min_pos=merc.POS_STANDING,
    slot=0,
    min_mana=50,
    beats=12,
    noun_damage="",
    msg_off="You are no longer resistant to mental attacks.",
    msg_obj="",
)
def spell_resist_mental(ctx: api.SpellCtx) -> None:
    """KBK moremagic.c spell_resist_mental 1246-1273."""
    _resist(ctx)


@api.spell(
    "resist acid",
    skill_level={},
    rating={},
    target=merc.TAR_CHAR_DEFENSIVE,
    min_pos=merc.POS_STANDING,
    slot=0,
    min_mana=50,
    beats=12,
    noun_damage="",
    msg_off="You are no longer resistant to acid.",
    msg_obj="",
)
def spell_resist_acid(ctx: api.SpellCtx) -> None:
    """KBK moremagic.c spell_resist_acid 1275-1302."""
    _resist(ctx)


@api.spell(
    "resist negative",
    skill_level={},
    rating={},
    target=merc.TAR_CHAR_DEFENSIVE,
    min_pos=merc.POS_STANDING,
    slot=0,
    min_mana=50,
    beats=12,
    noun_damage="",
    msg_off="You are no longer resistant to negative damage.",
    msg_obj="",
)
def spell_resist_negative(ctx: api.SpellCtx) -> None:
    """KBK moremagic.c spell_resist_negative 1304-1331."""
    _resist(ctx)


@api.spell(
    "resist paralysis",
    skill_level={},
    rating={},
    target=merc.TAR_CHAR_DEFENSIVE,
    min_pos=merc.POS_STANDING,
    slot=0,
    min_mana=50,
    beats=12,
    noun_damage="",
    msg_off="You are no longer resistant to paralysis.",
    msg_obj="",
)
def spell_resist_paralysis(ctx: api.SpellCtx) -> None:
    """KBK moremagic.c spell_resist_paralysis 1333-1360."""
    _resist(ctx)


@api.spell(
    "resist weapon",
    skill_level={},
    rating={},
    target=merc.TAR_CHAR_DEFENSIVE,
    min_pos=merc.POS_STANDING,
    slot=0,
    min_mana=50,
    beats=12,
    noun_damage="",
    msg_off="You are no longer resistant to weapons.",
    msg_obj="",
)
def spell_resist_weapon(ctx: api.SpellCtx) -> None:
    """KBK moremagic.c spell_resist_weapon 1362-1391."""
    _resist(ctx)


@api.spell(
    "strength of faith",
    skill_level={},
    rating={},
    target=merc.TAR_CHAR_SELF,
    min_pos=merc.POS_STANDING,
    slot=0,
    min_mana=250,
    beats=80,
    noun_damage="",
    msg_off="The absolute certainty in your faith begins to waver.",
    msg_obj="",
)
def spell_strength(ctx: api.SpellCtx) -> None:
    """KBK moremagic.c spell_strength 1465-1485: holy resistance for twice
    the caster's level in hours."""
    handler = api.pack_module("kbk/lib/sys_handler.py")
    state = api.pack_module("kbk/lib/state.py")
    ch = ctx.ch
    if ch.is_affected(ctx.sn):
        ch.send("You are as sure of your faith as you will ever get.\n")
        return
    af = handler.init_affect(
        ctx.sn,
        ctx.level,
        ch.level * 2,
        location=0,
        bitvector=ImmFlag.HOLY,
        where=merc.TO_RESIST,
        aftype=state.AFT_COMMUNE,
    )
    ch.affect_add(af)
    ch.send("You fast for a period of time, building up your absolute faith in the strength of your Deity.\n")
    handler_game.act(
        "$n meditates for a period of time, building up $s faith in $s Deity.", ch, None, None, merc.TO_ROOM
    )


# --- movement and concealment ---------------------------------------------------------------


@api.spell(
    "group teleport",
    skill_level={},
    rating={},
    target=merc.TAR_CHAR_DEFENSIVE,
    min_pos=merc.POS_STANDING,
    slot=0,
    min_mana=90,
    beats=12,
    noun_damage="",
    msg_off="",
    msg_obj="",
)
def spell_group_teleport(ctx: api.SpellCtx) -> None:
    """KBK moremagic.c spell_group_teleport 1435-1463: the caster teleports
    (KBK's teleport), and those of its group not fighting follow."""
    state = api.pack_module("kbk/lib/state.py")
    magic = api.pack_module("kbk/lib/magic.py")
    ch = ctx.ch
    old_room = _room(ch)
    magic.cast_spell("teleport", ctx.level, ch, ch, merc.TARGET_CHAR)
    if ch.in_room is old_room:
        return
    for group in state.people(old_room):
        if not magic.still_here(group, old_room):
            continue
        if not group.is_same_group(ch) or group.fighting is not None or group is ch:
            continue
        group.send("You have been teleported!\n")
        handler_game.act("$n vanishes!", group, None, None, merc.TO_ROOM)
        old_room.get(group)
        _room(ch).put(group)
        handler_game.act("$n slowly fades into existence.", group, None, None, merc.TO_ROOM)
        group.do_look("auto")


@api.spell(
    "duo dimension",
    skill_level={},
    rating={},
    target=merc.TAR_CHAR_SELF,
    min_pos=merc.POS_STANDING,
    slot=0,
    min_mana=125,
    beats=12,
    noun_damage="",
    msg_off="You feel three dimensional again.",
    msg_obj="",
)
def spell_duo_dimension(ctx: api.SpellCtx) -> None:
    """KBK moremagic.c spell_duo_dimension 1513-1548: improved invisibility
    (what it hides one from is KBK's can_see: hooks/remainder_handler.py).
    KBK has no spell "dew": that test never holds."""
    handler = api.pack_module("kbk/lib/sys_handler.py")
    state = api.pack_module("kbk/lib/state.py")
    ch, level = ctx.ch, ctx.level
    if ch.is_affected("faerie fog") or ch.is_affected("faerie fire"):
        ch.send("You are glowing too much for duo dimension.\n")
        return
    if ch.is_affected("dew"):
        ch.send("You cannot step out of the dimension while covered in dew.\n")
        return
    handler_game.act("You blink and $n is gone.", ch, None, None, merc.TO_ROOM)
    ch.send("You lose a dimension and disappear from view.\n")
    af = handler.init_affect(
        "duo dimension",
        level,
        game_utils.c_div(level, 5),
        location=0,
        aftype=state.AFT_SPELL,
        msg="grants improved invisibility",
    )
    ch.affect_add(af)


# --- fumble and knock ------------------------------------------------------------------------


def _fumble_obj(victim: Living, obj: Items, level: int, drop: bool) -> bool:
    """KBK moremagic.c fumble_obj 1550-1587: drop a thing carried, or let go
    of one held."""
    if drop:
        if not victim.can_drop_item(obj):
            return False
    elif obj.extra_flags & ExtraFlag.NO_REMOVE:
        return False
    if handler_magic.saves_spell(level, victim, merc.DAM_NONE):
        handler_game.act(
            "You nearly $T $p, but manage to keep your grip.",
            victim,
            obj,
            "drop" if drop else "lose hold of",
            merc.TO_CHAR,
        )
        handler_game.act(
            "$n nearly $T $p, but manages to keep $s grip.",
            victim,
            obj,
            "drops" if drop else "loses hold of",
            merc.TO_ROOM,
        )
        return False
    if drop:
        victim.get(obj)
        _room(victim).put(obj)
    else:
        victim.raw_unequip(obj)
    handler_game.act("You fumble and $T $p!", victim, obj, "drop" if drop else "lose hold of", merc.TO_CHAR)
    handler_game.act("$n fumbles and $T $p!", victim, obj, "drops" if drop else "loses hold of", merc.TO_ROOM)
    return True


@api.spell(
    "fumble",
    skill_level={},
    rating={},
    target=merc.TAR_CHAR_OFFENSIVE,
    min_pos=merc.POS_FIGHTING,
    slot=0,
    min_mana=15,
    beats=12,
    noun_damage="",
    msg_off="",
    msg_obj="",
)
def spell_fumble(ctx: api.SpellCtx) -> None:
    """KBK moremagic.c spell_fumble 1589-1644: one near the most one may
    carry drops things (each picked by a draw among those not worn), then
    lets go of what it holds, its light and its weapon."""
    state = api.pack_module("kbk/lib/state.py")
    level, victim = ctx.level, _victim(ctx)
    fumbled = False
    if not state_checks.IS_AWAKE(victim):
        return
    carry = len(state.carrying(victim))
    drop = carry - victim.can_carry_n() + 5
    for _check in range(drop):
        obj_drop = None
        count = 0
        for obj in state.carrying(victim):
            if not obj.equipped_to:
                if game_utils.number_range(0, count) == 0:
                    obj_drop = obj
                count += 1
        if obj_drop is None:
            break
        fumbled = _fumble_obj(victim, obj_drop, level, True) or fumbled
    for slot in ("held", "light", "main_hand"):
        obj_drop = victim.get_eq(slot)
        if obj_drop is not None:
            fumbled = _fumble_obj(victim, obj_drop, level, False) or fumbled
    if not fumbled:
        victim.send("You stumble momentarily, but quickly recover.\n")
        handler_game.act("$n stumbles momentarily, but quickly recovers.", victim, None, None, merc.TO_ROOM)


@api.spell(
    "knock",
    skill_level={},
    rating={},
    target=merc.TAR_IGNORE,
    min_pos=merc.POS_STANDING,
    slot=0,
    min_mana=5,
    beats=12,
    noun_damage="",
    msg_off="",
    msg_obj="",
)
def spell_knock(ctx: api.SpellCtx) -> None:
    """KBK moremagic.c spell_knock 1646-1731: unlock a container or a door
    (both sides) with no key. An immortal opens what no key or pick can."""
    ch = ctx.ch
    handler_magic.target_name, pick_obj = game_utils.read_word(handler_magic.target_name)
    if not pick_obj:
        ch.send("What would you like to try to unlock?\n")
        return
    obj = ch.get_item_here(pick_obj)
    if obj is not None:
        flags = cast("int", obj.value[1])  # a container (tested next): value[1] is its flags, a number
        if obj.item_type != merc.ITEM_CONTAINER:
            ch.send("That's not a container.\n")
            return
        if not flags & ContainerFlag.CLOSED:
            ch.send("It's not closed.\n")
            return
        if cast("int", obj.value[2]) < 0:  # a container: value[2] is its key vnum
            ch.send("It can't be unlocked.\n")
            return
        if not flags & ContainerFlag.LOCKED:
            ch.send("It's already unlocked.\n")
            return
        if flags & ContainerFlag.PICKPROOF:
            ch.send("Spell failed.\n")
            return
        obj.value[1] = flags & ~ContainerFlag.LOCKED.value
        ch.send("*Click*\n")
        return
    door = handler_room.find_door(ch, pick_obj)
    if door < 0:
        return
    here = _room(ch)
    pexit = cast("Exit", here.exit[door])  # find_door gives a door only where there is an exit
    if not pexit.exit_info & ExitFlag.CLOSED:
        ch.send("It's not closed.\n")
        return
    key = -1 if pexit.key is None else pexit.key
    if key < 0 and not ch.is_immortal():
        ch.send("That lock can't be opened.\n")
        return
    if not pexit.exit_info & ExitFlag.LOCKED:
        ch.send("It's already unlocked.\n")
        return
    if pexit.exit_info & ExitFlag.PICKPROOF and not ch.is_immortal():
        ch.send("Spell failed.\n")
        return
    pexit.exit_info &= ~ExitFlag.LOCKED
    ch.send("*Click*\n")
    to_room = instance.rooms.get(pexit.to_room) if pexit.to_room else None
    pexit_rev = to_room.exit[merc.rev_dir[door]] if to_room else None
    if pexit_rev and pexit_rev.to_room == here.instance_id:
        pexit_rev.exit_info &= ~ExitFlag.LOCKED


@api.spell(
    "protection",
    skill_level={},
    rating={},
    target=merc.TAR_CHAR_SELF,
    min_pos=merc.POS_STANDING,
    slot=0,
    min_mana=5,
    beats=12,
    noun_damage="",
    msg_off="You feel less protected.",
    msg_obj="",
)
def spell_protection(ctx: api.SpellCtx) -> None:
    """KBK moremagic.c spell_protection 1733-1752. KBK's gsn_protection is
    never set (const.c gives the row no gsn), so it is 0, the skill
    "reserved": the affect is of that type, as in KBK, and nothing reads
    it."""
    state = api.pack_module("kbk/lib/state.py")
    handler = api.pack_module("kbk/lib/sys_handler.py")
    ch = ctx.ch
    if ch.is_affected("reserved"):
        ch.send("You are already protected.\n")
        return
    ch.affect_add(handler.init_affect("reserved", ctx.level, 24, location=0, aftype=state.spell_aftype(ch)))
    ch.send("You feel protected.\n")


# --- the damage spells -------------------------------------------------------------------------

# KBK moremagic.c 1773-1859: each beam of the prismatic spray (number_range(1, 8)),
# its colour and its own damage (None: the spray's dice).
BEAMS = {
    1: ("A red", (100, 135)),
    2: ("A orange", (160, 250)),
    3: ("A yellow", (250, 330)),
    4: ("A green", None),
    5: ("A white", None),
    6: ("A blue", None),
    7: ("A indigo", (330, 380)),
    8: ("A violet", (400, 600)),
}


@api.spell(
    "prismatic spray",
    skill_level={},
    rating={},
    target=merc.TAR_CHAR_OFFENSIVE,
    min_pos=merc.POS_FIGHTING,
    slot=0,
    min_mana=15,
    beats=12,
    noun_damage="prismatic spray",
    msg_off="Your prismatic spray wears off.",
    msg_obj="",
)
def spell_prismatic_spray(ctx: api.SpellCtx) -> None:
    """KBK moremagic.c spell_prismatic_spray 1754-1862: only in a fight, at
    one's foe; one beam of eight. Green poisons, white blinds and blue
    weakens the saves against petrification (KBK's affect of no
    duration)."""
    handler = api.pack_module("kbk/lib/sys_handler.py")
    kbk_fight = api.pack_module("kbk/lib/fight.py")
    magic = api.pack_module("kbk/lib/magic.py")
    state = api.pack_module("kbk/lib/state.py")
    ch, level = ctx.ch, ctx.level
    if ch.fighting is None:
        return
    # KBK rolls these dice first and never uses them.
    game_utils.dice(level, 6 + (ch.level > 30) + (ch.level > 40))
    victim = ch.fighting
    if magic.check_spellcraft(ch, ctx.sn):
        dam = magic.spellcraft_dam(level, 13)
    else:
        dam = game_utils.dice(level, 13)
    if handler_magic.saves_spell(level, victim, merc.DAM_OTHER):
        dam = game_utils.c_div(dam, 2)
    i = game_utils.number_range(1, 8)
    colour, own = BEAMS[i]
    ch.send("A rainbow of colors shoots out from your hand.\n")
    handler_game.act("A rainbow of colors shoots out from $n's hand.", ch, None, victim, merc.TO_ROOM)
    handler_game.act("%s beam of light hits $N!" % colour, ch, None, victim, merc.TO_ROOM)
    handler_game.act("%s beam of light hits you!" % colour, ch, None, victim, merc.TO_VICT)
    handler_game.act("%s beam of light hits $N!" % colour, ch, None, victim, merc.TO_CHAR)
    if own is not None:
        kbk_fight.damage(ch, victim, game_utils.number_range(*own), ctx.sn, merc.DAM_OTHER, True)
        return
    if i == 4:
        magic.cast_spell("poison", ch.level, ch, victim, merc.TARGET_CHAR)
    elif i == 5:
        magic.cast_spell("blindness", ch.level, ch, victim, merc.TARGET_CHAR)
    else:
        af = handler.init_affect(ctx.sn, ch.level, 0, merc.APPLY_SAVING_PETRI, 60, aftype=state.AFT_SPELL)
        victim.affect_add(af)
    kbk_fight.damage(ch, victim, dam, ctx.sn, merc.DAM_OTHER, True)


@api.spell(
    "spire of flames",
    skill_level={},
    rating={},
    target=merc.TAR_CHAR_OFFENSIVE,
    min_pos=merc.POS_FIGHTING,
    slot=800,
    min_mana=65,
    beats=18,
    noun_damage="spire of flames",
    msg_off="",
    msg_obj="",
)
def spell_spire_of_flames(ctx: api.SpellCtx) -> None:
    """KBK moremagic.c spell_spire_of_flames 1910-1924. As in KBK, the whole
    room (the foe too) sees the spire fly "towards you"."""
    kbk_fight = api.pack_module("kbk/lib/fight.py")
    state = api.pack_module("kbk/lib/state.py")
    ch, level, victim = ctx.ch, ctx.level, _victim(ctx)
    dam = level * 2 + game_utils.dice(10, 40)
    if handler_magic.saves_spell(level, victim, merc.DAM_FIRE):
        dam = game_utils.c_div(dam, 2)
    if state.skill(ch, "spire of flames") == 100:
        dam = kbk_fight.times(dam, 1.2)
    handler_game.act(
        "You create a swirling column of incinerating flames and unleash it flying towards $N.",
        ch,
        None,
        victim,
        merc.TO_CHAR,
    )
    handler_game.act(
        "$n creates a swirling column of incinerating flames and unleash it flying towards you.",
        ch,
        None,
        None,
        merc.TO_ROOM,
    )
    kbk_fight.damage_new(
        ch,
        victim,
        dam,
        merc.TYPE_UNDEFINED,
        merc.DAM_FIRE,
        True,
        kbk_fight.HIT_UNBLOCKABLE,
        kbk_fight.HIT_NOADD,
        kbk_fight.HIT_NOMULT,
        "spire of flames",
    )


@api.spell(
    "worldbind",
    skill_level={},
    rating={},
    target=merc.TAR_CHAR_OFFENSIVE,
    min_pos=merc.POS_STANDING,
    slot=950,
    min_mana=75,
    beats=18,
    noun_damage="",
    msg_off="Your ties to the spiritual world recover.",
    msg_obj="",
)
def spell_worldbind(ctx: api.SpellCtx) -> None:
    """KBK moremagic.c spell_worldbind 1926-1958: no commune for 3 hours
    (commands/spells_more_commune.py)."""
    handler = api.pack_module("kbk/lib/sys_handler.py")
    state = api.pack_module("kbk/lib/state.py")
    ch, victim = ctx.ch, _victim(ctx)
    if victim.is_affected(ctx.sn):
        ch.send("They are already bound to this world.\n")
        return
    if handler_magic.saves_spell(ctx.level - 2, victim, merc.DAM_NEGATIVE):
        handler_game.act("You failed to bind $N to this world.", ch, None, victim, merc.TO_CHAR)
        return
    handler_game.act("You sever $N's ties to the spiritual world!", ch, None, victim, merc.TO_CHAR)
    handler_game.act("$n severs $N's ties to the spiritual world!", ch, None, victim, merc.TO_NOTVICT)
    handler_game.act("$n severs your ties to the spiritual world!", ch, None, victim, merc.TO_VICT, merc.POS_DEAD)
    af = handler.init_affect(
        ctx.sn, ctx.level, 3, location=0, aftype=state.AFT_SPELL, msg="restricts the ability to commune"
    )
    victim.affect_add(af)


@api.spell(
    "icy shards",
    skill_level={},
    rating={},
    target=merc.TAR_CHAR_OFFENSIVE,
    min_pos=merc.POS_FIGHTING,
    slot=951,
    min_mana=75,
    beats=36,
    noun_damage="icy shards",
    msg_off="",
    msg_obj="",
)
def spell_icy_shards(ctx: api.SpellCtx) -> None:
    """KBK moremagic.c spell_icy_shards 1960-1988: six shards, each likelier
    to miss and a fifth weaker than the last."""
    kbk_fight = api.pack_module("kbk/lib/fight.py")
    magic = api.pack_module("kbk/lib/magic.py")
    ch, level, victim = ctx.ch, ctx.level, _victim(ctx)
    if magic.check_spellcraft(ch, ctx.sn):
        dam = magic.spellcraft_dam(game_utils.c_div(level, 2), 11)
    else:
        dam = game_utils.dice(game_utils.c_div(level, 2), 10)
    if handler_magic.saves_spell(level, victim, merc.DAM_COLD):
        dam = game_utils.c_div(dam, 2)
    handler_game.act("$n releases an orb of icy cold shards towards $N!", ch, None, victim, merc.TO_ROOM)
    handler_game.act("You release an orb of icy cold shards towards $N!", ch, None, victim, merc.TO_CHAR)
    handler_game.act("$n releases an orb of icy cold shards towards you!", ch, None, victim, merc.TO_VICT)
    room = ch.in_room
    for num in range(6):
        if not magic.still_here(victim, room) or fight.is_safe(victim, ch):
            return
        if game_utils.number_percent() < 100 - num * 5:
            kbk_fight.damage_new(
                ch,
                victim,
                dam,
                merc.TYPE_UNDEFINED,
                merc.DAM_COLD,
                True,
                kbk_fight.HIT_UNBLOCKABLE,
                kbk_fight.HIT_NOADD,
                kbk_fight.HIT_NOMULT,
                "icy shards",
            )
        dam = dam - game_utils.c_div(dam, 5)


@api.spell(
    "sunray",
    skill_level={},
    rating={},
    target=merc.TAR_CHAR_OFFENSIVE,
    min_pos=merc.POS_FIGHTING,
    slot=0,
    min_mana=25,
    beats=12,
    noun_damage="sunray",
    msg_off="The bright spot fades from your vision and you can see again.",
    msg_obj="",
)
def spell_sunray(ctx: api.SpellCtx) -> None:
    """KBK moremagic.c spell_sunray 1990-2040: the sun burns by the hour and
    the sky, and a strong ray may blind."""
    handler = api.pack_module("kbk/lib/sys_handler.py")
    kbk_fight = api.pack_module("kbk/lib/fight.py")
    state = api.pack_module("kbk/lib/state.py")
    ch, level, victim = ctx.ch, ctx.level, _victim(ctx)
    if _room(ch).sector_type == merc.SECT_INSIDE:
        ch.send("You can't see the sun to use it to burn people.\n")
        return
    weather = handler_game.weather_info
    dam = {merc.SUN_DARK: 65, merc.SUN_RISE: 110, merc.SUN_LIGHT: 150, merc.SUN_SET: 100}.get(weather.sunlight, 100)
    if weather.sky == merc.SKY_CLOUDLESS:
        dam = kbk_fight.times(dam, 1.7)
    elif weather.sky == merc.SKY_RAINING:
        dam = kbk_fight.times(dam, 0.8)
    handler_game.act("$n burns $N with the light of the sun!", ch, None, victim, merc.TO_NOTVICT)
    handler_game.act("$n burns you with the light of the sun!", ch, None, victim, merc.TO_VICT)
    handler_game.act("You burn $N with the light of the sun!", ch, None, victim, merc.TO_CHAR)
    if dam > 120 and game_utils.number_percent() > 80:
        handler_game.act("$n appears to be blinded by the sun in $s eyes!", victim, None, None, merc.TO_ROOM)
        handler_game.act("You are blinded by the sun in your eyes!", victim, None, None, merc.TO_CHAR)
        af = handler.init_affect(
            ctx.sn,
            level,
            game_utils.c_div(level, 12),
            merc.APPLY_HITROLL,
            -6,
            bitvector=AffectFlag.BLIND,
            aftype=state.AFT_COMMUNE,
        )
        victim.affect_add(af)
    kbk_fight.damage(ch, victim, dam, ctx.sn, merc.DAM_LIGHT, True)


@api.spell(
    "conjure fire elemental",
    skill_level={},
    rating={},
    target=merc.TAR_IGNORE,
    min_pos=merc.POS_DEAD,
    slot=0,
    min_mana=0,
    beats=0,
    noun_damage="",
    msg_off="",
    msg_obj="",
)
def spell_create_fire_elemental(ctx: api.SpellCtx) -> None:
    """KBK moremagic.c spell_create_fire_elemental 2074-2096: a greater fire
    elemental (mob 28025) comes at one anywhere and fights it. KBK's areas
    here have no mob 28025; then nothing comes (KBK's create_mobile would
    stop the game)."""
    state = api.pack_module("kbk/lib/state.py")
    ch = ctx.ch
    name = handler_magic.target_name
    victim = ch.get_char_world(name)
    logger.info("Spell_create_fire_elemental: target name '%s'", name)
    if not name:
        ch.send("You must provide a target for the fire elemental.\n")
        return
    if victim is None:
        ch.send("They aren't here.\n")
        return
    template = instance.npc_templates.get(MOB_VNUM_FIRE_ELEMENTAL)
    if template is None:
        # KBK's world has no mob 28025 (it is an object in obsidian.are), and
        # KBK's create_mobile(NULL) ends the game. Here the caster is told.
        logger.warning("conjure fire elemental: there is no mob %d in this world", MOB_VNUM_FIRE_ELEMENTAL)
        ch.send("You try to conjure a fire elemental, but nothing answers.\n")
        return
    elemental = object_creator.create_mobile(template)
    _room(victim).put(elemental)
    handler_game.act("You conjure forth a greater fire elemental to destroy $N!", ch, None, victim, merc.TO_CHAR)
    handler_game.act("A greater fire elemental arrives in a pillar of searing flames!", victim, None, None, merc.TO_ALL)
    state.char(elemental).hunting = victim.instance_id
    fight.multi_hit(elemental, victim, merc.TYPE_UNDEFINED)


# --- size ----------------------------------------------------------------------------------


def _resize(ctx: api.SpellCtx, grow: bool) -> None:
    """KBK moremagic.c spell_enlarge 2098-2142 and spell_reduce 2144-2188:
    a groupmate a size bigger and 20% frailer, or a size smaller and 20%
    sturdier; the other spell is undone instead."""
    handler = api.pack_module("kbk/lib/sys_handler.py")
    state = api.pack_module("kbk/lib/state.py")
    ch, level, victim = ctx.ch, ctx.level, _victim(ctx)
    this, other = ("enlarge", "reduce") if grow else ("reduce", "enlarge")
    word = "enlarged" if grow else "reduced"
    if victim.is_affected(this) or (victim.size >= merc.SIZE_GIANT if grow else victim.size <= merc.SIZE_TINY):
        if victim is not ch:
            ch.send("They are already %s.\n" % word)
        if victim is ch:
            ch.send("You are already %s.\n" % word)
        return
    if not ch.is_same_group(victim):
        ch.send("You can only use this spell on groupmates.\n")
        return
    if victim.is_affected(other):
        if grow:
            ch.send("You grow to your normal size.\n")
            handler_game.act("$n grows to $s normal size!", victim, None, ch, merc.TO_ROOM)
        else:
            ch.send("You shrink down to your normal size.\n")
            handler_game.act("$n shrinks down to $s normal size.", victim, None, ch, merc.TO_ROOM)
        victim.affect_strip(other)
        return
    af = handler.init_affect(
        this,
        level,
        game_utils.c_div(level, 8),
        state.APPLY_SIZE,
        1 if grow else -1,
        aftype=state.AFT_SPELL,
        msg="increases size by 1" if grow else "decreases size by 1",
    )
    victim.affect_add(af)
    state.affect(af).aftype = state.AFT_INVIS
    af.location, af.modifier = state.APPLY_DAM_MOD, 20 if grow else -20
    victim.affect_add(af)
    if grow:
        victim.send("Your entire body and gear rapidly grow in size, but you feel somewhat more frail afterward.\n")
        handler_game.act(
            "$n suddenly swells in all directions, expanding to half $s normal size!", victim, None, None, merc.TO_ROOM
        )
    else:
        victim.send("Your entire body suddenly contracts, leaving you significantly smaller but somehow sturdier.\n")
        handler_game.act("$n rapidly shrinks to two-thirds of $s original size!", victim, None, None, merc.TO_ROOM)


@api.spell(
    "enlarge",
    skill_level={},
    rating={},
    target=merc.TAR_CHAR_DEFENSIVE,
    min_pos=merc.POS_STANDING,
    slot=0,
    min_mana=40,
    beats=24,
    noun_damage="",
    msg_off="You shrink back to your normal size.",
    msg_obj="",
)
def spell_enlarge(ctx: api.SpellCtx) -> None:
    """KBK moremagic.c spell_enlarge 2098-2142."""
    _resize(ctx, True)


@api.spell(
    "reduce",
    skill_level={},
    rating={},
    target=merc.TAR_CHAR_DEFENSIVE,
    min_pos=merc.POS_STANDING,
    slot=0,
    min_mana=40,
    beats=24,
    noun_damage="",
    msg_off="You return to your normal size.",
    msg_obj="",
)
def spell_reduce(ctx: api.SpellCtx) -> None:
    """KBK moremagic.c spell_reduce 2144-2188."""
    _resize(ctx, False)


@api.spell(
    "soften",
    skill_level={},
    rating={},
    target=merc.TAR_CHAR_OFFENSIVE,
    min_pos=merc.POS_FIGHTING,
    slot=0,
    min_mana=70,
    beats=12,
    noun_damage="",
    msg_off="You no longer feel so frail.",
    msg_obj="",
)
def spell_soften(ctx: api.SpellCtx) -> None:
    """KBK extra.c spell_soften 4090-4133 (moremagic.c's at 1487 is
    commented out): by one's skill the skin softens, 3000 worse armor; a
    stone skin makes it 75 harder and goes with it."""
    handler = api.pack_module("kbk/lib/sys_handler.py")
    state = api.pack_module("kbk/lib/state.py")
    ch, victim = ctx.ch, _victim(ctx)
    if victim.is_affected("soften"):
        ch.send("Their skin is already softened.\n")
        return
    chance = state.skill(ch, "soften")
    found = False
    if victim.is_affected("stone skin"):
        found = True
        chance -= 75
    if game_utils.number_percent() < chance:
        af = handler.init_affect(
            "soften",
            0,
            game_utils.c_div(ch.level, 7),
            merc.APPLY_AC,
            int(-40 * AC_PER_ONE_PERCENT_DECREASE_DAMAGE),
            aftype=state.AFT_SPELL,
            owner=state.original_name(ch),
        )
        victim.affect_add(af)
        handler_game.act("$N's skin becomes soft and supple.", ch, None, victim, merc.TO_CHAR)
        handler_game.act("$N's skin becomes soft and supple.", ch, None, victim, merc.TO_NOTVICT)
        handler_game.act("Your skin softens around you.", ch, None, victim, merc.TO_VICT)
        if found:
            victim.affect_strip("stone skin")
            victim.send("Your skin loses its stone protection.\n")
        return
    handler_game.act("$N's skin resists your softening.", ch, None, victim, merc.TO_CHAR)
    handler_game.act("Your skin feels momentarily softer, but quickly firmens.", ch, None, victim, merc.TO_VICT)
