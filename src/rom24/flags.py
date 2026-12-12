"""Every flag family: stock's names and bits, and the ones packs add.

Each family is one IntFlag class. A member's name in lower case is the name
stock's tables.c gives the flag, and the name it is saved and typed under.
Test a flag with ``&`` (``ch.act & ActFlag.PET``), as stock's IS_SET does. Do
not use ``in``: it raises TypeError when the two sides are of different
families.

A pack adds a flag with ``flag``. The new flag is a value of the core class,
so it mixes with the stock ones. It has no member, so its name is only in the
registry (``names``).

Each class ends with ANY, 64 bits wide. Python builds ``~flag`` only as wide
as the class's highest bit. Without ANY, clearing a stock flag would also
clear every pack flag above that bit.
"""

from __future__ import annotations

import enum
import functools
import operator
import re
from typing import Any, NamedTuple

from pydantic_core import core_schema


class FlagError(ValueError):
    """A pack asked for a flag it cannot have. The game must not start: wrong
    bits would be written into player files."""


class ActFlag(enum.IntFlag):
    """A mob's act (merc.h ACT_*)."""

    NPC = 1 << 0
    SENTINEL = 1 << 1
    SCAVENGER = 1 << 2
    AGGRESSIVE = 1 << 5
    STAY_AREA = 1 << 6
    WIMPY = 1 << 7
    PET = 1 << 8
    TRAIN = 1 << 9
    PRACTICE = 1 << 10
    UNDEAD = 1 << 14
    CLERIC = 1 << 16
    MAGE = 1 << 17
    THIEF = 1 << 18
    WARRIOR = 1 << 19
    NOALIGN = 1 << 20
    NOPURGE = 1 << 21
    OUTDOORS = 1 << 22
    INDOORS = 1 << 24
    HEALER = 1 << 26
    GAIN = 1 << 27
    UPDATE_ALWAYS = 1 << 28
    CHANGER = 1 << 29
    ANY = (1 << 64) - 1


class PlrFlag(enum.IntFlag):
    """A player's act (merc.h PLR_*)."""

    NPC = 1 << 0
    AUTOASSIST = 1 << 2
    AUTOEXIT = 1 << 3
    AUTOLOOT = 1 << 4
    AUTOSAC = 1 << 5
    AUTOGOLD = 1 << 6
    AUTOSPLIT = 1 << 7
    HOLYLIGHT = 1 << 13
    CAN_LOOT = 1 << 15
    NOSUMMON = 1 << 16
    NOFOLLOW = 1 << 17
    PERMIT = 1 << 20
    LOG = 1 << 22
    DENY = 1 << 23
    FREEZE = 1 << 24
    THIEF = 1 << 25
    KILLER = 1 << 26
    OMNI = 1 << 27  # the port's own; hidden, see _HIDDEN
    ANY = (1 << 64) - 1


class AffectFlag(enum.IntFlag):
    """affected_by (merc.h AFF_*)."""

    BLIND = 1 << 0
    INVISIBLE = 1 << 1
    DETECT_EVIL = 1 << 2
    DETECT_INVIS = 1 << 3
    DETECT_MAGIC = 1 << 4
    DETECT_HIDDEN = 1 << 5
    DETECT_GOOD = 1 << 6
    SANCTUARY = 1 << 7
    FAERIE_FIRE = 1 << 8
    INFRARED = 1 << 9
    CURSE = 1 << 10
    POISON = 1 << 12
    PROTECT_EVIL = 1 << 13
    PROTECT_GOOD = 1 << 14
    SNEAK = 1 << 15
    HIDE = 1 << 16
    SLEEP = 1 << 17
    CHARM = 1 << 18
    FLYING = 1 << 19
    PASS_DOOR = 1 << 20
    HASTE = 1 << 21
    CALM = 1 << 22
    PLAGUE = 1 << 23
    WEAKEN = 1 << 24
    DARK_VISION = 1 << 25
    BERSERK = 1 << 26
    SWIM = 1 << 27
    REGENERATION = 1 << 28
    SLOW = 1 << 29
    ANY = (1 << 64) - 1


class OffFlag(enum.IntFlag):
    """A mob's off_flags (merc.h OFF_* and ASSIST_*)."""

    AREA_ATTACK = 1 << 0
    BACKSTAB = 1 << 1
    BASH = 1 << 2
    BERSERK = 1 << 3
    DISARM = 1 << 4
    DODGE = 1 << 5
    FADE = 1 << 6
    FAST = 1 << 7
    KICK = 1 << 8
    DIRT_KICK = 1 << 9
    PARRY = 1 << 10
    RESCUE = 1 << 11
    TAIL = 1 << 12
    TRIP = 1 << 13
    CRUSH = 1 << 14
    ASSIST_ALL = 1 << 15
    ASSIST_ALIGN = 1 << 16
    ASSIST_RACE = 1 << 17
    ASSIST_PLAYERS = 1 << 18
    ASSIST_GUARD = 1 << 19
    ASSIST_VNUM = 1 << 20
    ANY = (1 << 64) - 1


class ImmFlag(enum.IntFlag):
    """imm_flags, res_flags and vuln_flags (merc.h IMM_*, RES_* and VULN_*:
    the same bits under the same names)."""

    SUMMON = 1 << 0
    CHARM = 1 << 1
    MAGIC = 1 << 2
    WEAPON = 1 << 3
    BASH = 1 << 4
    PIERCE = 1 << 5
    SLASH = 1 << 6
    FIRE = 1 << 7
    COLD = 1 << 8
    LIGHTNING = 1 << 9
    ACID = 1 << 10
    POISON = 1 << 11
    NEGATIVE = 1 << 12
    HOLY = 1 << 13
    ENERGY = 1 << 14
    MENTAL = 1 << 15
    DISEASE = 1 << 16
    DROWNING = 1 << 17
    LIGHT = 1 << 18
    SOUND = 1 << 19
    WOOD = 1 << 23
    SILVER = 1 << 24
    IRON = 1 << 25
    ANY = (1 << 64) - 1


class FormFlag(enum.IntFlag):
    """form (merc.h FORM_*)."""

    EDIBLE = 1 << 0
    POISON = 1 << 1
    MAGICAL = 1 << 2
    INSTANT_DECAY = 1 << 3
    OTHER = 1 << 4
    ANIMAL = 1 << 6
    SENTIENT = 1 << 7
    UNDEAD = 1 << 8
    CONSTRUCT = 1 << 9
    MIST = 1 << 10
    INTANGIBLE = 1 << 11
    BIPED = 1 << 12
    CENTAUR = 1 << 13
    INSECT = 1 << 14
    SPIDER = 1 << 15
    CRUSTACEAN = 1 << 16
    WORM = 1 << 17
    BLOB = 1 << 18
    MAMMAL = 1 << 21
    BIRD = 1 << 22
    REPTILE = 1 << 23
    SNAKE = 1 << 24
    DRAGON = 1 << 25
    AMPHIBIAN = 1 << 26
    FISH = 1 << 27
    COLD_BLOOD = 1 << 28
    ANY = (1 << 64) - 1


class PartFlag(enum.IntFlag):
    """parts (merc.h PART_*)."""

    HEAD = 1 << 0
    ARMS = 1 << 1
    LEGS = 1 << 2
    HEART = 1 << 3
    BRAINS = 1 << 4
    GUTS = 1 << 5
    HANDS = 1 << 6
    FEET = 1 << 7
    FINGERS = 1 << 8
    EAR = 1 << 9
    EYE = 1 << 10
    LONG_TONGUE = 1 << 11
    EYESTALKS = 1 << 12
    TENTACLES = 1 << 13
    FINS = 1 << 14
    WINGS = 1 << 15
    TAIL = 1 << 16
    CLAWS = 1 << 20
    FANGS = 1 << 21
    HORNS = 1 << 22
    SCALES = 1 << 23
    TUSKS = 1 << 24
    ANY = (1 << 64) - 1


class CommFlag(enum.IntFlag):
    """comm (merc.h COMM_*)."""

    QUIET = 1 << 0
    DEAF = 1 << 1
    NOWIZ = 1 << 2
    NOCLANGOSSIP = 1 << 3  # stock's table name for COMM_NOAUCTION
    NOAUCTION = NOCLANGOSSIP
    NOGOSSIP = 1 << 4
    NOQUESTION = 1 << 5
    NOMUSIC = 1 << 6
    NOCLAN = 1 << 7
    NOQUOTE = 1 << 8
    SHOUTSOFF = 1 << 9
    COMPACT = 1 << 11
    BRIEF = 1 << 12
    PROMPT = 1 << 13
    COMBINE = 1 << 14
    TELNET_GA = 1 << 15
    SHOW_AFFECTS = 1 << 16
    NOGRATS = 1 << 17
    NOEMOTE = 1 << 19
    NOSHOUT = 1 << 20
    NOTELL = 1 << 21
    NOCHANNELS = 1 << 22
    SNOOP_PROOF = 1 << 24
    AFK = 1 << 25
    ANY = (1 << 64) - 1


class ExitFlag(enum.IntFlag):
    """exit_info (merc.h EX_*)."""

    ISDOOR = 1 << 0
    CLOSED = 1 << 1
    LOCKED = 1 << 2
    PICKPROOF = 1 << 5
    NOPASS = 1 << 6
    EASY = 1 << 7
    HARD = 1 << 8
    INFURIATING = 1 << 9
    NOCLOSE = 1 << 10
    NOLOCK = 1 << 11
    ANY = (1 << 64) - 1


class WizFlag(enum.IntFlag):
    """wiznet (merc.h WIZ_*), in the order of stock's wiznet_table."""

    ON = 1 << 0
    PREFIX = 1 << 18
    TICKS = 1 << 1
    LOGINS = 1 << 2
    SITES = 1 << 3
    LINKS = 1 << 4
    NEWBIES = 1 << 17
    SPAM = 1 << 19
    DEATHS = 1 << 5
    RESETS = 1 << 6
    MOBDEATHS = 1 << 7
    FLAGS = 1 << 8
    PENALTIES = 1 << 9
    SACCING = 1 << 10
    LEVELS = 1 << 11
    LOAD = 1 << 16
    RESTORE = 1 << 15
    SNOOPS = 1 << 14
    SWITCHES = 1 << 13
    SECURE = 1 << 12
    ANY = (1 << 64) - 1


class RoomFlag(enum.IntFlag):
    """room_flags (merc.h ROOM_*)."""

    DARK = 1 << 0
    NO_MOB = 1 << 2
    INDOORS = 1 << 3
    PRIVATE = 1 << 9
    SAFE = 1 << 10
    SOLITARY = 1 << 11
    PET_SHOP = 1 << 12
    NO_RECALL = 1 << 13
    IMP_ONLY = 1 << 14
    GODS_ONLY = 1 << 15
    HEROES_ONLY = 1 << 16
    NEWBIES_ONLY = 1 << 17
    LAW = 1 << 18
    NOWHERE = 1 << 19
    ANY = (1 << 64) - 1


class GateFlag(enum.IntFlag):
    """A portal's value[2] (merc.h GATE_*)."""

    NORMAL_EXIT = 1 << 0
    NOCURSE = 1 << 1
    GOWITH = 1 << 2
    BUGGY = 1 << 3
    RANDOM = 1 << 4
    ANY = (1 << 64) - 1


class FurnitureFlag(enum.IntFlag):
    """Furniture's value[2] (merc.h STAND_AT to PUT_INSIDE)."""

    STAND_AT = 1 << 0
    STAND_ON = 1 << 1
    STAND_IN = 1 << 2
    SIT_AT = 1 << 3
    SIT_ON = 1 << 4
    SIT_IN = 1 << 5
    REST_AT = 1 << 6
    REST_ON = 1 << 7
    REST_IN = 1 << 8
    SLEEP_AT = 1 << 9
    SLEEP_ON = 1 << 10
    SLEEP_IN = 1 << 11
    PUT_AT = 1 << 12
    PUT_ON = 1 << 13
    PUT_IN = 1 << 14
    PUT_INSIDE = 1 << 15
    ANY = (1 << 64) - 1


class ContainerFlag(enum.IntFlag):
    """A container's value[1] (merc.h CONT_*)."""

    CLOSEABLE = 1 << 0
    PICKPROOF = 1 << 1
    CLOSED = 1 << 2
    LOCKED = 1 << 3
    PUT_ON = 1 << 4
    ANY = (1 << 64) - 1


class ExtraFlag(enum.IntFlag):
    """An object's extra_flags (merc.h ITEM_GLOW to ITEM_NOUNCURSE)."""

    GLOW = 1 << 0
    HUM = 1 << 1
    DARK = 1 << 2
    LOCK = 1 << 3
    EVIL = 1 << 4
    INVIS = 1 << 5
    MAGIC = 1 << 6
    NO_DROP = 1 << 7
    BLESS = 1 << 8
    ANTI_GOOD = 1 << 9
    ANTI_EVIL = 1 << 10
    ANTI_NEUTRAL = 1 << 11
    NO_REMOVE = 1 << 12
    INVENTORY = 1 << 13
    NO_PURGE = 1 << 14
    ROT_DEATH = 1 << 15
    VIS_DEATH = 1 << 16
    NON_METAL = 1 << 18
    NO_LOCATE = 1 << 19
    MELT_DROP = 1 << 20
    HAD_TIMER = 1 << 21
    SELL_EXTRACT = 1 << 22
    BURN_PROOF = 1 << 24
    NO_UNCURSE = 1 << 25
    ANY = (1 << 64) - 1


class WearFlag(enum.IntFlag):
    """An object's wear_flags (merc.h ITEM_TAKE to ITEM_WEAR_FLOAT)."""

    TAKE = 1 << 0
    FINGER = 1 << 1
    NECK = 1 << 2
    BODY = 1 << 3
    HEAD = 1 << 4
    LEGS = 1 << 5
    FEET = 1 << 6
    HANDS = 1 << 7
    ARMS = 1 << 8
    SHIELD = 1 << 9
    ABOUT = 1 << 10
    WAIST = 1 << 11
    WRIST = 1 << 12
    WIELD = 1 << 13
    HOLD = 1 << 14
    NO_SAC = 1 << 15
    FLOAT = 1 << 16
    ANY = (1 << 64) - 1


class WeaponFlag(enum.IntFlag):
    """A weapon's value[4] (merc.h WEAPON_FLAMING to WEAPON_POISON)."""

    FLAMING = 1 << 0
    FROST = 1 << 1
    VAMPIRIC = 1 << 2
    SHARP = 1 << 3
    VORPAL = 1 << 4
    TWO_HANDED = 1 << 5
    SHOCKING = 1 << 6
    POISON = 1 << 7
    ANY = (1 << 64) - 1


# No list names this flag, so the flag command does not know it. Stock has no
# such flag: "omni" toggles it.
_HIDDEN = PlrFlag.OMNI

# Each family's names, in stock's table order, then the packs' in the order
# added.
_names: dict[type[enum.IntFlag], dict[str, enum.IntFlag]] = {
    family: {member.name.lower(): member for member in family if member is not _HIDDEN}
    for family in (
        ActFlag, PlrFlag, AffectFlag, OffFlag, ImmFlag, FormFlag, PartFlag, CommFlag, ExitFlag, WizFlag,
        RoomFlag, GateFlag, FurnitureFlag, ContainerFlag, ExtraFlag, WearFlag, WeaponFlag,
    )
}

# The names before any pack adds one: the names a file may hold.
_CORE = {family: dict(known) for family, known in _names.items()}

# The flags stock's tables.c marks as not settable: the flag command leaves
# them alone.
_unsettable: dict[type[enum.IntFlag], enum.IntFlag] = {
    ActFlag: ActFlag.NPC,
    PlrFlag: functools.reduce(operator.or_, PlrFlag) & ~PlrFlag.PERMIT,
    CommFlag: (
        CommFlag.NOEMOTE | CommFlag.NOSHOUT | CommFlag.NOTELL | CommFlag.NOCHANNELS | CommFlag.SNOOP_PROOF
    ),
}


def names[F: enum.IntFlag](family: type[F]) -> dict[str, F]:
    """Each flag's name to its value, in stock's table order."""
    return {name: family(value) for name, value in _names[family].items()}


def lookup[F: enum.IntFlag](family: type[F], word: str) -> F | None:
    """The first flag whose name starts with `word`, in any case (stock
    lookup.c flag_lookup)."""
    word = word.lower()
    return next((value for name, value in names(family).items() if word and name.startswith(word)), None)


def is_settable(value: enum.IntFlag) -> bool:
    """May the flag command change this flag (stock flag_type.settable)?"""
    return not value & _unsettable.get(type(value), 0)


def flag[F: enum.IntFlag](
    family: type[F], name: str, bit: int, *, settable: bool = True, override: bool = False
) -> F:
    """Add a pack's flag to a family and return it.

    The bit must be free, unless the pack says it overrides the core flag that
    has it. Adding the same name and bit again changes nothing.
    """
    asked = "flag %r of %s" % (name, family.__name__)
    if not re.fullmatch("[a-z0-9_]+", name) or _BIT_NAME.fullmatch(name):
        raise FlagError("%s: the name is not one lower-case word of its own" % asked)
    if bit.bit_count() != 1 or not 0 < bit < family["ANY"]:
        raise FlagError("%s: %d is not one bit of 64" % (asked, bit))
    known = _names[family]
    value = family(bit)
    if known.get(name) == value:
        return value
    # A core name keeps its bit even once overridden: files still use it.
    named = known.get(name, _CORE[family].get(name))
    if named is not None and named != value:
        raise FlagError("%s: the name %r already has bit %d" % (asked, name, named))
    holder = next((other for other, held in known.items() if held == value), None)
    # An override takes a core flag's bit only: on another pack's, one saved
    # bit would have two meanings. The npc bit tells a mob from a player.
    ours = override and holder != "npc" and (holder is None or holder in _CORE[family])
    if not ours and (holder or value.name):
        raise FlagError("%s: %r has bit %d" % (asked, holder or str(value.name).lower(), bit))
    if holder:
        _names[family] = {name if other == holder else other: held for other, held in known.items()}
    else:
        known[name] = value
    kept = family(_unsettable.get(family, 0)) & ~value
    _unsettable[family] = kept if settable else kept | value
    return value


# How a file writes a bit no flag names: bit_4. Stock's areas set a few, and
# the pack that named a bit may be off.
_BIT_NAME = re.compile("bit_([0-9]|[1-5][0-9]|6[0-3])")


class Names:
    """A pydantic field that holds a flag value and is a list of flag names in
    JSON (with `one`, a single name). A name a pack added works too: pack code
    loads before the tables. So does a core name a pack has overridden: core's
    own rows still use it, for the same bit."""

    def __init__(self, family: type[enum.IntFlag], one: bool = False) -> None:
        self.family = family
        self.one = one

    def read(self, value: object) -> enum.IntFlag:
        if isinstance(value, self.family):
            return value
        found = [value] if self.one else value
        if not isinstance(found, list):
            raise ValueError("expected a list of flag names")
        known = {**_CORE[self.family], **names(self.family)}
        flag_value = self.family(0)
        for name in found:
            number = _BIT_NAME.fullmatch(name) if isinstance(name, str) else None
            if number is not None:
                flag_value |= 1 << int(number[1])
            elif isinstance(name, str) and name in known:
                flag_value |= known[name]
            else:
                raise ValueError("%s has no flag %r" % (self.family.__name__, name))
        return flag_value

    def write(self, value: enum.IntFlag) -> str | list[str]:
        found = [name for name, flag_value in names(self.family).items() if value & flag_value]
        rest = int(value) & ~sum(int(names(self.family)[name]) for name in found)
        found += ["bit_%d" % bit for bit in range(64) if rest >> bit & 1]
        if self.one and len(found) != 1:
            raise ValueError("%r is not one %s" % (value, self.family.__name__))
        return found[0] if self.one else found

    def __get_pydantic_core_schema__(self, source: object, handler: object) -> core_schema.CoreSchema:
        return core_schema.no_info_plain_validator_function(
            self.read, serialization=core_schema.plain_serializer_function_ser_schema(self.write)
        )


# --- the text immortals read --------------------------------------------------

# What stock handler.c's *_bit_name prints where it is not the flag's name.
# None: stock does not print the flag.
_TEXT: dict[type[enum.IntFlag], dict[str, str | None]] = {
    ActFlag: {
        "noalign": "no_align", "nopurge": "no_purge", "outdoors": None, "indoors": None, "gain": "skill_train",
    },
    PlrFlag: {
        "npc": None, "holylight": "holy_light", "can_loot": "loot_corpse", "nosummon": "no_summon",
        "nofollow": "no_follow", "permit": None, "log": None, "deny": None, "freeze": "frozen",
    },
    AffectFlag: {
        "protect_evil": "prot_evil", "protect_good": "prot_good", "weaken": None, "swim": None, "regeneration": None,
    },
    OffFlag: {"area_attack": "area attack", "dirt_kick": "kick_dirt"},
    ImmFlag: {"bash": "blunt", "pierce": "piercing", "slash": "slashing", "sound": None},
    FormFlag: {"instant_decay": "instant_rot", "cold_blood": "cold_blooded"},
    PartFlag: {"ear": "ears", "eye": "eyes", "tusks": None},
    CommFlag: {
        "nowiz": "no_wiz", "noclangossip": "no_auction", "nogossip": "no_gossip", "noquestion": "no_question",
        "nomusic": "no_music", "noclan": None, "noquote": "no_quote", "shoutsoff": None, "telnet_ga": None,
        "show_affects": None, "nograts": None, "noemote": "no_emote", "noshout": "no_shout", "notell": "no_tell",
        "nochannels": "no_channels", "snoop_proof": None, "afk": None,
    },
    ContainerFlag: {"closeable": "closable", "put_on": None},
    ExtraFlag: {
        "no_drop": "nodrop", "anti_good": "anti-good", "anti_evil": "anti-evil", "anti_neutral": "anti-neutral",
        "no_remove": "noremove", "no_purge": "nopurge", "non_metal": None, "melt_drop": None, "had_timer": None,
    },
    WearFlag: {"body": "torso", "about": "body", "no_sac": "nosac"},
    WeaponFlag: {"two_handed": "two-handed"},
}
# Stock prints these flags out of table order: each right after another one.
_AFTER: dict[type[enum.IntFlag], tuple[tuple[str, str], ...]] = {
    ActFlag: (("changer", "healer"),),
    AffectFlag: (
        ("detect_good", "detect_evil"), ("sleep", "protect_good"), ("berserk", "pass_door"), ("calm", "berserk"),
        ("haste", "calm"), ("slow", "haste"),
    ),
    ExtraFlag: (("vis_death", "no_purge"),),
    ImmFlag: (("iron", "light"),),
}


def text(value: enum.IntFlag) -> str:
    """The flags of a value, as stock handler.c's *_bit_name functions print
    them. A pack's flag shows under its own name."""
    family = type(value)
    known = names(family)
    order = list(known)
    for name, before in _AFTER.get(family, ()):
        if name in known and before in known:
            order.remove(name)
            order.insert(order.index(before) + 1, name)
    shown = _TEXT.get(family, {})
    words = [shown.get(name, name) for name in order if value & known[name]]
    if family is PlrFlag:
        words = ["player", *words] + ["omni"] * bool(value & _HIDDEN)
    if family is FormFlag and value & FormFlag.POISON and "edible" in words:
        words.remove("edible")
    return " ".join(word for word in words if word) or "none"


# --- the saved form ---------------------------------------------------------
#
# Player and area files hold a flag value as the old bit.Bit class wrote it:
# the number, and the name of its flag table. Files from before the table
# names hold the whole table. Both are read; only the short form is written.

SAVED_KEY = "__class__/rom24.bit.Bit"
_ACT_TABLES = ["act_flags", "plr_flags"]
_TABLES: dict[str, type[enum.IntFlag]] = {
    "affect_flags": AffectFlag,
    "off_flags": OffFlag,
    "imm_flags": ImmFlag,
    "form_flags": FormFlag,
    "part_flags": PartFlag,
    "comm_flags": CommFlag,
    "exit_flags": ExitFlag,
    "wiznet_table": WizFlag,
}
_TABLE_OF = {family: table for table, family in _TABLES.items()}


def saved(value: enum.IntFlag) -> object:
    """What a file holds for a flag value. A family with no table name (a
    room's) is a plain number."""
    if isinstance(value, (ActFlag, PlrFlag)):
        return {SAVED_KEY: {"bits": int(value), "flags_refs": _ACT_TABLES}}
    table = _TABLE_OF.get(type(value))
    if table is None:
        return int(value)
    return {SAVED_KEY: {"bits": int(value), "flags_ref": table}}


def _act(bits: int) -> ActFlag | PlrFlag:
    # Mobs and players share one saved form. The npc bit tells them apart
    # (Living.is_npc).
    return ActFlag(bits) if bits & ActFlag.NPC else PlrFlag(bits)


def from_saved(data: dict[str, Any]) -> int:
    """The flag value a file holds. A value saved with no table stays a plain
    number."""
    inner = data[SAVED_KEY]
    bits = int(inner["bits"])
    if "flags_refs" in inner:
        return _act(bits)
    if "flags_ref" in inner:
        return _TABLES[inner["flags_ref"]](bits)
    table = inner["flags"]
    if not table:
        return bits
    # The table's rows, before or after json.load's object hook decodes them.
    rows = table.get("__type__/OrderedDict")
    found = {row[0] for row in rows} if rows is not None else set(table)
    if found & _names[ActFlag].keys() >= {"npc"}:
        return _act(bits)
    return max(_TABLES.values(), key=lambda family: len(found & _names[family].keys()))(bits)


# --- an object's saved flags -------------------------------------------------
#
# Files hold an object's flags as the old ItemFlags class wrote them: four
# sets of names. The names are the members' own, but a wear flag is written as
# the slots it opens. The "light" slot is no flag: it stands for the item type.

ITEM_KEY = "__class__/rom24.item_flags.ItemFlags"

# Each wear flag and the slots it opens, in the order stock act_obj.c wear_obj
# tests them. A pair is tried left before right, NECK_1 ("neck") before NECK_2
# ("collar").
WEAR_SLOTS: dict[WearFlag, tuple[str, ...]] = {
    WearFlag.FINGER: ("left_finger", "right_finger"),
    WearFlag.NECK: ("neck", "collar"),
    WearFlag.BODY: ("body",),
    WearFlag.HEAD: ("head",),
    WearFlag.LEGS: ("legs",),
    WearFlag.FEET: ("feet",),
    WearFlag.HANDS: ("hands",),
    WearFlag.ARMS: ("arms",),
    WearFlag.ABOUT: ("about_body",),
    WearFlag.WAIST: ("waist",),
    WearFlag.WRIST: ("left_wrist", "right_wrist"),
    WearFlag.SHIELD: ("off_hand",),
    WearFlag.WIELD: ("main_hand",),
    WearFlag.HOLD: ("held",),
    WearFlag.FLOAT: ("float",),
}
# The extra flags a file holds with the restrictions; the rest are attributes.
_RESTRICTIONS = (
    ExtraFlag.NO_DROP
    | ExtraFlag.ANTI_GOOD
    | ExtraFlag.ANTI_EVIL
    | ExtraFlag.ANTI_NEUTRAL
    | ExtraFlag.NO_REMOVE
    | ExtraFlag.NO_PURGE
    | ExtraFlag.NO_LOCATE
    | ExtraFlag.NO_UNCURSE
)


class ItemFlags(NamedTuple):
    """The flags a file's four name sets stand for."""

    extra: ExtraFlag
    wear: WearFlag
    weapon: WeaponFlag


def _core_names(value: enum.IntFlag) -> list[str]:
    return [name for name, member in _CORE[type(value)].items() if value & member]


def core(value: enum.IntFlag) -> int:
    """The bits of a value that its class names: not a pack's."""
    return sum(int(_CORE[type(value)][name]) for name in _core_names(value))


def saved_item(flags: ItemFlags, light: bool) -> dict[str, object]:
    """The four name sets a file holds. Only core flags have a name in a
    file: a pack's could be gone at the next load."""
    extra, wear, weapon = flags
    slots = [slot for bit, opened in WEAR_SLOTS.items() if wear & bit for slot in opened]
    sets = {
        "equips_to": slots + ["light"] * light,
        "item_attributes": _core_names(extra & ~_RESTRICTIONS) + ["take"] * bool(wear & WearFlag.TAKE),
        "item_restrictions": _core_names(extra & _RESTRICTIONS) + ["no_sac"] * bool(wear & WearFlag.NO_SAC),
        "weapon_attributes": _core_names(weapon),
    }
    return {ITEM_KEY: {key: {"__type__/set": names} for key, names in sets.items()}}


def item_from_saved(data: dict[str, Any]) -> ItemFlags:
    """The flags of the four name sets, before or after json.load's object
    hook decodes them. A name no core flag has is dropped."""
    found: set[str] = set()
    for key in ("equips_to", "item_attributes", "item_restrictions"):
        found |= _saved_set(data[ITEM_KEY][key])
    weapon = _saved_set(data[ITEM_KEY]["weapon_attributes"])
    # Old resets stored "inventory" under another name.
    if "shop_inventory" in found:
        found.add("inventory")
    wear = WearFlag(0)
    for bit, opened in WEAR_SLOTS.items():
        if found & set(opened):
            wear |= bit
    if "take" in found:
        wear |= WearFlag.TAKE
    if "no_sac" in found:
        wear |= WearFlag.NO_SAC
    return ItemFlags(_named(ExtraFlag, found), wear, _named(WeaponFlag, weapon))


def _saved_set(value: Any) -> set[str]:  # noqa: ANN401 a set, or the JSON object that stands for one
    return set(value["__type__/set"] if isinstance(value, dict) else value)


def _named[F: enum.IntFlag](family: type[F], found: set[str]) -> F:
    value = family(0)
    for name, member in _CORE[family].items():
        if name in found:
            value |= member
    return value
