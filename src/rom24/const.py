from __future__ import annotations

from collections import OrderedDict
from collections.abc import Callable
import logging
from typing import TYPE_CHECKING, Annotated, override

from pydantic import BaseModel, ConfigDict, PlainSerializer, PlainValidator

from rom24 import flags
from rom24.flags import ActFlag, AffectFlag, FormFlag, ImmFlag, OffFlag, PartFlag, WizFlag

if TYPE_CHECKING:
    from rom24.handler_item import Items
    from rom24.living import Living

logger = logging.getLogger(__name__)

# The tables below start empty. database.read.read_tables fills them in
# place from each pack's <name>.json at boot (spells register into
# skill_table when their pack code loads). A key that is all digits is read
# as an int (read_tables), so tables keyed by number have int keys.


class Row(BaseModel):
    """One row of a pack table: a JSON object whose fields are checked as it
    is read. Nothing is converted ("3" is no number), no field may be missing
    or unknown, and a row never changes."""

    model_config = ConfigDict(frozen=True, extra="forbid", strict=True)


# Each registered spell's name to [its slot] (register_spell).
spell_lookup_dict: dict[str, list[int]] = {}


class race_type(Row):
    name: str
    pc_race: bool
    act: Annotated[ActFlag, flags.Names(ActFlag)]
    aff: Annotated[AffectFlag, flags.Names(AffectFlag)]
    off: Annotated[OffFlag, flags.Names(OffFlag)]
    imm: Annotated[ImmFlag, flags.Names(ImmFlag)]
    res: Annotated[ImmFlag, flags.Names(ImmFlag)]
    vuln: Annotated[ImmFlag, flags.Names(ImmFlag)]
    form: Annotated[FormFlag, flags.Names(FormFlag)]
    parts: Annotated[PartFlag, flags.Names(PartFlag)]


race_table: OrderedDict[str, race_type] = OrderedDict()


class pc_race_type(Row):
    name: str
    who_name: str
    points: int
    class_mult: dict[str, int]  # each guild's name to its multiplier
    skills: list[str]
    stats: list[int]
    max_stats: list[int]
    size: int


pc_race_table: OrderedDict[str, pc_race_type] = OrderedDict()


def SLOT(i: int) -> int:
    return i


if TYPE_CHECKING:
    # A spell's function: (skill name, level, caster, target, target type).
    # api.spell registers each spell's shim with this signature. The target
    # is stock's vo: a character, an object, or None for TAR_IGNORE.
    type SpellFun = Callable[[str, int, Living, Living | Items | None, int], None]
else:
    SpellFun = Callable  # pydantic reads a row's types as the module runs


class _NullSpellFun:
    """Stock's NULL spell_fun. Only "reserved" (stock's sn-0 placeholder)
    has one. It is neither a spell nor spell_null (the port stores spell_null
    as None), so stock's `spell_fun == spell_null` tests are false for it:
    gain and character creation do not offer it as a skill, and `gain
    reserved` answers "You must learn the full group." Stock never casts it
    (`sn < 1`); it is falsy, so the port's `if skill.spell_fun:` guards skip
    it too. skill_table.json spells it "NULL"."""

    __name__ = "NULL"

    def __bool__(self) -> bool:
        return False

    @override
    def __repr__(self) -> str:
        return "SPELL_FUN_NULL"

    @override
    def __reduce__(self) -> str:
        return "SPELL_FUN_NULL"  # copy, deepcopy and pickle keep the one object


SPELL_FUN_NULL = _NullSpellFun()


def _read_spell_fun(value: object) -> object:
    if value is None or value is SPELL_FUN_NULL or callable(value):
        return value
    if value == "NULL":
        return SPELL_FUN_NULL
    raise ValueError('a spell function in a file is null or "NULL"')


def _write_spell_fun(value: object) -> str | None:
    if value is None:
        return None
    if value is SPELL_FUN_NULL:
        return "NULL"
    raise ValueError("a spell's function cannot be written: %r" % value)


class skill_type(Row):
    name: str
    skill_level: dict[str, int]  # each guild's name to its level
    rating: dict[str, int]  # each guild's name to its rating
    # A spell's function; None for spell_null (a skill); SPELL_FUN_NULL for
    # stock's NULL, which a file writes as "NULL".
    spell_fun: Annotated[
        SpellFun | _NullSpellFun | None, PlainValidator(_read_spell_fun), PlainSerializer(_write_spell_fun)
    ]
    target: int
    minimum_position: int
    pgsn: None  # stock's gsn pointer; the port keeps none
    slot: int
    min_mana: int
    beats: int
    noun_damage: str
    msg_off: str
    msg_obj: str


skill_table: OrderedDict[str, skill_type] = OrderedDict()


def register_spell(entry: skill_type) -> None:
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


def sort_skill_table() -> None:
    """Reorder `skill_table` in place: stock skills in `SKILL_ORDER`, then
    any skill stock does not have, in its current (load) order."""
    rank = {name: i for i, name in enumerate(SKILL_ORDER)}
    unranked = len(SKILL_ORDER)
    for name in sorted(skill_table, key=lambda name: rank.get(name, unranked)):
        skill_table.move_to_end(name)


class group_type(Row):
    name: str
    rating: dict[str, int]  # each guild's name to its cost
    spells: list[str]


group_table: OrderedDict[str, group_type] = OrderedDict()


class guild_type(Row):
    name: str
    who_name: str
    attr_prime: int
    weapon: int  # the school weapon's vnum
    guild_rooms: list[int]
    skill_adept: int
    thac0_00: int
    thac0_32: int
    hp_min: int
    hp_max: int
    fMana: bool
    base_group: str
    default_group: str


guild_table: OrderedDict[str, guild_type] = OrderedDict()


class weapon_type(Row):
    name: str
    vnum: int
    type: int
    gsn: str  # the weapon skill's name


weapon_table: OrderedDict[str, weapon_type] = OrderedDict()

# Each guild's name to its titles: for each level, [male title, female title].
title_table: dict[str, list[list[str]]] = {}

# * Attribute bonus structures.

class str_app_type(Row):
    tohit: int
    todam: int
    carry: int
    wield: int


str_app: OrderedDict[int, str_app_type] = OrderedDict()


class int_app_type(Row):
    learn: int


int_app: OrderedDict[int, int_app_type] = OrderedDict()


class wis_app_type(Row):
    practice: int


wis_app: OrderedDict[int, wis_app_type] = OrderedDict()


class dex_app_type(Row):
    defensive: int


dex_app: OrderedDict[int, dex_app_type] = OrderedDict()


class con_app_type(Row):
    hitp: int
    shock: int


con_app: OrderedDict[int, con_app_type] = OrderedDict()


# /* attack table  -- not very organized :( */

class attack_type(Row):
    name: str
    noun: str
    damage: int


attack_table: OrderedDict[int, attack_type] = OrderedDict()


class wiznet_type(Row):
    name: str
    bit: Annotated[WizFlag, flags.Names(WizFlag, one=True)]
    level: int


wiznet_table: OrderedDict[str, wiznet_type] = OrderedDict()


class liq_type(Row):
    name: str
    color: str
    proof: int
    full: int
    thirst: int
    food: int
    ssize: int


liq_table: OrderedDict[str, liq_type] = OrderedDict()
