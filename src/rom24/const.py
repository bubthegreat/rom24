"""The game's tables as typed rows (races, skills, groups, guilds, stat bonuses and others), and how they are read."""

from __future__ import annotations

from collections import OrderedDict
from collections.abc import Callable
from typing import TYPE_CHECKING, Annotated, override

from pydantic import BaseModel, ConfigDict, Field, PlainSerializer, PlainValidator

from rom24 import flags, merc, registry
from rom24.flags import ActFlag, AffectFlag, FormFlag, ImmFlag, OffFlag, PartFlag, WizFlag

if TYPE_CHECKING:
    from rom24.handler_item import Items
    from rom24.living import Living

# The tables below start empty. database.read.read_tables fills them in
# place from each pack's <name>.json at boot (spells register into
# skill_table when their pack code loads). A key that is all digits is read
# as an int (read_tables), so tables keyed by number have int keys.


class Row(BaseModel):
    """One row of a pack table: a JSON object whose fields are checked as it
    is read. Nothing is converted ("3" is no number), no field may be missing
    or unknown, and a row never changes."""

    model_config = ConfigDict(frozen=True, extra="forbid", strict=True)


class Race(Row):
    """One race: its row in race_table.json, and how it plays. A pack gives a
    race behavior of its own with a subclass (api.race)."""

    name: str
    act: Annotated[ActFlag, flags.Names(ActFlag)]
    aff: Annotated[AffectFlag, flags.Names(AffectFlag)]
    off: Annotated[OffFlag, flags.Names(OffFlag)]
    imm: Annotated[ImmFlag, flags.Names(ImmFlag)]
    res: Annotated[ImmFlag, flags.Names(ImmFlag)]
    vuln: Annotated[ImmFlag, flags.Names(ImmFlag)]
    form: Annotated[FormFlag, flags.Names(FormFlag)]
    parts: Annotated[PartFlag, flags.Names(PartFlag)]

    def shrugs_off(self, ch: Living, skill: str, tick: bool = False) -> bool:
        """Does a poison, plague or blindness ("poison", ...) do nothing to one
        of this race? Asked when a spell of it is about to take hold, and
        (``tick``) each time it would hurt. The race tells those who should
        know."""
        return False


class PcRace(Race):
    """A race a player may have (stock's pc_race_table)."""

    who_name: str
    points: int
    class_mult: dict[str, int]  # each guild's name to its multiplier
    skills: list[str]
    stats: list[int]
    max_stats: list[int]
    size: int
    new_characters: bool = True  # False: a player becomes one in the game, and no new character picks it

    def exp_mult(self, guild: Guild) -> int:
        """How much experience a level takes this race in that class, in percent."""
        return self.class_mult.get(guild.name, 100)

    def stat_cap(self, stat: int, prime: bool) -> int:
        """How high a player's attribute counts, before the 25 that holds for
        all (stock get_curr_stat). ``prime``: it is the class's own."""
        return self.max_stats[stat] + 4 + (2 if prime else 0)

    def train_cap(self, stat: int, prime: bool) -> int:
        """How high a player may train an attribute (stock get_max_train)."""
        return self.max_stats[stat] + (2 if prime else 0)


race_table: OrderedDict[str, Race] = OrderedDict()
pc_race_table: OrderedDict[str, PcRace] = OrderedDict()  # those of race_table a player may have


def race_class(name: str, row: dict[str, object]) -> type[Race]:
    """The class that a row of race_table.json becomes."""
    return RACES.table.get(name) or (PcRace if "points" in row else Race)


def races_to_pick() -> dict[str, PcRace]:
    """Those that a new character picks from."""
    return {name: race for name, race in pc_race_table.items() if race.new_characters}


def link_pc_races() -> None:
    """Fill pc_race_table with the rows of race_table that are a PcRace (a race a player may have)."""
    pc_race_table.clear()
    pc_race_table.update({name: race for name, race in race_table.items() if isinstance(race, PcRace)})


RACES: registry.Kind[str, type[Race]] = registry.Kind("race", {})


def SLOT(i: int) -> int:
    """Stock's SLOT macro: a spell's slot number. It gives back ``i``, as the port keeps no other order."""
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
    """One row of skill_table: a skill or spell, with each guild's level and rating, its target,
    the least position, mana, beats (lag) and the words it shows."""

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


class SpellData(Row):
    """A row of skill_table.json with "__override__" for a spell that an
    earlier pack's code registers: the numbers and words it changes. The
    spell's function stays."""

    skill_level: dict[str, int] | None = None
    rating: dict[str, int] | None = None
    target: int | None = None
    minimum_position: int | None = None
    slot: int | None = None
    min_mana: int | None = None
    beats: int | None = None
    noun_damage: str | None = None
    msg_off: str | None = None
    msg_obj: str | None = None


# What the packs' rows change of spells that code registers: of each spell, the
# field and its value. A spell whose code is loaded again keeps them.
spell_data: dict[str, dict[str, object]] = {}


def spell_shown(name: str, spell: skill_type | None) -> None:
    """A file registered (or took away) a spell: apply what the tables change."""
    if spell is not None and name in spell_data:
        skill_table[name] = spell.model_copy(update=spell_data[name])
    sort_skill_table()


SPELLS = registry.Kind("spell", skill_table, spell_shown)


# The skills in the order that a prefix finds them: stock skill_lookup and
# find_spell walk skill_table (const.c), so "fire" is fireball, not fire
# breath. It comes from the last pack on that ships a skill_order.json. This
# port fills skill_table in two passes (spells from pack code, then the rows
# of skill_table.json), so `sort_skill_table` puts it in order after them.
skill_order: dict[str, int] = {}  # each name's place


def sort_skill_table() -> None:
    """Reorder `skill_table` in place: the skills in `skill_order`, then any
    other, in its current (load) order."""
    for name in sorted(skill_table, key=lambda name: skill_order.get(name, len(skill_order))):
        skill_table.move_to_end(name)


class group_type(Row):
    """One row of group_table: a group of skills, with each guild's cost to take it and the skills in it."""

    name: str
    rating: dict[str, int]  # each guild's name to its cost
    spells: list[str]


group_table: OrderedDict[str, group_type] = OrderedDict()


class Guild(Row):
    """One class (the port calls it a guild): its row in guild_table.json, and
    how it plays. A pack gives a class behavior of its own with a subclass
    (api.guild)."""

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
    titles: Annotated[
        list[Annotated[list[str], Field(min_length=2, max_length=2)]],
        Field(min_length=merc.MAX_LEVEL + 1, max_length=merc.MAX_LEVEL + 1),
    ]  # for each level, [a man's, a woman's]
    # `pose`: [what the player sees, what the room sees], the weakest first.
    # With none, `pose` shows nothing.
    poses: list[Annotated[list[str], Field(min_length=2, max_length=2)]]

    # What this class learns apart from the skills' and groups' own rows, so
    # that a pack's class needs no change to another pack's spells.
    skills: dict[str, Annotated[list[int], Field(min_length=2, max_length=2)]] = {}  # [level, rating]
    groups: dict[str, int] = {}  # what each costs

    def level_of(self, skill: skill_type) -> int:
        """The level this class can use a skill at; past every mortal's when
        nothing says it can (stock writes 53)."""
        own = self.skills.get(skill.name)
        return own[0] if own else skill.skill_level.get(self.name, merc.LEVEL_IMMORTAL + 1)

    def rating_of(self, skill: skill_type) -> int:
        """How hard a skill is for this class; 0: it cannot be learned."""
        own = self.skills.get(skill.name)
        return own[1] if own else skill.rating.get(self.name, 0)

    def cost_of(self, group: group_type) -> int:
        """What a group costs this class; -1: it cannot have it."""
        return self.groups.get(group.name, group.rating.get(self.name, -1))

    def flees_unseen(self, ch: Living) -> bool:
        """Does this one get away from a fight without losing experience?"""
        return False


guild_table: OrderedDict[str, Guild] = OrderedDict()


def first_guild() -> Guild:
    """Stock's class 0: what a mob casts as, and what a character is before it
    chose."""
    return next(iter(guild_table.values()))


GUILDS: registry.Kind[str, type[Guild]] = registry.Kind("class", {})


class weapon_type(Row):
    """One row of weapon_table: a weapon type, its object vnum and the skill (gsn) that it uses."""

    name: str
    vnum: int
    type: int
    gsn: str  # the weapon skill's name


weapon_table: OrderedDict[str, weapon_type] = OrderedDict()

# * Attribute bonus structures.


class str_app_type(Row):
    """One row of str_app, by strength: the bonus to hit and to damage, the weight carried
    and the weight that can be wielded."""

    tohit: int
    todam: int
    carry: int
    wield: int


str_app: OrderedDict[int, str_app_type] = OrderedDict()


class int_app_type(Row):
    """One row of int_app, by intelligence: the percent a player learns when practicing."""

    learn: int


int_app: OrderedDict[int, int_app_type] = OrderedDict()


class wis_app_type(Row):
    """One row of wis_app, by wisdom: how many practices a player gains at a level."""

    practice: int


wis_app: OrderedDict[int, wis_app_type] = OrderedDict()


class dex_app_type(Row):
    """One row of dex_app, by dexterity: the armor bonus (defensive)."""

    defensive: int


dex_app: OrderedDict[int, dex_app_type] = OrderedDict()


class con_app_type(Row):
    """One row of con_app, by constitution: the hit points gained at a level and the shock (survival) chance."""

    hitp: int
    shock: int


con_app: OrderedDict[int, con_app_type] = OrderedDict()


# /* attack table  -- not very organized :( */


class attack_type(Row):
    """One row of attack_table: an attack's name, the noun it shows, and its damage type."""

    name: str
    noun: str
    damage: int


attack_table: OrderedDict[int, attack_type] = OrderedDict()


class wiznet_type(Row):
    """One row of wiznet_table: a wiznet channel's name, its bit, and the level that may listen."""

    name: str
    bit: Annotated[WizFlag, flags.Names(WizFlag, one=True)]
    level: int


wiznet_table: OrderedDict[str, wiznet_type] = OrderedDict()


class liq_type(Row):
    """One row of liq_table: a liquid's name and color, its proof, and what a drink
    fills (full, thirst, food) and its size (ssize)."""

    name: str
    color: str
    proof: int
    full: int
    thirst: int
    food: int
    ssize: int


liq_table: OrderedDict[str, liq_type] = OrderedDict()
