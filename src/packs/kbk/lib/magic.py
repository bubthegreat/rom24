"""What KBK's spells share (magic.c, moremagic.c, commune.c): the choice of
a target, a spell cast by its name, spellcraft, curing and dispelling, and
the mana that intelligence saves.

Shared code of the pack (README, "Shared code"): get it with
``api.pack_module("kbk/lib/magic.py")`` inside the function
that uses it. It registers nothing and keeps no state.

    magic = api.pack_module("kbk/lib/magic.py")
    dam = magic.spellcraft_dam(level, 9) if magic.check_spellcraft(ch, sn) else game_utils.dice(level, 8)
    magic.cast_spell("curse", level, ch, victim)
"""

from __future__ import annotations

import functools
import json
import logging
import os
from typing import TYPE_CHECKING, cast

from rom24 import api, const, fight, game_utils, handler_game, handler_magic, instance, merc, state_checks
from rom24.flags import AffectFlag

if TYPE_CHECKING:
    import types

    from rom24.const import SpellFun, skill_type
    from rom24.handler_item import Items
    from rom24.handler_room import Room
    from rom24.living import Living


logger = logging.getLogger(__name__)
_PACK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def _state() -> types.ModuleType:
    return api.pack_module("kbk/lib/state.py")


@functools.cache
def skill_kinds() -> dict[str, str]:
    """KBK skill_table[sn].ctype of each skill of KBK's: "none", "spell",
    "commune", "power" or "both" (kbk_skills.json, made by the converter)."""
    with open(os.path.join(_PACK, "kbk_skills.json"), encoding="utf-8") as fp:
        rows = cast("dict[str, dict[str, str]]", json.load(fp))  # the converter writes it so
    return {name: row["ctype"] for name, row in rows.items()}


# KBK do_cast, do_commune, do_spells, do_skills...: intelligence cuts the mana, as numerator and denominator.
INT_CUT = {25: (43, 50), 24: (22, 25), 23: (45, 50), 22: (23, 25), 21: (47, 50), 20: (24, 25), 19: (49, 50)}


def int_cut(ch: Living, mana: int) -> int:
    """KBK's cut of the mana by intelligence (magic.c 548-570, commune.c
    129-151 and 249-298, skills.c 214-236 and 1036-1058)."""
    cut = INT_CUT.get(ch.stat(merc.STAT_INT))
    return game_utils.c_div(cut[0] * mana, cut[1]) if cut else mana


def mana_cost(ch: Living, sn: skill_type) -> int:
    """KBK's price of a spell, the pack's answer to the engine's mana_cost
    (magic.c do_cast 532-563, skills.c do_call 1024-1051, and the lists):
    stock's by the level, cut by intelligence."""
    return int_cut(ch, handler_magic.stock_mana_cost(ch, sn))


# What do_cast and do_commune say: who is missing, one's own only, what is missing.
CAST_WORDS = ("Cast the spell on whom", "You cannot cast this spell on another.", "What should the spell be cast upon?")
COMMUNE_WORDS = (
    "Commune the prayer on whom",
    "You cannot commune this prayer on another.",
    "What should the prayer be communed upon?",
)


def spell_target(
    ch: Living, sn: skill_type, arg2: str, words: tuple[str, str, str]
) -> tuple[Living | None, Living | Items | None, int] | None:
    """KBK magic.c do_cast 583-711 and commune.c do_commune 301-424, the same
    but for their words (CAST_WORDS, COMMUNE_WORDS): the victim, what the
    spell is cast at and its kind; None when ``ch`` has been told why there
    is none."""
    on_whom, not_another, upon_what = words
    name = handler_magic.target_name
    victim: Living | None = None
    if sn.target == merc.TAR_IGNORE:
        return None, None, merc.TARGET_NONE
    if sn.target == merc.TAR_CHAR_OFFENSIVE:
        victim = ch.fighting if not arg2 else ch.get_char_room(name)
        if victim is None:
            ch.send(on_whom + "?\n" if not arg2 else "They aren't here.\n")
            return None
        if not ch.is_npc():
            fight.check_killer(ch, victim)
        if ch.is_affected(AffectFlag.CHARM) and ch.master == victim.instance_id:
            ch.send("You can't do that on your own master.\n")
            return None
        return victim, victim, merc.TARGET_CHAR
    if sn.target == merc.TAR_CHAR_DEFENSIVE:
        victim = ch if not arg2 else ch.get_char_room(name)
        if victim is None:
            ch.send("They aren't here.\n")
            return None
        return victim, victim, merc.TARGET_CHAR
    if sn.target == merc.TAR_CHAR_SELF:
        if arg2 and not game_utils.is_name(name, ch.name):
            ch.send(not_another + "\n")
            return None
        return None, ch, merc.TARGET_CHAR
    if sn.target == merc.TAR_OBJ_INV:
        if not arg2:
            ch.send(upon_what + "\n")
            return None
        obj = ch.get_item_carry(name, ch)
        if obj is None:
            ch.send("You are not carrying that.\n")
            return None
        return None, obj, merc.TARGET_ITEM
    if sn.target == merc.TAR_OBJ_CHAR_OFF:
        if not arg2:
            victim = ch.fighting
            if victim is None:
                ch.send(on_whom + " or what?\n")
                return None
        else:
            victim = ch.get_char_room(name)
        if victim is not None:
            if ch.is_affected(AffectFlag.CHARM) and ch.master == victim.instance_id:
                ch.send("You can't do that on your own follower.\n")
                return None
            if not ch.is_npc():
                fight.check_killer(ch, victim)
            return victim, victim, merc.TARGET_CHAR
        obj = ch.get_item_here(name)
        if obj is None:
            ch.send("You don't see that here.\n")
            return None
        return None, obj, merc.TARGET_ITEM
    if sn.target == merc.TAR_OBJ_CHAR_DEF:
        if not arg2:
            return None, ch, merc.TARGET_CHAR
        victim = ch.get_char_room(name)
        if victim is not None:
            return victim, victim, merc.TARGET_CHAR
        obj = ch.get_item_carry(name, ch)
        if obj is None:
            ch.send("You don't see that here.\n")
            return None
        return None, obj, merc.TARGET_ITEM
    logger.error("BUG: Do_cast: bad target for sn %s.", sn.name)
    return None


def level_range(ch: Living, argument: str, filtering: bool) -> tuple[int, int, str] | None:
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


def trusts(ch: Living, victim: Living) -> bool:
    """KBK extra.c trusts 1329-1336: only a player trusts, and only itself."""
    if ch.is_npc() or victim.is_npc():
        return False
    return ch is victim


# KBK merc.h IS_METAL 3301-3309: the materials a ward of magnetism minds.
METALS = ("iron", "metal", "tin", "titanium", "mithril", "copper", "silver", "steel", "bronze")


def is_metal(obj: Items) -> bool:
    """KBK merc.h IS_METAL 3301-3309, by the object's material."""
    return str(obj.material or "").lower() in METALS


def cast_spell(
    name: str,
    level: int,
    ch: Living,
    vo: Living | Items | None,
    target: int = merc.TARGET_CHAR,
    as_sn: str | None = None,
) -> None:
    """KBK's call of a spell's function, ``(*skill_table[sn].spell_fun)(sn,
    level, ch, vo, target)`` or ``spell_curse(...)``: the spell of that name
    in the game. One with no code does nothing. ``as_sn`` is the sn the spell
    is told, where KBK's C passes another spell's (spec_beholder, spec_hydra)."""
    skill = const.skill_table.get(name)
    if skill is not None and skill.spell_fun:
        cast("SpellFun", skill.spell_fun)(
            as_sn or name, level, ch, vo, target
        )  # SpellFun: a truthy spell_fun is a spell


def check_spellcraft(ch: Living, sn: str) -> bool:
    """KBK magic.c check_spellcraft 8033-8078: a spellcrafter's spell may do
    more. "magic missle" and "color spray" are KBK's own misspellings: they
    find no spell, so those two get no bonus."""
    state = _state()
    if ch.is_npc():
        return False
    chance = state.skill(ch, "spellcraft")
    if chance == 0 or ch.level < state.skill_level(ch, "spellcraft"):
        return False
    chance = game_utils.c_div(chance, 5)
    if sn in ("windwall", "tsunami"):
        chance = 0
    if sn in ("fireball", "iceball", "cone of cold"):
        chance -= 12
    if sn in ("acid blast", "concatenate"):
        chance -= 10
    if sn in ("chill touch", "firestream"):
        chance += 10
    if sn == "fire and ice":
        chance -= 6
    if sn == "earthmaw":
        chance -= 11
    chance += game_utils.c_div(state.hitroll(ch), 5)
    if game_utils.number_percent() > chance:
        state.improve(ch, "spellcraft", False, 6)
        return False
    state.improve(ch, "spellcraft", True, 6)
    if ch.is_immortal():
        ch.send("Spellcraft boost now!\n")
    return True


def spellcraft_dam(num: int, die: int) -> int:
    """KBK magic.c spellcraft_dam 8080-8097: a spellcrafted spell's damage."""
    if num == 0 or die == 0:
        return 0
    if die == 1:
        return num
    if die == 2:
        return num * 2
    if die == 3:
        return num * game_utils.number_range(2, 3)
    dam = game_utils.c_div(num * die, 2)
    dam += game_utils.dice(game_utils.c_div(num, 2), die)
    return dam


def affect_level(ch: Living, sn: str) -> int:
    """KBK moremagic.c get_affect_level 962-970: the level of ``ch``'s first
    affect of ``sn``; -1 for none."""
    return next((paf.level for paf in ch.affected if paf.type == sn), -1)


def cleansed(ch: Living, victim: Living, diffmodifier: int, sn: str) -> bool:
    """KBK moremagic.c cleansed 950-961: whether ``ch`` cures ``victim`` of
    ``sn``; the harder (``diffmodifier``), the less likely."""
    chance = game_utils.c_div(100, diffmodifier)
    level = affect_level(victim, sn)
    if level < 0:
        return False
    chance -= (level - ch.level) * 2
    return game_utils.number_percent() <= chance


def check_dispel_cancellation(dis_level: int, victim: Living, ch: Living, sn: str, commune: bool) -> bool:
    """KBK magic.c check_dispel_cancellation 10505-10560: only a spell's
    affect (and a supplication's, with ``commune``) unravels, and the room
    hears of it."""
    handler = api.pack_module("kbk/lib/sys_handler.py")
    state = _state()
    if not victim.is_affected(sn):
        return False
    for af in victim.affected[:]:
        if af.type != sn or af not in victim.affected:
            continue
        aftype = state.affect(af).aftype
        if aftype == state.AFT_SPELL:
            what, kind = "magic", "spell"
        elif aftype == state.AFT_COMMUNE and commune:
            what, kind = "power", "supplication"
        else:
            continue
        if not handler.saves_dispel(dis_level, af.level, af.duration):
            victim.affect_strip(sn)
            victim.send("The %s of your %s %s unravels.\n" % (what, sn, kind))
            handler_game.act("The %s of $n's %s %s unravels." % (what, sn, kind), victim, None, None, merc.TO_ROOM)
            return True
        victim.send("The %s of your %s %s is unaffected.\n" % (what, sn, kind))
        if victim.fighting:
            handler_game.act("The %s of $n's %s %s is unaffected." % (what, sn, kind), victim, None, None, merc.TO_ROOM)
    return False


def yell_at(ch: Living, victim: Living) -> None:
    """The cry of a player whom another player's spell strikes out of a fight
    (KBK magic.c, in do_cast 735-751 and each spell of a room):
    number_range(0, 2) picks the words."""
    extra = api.pack_module("kbk/lib/extra_helpers.py")
    if ch.is_npc() or victim.is_npc() or (ch.fighting is not None and victim.fighting is not None):
        return
    if game_utils.number_range(0, 2) < 2:
        buf = "Die, %s you sorcerous dog!" % state_checks.PERS(ch, victim)
    else:
        buf = "Help! %s is casting a spell on me!" % state_checks.PERS(ch, victim)
    if victim is not ch:
        extra.myell(victim, buf)


def still_here(vch: Living, room: Room | None) -> bool:
    """Whether ``vch`` is still in the game and in ``room`` (a room spell's
    loop: one killed or fled is passed over)."""
    return vch.instance_id in instance.characters and vch.in_room is room
