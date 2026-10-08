from collections import OrderedDict, namedtuple
import logging

from typing import *

logger = logging.getLogger(__name__)

spell_lookup_dict: Dict[str, Any] = {}

race_type = namedtuple(
    "race_type", "name, pc_race, act, aff, off, imm, res, vuln, form, parts"
)
race_table: Dict[str, Any] = OrderedDict()

pc_race_type = namedtuple(
    "pc_race_type", "name, who_name, points, class_mult, skills, stats, max_stats, size"
)
pc_race_table: Dict[str, Any] = OrderedDict()


def SLOT(i):
    return i


skill_type = namedtuple(
    "skill_type",
    "name, skill_level, rating, spell_fun, "
    "target, minimum_position, pgsn, slot, "
    "min_mana, beats, noun_damage, msg_off, msg_obj",
)
skill_table: Dict[str, Any] = OrderedDict()


class _NullSpellFun:
    """Stock's NULL spell_fun. Only "reserved" (stock's sn-0 placeholder)
    has one. It is neither a spell nor spell_null (the port stores spell_null
    as None), so stock's `spell_fun == spell_null` tests are false for it:
    gain and character creation do not offer it as a skill, and `gain
    reserved` answers "You must learn the full group." Stock never casts it
    (`sn < 1`); it is falsy, so the port's `if skill.spell_fun:` guards skip
    it too. skill_table.json spells it "NULL" (see resolve_null_spell_funs)."""

    __name__ = "NULL"

    def __bool__(self):
        return False

    def __repr__(self):
        return "SPELL_FUN_NULL"

    def __reduce__(self):
        return "SPELL_FUN_NULL"  # copy, deepcopy and pickle keep the one object


SPELL_FUN_NULL = _NullSpellFun()


def resolve_null_spell_funs():
    """Swap the "NULL" that skill_table.json writes for SPELL_FUN_NULL."""
    for name, entry in skill_table.items():
        if isinstance(entry.spell_fun, str) and entry.spell_fun == "NULL":
            skill_table[name] = entry._replace(spell_fun=SPELL_FUN_NULL)


def register_spell(entry: skill_type):
    skill_table[entry.name] = entry
    spell_lookup_dict[entry.name] = [entry.slot]
    logger.debug("    %s  %d added to lookup", entry.name, entry.slot)
    logger.debug("    %s registered in skill table.", entry.name)


# Stock const.c skill_table order (ROM 2.4b6), skill names only. Stock
# skill_lookup and find_spell return the first prefix match in this order
# ("fire" is fireball, not fire breath). This port fills skill_table in two
# passes (spells register when their pack code is imported, table skills
# load from skill_table.json), so `sort_skill_table` puts it back into
# stock order after the tables load.
SKILL_ORDER = (
    "reserved", "acid blast", "armor", "bless", "blindness",
    "burning hands", "call lightning", "calm", "cancellation",
    "cause critical", "cause light", "cause serious", "chain lightning",
    "change sex", "charm person", "chill touch", "colour spray",
    "continual light", "control weather", "create food", "create rose",
    "create spring", "create water", "cure blindness", "cure critical",
    "cure disease", "cure light", "cure poison", "cure serious", "curse",
    "demonfire", "detect evil", "detect good", "detect hidden",
    "detect invis", "detect magic", "detect poison", "dispel evil",
    "dispel good", "dispel magic", "earthquake", "enchant armor",
    "enchant weapon", "energy drain", "faerie fire", "faerie fog",
    "farsight", "fireball", "fireproof", "flamestrike", "fly",
    "floating disc", "frenzy", "gate", "giant strength", "harm", "haste",
    "heal", "heat metal", "holy word", "identify", "infravision",
    "invisibility", "know alignment", "lightning bolt", "locate object",
    "magic missile", "mass healing", "mass invis", "nexus", "pass door",
    "plague", "poison", "portal", "protection evil", "protection good",
    "ray of truth", "recharge", "refresh", "remove curse", "sanctuary",
    "shield", "shocking grasp", "sleep", "slow", "stone skin", "summon",
    "teleport", "ventriloquate", "weaken", "word of recall", "acid breath",
    "fire breath", "frost breath", "gas breath", "lightning breath",
    "general purpose", "high explosive", "axe", "dagger", "flail", "mace",
    "polearm", "shield block", "spear", "sword", "whip", "backstab", "bash",
    "berserk", "dirt kicking", "disarm", "dodge", "enhanced damage",
    "envenom", "hand to hand", "kick", "parry", "rescue", "trip",
    "second attack", "third attack", "fast healing", "haggle", "hide",
    "lore", "meditation", "peek", "pick lock", "sneak", "steal", "scrolls",
    "staves", "wands", "recall",
)


def sort_skill_table():
    """Reorder `skill_table` in place: stock skills in `SKILL_ORDER`, then
    any skill stock does not have, in its current (load) order."""
    rank = {name: i for i, name in enumerate(SKILL_ORDER)}
    unranked = len(SKILL_ORDER)
    for name in sorted(skill_table, key=lambda name: rank.get(name, unranked)):
        skill_table.move_to_end(name)


group_type = namedtuple("group_type", "name, rating, spells")
group_table: Dict[str, Any] = OrderedDict()

guild_type = namedtuple(
    "guild_type",
    "name, who_name, attr_prime, weapon, guild_rooms, "
    "skill_adept, thac0_00, thac0_32, hp_min, hp_max, "
    "fMana, base_group, default_group",
)
guild_table: Dict[str, Any] = OrderedDict()

weapon_type = namedtuple("weapon_type", "name, vnum, type, gsn")
weapon_table: Dict[str, Any] = OrderedDict()

title_table: Dict[str, Any] = {}

# * Attribute bonus structures.
str_app_type = namedtuple("str_app_type", "tohit, todam, carry, wield")
str_app: Dict[str, Any] = OrderedDict()

int_app_type = namedtuple("int_app_type", "learn")
int_app: Dict[str, Any] = OrderedDict()

wis_app_type = namedtuple("wis_app_type", "practice")
wis_app: Dict[str, Any] = OrderedDict()

dex_app_type = namedtuple("dex_app_type", "defensive")
dex_app: Dict[str, Any] = OrderedDict()

con_app_type = namedtuple("con_app_type", "hitp, shock")
con_app: Dict[str, Any] = OrderedDict()


# /* attack table  -- not very organized :( */
attack_type = namedtuple("attack_type", "name, noun, damage")
attack_table: Dict[str, Any] = OrderedDict()


wiznet_type = namedtuple("wiznet_type", "name bit level")
wiznet_table: Dict[str, Any] = OrderedDict()

# Register wiznet_table so bit.Bit serializes a name reference, not the table.
from rom24 import flag_registry as _flag_registry

_flag_registry.register("wiznet_table", wiznet_table)

liq_type = namedtuple("liq_type", "name color proof full thirst food ssize")
liq_table: Dict[str, Any] = OrderedDict()
