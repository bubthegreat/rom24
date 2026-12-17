"""Turn KBK's C tables into this pack's tables.

    python src/packs/kbk/tools/convert_tables.py <kbk src folder> [<pack folder>]
    python src/packs/kbk/tools/convert_tables.py --check <kbk src folder>

The first form reads KBK's const.c, titles.c, act_comm.c and tables.c (with
merc.h for the constants) and writes the races, classes, skills and groups of
the pack (default: the pack this file is in). The second converts them in
memory and compares the counts with a count of the source made another way.

It parses the C brace initializers with a small tokenizer: strings, numbers,
names, SLOT(n), &gsn_x and the constants and flag letters of merc.h. Nothing
is typed by hand. Where a table holds what the engine has no place for, the
choice is written below, at the place it is made.

Run it again after a spell or skill of KBK gets code here: a name that a code
file registers (api.spell) has its levels in each class's own row. When the
file is core's, skill_table.json has a row with "__override__" and KBK's
numbers for it; when it is this pack's, it has no row.
"""

from __future__ import annotations

import argparse
import dataclasses
import json
import os
import re
import sys
from typing import TYPE_CHECKING, final

if TYPE_CHECKING:
    from collections.abc import Iterator

_PACK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
_PACKS = os.path.dirname(_PACK)
sys.path.insert(0, os.path.dirname(_PACKS))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
if __name__ == "__main__":
    os.environ.setdefault("ROM24_LOGGING_LEVEL", "WARNING")

from convert_areas import _flags  # noqa: E402 the same mapping of KBK's flag bits as the areas

from rom24 import flags as F  # noqa: E402, N812

# --- C -----------------------------------------------------------------------------

_TOKEN = re.compile(
    r"""(?P<space>\s+|//[^\n]*|/\*.*?\*/)
    |(?P<string>"(?:[^"\\]|\\.)*")
    |(?P<number>0[xX][0-9a-fA-F]+|\d+)
    |(?P<name>[A-Za-z_]\w*)
    |(?P<punct><<|>>|[{}(),|&+\-~*/;=\[\]])""",
    re.S | re.X,
)
_ESCAPES = {"n": "\n", "r": "\r", "t": "\t", '"': '"', "\\": "\\", "'": "'", "0": "\0"}


class CError(ValueError):
    """The C says something this reader does not know."""


@final
@dataclasses.dataclass(frozen=True)
class Name:
    """A name that is no constant: a function (spell_absorb)."""

    text: str


@final
@dataclasses.dataclass(frozen=True)
class Gsn:
    """&gsn_x."""

    text: str


type Value = str | int | None | Name | Gsn | list[Value]


def tokens(text: str) -> Iterator[tuple[str, str]]:
    """Each token of C text, with its kind, as far as it is read. Preprocessor
    lines are left out."""
    text = re.sub(r"(?m)^\s*#.*$", "", text)
    at = 0
    while at < len(text):
        match = _TOKEN.match(text, at)
        if not match or not match.lastgroup:
            raise CError("cannot read %r" % text[at : at + 40])
        if match.lastgroup != "space":
            yield match.lastgroup, match[0]
        at = match.end()


def _string(token: str) -> str:
    return re.sub(r"\\(.)", lambda m: _ESCAPES.get(m[1], m[1]), token[1:-1])


class Defines:
    """merc.h's #define constants, worked out when first asked for."""

    def named(self, prefix: str, words: str) -> dict[int, str]:
        """The value of each constant of a kind to its word in lower case
        (ALIGN_GN: "gn")."""
        return {self[prefix + word]: word.lower() for word in words.split()}

    def __init__(self, text: str) -> None:
        self.text: dict[str, str] = {}
        for line in text.replace("\\\n", " ").splitlines():
            match = re.match(r"\s*#define\s+(\w+)(?!\()\s+(.*)", line)
            if match:
                self.text[match[1]] = re.sub(r"/\*.*?(\*/|$)|//.*", "", match[2]).strip()
        self.known: dict[str, int] = {"TRUE": 1, "FALSE": 0}

    def __getitem__(self, name: str) -> int:
        if name not in self.known:
            if name not in self.text:
                raise KeyError(name)
            value = Expression(tokens(self.text[name]), self).value()
            if not isinstance(value, int):
                raise CError("#define %s is no number" % name)
            self.known[name] = value
        return self.known[name]


class Expression:
    """A brace initializer, or one value of it."""

    def __init__(self, found: Iterator[tuple[str, str]], defines: Defines) -> None:
        self.found = found
        self.next = next(found, ("", ""))
        self.defines = defines

    def peek(self) -> str:
        """The text of the next token, without taking it."""
        return self.next[1]

    def take(self, want: str | None = None) -> tuple[str, str]:
        """Take the next token and return it. With `want`, it must be that text, or CError is raised."""
        token = self.next
        if not token[0]:
            raise CError("the text ends early")
        if want is not None and token[1] != want:
            raise CError("%r where %r was expected" % (token[1], want))
        self.next = next(self.found, ("", ""))
        return token

    def value(self) -> Value:
        """One value: a {...} list, strings, NULL, &gsn_x, a name or a number."""
        if self.peek() == "{":
            self.take("{")
            items: list[Value] = []
            while self.peek() != "}":
                items.append(self.value())
                if self.peek() != "}":
                    self.take(",")
            self.take("}")
            return items
        kind, text = self.next
        if kind == "string":
            parts = []
            while self.next[0] == "string":
                parts.append(_string(self.take()[1]))
            return "".join(parts)
        if text == "NULL":
            self.take()
            return None
        if text == "&":
            self.take()
            name = self.take()[1]
            if not name.startswith("gsn_"):
                raise CError("&%s is no gsn" % name)
            return Gsn(name.removeprefix("gsn_"))
        if kind == "name" and text not in self.defines.text and text not in self.defines.known and text != "SLOT":
            self.take()
            return Name(text)
        return self.number()

    # C's order: | below & below << >> below + - below * / below unary
    def number(self) -> int:
        """One number of a C expression: |, &, shifts, + and - and * and / in C's order."""
        value = self._and()
        while self.peek() == "|":
            self.take()
            value |= self._and()
        return value

    def _and(self) -> int:
        value = self._shift()
        while self.peek() == "&":
            self.take()
            value &= self._shift()
        return value

    def _shift(self) -> int:
        value = self._sum()
        while self.peek() in ("<<", ">>"):
            value = value << self._sum() if self.take()[1] == "<<" else value >> self._sum()
        return value

    def _sum(self) -> int:
        value = self._product()
        while self.peek() in ("+", "-"):
            value = value + self._product() if self.take()[1] == "+" else value - self._product()
        return value

    def _product(self) -> int:
        value = self._unary()
        while self.peek() in ("*", "/"):
            value = value * self._unary() if self.take()[1] == "*" else int(value / self._unary())
        return value

    def _unary(self) -> int:
        kind, text = self.take()
        if text == "-":
            return -self._unary()
        if text == "~":
            return ~self._unary()
        if text == "(":
            value = self.number()
            self.take(")")
            return value
        if text == "SLOT":  # const.c 925: #define SLOT(n) n
            self.take("(")
            value = self.number()
            self.take(")")
            return value
        if kind == "number":
            return int(text, 0)
        if kind == "name":
            return self.defines[text]
        raise CError("%r is no number" % text)


def initializer(text: str, name: str, defines: Defines) -> list[Value]:
    """The value a C file gives the table ``name``."""
    match = re.search(r"\b%s\s*(\[[^\]]*\]\s*)*=\s*\{" % re.escape(name), text)
    if not match:
        raise CError("no table %s" % name)
    found = Expression(tokens(text[match.end() - 1 :]), defines)
    value = found.value()
    if not isinstance(value, list):
        raise CError("%s is no list" % name)
    return value


# --- KBK's tables, as C has them ---------------------------------------------------


@dataclasses.dataclass
class Kbk:
    """What was read of KBK's C source: its defines and the raw rows of each table."""

    defines: Defines
    races: list[list[Value]]  # race_table, to its NULL row
    pc_races: list[list[Value]]  # pc_race_table, its "null race" row 0 too
    classes: list[list[Value]]
    titles: list[list[list[Value]]]  # [class][level] = [man's, woman's]
    skills: list[list[Value]]
    groups: list[list[Value]]
    poses: list[list[Value]]  # act_comm.c pose_table: [row][2 * class + 0/1]
    hometowns: list[list[Value]]


def _rows(table: list[Value]) -> list[list[Value]]:
    rows: list[list[Value]] = []
    for row in table:
        if not isinstance(row, list):
            raise CError("a row is no list: %r" % row)
        rows.append(row)
    return rows


def _read(folder: str, name: str) -> str:
    with open(os.path.join(folder, name), encoding="latin-1") as fp:
        return fp.read()


def read_kbk(folder: str) -> Kbk:
    """KBK's tables from its src folder."""
    defines = Defines(_read(folder, "merc.h"))
    const_c = _read(folder, "const.c")
    races = [row for row in _rows(initializer(const_c, "race_table", defines)) if row and row[0] is not None]
    poses = [row[0] for row in _rows(initializer(_read(folder, "act_comm.c"), "pose_table", defines))]
    return Kbk(
        defines=defines,
        races=races,
        pc_races=_rows(initializer(const_c, "pc_race_table", defines)),
        classes=_rows(initializer(const_c, "class_table", defines)),
        titles=[
            [_list(level) for level in _list(one)]
            for one in initializer(_read(folder, "titles.c"), "title_table", defines)
        ],
        skills=_rows(initializer(const_c, "skill_table", defines)),
        groups=_rows(initializer(const_c, "group_table", defines)),
        poses=[_list(row) for row in poses],
        hometowns=_rows(initializer(_read(folder, "tables.c"), "hometown_table", defines)),
    )


def _list(value: Value) -> list[Value]:
    if not isinstance(value, list):
        raise CError("%r is no list" % value)
    return value


def _str(value: Value) -> str:
    if not isinstance(value, str):
        raise CError("%r is no text" % value)
    return value


def _text(value: Value) -> str:
    """A message, where C's NULL (or a 0 in its place) is none."""
    return "" if value is None or value == 0 else _str(value)


def _int(value: Value) -> int:
    if not isinstance(value, int):
        raise CError("%r is no number" % value)
    return value


# --- to the tables here ----------------------------------------------------------

# merc.h's kinds: the alignments a race or a class allows (ALIGN_*), a class's
# ctype (CLASS_*) and a skill's (CMD_*).
_ALIGNS = "G N GN E GE NE ANY"
_CLASS_KINDS = "CASTER COMMUNER SING FIGHTER"
_SKILL_KINDS = "NONE SPELL COMMUNE POWER BOTH"
# The engine's class needs a prime attribute; KBK has none. KBK's one use of a
# class's own attribute is a human's limit in it (handler.c get_curr_stat
# 1011-1019, get_max_train 1045-1055): it is taken from there. Bard and
# healer, which it leaves out, get none (-1, no attribute): a human of those
# classes stays at 20 in all.
_NO_PRIME = -1
_PRIME = {
    "warrior": 0,
    "paladin": 0,
    "anti-paladin": 0,
    "ranger": 0,
    "thief": 3,
    "druid": 3,
    "assassin": 3,
    "zealot": 2,
    "channeler": 1,
    "necromancer": 1,
    "elementalist": 1,
}
_RACE_FLAGS: list[
    tuple[
        str,
        type[F.ActFlag] | type[F.AffectFlag] | type[F.OffFlag] | type[F.ImmFlag] | type[F.FormFlag] | type[F.PartFlag],
    ]
] = [
    ("act", F.ActFlag),
    ("aff", F.AffectFlag),
    ("off", F.OffFlag),
    ("imm", F.ImmFlag),
    ("res", F.ImmFlag),
    ("vuln", F.ImmFlag),
    ("form", F.FormFlag),
    ("parts", F.PartFlag),
]

type Row = dict[str, object]


def registered_spells(packs: str = _PACKS) -> dict[str, str]:
    """Each spell that a code file of core or of this pack registers, and the
    pack: such a name gets no row of skill_table.json."""
    found: dict[str, str] = {}
    for pack in ("core", "kbk"):
        for folder, _dirs, files in os.walk(os.path.join(packs, pack)):
            for file in sorted(files):
                if file.endswith(".py") and "/tests" not in folder and "/tools" not in folder:
                    with open(os.path.join(folder, file), encoding="utf-8") as fp:
                        for name in re.findall(r"api\.spell\(\s*\"([^\"]+)\"", fp.read()):
                            found[name] = pack
    return found


def stock_skills(packs: str = _PACKS) -> set[str]:
    """The names of stock's skills and spells (core's skill_order.json)."""
    with open(os.path.join(packs, "core", "skill_order.json"), encoding="utf-8") as fp:
        return set(json.load(fp))


def class_names(kbk: Kbk) -> list[str]:
    """The class names of KBK, in table order."""
    return [_str(row[0]) for row in kbk.classes]


def races(kbk: Kbk) -> dict[str, Row]:
    """race_table.json: each race of race_table, and pc_race_table's part of
    the 23 a player may have (pc_race_table's row 0 is "null race")."""
    classes = class_names(kbk)
    pc = {_str(row[0]): row for row in kbk.pc_races[1:]}
    table: dict[str, Row] = {}
    for row in kbk.races:
        name = _str(row[0])
        if name == "null":  # race 0: a mob of KBK's areas may have it; put last, below
            continue
        out: Row = {"name": name}
        for (field, family), value in zip(_RACE_FLAGS, row[2:], strict=True):
            out[field] = F.Names(family).write(_flags(family, _int(value)))
        if name in pc:
            (_name, who, align, xpadd, skills, allowed, _stats, max_stats, size, set_race) = pc.pop(name)
            out.update(
                who_name=_str(who),
                points=0,  # KBK has no creation points
                class_mult={},  # nor a multiplier: what a level costs is in xpadd (hooks/experience.py)
                skills=[_str(skill) for skill in _list(skills) if skill],
                # KBK sets the stats to the most at creation (comm.c 2099-2103);
                # its "stats" (comm.c 1956) are gone by then.
                stats=[_int(stat) for stat in _list(max_stats)],
                max_stats=[_int(stat) for stat in _list(max_stats)],
                size=_int(size),
                # Only a race that is pc_race in race_table and no set_race is
                # offered (comm.c 1885-1890).
                new_characters=bool(row[1]) and not set_race,
                align=kbk.defines.named("ALIGN_", _ALIGNS)[_int(align)],
                xpadd=_int(xpadd),
                classes=[guild for guild, yes in zip(classes, _list(allowed), strict=True) if yes == 1],
            )
        table[name] = out
    if pc:
        raise CError("pc_race_table has races that race_table has not: %s" % ", ".join(pc))
    # KBK's race 0, "null", with no flags (a mob of The Wild Woods has it).
    # Last, so that no lookup by a word's start finds it before a real race.
    table["null"] = {
        "name": "null",
        **{field: F.Names(family).write(_flags(family, 0)) for field, family in _RACE_FLAGS},
    }
    return table


def guilds(kbk: Kbk, skills_of_code: dict[str, list[list[int]]]) -> dict[str, Row]:
    """guild_table.json: the 13 classes, their titles and poses. Each lists the
    levels of the spells that code registers (``skills_of_code``)."""
    table: dict[str, Row] = {}
    for number, row in enumerate(kbk.classes):
        (
            name,
            who,
            align,
            xpadd,
            weapon,
            rooms,
            adept,
            thac0_00,
            thac0_32,
            hp_min,
            hp_max,
            mana,
            _base,
            default,
            ctype,
        ) = row
        name, kind = _str(name), kbk.defines.named("CLASS_", _CLASS_KINDS)[_int(ctype)]
        # Pose row by row, from the column of this class. Past the fourth class
        # KBK's table has nothing, and its act() then shows nothing.
        poses = [
            [_str(pose[2 * number]), _str(pose[2 * number + 1])] for pose in kbk.poses if 2 * number + 1 < len(pose)
        ]
        table[name] = {
            "name": name,
            "who_name": _str(who),
            "attr_prime": _PRIME.get(name, _NO_PRIME),
            "weapon": _int(weapon),
            "guild_rooms": [_int(room) for room in _list(rooms) if room],
            "skill_adept": _int(adept),
            "thac0_00": _int(thac0_00),
            "thac0_32": _int(thac0_32),
            "hp_min": _int(hp_min),
            "hp_max": _int(hp_max),
            "fMana": bool(mana),
            # KBK adds "class basics" to each new character (comm.c 2077) and
            # reads no base_group; zealot's says "class  basics".
            "base_group": "class basics",
            "default_group": _str(default),
            "titles": [[_str(man), _str(woman)] for man, woman in kbk.titles[number]],
            "poses": poses,
            "skills": {skill: levels[number] for skill, levels in skills_of_code.items()},
            "align": kbk.defines.named("ALIGN_", _ALIGNS)[_int(align)],
            "xpadd": _int(xpadd),
            "ctype": kind,
        }
    return table


@dataclasses.dataclass
class Skills:
    """The converted skills: the engine rows, their order, what a registered code gives each class, and KBK's own row."""

    table: dict[str, Row]  # skill_table.json
    order: list[str]  # skill_order.json
    of_code: dict[str, list[list[int]]]  # a name code registers: [level, rating] of each class
    kbk: dict[str, Row]  # kbk_skills.json: what the engine's row has no place for, of each


def skills(kbk: Kbk, registered: dict[str, str], stock: set[str]) -> Skills:
    """Convert KBK's skill_table rows. A second row of one name is dropped, as skill_lookup finds the first.
    A skill with code registered keeps its levels in of_code, and a core one gets only KBK's numbers."""
    classes = class_names(kbk)
    found = Skills({}, [], {}, {})
    for row in kbk.skills:
        # Six rows leave out a field, so the rest move up one, as C reads
        # them, and C sets the last (ctype) to 0, CMD_NONE.
        (name, levels, ratings, fun, target, position, _gsn, slot, mana, beats, noun, off, obj, ctype) = [*row, 0][:14]
        name = _str(name)
        if name in found.kbk:  # a second row of one name: skill_lookup finds the first
            continue
        levels, ratings = _per_class(levels, classes), _per_class(ratings, classes)
        found.order.append(name)
        function = fun.text if isinstance(fun, Name) else "NULL"
        found.kbk[name] = {
            "function": function,  # KBK's C function, for the load report
            "ctype": kbk.defines.named("CMD_", _SKILL_KINDS)[_int(ctype)],  # cast, commune, power or both
            "stock": name in stock,  # the engine's code knows it by that name
        }
        data: Row = {
            "target": _int(target),
            "minimum_position": _int(position),
            "slot": _int(slot),
            "min_mana": _int(mana),
            "beats": _int(beats),
            "noun_damage": _text(noun),
            "msg_off": _text(off),
            "msg_obj": _text(obj),
        }
        if name in registered:
            found.of_code[name] = [[level, rating] for level, rating in zip(levels, ratings, strict=True)]
            if registered[name] == "core" and function != "spell_null":
                found.table[name] = {"__override__": True, **data}  # stock's code, KBK's numbers
            continue
        found.table[name] = {
            "name": name,
            "skill_level": dict(zip(classes, levels, strict=True)),
            "rating": dict(zip(classes, ratings, strict=True)),
            # spell_null is a skill (None). A spell whose code is not here yet
            # is "NULL", as stock's reserved: it is not cast, nor offered as a
            # skill, and the load report names it (hooks/skills_named.py).
            "spell_fun": None if function == "spell_null" else "NULL",
            "pgsn": None,
            **data,
        }
    return found


def _per_class(values: Value, classes: list[str]) -> list[int]:
    """A number for each class. A shorter list in C (haggle's levels, three
    cabals' ratings) is filled with 0."""
    found = [_int(value) for value in _list(values)]
    return found + [0] * (len(classes) - len(found))


def groups(kbk: Kbk) -> dict[str, Row]:
    """group_table.json. An empty name ("") in a group finds nothing in KBK's
    group_add, so it is left out."""
    classes = class_names(kbk)
    table: dict[str, Row] = {}
    for name, ratings, spells in kbk.groups:
        table[_str(name)] = {
            "name": _str(name),
            "rating": dict(zip(classes, _per_class(ratings, classes), strict=True)),
            "spells": [_str(spell) for spell in _list(spells) if spell],
        }
    return table


@dataclasses.dataclass
class Tables:
    """The converted tables: the files of the pack to what each holds, and the hometown count."""

    files: dict[str, object]  # each file of the pack to what it holds
    hometowns: int  # KBK's; the engine has no hometowns


def convert(kbk: Kbk, registered: dict[str, str], stock: set[str]) -> Tables:
    """Convert all of KBK's tables at once."""
    found = skills(kbk, registered, stock)
    return Tables(
        {
            "race_table.json": races(kbk),
            "guild_table.json": guilds(kbk, found.of_code),
            "skill_table.json": found.table,
            "skill_order.json": found.order,
            "group_table.json": groups(kbk),
            "kbk_skills.json": found.kbk,
        },
        sum(1 for row in kbk.hometowns if row and row[0]),
    )


# --- counts --------------------------------------------------------------------------


def count_source(folder: str) -> dict[str, int]:
    """How many rows each table has, by patterns alone."""

    def body(text: str, name: str) -> str:
        start = re.search(r"\b%s\s*(\[[^\]]*\]\s*)*=" % name, text)
        if not start:
            return ""
        end = text.find("\n};", start.end())
        return re.sub(r"/\*.*?\*/|//[^\n]*", "", text[start.end() : end], flags=re.S)

    const_c, titles_c = _read(folder, "const.c"), _read(folder, "titles.c")
    return {
        "races": len(re.findall(r"\{\s*\"[^\"]+\",\s*(TRUE|FALSE)", body(const_c, "race_table"))),
        "pc races": len(
            re.findall(r"\{\s*\"[^\"]+\",\s*\"[^\"]*\",\s*ALIGN_", body(const_c, "pc_race_table"))
        ),  # "null race" has 0, no ALIGN_
        "classes": len(
            re.findall(r"\{\s*//\s*\d+", const_c[const_c.find("class_table[MAX_CLASS]") :].split("\n};")[0])
        ),
        "titles": len(re.findall(r"\{\s*\"[^\"]*\",\s*\"[^\"]*\",?\s*\}", body(titles_c, "title_table"))),
        "skills": len(set(re.findall(r"\{\s*\"([^\"]+)\",\s*\{", body(const_c, "skill_table")))),
        "groups": len(re.findall(r"\{\s*\"[^\"]+\",\s*\{", body(const_c, "group_table"))),
        "hometowns": len(re.findall(r"\{\s*\"[^\"]+\",", body(_read(folder, "tables.c"), "hometown_table"))),
    }


def counts(tables: Tables) -> dict[str, int]:
    """How many rows of each kind the converted tables hold."""
    files = tables.files
    race_rows = files["race_table.json"]
    guild_rows = files["guild_table.json"]
    assert isinstance(race_rows, dict) and isinstance(guild_rows, dict)
    order = files["skill_order.json"]
    group_rows = files["group_table.json"]
    assert isinstance(order, list) and isinstance(group_rows, dict)
    return {
        "races": len(race_rows),
        "pc races": sum("xpadd" in row for row in race_rows.values()),
        "classes": len(guild_rows),
        "titles": sum(len(row["titles"]) for row in guild_rows.values()),
        "skills": len(order),
        "groups": len(group_rows),
        "hometowns": tables.hometowns,
    }


def write(tables: Tables, pack: str) -> None:
    """Write each converted table as a JSON file in the pack folder."""
    for name, value in tables.files.items():
        with open(os.path.join(pack, name), "w", encoding="utf-8") as fp:
            fp.write(json.dumps(value, indent=4, ensure_ascii=False) + "\n")


def main(argv: list[str] | None = None) -> int:
    """Convert KBK's tables. With --check, convert in memory and compare the counts with the source. Exit 1 if they differ."""
    parser = argparse.ArgumentParser(description="Turn KBK's C tables into this pack's tables.")
    parser.add_argument("--check", action="store_true", help="convert in memory and compare counts with the source")
    parser.add_argument("source", help="KBK's src folder; only read")
    parser.add_argument("pack", nargs="?", default=_PACK, help="where the tables go (default: this pack)")
    args = parser.parse_args(argv)
    tables = convert(read_kbk(args.source), registered_spells(), stock_skills())
    found = counts(tables)
    wrong = 0
    if args.check:
        for kind, count in count_source(args.source).items():
            if found[kind] != count:
                print("%d %s, and the source has %d" % (found[kind], kind, count), file=sys.stderr)
                wrong += 1
    else:
        write(tables, args.pack)
    print(", ".join("%s %d" % one for one in found.items()))
    return 1 if wrong else 0


if __name__ == "__main__":
    raise SystemExit(main())
