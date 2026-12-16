"""KBK's skill-learning commands and the skills of skills.c that are no fight
moves: groups (ginfo), skills, spells, gain, call, plantexplosive, disguise,
undisguise, gag and specialize."""

from __future__ import annotations

import functools
import json
import logging
import os
from typing import TYPE_CHECKING, cast

from rom24 import (
    api,
    comm,
    const,
    fight,
    game_utils,
    handler_game,
    handler_magic,
    instance,
    merc,
    object_creator,
    state_checks,
)
from rom24.flags import ActFlag, AffectFlag

if TYPE_CHECKING:
    from rom24.const import SpellFun
    from rom24.handler_item import Items
    from rom24.handler_pc import Pc
    from rom24.handler_room import Room
    from rom24.living import Living

logger = logging.getLogger(__name__)
_PACK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OBJ_VNUM_THIEF_PLANT_EXPLOSIVE = 218  # KBK merc.h 1310


@functools.cache
def _skill_kinds() -> dict[str, str]:
    """Each KBK skill's ctype (skill_table[sn].ctype): "none", "spell",
    "commune", "power" or "both" (kbk_skills.json, made by the converter)."""
    with open(os.path.join(_PACK, "kbk_skills.json"), encoding="utf-8") as fp:
        rows = cast("dict[str, dict[str, str]]", json.load(fp))  # the converter writes it so
    return {name: row["ctype"] for name, row in rows.items()}


def _int_mana(ch: Living, mana: int) -> int:
    """KBK's cut of the mana by intelligence (skills.c 214-236, 1036-1058)."""
    cut = {25: (43, 50), 24: (22, 25), 23: (45, 50), 22: (23, 25), 21: (47, 50), 20: (24, 25), 19: (49, 50)}
    times = cut.get(ch.stat(merc.STAT_INT))
    return game_utils.c_div(times[0] * mana, times[1]) if times else mana


def _myell(ch: Living, argument: str) -> None:
    """KBK act_comm.c do_myell 1358-1413: a yell that the game makes, heard
    in the area; an enforcer hears it "in panic" (lib/extra_helpers.py, the
    one port of it)."""
    api.pack_module("kbk/lib/extra_helpers.py").myell(ch, argument)


# --- groups, skills, spells, gain -----------------------------------------------------


def do_groups(ctx: api.CommandCtx) -> None:
    """KBK skills.c 569-573: nothing, for a mob or a player. KBK keeps no
    groups to show (do_ginfo at 561 comes here too)."""
    if ctx.ch.is_npc():
        return
    return


api.register("groups", do_groups, pos=merc.POS_SLEEPING, override=True)
api.register("ginfo", do_groups, pos=merc.POS_SLEEPING)


def _level_range(ch: Living, argument: str, filtering: bool) -> tuple[int, int, str] | None:
    """The levels (and, for skills, the name filter) of `skills` and
    `spells` (KBK skills.c 139-182, 283-333). None: the caller is told why."""
    min_lev, max_lev, name = 1, merc.LEVEL_HERO, ""
    if not argument or "all".startswith(argument.lower()):  # str_prefix(argument, "all") is false
        return min_lev, max_lev, name
    argument, arg = game_utils.read_word(argument)
    if not game_utils.is_number(arg):
        if filtering:
            return min_lev, max_lev, arg
        ch.send("Arguments must be numerical or all.\n")
        return None
    max_lev = game_utils.atoi(arg)
    if max_lev < 1 or max_lev > merc.LEVEL_HERO:
        ch.send("Levels must be between 1 and %d.\n" % merc.LEVEL_HERO)
        return None
    if argument:
        argument, arg = game_utils.read_word(argument)
        if not game_utils.is_number(arg):
            ch.send("Arguments must be numerical or all.\n")
            return None
        min_lev, max_lev = max_lev, game_utils.atoi(arg)
        if max_lev < 1 or max_lev > merc.LEVEL_HERO:
            ch.send("Levels must be between 1 and %d.\n" % merc.LEVEL_HERO)
            return None
        if min_lev > max_lev:
            ch.send("That would be silly.\n")
            return None
    return min_lev, max_lev, name


def _page_columns(ch: Living, rows: list[tuple[int, str]]) -> None:
    """Each level's line, two to a row (KBK skills.c 248-260, 376-390)."""
    lists: dict[int, str] = {}
    columns: dict[int, int] = {}
    for level, buf in rows:
        if level not in lists:
            lists[level], columns[level] = "\nLevel %2d: %s" % (level, buf), 0
        else:
            columns[level] += 1
            if columns[level] % 2 == 0:
                lists[level] += "\n          "
            lists[level] += buf
    output = game_utils.Buffer()
    for level in sorted(lists):
        output.add(lists[level])
    output.add("\n")
    comm.page_to_char(output.string, ch)


def do_skills(ctx: api.CommandCtx) -> None:
    """KBK skills.c 263-390. Unlike stock it shows the skills of every
    level, not only those one has, and `skills <word>` shows those whose
    name holds the word."""
    ch = ctx.ch
    if ch.is_npc():
        return
    pc = cast("Pc", ch)  # Pc: the is_npc() test above
    found = _level_range(ch, ctx.arg, filtering=True)
    if found is None:
        return
    min_lev, max_lev, name = found
    rows = []
    for sn, skill in const.skill_table.items():
        level = pc.guild.level_of(skill)  # ty: ignore[missing-union-attribute] a Pc has a guild once creation chose one
        if not (level < merc.LEVEL_HERO + 1 and min_lev <= level <= max_lev and skill.spell_fun is None and pc.learned.get(sn, 0) > 0):
            continue
        if name and name.lower() not in skill.name.lower():  # str_infix
            continue
        if pc.level < level:
            rows.append((level, "%-18s n/a      " % skill.name))
        else:
            rows.append((level, "%-18s %3d%%      " % (skill.name, pc.learned[sn])))
    if not rows:
        ch.send("You don't know any skill matching '%s'.\n" % name if name else "No skills found.\n")
        return
    _page_columns(ch, rows)


api.register("skills", do_skills, pos=merc.POS_DEAD, override=True)


def do_spells(ctx: api.CommandCtx) -> None:
    """KBK skills.c 119-261: a caster's spells (those KBK casts, not those it
    communes), with their mana, of every level."""
    ch = ctx.ch
    if ch.is_npc():
        return
    pc = cast("Pc", ch)  # Pc: the is_npc() test above
    if getattr(pc.guild, "ctype", None) != "caster":  # KbkGuild.ctype (races.py)
        ch.send("Your class knows no spells.\n")
        return
    found = _level_range(ch, ctx.arg, filtering=False)
    if found is None:
        return
    min_lev, max_lev, _name = found
    kinds = _skill_kinds()
    rows = []
    for sn, skill in const.skill_table.items():
        level = pc.guild.level_of(skill)  # ty: ignore[missing-union-attribute] a Pc has a guild once creation chose one
        if not (
            level < merc.LEVEL_HERO + 1
            and min_lev <= level <= max_lev
            and skill.spell_fun is not None
            and pc.learned.get(sn, 0) > 0
            and kinds.get(sn) in ("spell", "both")
        ):
            continue
        if pc.level < level:
            rows.append((level, "%-18s n/a      " % skill.name))
        else:
            mana = _int_mana(ch, max(skill.min_mana, game_utils.c_div(100, 2 + pc.level - level)))
            rows.append((level, "%-18s  %3d mana  " % (skill.name, mana)))
    if not rows:
        ch.send("No spells found.\n")
        return
    _page_columns(ch, rows)


api.register("spells", do_spells, pos=merc.POS_DEAD, override=True)


def do_gain(ctx: api.CommandCtx) -> None:
    """KBK skills.c 51-117: a trainer (gain or train) turns practices into a
    train and back. KBK has no list and no points here."""
    ch = ctx.ch
    if ch.is_npc():
        return
    pc = cast("Pc", ch)  # Pc: the is_npc() test above
    trainer = None
    for number in cast("Room", ch.in_room).people:  # Room: one who types a command is in a room
        mob = instance.characters[number]
        if mob.is_npc() and mob.act & (ActFlag.GAIN | ActFlag.TRAIN):
            trainer = mob
            break
    if trainer is None or not ch.can_see(trainer):
        ch.send("You can't do that here.\n")
        return
    _rest, arg = game_utils.read_word(ctx.arg)
    if not arg:
        trainer.do_say("Use gain convert to convert 10 practices into 1 train.")
        trainer.do_say("Or use gain revert to revert 1 train into 10 practices.")
        return
    if "convert".startswith(arg):
        if pc.practice < 10:
            handler_game.act("$N tells you 'You are not yet ready.'", ch, None, trainer, merc.TO_CHAR)
            return
        handler_game.act("$N helps you apply your practice to training", ch, None, trainer, merc.TO_CHAR)
        pc.practice -= 10
        pc.train += 1
        return
    if "revert".startswith(arg):
        if pc.train < 1:
            handler_game.act(
                "$N tells you 'You do not have the training to apply to your skill practices yet.'", ch, None, trainer, merc.TO_CHAR
            )
            return
        handler_game.act("$N helps you apply your training to skills practices.", ch, None, trainer, merc.TO_CHAR)
        pc.practice += 10
        pc.train -= 1
        return
    handler_game.act("$N tells you 'I do not understand...'", ch, None, trainer, merc.TO_CHAR)


api.register("gain", do_gain, pos=merc.POS_STANDING, override=True)


# --- call: a power --------------------------------------------------------------------


def _call_target(ch: Living, sn: const.skill_type, target_name: str, arg2: str) -> tuple[Living | Items | None, int, Living | None] | None:
    """KBK skills.c 1063-1176: what the power is called upon. None: the
    caller was told why."""
    victim: Living | None = None
    if sn.target == merc.TAR_IGNORE:
        return None, merc.TARGET_NONE, None
    if sn.target == merc.TAR_CHAR_OFFENSIVE:
        victim = ch.fighting if not arg2 else ch.get_char_room(target_name)
        if victim is None:
            ch.send("Call the power on whom?\n" if not arg2 else "They aren't here.\n")
            return None
        if not ch.is_npc():
            fight.check_killer(ch, victim)
        if ch.is_affected(AffectFlag.CHARM) and ch.master == victim.instance_id:
            ch.send("You can't do that on your own master.\n")
            return None
        return victim, merc.TARGET_CHAR, victim
    if sn.target == merc.TAR_CHAR_DEFENSIVE:
        victim = ch if not arg2 else ch.get_char_room(target_name)
        if victim is None:
            ch.send("They aren't here.\n")
            return None
        return victim, merc.TARGET_CHAR, victim
    if sn.target == merc.TAR_CHAR_SELF:
        if arg2 and not game_utils.is_name(target_name, ch.name):
            ch.send("You cannot call this power on another.\n")
            return None
        return ch, merc.TARGET_CHAR, None
    if sn.target == merc.TAR_OBJ_INV:
        if not arg2:
            ch.send("What should the power be called upon?\n")
            return None
        obj = ch.get_item_carry(target_name, ch)
        if obj is None:
            ch.send("You are not carrying that.\n")
            return None
        return obj, merc.TARGET_ITEM, None
    if sn.target == merc.TAR_OBJ_CHAR_OFF:
        if not arg2:
            victim = ch.fighting
            if victim is None:
                ch.send("Call the power on who or what?\n")
                return None
        else:
            victim = ch.get_char_room(target_name)
        if victim is not None:
            if ch.is_affected(AffectFlag.CHARM) and ch.master == victim.instance_id:
                ch.send("You can't do that on your own follower.\n")
                return None
            if not ch.is_npc():
                fight.check_killer(ch, victim)
            return victim, merc.TARGET_CHAR, victim
        obj = ch.get_item_here(target_name)
        if obj is None:
            ch.send("You don't see that here.\n")
            return None
        return obj, merc.TARGET_ITEM, None
    if sn.target == merc.TAR_OBJ_CHAR_DEF:
        if not arg2:
            return ch, merc.TARGET_CHAR, None
        victim = ch.get_char_room(target_name)
        if victim is not None:
            return victim, merc.TARGET_CHAR, victim
        obj = ch.get_item_carry(target_name, ch)
        if obj is None:
            ch.send("You don't see that here.\n")
            return None
        return obj, merc.TARGET_ITEM, None
    logger.error("BUG: Do_cast: bad target for sn %s.", sn.name)
    return None


def do_call(ctx: api.CommandCtx) -> None:
    """KBK skills.c 996-1218: call a power (a skill of ctype CMD_POWER), as
    cast calls a spell. An immortal may call any. A row with no code
    (KBK's NULL spell_fun, such as "icelance wound") is refused: KBK would
    call through the NULL and crash."""
    state = api.pack_module("kbk/lib/state.py")
    ch = ctx.ch
    if ch.is_npc() and not ch.desc:
        return
    target_name, arg1 = game_utils.read_word(ctx.arg)
    _rest, arg2 = game_utils.read_word(target_name)
    if not arg1:
        ch.send("Call which what where?\n")
        return
    sn = handler_magic.find_spell(ch, arg1)
    if (
        sn is None
        or sn.name == "reserved"  # KBK's sn 0: `sn < 1`
        or (not ch.is_npc() and ch.get_skill(sn.name) < 5)
        or (not ch.is_npc() and cast("Pc", ch).learned.get(sn.name, 0) == 0)  # Pc: not is_npc()
    ):
        ch.send("You don't know any powers of that name.\n")
        return
    if ch.position < sn.minimum_position and ch.trust < merc.MAX_LEVEL - 1:
        ch.send("You can't concentrate enough.\n")
        return
    if _skill_kinds().get(sn.name) != "power" and not state_checks.IS_IMMORTAL(ch):
        ch.send("You can't call that.\n")
        return
    if sn.spell_fun is const.SPELL_FUN_NULL:
        ch.send("That power does not work here yet.\n")  # KBK: a NULL spell_fun, which crashes
        return
    skill_level = (const.first_guild() if ch.is_npc() else ch.guild).level_of(sn)  # ty: ignore[missing-union-attribute] a Pc has a guild; a mob's class is KBK's 0, the first
    mana = 50 if ch.level + 2 == skill_level else max(sn.min_mana, game_utils.c_div(100, 2 + ch.level - skill_level))
    mana = _int_mana(ch, mana)
    found = _call_target(ch, sn, target_name, arg2)
    if found is None:
        return
    vo, target, victim = found
    if handler_magic.cast_refused(ch, vo):  # the engine's refusal, as do_cast asks it
        return
    if not ch.is_npc() and ch.mana < mana:
        ch.send("You don't have enough mana.\n")
        return
    state.wait_state(ch, sn.beats)
    if not ch.is_npc() and game_utils.number_percent() > ch.get_skill(sn.name):
        ch.send("You lost your concentration.\n")
        cast("Pc", ch).check_improve(sn.name, False, 1)  # Pc: not is_npc()
        ch.mana -= game_utils.c_div(mana, 2)
    else:
        ch.mana -= mana
        if sn.target == merc.TAR_CHAR_OFFENSIVE and fight.is_safe(ch, cast("Living", victim)):  # Living: an offensive power has its victim
            return
        if sn.target == merc.TAR_CHAR_OFFENSIVE:
            hurt = cast("Living", victim)  # Living: as above
            if not ch.is_npc() and not hurt.is_npc() and (ch.fighting is None or hurt.fighting is None):
                if game_utils.number_range(0, 2) < 2:
                    buf = "Die, %s you sorcerous dog!" % state_checks.PERS(ch, hurt)
                else:
                    buf = "Help! %s is casting a spell on me!" % state_checks.PERS(ch, hurt)
                if hurt is not ch:
                    _myell(hurt, buf)
        if sn.spell_fun is None:
            ch.send("That's not a spell!\n")  # KBK magic.c spell_null 4358
        else:
            cast("SpellFun", sn.spell_fun)(sn.name, ch.level, ch, vo, target)  # SpellFun: neither None nor SPELL_FUN_NULL (above)
        if ch.is_pc:
            cast("Pc", ch).check_improve(sn.name, True, 1)  # Pc: is_pc
    if (sn.target == merc.TAR_CHAR_OFFENSIVE or (sn.target == merc.TAR_OBJ_CHAR_OFF and target == merc.TARGET_CHAR)) and victim is not None:
        if victim is not ch and victim.master != ch.instance_id and victim.in_room is ch.in_room and victim.fighting is None:
            fight.check_killer(victim, ch)
            fight.multi_hit(victim, ch, merc.TYPE_UNDEFINED)


api.register("call", do_call, pos=merc.POS_FIGHTING)


# --- plant explosive ------------------------------------------------------------------

_WORD_ONE = (
    "a black", "a ruby-laden", "a jade-encrusted", "an ornate", "an exquisite", "a gleaming white", "a glinting",
    "a heavy", "an ancient", "a dusty", "an intricately-decorated", "a large", "an enormous", "a dull", "a red",
    "a blue-hued", "a chromatic", "a shining", "a blackened", "a slightly charred", "a finely-crafted",
    "a grey-tinted", "a glimmering", "a long-forgotten", "a polished", "a battered", "a fiery", "an ice-encrusted",
    "a pulsing",
)
# KBK skips case 21: its word stays NULL, which glibc's sprintf writes "(null)".
_WORD_TWO = (
    "steel", "iron", "wooden", "mithril", "glass", "stone", "silver", "gold", "adamantite", "brass", "bronze",
    "crystal", "ivory", "diamond", "golden", "wood", "onyx", "bone", "metallic", "metal", "(null)", "obsidian",
    "dragonscale",
)
_WORD_THREE = (
    "sword", "axe", "whip", "flail", "pike", "spear", "polearm", "blade", "dagger", "skewer", "double-bladed axe",
    "cleaver", "bastard sword", "great axe", "poleaxe", "halberd", "mace", "hammer", "double-bladed sword",
    "breastplate", "helmet", "helm", "shortsword", "longsword", "morning-star", "skull cap", "shortspear",
    "long spear", "chest harness", "chest-protector", "torso", "cap", "full helm", "dirk", "hand-axe", "large axe",
    "claymore",
)


def do_plant_explosive(ctx: api.CommandCtx) -> None:
    """KBK skills.c 1235-1596: hide a timed explosive among a player's
    things. The explosion itself is KBK update.c obj_update 1459-1505
    (hooks/room_affects.py item_expired), when its timer ends.
    A newbie or a short ghost (isNewbie, ch->ghost) is refused (1263)."""
    state = api.pack_module("kbk/lib/state.py")
    handler = api.pack_module("kbk/lib/sys_handler.py")
    ch = ctx.ch
    if ch.get_skill("plant explosive") <= 0:
        ch.send("You don't know how to plant explosives.\n")
        return
    if ch.is_affected("plant explosive"):
        ch.send("You have not yet crafted another explosive to plant.\n")
        return
    target, arg1 = game_utils.read_word(ctx.arg)
    _rest, arg2 = game_utils.read_word(target)
    if not arg1:
        ch.send("You must specify a target.\n")
        return
    victim = ch.get_char_room(arg1)
    if victim is None:
        ch.send("They aren't here.\n")
        return
    if victim is ch:
        ch.send("You wouldn't do that to yourself.\n")
        return
    if fight.is_safe(ch, victim):
        return
    if victim.is_npc():
        ch.send("They are too wary for you to plant an explosive on.\n")
        return
    held = api.pack_module("kbk/lib/state.py").char(victim)
    if held.newbie or held.ghost_timer != 0:
        ch.send("You cannot plant explosives on those who cannot defend themselves.\n")
        return
    if not arg2:
        ch.send("You must specify a timer for the explosive.\n")
        return
    duration = game_utils.atoi(arg2)
    if duration <= 0:
        ch.send("You can't set a timer that is less than at least an hour!\n")
        return
    chance = game_utils.number_percent()
    af = handler.init_affect(
        "plant explosive", 60, duration, aftype=state.AFT_POWER, msg="prevents planting of explosives",
    )
    if chance <= 80:
        explosive = object_creator.create_item(instance.item_templates[OBJ_VNUM_THIEF_PLANT_EXPLOSIVE], 55)
        explosive.timer = duration
        explosive.level = duration
        one = _WORD_ONE[game_utils.number_range(1, 29) - 1]
        two = _WORD_TWO[game_utils.number_range(1, 23) - 1]
        three = _WORD_THREE[game_utils.number_range(1, 37) - 1]
        explosive.name = "%s %s" % (two, three)
        explosive.short_descr = "%s %s %s" % (one, two, three)
        explosive.description = "%s %s %s is lying here." % (one, two, three)
        explosive.owner = ch.true_name  # KBK: ch->original_name
        victim.put(explosive)
        ch.affect_add(af)
        ch.send("You have successfully planted an explosive among %s's belongings!\n" % victim.name)
    elif chance <= 95:
        af.duration = 0
        ch.affect_add(af)
        ch.send("You failed to plant the explosive, but remained uncaught.\n")
    else:
        victim.do_yell("%s is attempting to plant something within my possessions!" % (ch.short_descr if ch.is_npc() else ch.name))
        fight.multi_hit(victim, ch, merc.TYPE_UNDEFINED)
        af.duration = game_utils.c_div(duration, 3)
        ch.affect_add(af)
        ch.send("You failed to plant the explosive and revealed your intentions!\n")


api.register("plantexplosive", do_plant_explosive, pos=merc.POS_STANDING, show=0)


# --- disguise -------------------------------------------------------------------------


def do_disguise(ctx: api.CommandCtx) -> None:
    """KBK skills.c do_disguise 1613-1649: take the name of whom a corpse
    was (its corpse_of); one's own stays (the engine's true_name), and comes
    back when the affect ends (lib/state.py own_name_back). As in KBK, no
    skill is checked, and any object here will do: one that is no corpse
    was "none"."""
    ch = ctx.ch
    if ch.is_affected("disguise timer"):
        ch.send("You have not yet readied yourself to craft a disguise.\n")
        return
    if ch.is_affected("disguise"):
        ch.send("You are already disguised!\n")
        return
    if not ctx.arg:
        ch.send("You must specify a target.\n")
        return
    corpse = ch.get_item_here(ctx.arg)
    if corpse is None:
        ch.send("That isn't here.\n")
        return
    state = api.pack_module("kbk/lib/state.py")
    corpse_of = cast("str", corpse.packs["kbk"].corpse_of)
    af = handler_game.AFFECT_DATA(
        where=merc.TO_AFFECTS, type="disguise", level=ch.level, duration=ch.level, location=merc.APPLY_NONE, modifier=0
    )
    state.affect(af).aftype = state.AFT_SKILL
    state.affect(af).affect_list_msg = "disguised as %s" % corpse_of
    ch.affect_add(af)
    af.type, af.duration = "disguise timer", game_utils.c_div(ch.level, 10)
    state.affect(af).affect_list_msg = "prevents usage of disguise"
    ch.affect_add(af)
    ch.true_name = ch.true_name  # the name of its file, before it changes
    ch.name = corpse_of
    ch.send("Using the corpse and its belongings, you cleverly disguise yourself as %s!\n" % corpse_of)


api.register("disguise", do_disguise, pos=merc.POS_STANDING, show=0)


def do_undisguise(ctx: api.CommandCtx) -> None:
    """KBK skills.c 1598-1611."""
    ch = ctx.ch
    if ch.get_skill("disguise") <= 0:
        ch.send("Huh?\n")
        return
    if ch.is_affected("disguise"):
        ch.send("You toss your disguise aside.\n")
        ch.affect_strip("disguise")
    else:
        ch.send("You aren't wearing a disguise!\n")


api.register("undisguise", do_undisguise, pos=merc.POS_STANDING, show=0)


# --- gag ------------------------------------------------------------------------------


def do_gag(ctx: api.CommandCtx) -> None:
    """KBK skills.c 915-994: gag one who sleeps, so it cannot speak (KBK's
    speech commands test the affect)."""
    state = api.pack_module("kbk/lib/state.py")
    handler = api.pack_module("kbk/lib/sys_handler.py")
    ch = ctx.ch
    _rest, arg = game_utils.read_word(ctx.arg)
    chance = ch.get_skill("gag")
    if chance == 0:
        ch.send("You do not know where to start.\n")
        return
    if not arg:
        ch.send("Gag who?\n")
        return
    if ch.fighting is not None:
        ch.send("You can't do that while fighting.\n")
        return
    victim = ch.get_char_room(arg)
    if victim is None:
        ch.send("They aren't here.\n")
        return
    if victim is ch:
        ch.send("Kinky.\n")
        return
    if fight.is_safe(ch, victim):
        return
    if victim.position > merc.POS_SLEEPING:
        ch.send("But they are still awake!\n")
        return
    chance += ch.stat(merc.STAT_DEX) - victim.stat(merc.STAT_DEX)
    chance += max(-10, min(ch.level - victim.level, 10))
    state.wait_state(ch, const.skill_table["gag"].beats)
    percent = game_utils.number_percent()
    if percent > chance or percent > 90:
        _myell(victim, "Help!  %s just tried to gag me!" % state_checks.PERS(ch, victim))
        if ch.is_pc:
            cast("Pc", ch).check_improve("gag", False, 1)  # Pc: is_pc
        fight.damage(ch, victim, 1, "gag", merc.DAM_NONE, True)
        handler_game.act("You tie a gag around $N's mouth, but it falls off.", ch, None, victim, merc.TO_CHAR)
        handler_game.act("$n ties a gag around $N's mouth, but it falls off.", ch, None, victim, merc.TO_NOTVICT)
    elif percent < game_utils.c_div(3 * chance, 4):
        if not state_checks.IS_AWAKE(victim):
            victim.do_wake("")
        if victim.is_npc() and state_checks.IS_AWAKE(victim):
            fight.multi_hit(victim, ch, merc.TYPE_UNDEFINED)
        victim.affect_add(handler.init_affect("gag", ch.level, game_utils.number_range(0, 1), aftype=state.AFT_SKILL))
        if ch.is_pc:
            cast("Pc", ch).check_improve("gag", True, 1)  # Pc: is_pc
        handler_game.act("You deftly slide a gag into $N's mouth.", ch, None, victim, merc.TO_CHAR)
        handler_game.act("$n slides a gag into $N's mouth.", ch, None, victim, merc.TO_NOTVICT)


api.register("gag", do_gag, pos=merc.POS_STANDING)


# --- specialize -----------------------------------------------------------------------


MAX_SPECS = 8  # KBK merc.h 569: the size of pcdata->warrior_specs


def do_specialize(ctx: api.CommandCtx) -> None:
    """KBK skills.c do_specialize 741-835: a warrior's weapon
    specializations. With no word, the weapons one is not specialized in
    (lib/sys_handler.py is_specced); with one, it takes one of its free
    specializations (pcdata->special) in a weapon of whose skill it knows
    80%, and learns the weapon's "ws" group. KBK's loop reads one past the
    8 it keeps (warrior_specs[MAX_SPECS]); here that one is full."""
    ch = ctx.ch
    if ch.is_npc():
        return
    state = api.pack_module("kbk/lib/state.py")
    specs = api.pack_module("kbk/lib/sys_handler.py")
    held = state.char(ch)
    if ch.act & state.flag(api.PlrFlag, "betrayer"):
        ch.send("You don't feel ready to specialize.\n")
        return
    if held.special == 0:
        ch.send("You have no specializations available.\n")
        return
    arg = ctx.word()
    if not arg:
        ch.send("You can currently specialize in: ")
        names = [specs.WEAPON_NAMES[weapon] for weapon in range(1, 11) if not specs.is_specced(ch, weapon)]
        for name in names:
            ch.send(name + " ")
        ch.send("\n" if names else "nothing.\n")
        return
    # KBK handler.c weapon_num_lookup: the first of weapon_table whose name the word starts.
    table = ("sword", "mace", "dagger", "axe", "spear", "flail", "whip", "polearm", "staff", "hand to hand")
    numbers = {name: number for number, name in specs.WEAPON_NAMES.items()}
    weapon = next((numbers[name] for name in table if name[0] == arg[0].lower() and name.startswith(arg.lower())), -1)
    if weapon <= 0:
        ch.send("You can't specialize in that.\n")
        return
    pairs = {
        (specs.WEAPON_STAFF, specs.WEAPON_SPEAR), (specs.WEAPON_SPEAR, specs.WEAPON_STAFF),
        (specs.WEAPON_WHIP, specs.WEAPON_FLAIL), (specs.WEAPON_FLAIL, specs.WEAPON_WHIP),
    }
    sn = handler_magic.skill_lookup(arg)
    taken = False
    for i in range(MAX_SPECS + 1):
        if (state.skill(ch, sn) if sn else 0) < 80:
            ch.send("You do not feel knowledgable enough in that weapon to specialize in it.\n")
            return
        if i == MAX_SPECS:
            break
        chosen = held.warrior_specs[i]
        if not chosen:
            held.warrior_specs[i] = weapon
            taken = True
            break
        if chosen == weapon or (chosen, weapon) in pairs:
            ch.send("You are already specialized in that.\n")
            return
    if not taken:
        ch.send("You cannot specialize anymore!\n")
        return
    name = specs.WEAPON_NAMES[weapon]
    cast("Pc", ch).group_add("ws %s" % name, False)
    ch.send("You are now specialized in %s.\n" % name)
    held.special -= 1


api.register("specialize", do_specialize, pos=merc.POS_DEAD, log=merc.LOG_ALWAYS)
