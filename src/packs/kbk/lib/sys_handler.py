"""KBK's internal rules of handler.c, magic.c and skills.c that differ
from stock's: saving throws and dispels, a skill's value and its learning,
the weapon specializations, who may kill whom (can_pk), a joined affect's
duration and who sleeps.
Shared code of the pack (README, "Shared code"): get it with
``api.pack_module("kbk/lib/sys_handler.py")`` inside the function that uses
it. It registers nothing and keeps no state. hooks/sys_handler.py makes the
engine's own (handler_magic.saves_spell, Living.get_skill, ...) these.
"""

from __future__ import annotations

import logging
from typing import TYPE_CHECKING, cast

from rom24 import const, game_utils, handler_game, merc, registry
from rom24.flags import ActFlag, AffectFlag, ImmFlag, OffFlag, PlrFlag

if TYPE_CHECKING:
    import types

    from rom24.handler_game import AFFECT_DATA
    from rom24.handler_item import Items
    from rom24.handler_pc import Pc
    from rom24.living import Living

logger = logging.getLogger(__name__)


def _state() -> types.ModuleType:
    return registry.module_of("kbk/lib/state.py")


STRENGTH_OF_FAITH = "strength of faith"
ELEMENTAL_AFFINITY = "elemental affinity"


def saves_spell(level: int, victim: Living, dam_type: int) -> bool:
    """KBK magic.c saves_spell 253-301. Stock: 50 and twice the saving
    throw, 5% to 95%. KBK: 35 and two thirds of it, a mob's level adds a
    third, resistance and vulnerability multiply, 5% to 85%. One who fights
    a player of the highest trust never saves. Strength of faith saves half
    the time, and always against holy damage; elemental affinity past 75
    raises the save against magic damage by up to 90%. KBK's log line of
    each player's save is left out."""
    state = _state()
    foe = victim.fighting
    if foe and foe.trust == merc.MAX_LEVEL:
        return False
    # An int minus a double, truncated to an int: C's conversion, Python's int().
    save = int(35 + (victim.level - level) * 5 - victim.saving_throw * 0.66)
    if victim.is_affected(AffectFlag.BERSERK):
        save += game_utils.c_div(state.char(victim).drain_level + victim.level, 5)
    if victim.is_npc():
        save += game_utils.c_div(victim.level, 3)
    immunity = victim.check_immune(dam_type)
    if immunity == merc.IS_IMMUNE:
        return True
    if immunity == merc.IS_RESISTANT:
        save = int(save * 1.3)
    elif immunity == merc.IS_VULNERABLE:
        save = int(save * 0.7)
    # The draw comes first, then the damage type (C's ||).
    if victim.is_affected(STRENGTH_OF_FAITH) and (game_utils.number_percent() < 50 or dam_type == merc.DAM_HOLY):
        return True
    if state.skill(victim, ELEMENTAL_AFFINITY) > 75 and dam_type > merc.DAM_SLASH:
        chance = game_utils.number_percent()
        save = game_utils.c_div((10 + chance // 10) * save, 10)
    save = game_utils.c_div(9 * save, 10)
    save = max(5, min(save, 85))
    return game_utils.number_percent() < save


def saves_dispel(dis_level: int, spell_level: int, duration: int) -> bool:
    """KBK magic.c saves_dispel 304-314. Stock: 50, 5% to 95%, and a
    permanent affect counts 5 levels more. KBK: 68, 20% to 80%, and a
    permanent affect always holds, with no draw."""
    if duration == -1:
        return True
    save = max(20, min(68 + (spell_level - dis_level) * 5, 80))
    return game_utils.number_percent() < save


def check_dispel(dis_level: int, victim: Living, sn: str) -> bool:
    """KBK magic.c check_dispel 10479-10503: the first affect of ``sn`` that
    fails its save goes, with all of that spell. One that holds keeps its
    level (stock's loses one)."""
    for af in victim.affected[:]:
        if af.type == sn and not saves_dispel(dis_level, af.level, af.duration):
            victim.affect_strip(sn)
            if sn in const.skill_table and const.skill_table[sn].msg_off:
                victim.send(const.skill_table[sn].msg_off + "\n")
            return True
    return False


# --- a skill's value (handler.c get_skill) ------------------------------------------------

# KBK const.c weapon_table: each weapon type's number (merc.h WEAPON_*) and name.
WEAPON_NAMES = {
    1: "sword",
    2: "dagger",
    3: "spear",
    4: "mace",
    5: "axe",
    6: "flail",
    7: "whip",
    8: "polearm",
    9: "staff",
    10: "hand to hand",
}
WEAPON_SPEAR, WEAPON_FLAIL, WEAPON_WHIP, WEAPON_STAFF = 3, 6, 7, 9
MAX_SPEC_SKILLS = 1  # merc.h: is_spec_skill reads spells 0 and 1 of each "ws" group
# KBK's groups GROUP_SWORD (25) to GROUP_POLEARM (32), in order, and the mob's
# flag (extended_flags, Char.specs) that is_specced asks of each. merc.h has
# GROUP_WHIP 21, not 31, so no mob is specced in "mob whip".
MOB_SPEC_GROUPS = (
    ("mob sword", "sword_spec"),
    ("mob axe", "axe_spec"),
    ("mob hand to hand", "hth_spec"),
    ("mob dagger", "dagger_spec"),
    ("mob spear", "spear_spec"),
    ("mob mace", "mace_spec"),
    ("mob whip", ""),
    ("mob polearm", "polearm_spec"),
)
WEAPON_SKILLS = ("sword", "dagger", "spear", "mace", "axe", "flail", "whip", "polearm")


def _group_spells(name: str) -> list[str]:
    group = const.group_table.get(name)
    return list(group.spells) if group else []


def is_spec_skill(sn: str) -> int:
    """KBK skills.c is_spec_skill 838-856: the weapon type whose "ws" group
    has ``sn`` among its first two skills; -1 for none."""
    for weapon in range(1, 11):
        if sn in _group_spells("ws %s" % WEAPON_NAMES[weapon])[: MAX_SPEC_SKILLS + 1]:
            return weapon
    return -1


def is_mob_spec(sn: str) -> str:
    """KBK skills.c is_mob_spec 858-872: the "mob" group (GROUP_SWORD to
    GROUP_POLEARM) that has ``sn`` among its first five skills; "" for none."""
    for name, _flag in MOB_SPEC_GROUPS:
        if sn in _group_spells(name)[:5]:
            return name
    return ""


def is_specced(ch: Living, spec: int | str) -> bool:
    """KBK skills.c is_specced 874-911: an immortal is in all; a mob by its
    flag of the group (``spec`` the group's name); a player by its chosen
    weapons (``spec`` a weapon type), staff counting as spear and whip as
    flail, and the other way."""
    if ch.is_immortal():
        return True
    if ch.is_npc():
        flag = dict(MOB_SPEC_GROUPS).get(cast("str", spec), "")
        return bool(flag) and flag in _state().char(ch).specs
    pairs = {
        (WEAPON_STAFF, WEAPON_SPEAR),
        (WEAPON_SPEAR, WEAPON_STAFF),
        (WEAPON_WHIP, WEAPON_FLAIL),
        (WEAPON_FLAIL, WEAPON_WHIP),
    }
    return any(chosen == spec or (chosen, spec) in pairs for chosen in _state().char(ch).warrior_specs)


def _mob_skill(ch: Living, sn: str) -> int:
    """KBK handler.c get_skill 441-525: a mob's skill, by its level and flags."""
    level, act, off = ch.level, ch.act, getattr(ch, "off_flags", OffFlag(0))
    specs = _state().char(ch).specs
    if const.skill_table[sn].spell_fun is not None:
        return 40 + 2 * level
    if sn == "hide":
        return level * 2 + 20 if act & ActFlag.THIEF else 0
    if sn == "sneak":
        return level * 2 + 20
    if (sn == "dodge" and off & OffFlag.DODGE) or (sn == "parry" and off & OffFlag.PARRY):
        return level * 2
    if sn == "shield block":
        return 10 + 2 * level
    if sn in ("palm", "throw"):
        return 20 + 2 * level
    if sn == "enhanced damage II" and act & ActFlag.WARRIOR:
        return 0 if level < 35 else 2 * level - 10
    if sn == "second attack" and act & (ActFlag.WARRIOR | ActFlag.THIEF):
        return 10 + 3 * level
    if sn == "third attack" and act & ActFlag.WARRIOR:
        return 4 * level - 40
    if sn == "hand to hand":
        return 40 + 2 * level
    if sn == "trip" and off & OffFlag.TRIP:
        return 10 + 3 * level
    if sn == "bash" and off & OffFlag.BASH:
        return 10 + 3 * level
    if sn == "disarm" and (off & OffFlag.DISARM or act & (ActFlag.WARRIOR | ActFlag.THIEF)):
        return 20 + 3 * level
    if sn == "berserk" and off & OffFlag.BERSERK:
        return 3 * level
    if sn == "tail" and off & OffFlag.TAIL:
        return 3 * level + 20
    if sn == "kick":
        return 10 + 3 * level
    if sn == "backstab" and act & ActFlag.THIEF:
        return 20 + 2 * level
    if sn in ("rescue", "recall"):  # KBK's second case of rescue (40 + 2 * level) is never reached
        return 40 + level
    if sn == "crush":
        return 3 * level
    if sn == "ground control" and level > 28:
        return 40 + 2 * level
    if sn in WEAPON_SKILLS:
        return 40 + game_utils.c_div(5 * level, 2)
    if sn == "parting blow" and "parting_blow" in specs:
        return 10 + level
    if sn == "cheap shot" and "cheap_shot" in specs:
        return 30 + level
    group = is_mob_spec(sn)
    if group and is_specced(ch, group):
        return 35 + level
    return 0


def get_skill(ch: Living, sn: str | int) -> int:
    """KBK handler.c get_skill 412-553. Unlike stock: an immortal player has
    every skill of the class at any level, a skill of a weapon that one is
    not specialized in is 0, a mob has KBK's own (hide only as a thief;
    palm, throw, tail, crush, ground control, enhanced damage II, parting
    blow, cheap shot and the mob's specializations), forget may cut it to a
    third (a draw), and a moron has a third."""
    if sn == -1:
        skill = game_utils.c_div(ch.level * 5, 2)
    elif sn not in const.skill_table:
        logger.error("BUG: Bad sn %s in get_skill.", sn)
        skill = 0
    elif ch.is_pc:
        name = sn  # a str: in skill_table
        pc = cast("Pc", ch)
        if ch.level < pc.guild.level_of(const.skill_table[name]) and not ch.is_immortal():  # ty: ignore[missing-union-attribute] a Pc has a guild once creation chose one, as in the engine's get_skill
            skill = 0
        else:
            skill = pc.learned.get(name, 0)
        if skill == -2:
            skill = 0
        spec = is_spec_skill(name)
        if spec != -1 and not is_specced(ch, spec):
            skill = 0
    else:
        skill = _mob_skill(ch, sn)
    if ch.daze > 0:
        # sn -1 counts as a skill, as in the engine's (KBK reads past the table).
        entry = const.skill_table.get(sn) if isinstance(sn, str) else None
        skill = (
            game_utils.c_div(skill, 2)
            if entry is not None and entry.spell_fun is not None
            else game_utils.c_div(2 * skill, 3)
        )
    if ch.is_pc and cast("Pc", ch).condition[merc.COND_DRUNK] > 10:
        skill = game_utils.c_div(9 * skill, 10)
    if ch.is_affected("forget") and game_utils.number_percent() > game_utils.c_div(skill, 2):
        skill = game_utils.c_div(skill, 3)
    if ch.is_pc and ch.act & _state().flag(PlrFlag, "moron"):
        skill = game_utils.c_div(skill, 3)
    return max(0, min(skill, 100))


# --- learning (skills.c check_improve) --------------------------------------------------

SCROLLS_OF_ACUMEN = 1231
# KBK skills.c check_improve 592: what a newbie never learns by use.
NOT_FOR_NEWBIES = ("assassinate", "impale", "cleave", "power word kill")


def has_scrolls_of_acumen(ch: Living) -> bool:
    """KBK skills.c checkScrollsAcumen 1221-1232: one holds the scrolls."""
    held = ch.get_eq("held")
    return held is not None and held.vnum == SCROLLS_OF_ACUMEN


def check_improve(ch: Living, sn: str, success: bool, multiplier: int) -> None:
    """KBK skills.c check_improve 577-635. Unlike stock: 45 times the
    intelligence's learn in 500 (stock 10 in 1000, and the level), a newbie
    never learns assassinate, impale, cleave or power word kill, a moron
    learns a sixth as often and one with the scrolls of Acumen six times; a
    success teaches 30% to 95% of the time (stock 5%), a failure 25% to 60%
    (stock 5% to 30%); and no experience comes of it."""
    if ch.is_npc():
        return
    pc = cast("Pc", ch)
    skill = const.skill_table[sn]
    guild = cast("const.Guild", pc.guild)  # a Pc has one once creation chose it
    learned = pc.learned.get(sn, 0)
    if ch.level < guild.level_of(skill) or guild.rating_of(skill) == 0 or learned in (0, 100):
        return
    chance = 45 * const.int_app[ch.stat(merc.STAT_INT)].learn
    chance = game_utils.c_div(chance, multiplier * guild.rating_of(skill) * 4)
    if _state().char(ch).newbie and sn in NOT_FOR_NEWBIES:
        return
    if ch.act & _state().flag(PlrFlag, "moron"):
        chance = game_utils.c_div(chance, 6)
    if has_scrolls_of_acumen(ch):
        chance *= 6
    if game_utils.number_range(1, 500) > chance:
        return
    if success:
        chance = max(30, min(100 - learned, 95))
        if game_utils.number_percent() < chance:
            pc.learned[sn] = learned + 1
            if ch.get_skill(sn) == 100:
                ch.send("You have perfected %s!\n" % skill.name)
            else:
                ch.send("You have become better at %s!\n" % skill.name)
    else:
        chance = max(25, min(learned // 2, 60))
        if game_utils.number_percent() < chance:
            pc.learned[sn] = min(learned + game_utils.number_range(1, 3), 100)
            if ch.get_skill(sn) == 100:
                ch.send("You learn from your mistakes, and manage to perfect %s!\n" % skill.name)
            else:
                ch.send("You learn from your mistakes, and your %s skill improves!\n" % skill.name)


# --- who may kill whom (handler.c can_pk) ------------------------------------------------

MIN_LEVEL_TO_PK = 10  # KBK merc.h 2015


def can_pk(ch: Living, victim: Living | None) -> bool:
    """KBK handler.c can_pk 1089-1108, where the pack's permanent ghost counts
    as a ghost too. No one (KBK would read NULL) is no one to kill."""
    if victim is None:
        return False
    if ch is victim:
        return True
    state = _state()
    if ch.is_npc() or victim.is_npc() or state.is_ghost(ch) or state.is_ghost(victim):
        return False
    if ch.level < MIN_LEVEL_TO_PK or victim.level < MIN_LEVEL_TO_PK:
        return False
    return not state.is_newbie(victim) and not state.is_newbie(ch)


GROUP_RANGE = 8  # KBK fight.c group_gain 4397-4409: further from the leader, no share of a kill


def group_bar(ch: Living, victim: Living) -> str:
    """Why ``ch`` may not take ``victim`` into its group; "" when it may.
    KBK act_comm.c do_group 2266-2289: good and evil do not group, nor a
    Rager and a caster."""
    if victim.is_good() and ch.is_evil():
        return "That person is too pure to group with you.\n"
    if victim.is_evil() and ch.is_good():
        return "That person is too evil to group with you.\n"
    cabals = registry.module_of("kbk/lib/cabals_helpers.py")
    if (cabals.of(ch) == "rager" and getattr(victim.guild, "ctype", None) == "caster") or (
        cabals.of(victim) == "rager" and getattr(ch.guild, "ctype", None) == "caster"
    ):
        return "Ragers and mages are incompatible as groupmates.\n"
    return ""


def attack_lookup(word: str) -> int:
    """KBK handler.c attack_lookup 217-228: the first attack whose name
    ``word`` starts; 0 for none."""
    for number, attack in const.attack_table.items():
        if attack.name and attack.name.lower().startswith(word.lower()):
            return number
    return 0


# --- affects (handler.c init_affect, affect_join, affect_to_char) -------------------------


def init_affect(
    sn: str | int,
    level: int = 0,
    duration: int = 0,
    location: int = merc.APPLY_NONE,
    modifier: int = 0,
    bitvector: int = 0,
    where: int = merc.TO_AFFECTS,
    aftype: int = 0,
    msg: str = "",
    owner: str = "",
    name: str = "",
    strippable: bool = True,
) -> AFFECT_DATA:
    """KBK handler.c init_affect 1198-1217 and the fields KBK's code then sets:
    an affect of ``sn`` with KBK's own aftype (state.AFT_SPELL, 0, unless
    given), affect_list_msg (``msg``, what `affects` says it does), owner_name
    (``owner``), name (what `affects` calls it) and strippable. Give it with
    ``ch.affect_add(af)``, KBK's affect_to_char."""
    af = handler_game.AFFECT_DATA(
        where=where, type=sn, level=level, duration=duration, location=location, modifier=modifier, bitvector=bitvector
    )
    held = _state().affect(af)
    held.aftype, held.affect_list_msg, held.owner_name = aftype, msg, owner
    held.name, held.strippable = name, strippable
    return af


def is_affected_obj(obj: Items, sn: str) -> bool:
    """KBK handler.c is_affected_obj 1730-1741."""
    return any(paf.type == sn for paf in obj.affected)


def joined_duration(old: AFFECT_DATA, new: AFFECT_DATA) -> int:
    """KBK handler.c affect_join 1754-1757: an old affect of more than 20
    hours keeps its time (stock adds the two)."""
    return new.duration + old.duration if old.duration <= 20 else old.duration


def sleep_refused(ch: Living, paf: AFFECT_DATA) -> bool:
    """KBK handler.c affect_to_char 1517-1531: sleep does not take on one
    immune to it ("You are unaffected."), on one who already sleeps so, nor
    on a cabal's guard."""
    state = _state()
    if not (paf.bitvector & AffectFlag.SLEEP):
        return False
    if ch.imm_flags & state.flag(ImmFlag, "sleep") and paf.where == merc.TO_AFFECTS:
        ch.send("You are unaffected.\n")
        handler_game.act("$n is unaffected.", ch, None, None, merc.TO_ROOM)
        return True
    if ch.is_affected(AffectFlag.SLEEP) and ch.position == merc.POS_SLEEPING:
        return True
    return bool(state.cabal_guard(ch) or state.cabal_outer_guard(ch))
