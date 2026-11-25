from __future__ import annotations

from collections import OrderedDict, namedtuple
import logging
from typing import TYPE_CHECKING, NamedTuple, override

if TYPE_CHECKING:
    from collections.abc import Callable

    from rom24.handler_item import Items
    from rom24.living import Living

logger = logging.getLogger(__name__)

# The tables below start empty. database.read.read_tables fills them in
# place from each pack's <name>.json at boot (spells register into
# skill_table when their pack code loads). A key that is all digits is read
# as an int (read_tables), so tables keyed by number have int keys.
#
# Each entry type is a collections.namedtuple at run time (the `else`
# branch). For the type checker it is the NamedTuple class above it, with
# the same name and fields, so each field has its type. The field types are
# those of the core pack's <name>.json (and of api.spell for skill_type).

# Each registered spell's name to [its slot] (register_spell).
spell_lookup_dict: dict[str, list[int]] = {}

if TYPE_CHECKING:

    class race_type(NamedTuple):
        name: str
        pc_race: bool
        act: int
        aff: int
        off: int
        imm: int
        res: int
        vuln: int
        form: int
        parts: int

else:
    race_type = namedtuple(
        "race_type", "name, pc_race, act, aff, off, imm, res, vuln, form, parts"
    )
race_table: OrderedDict[str, race_type] = OrderedDict()

if TYPE_CHECKING:

    class pc_race_type(NamedTuple):
        name: str
        who_name: str
        points: int
        class_mult: dict[str, int]  # each guild's name to its multiplier
        skills: list[str]
        stats: list[int]
        max_stats: list[int]
        size: int

else:
    pc_race_type = namedtuple(
        "pc_race_type", "name, who_name, points, class_mult, skills, stats, max_stats, size"
    )
pc_race_table: OrderedDict[str, pc_race_type] = OrderedDict()


def SLOT(i: int) -> int:
    return i


if TYPE_CHECKING:
    # A spell's function: (skill name, level, caster, target, target type).
    # api.spell registers each spell's shim with this signature. The target
    # is stock's vo: a character, an object, or None for TAR_IGNORE.
    type SpellFun = Callable[[str, int, Living, Living | Items | None, int], None]

    class skill_type(NamedTuple):
        name: str
        skill_level: dict[str, int]  # each guild's name to its level
        rating: dict[str, int]  # each guild's name to its rating
        # A spell's function; None for spell_null (a skill); SPELL_FUN_NULL
        # for stock's NULL; the "NULL" skill_table.json writes until
        # resolve_null_spell_funs swaps it (read_tables does, at its end).
        spell_fun: SpellFun | _NullSpellFun | str | None
        target: int
        minimum_position: int
        pgsn: None  # stock's gsn pointer; the port keeps none
        slot: int
        min_mana: int
        beats: int
        noun_damage: str
        msg_off: str
        msg_obj: str

else:
    skill_type = namedtuple(
        "skill_type",
        "name, skill_level, rating, spell_fun, "
        "target, minimum_position, pgsn, slot, "
        "min_mana, beats, noun_damage, msg_off, msg_obj",
    )
skill_table: OrderedDict[str, skill_type] = OrderedDict()


class _NullSpellFun:
    """Stock's NULL spell_fun. Only "reserved" (stock's sn-0 placeholder)
    has one. It is neither a spell nor spell_null (the port stores spell_null
    as None), so stock's `spell_fun == spell_null` tests are false for it:
    gain and character creation do not offer it as a skill, and `gain
    reserved` answers "You must learn the full group." Stock never casts it
    (`sn < 1`); it is falsy, so the port's `if skill.spell_fun:` guards skip
    it too. skill_table.json spells it "NULL" (see resolve_null_spell_funs)."""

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


def resolve_null_spell_funs() -> None:
    """Swap the "NULL" that skill_table.json writes for SPELL_FUN_NULL."""
    for name, entry in skill_table.items():
        if isinstance(entry.spell_fun, str) and entry.spell_fun == "NULL":
            skill_table[name] = entry._replace(spell_fun=SPELL_FUN_NULL)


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


if TYPE_CHECKING:

    class group_type(NamedTuple):
        name: str
        rating: dict[str, int]  # each guild's name to its cost
        spells: list[str]

else:
    group_type = namedtuple("group_type", "name, rating, spells")
group_table: OrderedDict[str, group_type] = OrderedDict()

if TYPE_CHECKING:

    class guild_type(NamedTuple):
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

else:
    guild_type = namedtuple(
        "guild_type",
        "name, who_name, attr_prime, weapon, guild_rooms, "
        "skill_adept, thac0_00, thac0_32, hp_min, hp_max, "
        "fMana, base_group, default_group",
    )
guild_table: OrderedDict[str, guild_type] = OrderedDict()

if TYPE_CHECKING:

    class weapon_type(NamedTuple):
        name: str
        vnum: int
        type: int
        gsn: str  # the weapon skill's name

else:
    weapon_type = namedtuple("weapon_type", "name, vnum, type, gsn")
weapon_table: OrderedDict[str, weapon_type] = OrderedDict()

# Each guild's name to its titles: for each level, [male title, female title].
title_table: dict[str, list[list[str]]] = {}

# * Attribute bonus structures.
if TYPE_CHECKING:

    class str_app_type(NamedTuple):
        tohit: int
        todam: int
        carry: int
        wield: int

else:
    str_app_type = namedtuple("str_app_type", "tohit, todam, carry, wield")
str_app: OrderedDict[int, str_app_type] = OrderedDict()

if TYPE_CHECKING:

    class int_app_type(NamedTuple):
        learn: int

else:
    int_app_type = namedtuple("int_app_type", "learn")
int_app: OrderedDict[int, int_app_type] = OrderedDict()

if TYPE_CHECKING:

    class wis_app_type(NamedTuple):
        practice: int

else:
    wis_app_type = namedtuple("wis_app_type", "practice")
wis_app: OrderedDict[int, wis_app_type] = OrderedDict()

if TYPE_CHECKING:

    class dex_app_type(NamedTuple):
        defensive: int

else:
    dex_app_type = namedtuple("dex_app_type", "defensive")
dex_app: OrderedDict[int, dex_app_type] = OrderedDict()

if TYPE_CHECKING:

    class con_app_type(NamedTuple):
        hitp: int
        shock: int

else:
    con_app_type = namedtuple("con_app_type", "hitp, shock")
con_app: OrderedDict[int, con_app_type] = OrderedDict()


# /* attack table  -- not very organized :( */
if TYPE_CHECKING:

    class attack_type(NamedTuple):
        name: str
        noun: str
        damage: int

else:
    attack_type = namedtuple("attack_type", "name, noun, damage")
attack_table: OrderedDict[int, attack_type] = OrderedDict()


if TYPE_CHECKING:

    class wiznet_type(NamedTuple):
        name: str
        bit: int
        level: int

else:
    wiznet_type = namedtuple("wiznet_type", "name bit level")
wiznet_table: OrderedDict[str, wiznet_type] = OrderedDict()

# Register wiznet_table so bit.Bit serializes a name reference, not the table.
from rom24 import flag_registry as _flag_registry

_flag_registry.register("wiznet_table", wiznet_table)

if TYPE_CHECKING:

    class liq_type(NamedTuple):
        name: str
        color: str
        proof: int
        full: int
        thirst: int
        food: int
        ssize: int

else:
    liq_type = namedtuple("liq_type", "name color proof full thirst food ssize")
liq_table: OrderedDict[str, liq_type] = OrderedDict()
