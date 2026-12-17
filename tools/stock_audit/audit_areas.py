"""Stock-area audit: compare the port's JSON areas with stock ROM 2.4b6's .are files.

Run from the repo root:

    uv run python tools/stock_audit/audit_areas.py [--examples N] [--class NAME]

It reads every area file in the stock area.lst with the stock loader rules
(db.c fread_* and load_area/load_helps/load_resets/load_rooms/load_shops/
load_specials/fix_exits, db2.c load_mobiles/load_objects/load_socials), then
loads the port's JSON areas the way the game boots them, and prints one
mismatch class per kind of difference, with a count and examples.

The file format is not compared (JSON areas are a port convention). Each
field is compared as the value the stock loader would leave in memory,
turned into the port's way of holding it:
- strings: stock fread_string keeps "\\n\\r" line ends and the newline before
  "~". The port holds "\\n" line ends. The lost final newline is its own
  class ("text-final-newline", wave-4 backlog item 8).
- flags: the port holds the stock bits.
- names: where stock keeps a table index (skill, liquid, weapon class, item
  type), the port keeps the table's name. The stock word is resolved with
  the stock lookup rule (first entry whose name starts with the word).

The stock area files are git-ignored. Set ROM_STOCK_AREA to point somewhere
other than .superpowers/ref/rom24b6/area.
"""

from __future__ import annotations

import argparse
import collections
import logging
import os
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from collections.abc import Sequence
    from typing import Any

    # A stock record (area, room, mob, ...) is a dict that gains keys while
    # the loader reads it. Its values mix int, str, list and dict, hence `Any`.
    type Rec = dict[str, Any]

REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
STOCK_AREA = os.environ.get("ROM_STOCK_AREA", os.path.join(REPO, ".superpowers", "ref", "rom24b6", "area"))

# --- A reader with stock db.c fread_* semantics -------------------------------


class StockReader:
    """db.c fread_letter/number/flag/string/string_eol/to_eol/word over text."""

    s: str
    i: int

    def __init__(self, text: str) -> None:
        self.s = text
        self.i = 0

    def getc(self) -> str:
        """The next character, or "" at the end. It moves on even at the end, as C getc does."""
        if self.i >= len(self.s):
            self.i += 1
            return ""
        c = self.s[self.i]
        self.i += 1
        return c

    def ungetc(self) -> None:
        """Step back one character."""
        self.i -= 1

    def letter(self) -> str:
        """Stock db.c fread_letter: the next character that is not white space."""
        c = self.getc()
        while c and c.isspace():
            c = self.getc()
        return c

    def number(self) -> int:
        """Stock db.c fread_number: an integer with an optional sign. Raises ValueError if no digit follows."""
        c = self.letter()
        sign = False
        if c == "+":
            c = self.getc()
        elif c == "-":
            sign = True
            c = self.getc()
        if not c.isdigit():
            raise ValueError("fread_number: bad format at %d" % self.i)
        n = 0
        while c and c.isdigit():
            n = n * 10 + int(c)
            c = self.getc()
        if sign:
            n = -n
        if c == "|":
            n += self.number()
        elif c != " ":
            self.ungetc()
        return n

    @staticmethod
    def flag_convert(c: str) -> int:
        """Stock db.c flag_convert: the bit for a flag letter (A to Z are bits 0 to 25, a to z are 26 to 51), else 0."""
        if "A" <= c <= "Z":
            return 1 << (ord(c) - ord("A"))
        if "a" <= c <= "z":
            return 1 << (26 + ord(c) - ord("a"))
        return 0

    def flag(self) -> int:
        """Stock db.c fread_flag: a flag word of letters, or a plain number, with an optional minus sign."""
        c = self.letter()
        negative = False
        if c == "-":
            negative = True
            c = self.getc()
        n = 0
        if not c.isdigit():
            while c and (("A" <= c <= "Z") or ("a" <= c <= "z")):
                n += self.flag_convert(c)
                c = self.getc()
        while c and c.isdigit():
            n = n * 10 + int(c)
            c = self.getc()
        if c == "|":
            n += self.flag()
        elif c != " ":
            self.ungetc()
        return -n if negative else n

    def string(self) -> str:
        """Stock db.c fread_string: text up to the next ~, with each newline written as newline and carriage return."""
        c = self.letter()
        if c == "~":
            return ""
        out = [c]
        while True:
            c = self.getc()
            if c == "":
                raise ValueError("fread_string: EOF")
            if c == "\n":
                out.append("\n\r")
            elif c == "\r":
                continue
            elif c == "~":
                return "".join(out)
            else:
                out.append(c)

    def string_eol(self) -> str:
        """Stock db.c fread_string_eol: the rest of the line, or "" if the line is empty."""
        c = self.letter()
        if c == "\n":
            return ""
        out = [c]
        while True:
            c = self.getc()
            if c in ("", "\n", "\r"):
                return "".join(out)
            out.append(c)

    def to_eol(self) -> None:
        """Stock db.c fread_to_eol: skip the rest of the line and the line breaks after it."""
        c = self.getc()
        while c and c not in "\n\r":
            c = self.getc()
        c = self.getc()
        while c and c in "\n\r":
            c = self.getc()
        if c:
            self.ungetc()

    def word(self) -> str:
        """Stock db.c fread_word: a word that ends at white space, or a quoted word that ends at its quote."""
        c = self.letter()
        if c in ("'", '"'):
            end = c
            out = []
        else:
            end = " "
            out = [c]
        while True:
            c = self.getc()
            if c == "":
                return "".join(out)
            if c.isspace() if end == " " else c == end:
                if end == " ":
                    self.ungetc()
                return "".join(out)
            out.append(c)


def stock_prefix_lookup(names: Sequence[str], word: str, missing: int) -> int:
    """Stock lookup rule: the first name whose first letter matches and
    that the word is a prefix of (str_prefix ignores case)."""
    if not word:
        return missing
    w = word.lower()
    for i, name in enumerate(names):
        if name and name[0].lower() == w[0] and name.lower().startswith(w):
            return i
    return missing


# --- Stock loaders -------------------------------------------------------------

TO_AFFECTS, TO_OBJECT, TO_IMMUNE, TO_RESIST, TO_VULN = 0, 1, 2, 3, 4
EX_ISDOOR, EX_PICKPROOF, EX_NOPASS = 1, 1 << 5, 1 << 10
ROOM_NO_MOB, ROOM_LAW = 1 << 2, 1 << 18


class StockWorld:
    """The stock world as the C game reads it from the stock area files: areas, rooms, mobs, objects, resets,
    shops, helps and socials, as plain records."""

    t: Tables
    areas: list[Rec]  # one #AREA header each: file, file_name, name, credits, min_vnum, max_vnum
    rooms: dict[int, Rec]
    mobs: dict[int, Rec]
    objs: dict[int, Rec]
    resets: collections.OrderedDict[str, list[tuple[str, int, int, int, int]]]  # file -> [reset tuples]
    shops: dict[int, Rec]
    helps: list[Rec]
    socials: list[Rec]
    area_of: dict[int, str]

    def __init__(self, tables: Tables) -> None:
        self.t = tables
        self.areas = []
        self.rooms = {}
        self.mobs = {}
        self.objs = {}
        self.resets = collections.OrderedDict()
        self.shops = {}
        self.helps = []
        self.socials = []
        self.area_of = {}

    def load_all(self) -> None:
        """Read every file named in area.lst, then fix the exits."""
        with open(os.path.join(STOCK_AREA, "area.lst")) as fp:
            files = [w for w in fp.read().split() if w != "$"]
        for name in files:
            # newline="": no universal-newline translation. Stock fopen(.., "r")
            # reads a bare "\r" as itself, and fread_string skips it (db.c 2344).
            with open(os.path.join(STOCK_AREA, name), encoding="latin-1", newline="") as fp:
                self.load_file(name, StockReader(fp.read()))
        self.fix_exits()

    def load_file(self, fname: str, r: StockReader) -> None:
        """Stock db.c boot_db: read the #SECTIONs of one area file until the #$ end."""
        current = None
        while True:
            if r.letter() != "#":
                raise ValueError("Boot_db: # not found in %s" % fname)
            word = r.word()
            if word.startswith("$"):
                return
            if word == "AREA":
                current = {
                    "file": fname,
                    "file_name": r.string(),
                    "name": r.string(),
                    "credits": r.string(),
                    "min_vnum": r.number(),
                    "max_vnum": r.number(),
                }
                self.areas.append(current)
                self.resets[fname] = []
            elif word == "HELPS":
                self.load_helps(r)
            elif word == "MOBILES":
                self.load_mobiles(r, fname)
            elif word == "OBJECTS":
                self.load_objects(r, fname)
            elif word == "RESETS":
                self.load_resets(r, fname)
            elif word == "ROOMS":
                self.load_rooms(r, fname)
            elif word == "SHOPS":
                self.load_shops(r)
            elif word == "SOCIALS":
                self.load_socials(r)
            elif word == "SPECIALS":
                self.load_specials(r)
            else:
                raise ValueError("bad section %s in %s" % (word, fname))

    def load_helps(self, r: StockReader) -> None:
        """Stock db.c load_helps: help entries (level, keyword, text) until a keyword that starts with $."""
        while True:
            level = r.number()
            keyword = r.string()
            if keyword.startswith("$"):
                return
            self.helps.append({"level": level, "keyword": keyword, "text": r.string()})

    def load_mobiles(self, r: StockReader, fname: str) -> None:
        """Stock db2.c load_mobiles: read the mob records of a #MOBILES section into self.mobs."""
        t = self.t
        while True:
            if r.letter() != "#":
                raise ValueError("Load_mobiles: # not found")
            vnum = r.number()
            if vnum == 0:
                return
            m: Rec = {"vnum": vnum, "file": fname}
            m["name"] = r.string()
            m["short_descr"] = r.string()
            long_descr = r.string()
            description = r.string()
            race_word = r.string()
            m["race"] = t.race_names[stock_prefix_lookup(t.race_names, race_word, 0)]
            m["race_word"] = race_word
            race = t.races[m["race"]]
            m["long_descr"] = long_descr[:1].upper() + long_descr[1:]
            m["description"] = description[:1].upper() + description[1:]
            m["act"] = r.flag() | 1 | race.act  # ACT_IS_NPC
            m["affected_by"] = r.flag() | race.aff
            m["alignment"] = r.number()
            m["group"] = r.number()
            m["level"] = r.number()
            m["hitroll"] = r.number()
            dice = []
            for _ in range(3):
                n = r.number()
                r.letter()
                s = r.number()
                r.letter()
                b = r.number()
                dice.append([n, s, b])
            m["hit"], m["mana"], m["damage"] = dice
            m["dam_type"] = stock_prefix_lookup(t.attack_names, r.word(), 0)
            m["ac"] = [r.number() * 10 for _ in range(4)]
            m["off_flags"] = r.flag() | race.off
            m["imm_flags"] = r.flag() | race.imm
            m["res_flags"] = r.flag() | race.res
            m["vuln_flags"] = r.flag() | race.vuln
            m["start_pos"] = stock_prefix_lookup(t.position_names, r.word(), -1)
            m["default_pos"] = stock_prefix_lookup(t.position_names, r.word(), -1)
            m["sex"] = stock_prefix_lookup(("none", "male", "female", "either"), r.word(), -1)
            m["wealth"] = r.number()
            m["form"] = r.flag() | race.form
            m["parts"] = r.flag() | race.parts
            m["size"] = stock_prefix_lookup(t.size_names, r.word(), -1)
            m["material"] = r.word()
            m["spec_fun"] = None
            m["pShop"] = None
            while True:
                c = r.letter()
                if c != "F":
                    r.ungetc()
                    break
                word = r.word()
                vector = r.flag()
                for prefix, key in (
                    ("act", "act"),
                    ("aff", "affected_by"),
                    ("off", "off_flags"),
                    ("imm", "imm_flags"),
                    ("res", "res_flags"),
                    ("vul", "vuln_flags"),
                    ("for", "form"),
                    ("par", "parts"),
                ):
                    if prefix.startswith(word.lower()):
                        m[key] &= ~vector
                        break
                else:
                    raise ValueError("Flag remove: flag not found")
            self.mobs[vnum] = m

    def load_objects(self, r: StockReader, fname: str) -> None:
        """Stock db2.c load_objects: read the object records of an #OBJECTS section into self.objs."""
        t = self.t
        while True:
            if r.letter() != "#":
                raise ValueError("Load_objects: # not found")
            vnum = r.number()
            if vnum == 0:
                return
            o: Rec = {"vnum": vnum, "file": fname}
            o["name"] = r.string()
            o["short_descr"] = r.string()
            o["description"] = r.string()
            o["material"] = r.string()
            idx = stock_prefix_lookup(t.item_names, r.word(), -1)
            o["item_type"] = t.item_names[idx] if idx >= 0 else None
            o["extra_flags"] = r.flag()
            o["wear_flags"] = r.flag()
            it = o["item_type"]
            if it == "weapon":
                w = r.word()
                o["value"] = [
                    t.weapon_type(w),
                    r.number(),
                    r.number(),
                    stock_prefix_lookup(t.attack_names, r.word(), 0),
                    r.flag(),
                ]
            elif it == "container":
                o["value"] = [r.number(), r.flag(), r.number(), r.number(), r.number()]
            elif it in ("drink", "fountain"):
                v0, v1 = r.number(), r.number()
                liq = stock_prefix_lookup(t.liq_names, r.word(), -1)
                o["value"] = [v0, v1, t.liq_names[liq] if liq >= 0 else None, r.number(), r.number()]
            elif it in ("wand", "staff"):
                v = [r.number(), r.number(), r.number()]
                sn = stock_prefix_lookup(t.skill_names, r.word(), -1)
                v.append(t.skill_names[sn] if sn >= 0 else None)
                v.append(r.number())
                o["value"] = v
            elif it in ("potion", "pill", "scroll"):
                v = [r.number()]
                for _ in range(4):
                    sn = stock_prefix_lookup(t.skill_names, r.word(), -1)
                    v.append(t.skill_names[sn] if sn >= 0 else None)
                o["value"] = v
            else:
                o["value"] = [r.flag() for _ in range(5)]
            o["level"] = r.number()
            o["weight"] = r.number()
            o["cost"] = r.number()
            cond = r.letter()
            o["condition"] = {"P": 100, "G": 90, "A": 75, "W": 50, "D": 25, "B": 10, "R": 0}.get(cond, 100)
            o["affected"] = []  # stock list order: newest (last read) first
            o["extra_descr"] = []
            while True:
                c = r.letter()
                if c == "A":
                    o["affected"].insert(
                        0,
                        {
                            "where": TO_OBJECT,
                            "type": -1,
                            "level": o["level"],
                            "duration": -1,
                            "location": r.number(),
                            "modifier": r.number(),
                            "bitvector": 0,
                        },
                    )
                elif c == "F":
                    where = {"A": TO_AFFECTS, "I": TO_IMMUNE, "R": TO_RESIST, "V": TO_VULN}[r.letter()]
                    o["affected"].insert(
                        0,
                        {
                            "where": where,
                            "type": -1,
                            "level": o["level"],
                            "duration": -1,
                            "location": r.number(),
                            "modifier": r.number(),
                            "bitvector": r.flag(),
                        },
                    )
                elif c == "E":
                    o["extra_descr"].insert(0, (r.string(), r.string()))
                else:
                    r.ungetc()
                    break
            self.objs[vnum] = o

    def load_resets(self, r: StockReader, fname: str) -> None:
        """Stock db.c load_resets: read the reset lines of a #RESETS section until S."""
        while True:
            letter = r.letter()
            if letter == "S":
                return
            if letter == "*":
                r.to_eol()
                continue
            r.number()  # if_flag
            arg1 = r.number()
            arg2 = r.number()
            arg3 = 0 if letter in ("G", "R") else r.number()
            arg4 = r.number() if letter in ("P", "M") else 0
            r.to_eol()
            self.resets[fname].append((letter, arg1, arg2, arg3, arg4))

    def load_rooms(self, r: StockReader, fname: str) -> None:
        """Stock db.c load_rooms: read the room records of a #ROOMS section into self.rooms."""
        t = self.t
        while True:
            if r.letter() != "#":
                raise ValueError("Load_rooms: # not found")
            vnum = r.number()
            if vnum == 0:
                return
            rm: Rec = {"vnum": vnum, "file": fname, "owner": "", "clan": 0, "extra_descr": []}
            rm["name"] = r.string()
            rm["description"] = r.string()
            r.number()  # area number
            rm["room_flags"] = r.flag()
            if 3000 <= vnum < 3400:  # db.c 906-909, the "horrible hack"
                rm["room_flags"] |= ROOM_LAW
            rm["sector_type"] = r.number()
            rm["heal_rate"] = 100
            rm["mana_rate"] = 100
            rm["exit"] = [None] * 6
            while True:
                letter = r.letter()
                if letter == "S":
                    break
                if letter == "H":
                    rm["heal_rate"] = r.number()
                elif letter == "M":
                    rm["mana_rate"] = r.number()
                elif letter == "C":
                    rm["clan"] = t.clan_lookup(r.string())
                elif letter == "D":
                    door = r.number()
                    ex: Rec = {"description": r.string(), "keyword": r.string()}
                    locks = r.number()
                    ex["key"] = r.number()
                    ex["vnum"] = r.number()
                    ex["exit_info"] = {
                        1: EX_ISDOOR,
                        2: EX_ISDOOR | EX_PICKPROOF,
                        3: EX_ISDOOR | EX_NOPASS,
                        4: EX_ISDOOR | EX_NOPASS | EX_PICKPROOF,
                    }.get(locks, 0)
                    rm["exit"][door] = ex
                elif letter == "E":
                    rm["extra_descr"].insert(0, (r.string(), r.string()))
                elif letter == "O":
                    rm["owner"] = r.string()
                else:
                    raise ValueError("Load_rooms: vnum %d has flag not 'DES'" % vnum)
            self.rooms[vnum] = rm

    def load_shops(self, r: StockReader) -> None:
        """Stock db.c load_shops: read the shop rows of a #SHOPS section and tie each to its keeper mob."""
        while True:
            keeper = r.number()
            if keeper == 0:
                return
            s: Rec = {"keeper": keeper, "buy_type": [r.number() for _ in range(5)]}
            s["profit_buy"] = r.number()
            s["profit_sell"] = r.number()
            s["open_hour"] = r.number()
            s["close_hour"] = r.number()
            r.to_eol()
            self.shops[keeper] = s
            self.mobs[keeper]["pShop"] = s

    def load_socials(self, r: StockReader) -> None:
        """Stock db2.c load_socials: read the social entries of a #SOCIALS section until #0."""
        fields = (
            "char_no_arg",
            "others_no_arg",
            "char_found",
            "others_found",
            "vict_found",
            "char_not_found",
            "char_auto",
            "others_auto",
        )
        while True:
            name = r.word()
            if name == "#0":
                return
            s: Rec = {"name": name}
            s.update({f: None for f in fields})
            r.to_eol()
            for f in fields:
                temp = r.string_eol()
                if temp == "$":
                    s[f] = None
                elif temp == "#":
                    break
                else:
                    s[f] = temp
            self.socials.append(s)

    def load_specials(self, r: StockReader) -> None:
        """Stock db.c load_specials: read a #SPECIALS section, giving each M row's mob its spec function."""
        while True:
            letter = r.letter()
            if letter == "S":
                return
            if letter == "M":
                vnum = r.number()
                word = r.word()
                idx = stock_prefix_lookup(self.t.spec_names, word, -1)
                self.mobs[vnum]["spec_fun"] = self.t.spec_names[idx] if idx >= 0 else None
            elif letter != "*":
                raise ValueError("Load_specials: letter %r not *MS" % letter)
            r.to_eol()

    def fix_exits(self) -> None:
        """db.c fix_exits 1116-1136: a room with no exit that leads to a
        real room gets ROOM_NO_MOB."""
        for rm in self.rooms.values():
            fexit = False
            for ex in rm["exit"]:
                if ex is not None:
                    ex["to_room"] = ex["vnum"] if ex["vnum"] > 0 and ex["vnum"] in self.rooms else None
                    if ex["to_room"] is not None:
                        fexit = True
            if not fexit:
                rm["room_flags"] |= ROOM_NO_MOB


# --- The port's tables, used to resolve stock words ----------------------------


class Tables:
    """The port's own tables (races, attacks, positions, skills and so on) as lists of names, for turning
    the number or prefix in a stock file into a name."""

    races: dict[str, Any]
    race_names: list[str]
    attack_names: list[str]
    position_names: list[str]
    size_names: list[str]
    liq_names: list[str]
    skill_names: list[str]
    spec_names: list[str]
    clan_names: list[str]
    item_names: list[str]
    weapon_rows: list[tuple[str, int]]

    def __init__(self) -> None:
        from rom24 import const, merc, special, tables

        self.races = dict(const.race_table)
        self.race_names = list(const.race_table.keys())
        self.attack_names = [a.name for a in const.attack_table.values()]
        self.position_names = [p.name for p in tables.position_table.values()]
        self.size_names = list(tables.size_table)
        self.liq_names = [liq.name for liq in const.liq_table.values()]
        self.skill_names = list(const.skill_table.keys())
        self.spec_names = list(special.spec_table.keys())
        self.clan_names = list(tables.clan_table.keys())
        self.item_names = [
            merc.ITEM_LIGHT,
            merc.ITEM_SCROLL,
            merc.ITEM_WAND,
            merc.ITEM_STAFF,
            merc.ITEM_WEAPON,
            merc.ITEM_TREASURE,
            merc.ITEM_ARMOR,
            merc.ITEM_POTION,
            merc.ITEM_CLOTHING,
            merc.ITEM_FURNITURE,
            merc.ITEM_TRASH,
            merc.ITEM_CONTAINER,
            merc.ITEM_DRINK_CON,
            merc.ITEM_KEY,
            merc.ITEM_FOOD,
            merc.ITEM_MONEY,
            merc.ITEM_BOAT,
            merc.ITEM_CORPSE_NPC,
            merc.ITEM_CORPSE_PC,
            merc.ITEM_FOUNTAIN,
            merc.ITEM_PILL,
            merc.ITEM_PROTECT,
            merc.ITEM_MAP,
            merc.ITEM_PORTAL,
            merc.ITEM_WARP_STONE,
            merc.ITEM_ROOM_KEY,
            merc.ITEM_GEM,
            merc.ITEM_JEWELRY,
            merc.ITEM_JUKEBOX,
        ]
        self.weapon_rows = [(w.name, w.type) for w in const.weapon_table.values()]

    def weapon_type(self, word: str) -> int:
        """The weapon type number for a stock weapon word, or 0 (exotic) if no name starts with it."""
        names = [n for n, _ in self.weapon_rows]
        idx = stock_prefix_lookup(names, word, -1)
        return self.weapon_rows[idx][1] if idx >= 0 else 0  # WEAPON_EXOTIC

    def clan_lookup(self, word: str) -> int:
        """The clan number for a stock clan word, taking a prefix; 0 when none matches."""
        idx = stock_prefix_lookup(self.clan_names, word, 0)
        return idx


# --- The port, loaded the way the game boots it --------------------------------


def load_port_tables() -> None:
    """Boot the port's tables and pack code, as the game does, but load no areas."""
    from rom24.database.read import read_tables
    from rom24.packs import load_pack_code

    load_pack_code()
    read_tables.read_tables()


def load_port() -> None:
    """Boot the port's tables and load its areas, then fix its exits as boot_db does."""
    load_port_tables()
    from rom24 import area_loader_json, db

    area_loader_json.load_areas_json()
    db.fix_exits()  # as boot_db runs it


def bits(v: int | None) -> int:
    """An optional flag value as an int; None is 0."""
    return int(v or 0)


class Report:
    """The differences found: a list of (where, stock, port) for each class of difference."""

    classes: collections.OrderedDict[str, list[tuple[object, object, object]]]

    def __init__(self) -> None:
        self.classes = collections.OrderedDict()

    def add(self, cls: str, where: object, stock: object, port: object) -> None:
        """Record one difference under its class."""
        self.classes.setdefault(cls, []).append((where, stock, port))

    def text(self, stock_text: str | None, port_text: str | None, cls: str, where: str) -> None:
        """Compare a stock fread_string value with the port's text."""
        s = (stock_text or "").replace("\n\r", "\n")
        p = port_text or ""
        if s == p:
            return
        if s == p + "\n":
            self.add("text-final-newline", where, None, None)
        elif _ws_norm(s) == _ws_norm(p):
            self.add("text-trailing-whitespace", where, s, p)
        else:
            self.add(cls, where, s, p)


def _ws_norm(t: str) -> str:
    """Text with each line's trailing blanks and the final newlines dropped."""
    return "\n".join(line.rstrip() for line in t.split("\n")).rstrip("\n")


def compare(stock: StockWorld, rep: Report) -> None:
    """Compare the stock world with the port's loaded world, record each difference in `rep`."""
    from rom24 import handler_item, instance, merc

    # Areas: file order and headers.
    port_areas = list(instance.areas.values())
    if [a["name"] for a in stock.areas] != [a.name for a in port_areas]:
        rep.add("area-order", "areas", [a["name"] for a in stock.areas], [a.name for a in port_areas])
    for sa, pa in zip(stock.areas, port_areas):
        for f in ("file_name", "name", "credits"):
            rep.text(sa[f], getattr(pa, f), "area-" + f, sa["file"])
        for f in ("min_vnum", "max_vnum"):
            if sa[f] != getattr(pa, f):
                rep.add("area-" + f, sa["file"], sa[f], getattr(pa, f))

    # Rooms.
    for vnum in sorted(set(stock.rooms) | set(instance.room_templates)):
        sr, pr = stock.rooms.get(vnum), instance.room_templates.get(vnum)
        if sr is None or pr is None:
            rep.add("room-missing", vnum, sr is not None, pr is not None)
            continue
        where = "room %d" % vnum
        rep.text(sr["name"], pr.name, "room-name", where)
        rep.text(sr["description"], pr.description, "room-description", where)
        if sr["room_flags"] != bits(pr.room_flags):
            rep.add("room-flags", where, sr["room_flags"], bits(pr.room_flags))
        for f in ("sector_type", "heal_rate", "mana_rate"):
            if sr[f] != getattr(pr, f):
                rep.add("room-" + f, where, sr[f], getattr(pr, f))
        if (sr["owner"] or "") != (pr.owner or ""):
            rep.add("room-owner", where, sr["owner"], pr.owner)
        if sr["clan"] != (pr.clan or 0):
            rep.add("room-clan", where, sr["clan"], pr.clan)
        sed = [(k, d.replace("\n\r", "\n")) for k, d in sr["extra_descr"]]
        ped = [(e.keyword, e.description) for e in pr.extra_descr]
        if [k for k, _ in sed] != [k for k, _ in ped]:
            if sorted(k for k, _ in sed) == sorted(k for k, _ in ped):
                rep.add("room-extra-descr-order", where, [k for k, _ in sed], [k for k, _ in ped])
            else:
                rep.add("room-extra-descr-keywords", where, [k for k, _ in sed], [k for k, _ in ped])
        for k, d in sed:
            for pk, pd in ped:
                if pk == k:
                    rep.text(d, pd, "room-extra-descr-text", where + " ed " + k)
                    break
        for door in range(6):
            se, pe = sr["exit"][door], pr.exit[door]
            if (se is None) != (pe is None):
                rep.add("exit-missing", "%s door %d" % (where, door), se is not None, pe is not None)
                continue
            if se is None or pe is None:  # the two are None together (the test above)
                continue
            ew = "%s door %d" % (where, door)
            if se["exit_info"] != bits(pe.exit_info):
                rep.add("exit-info", ew, se["exit_info"], bits(pe.exit_info))
            if se["key"] != pe.key:
                rep.add("exit-key", ew, se["key"], pe.key)
            if se["vnum"] != pe.to_room_vnum:
                rep.add("exit-to-vnum", ew, se["vnum"], pe.to_room_vnum)
            rep.text(se["keyword"], pe.keyword, "exit-keyword", ew)
            rep.text(se["description"], pe.description, "exit-description", ew)

    # Mobiles.
    for vnum in sorted(set(stock.mobs) | set(instance.npc_templates)):
        sm, pm = stock.mobs.get(vnum), instance.npc_templates.get(vnum)
        if sm is None or pm is None:
            rep.add("mob-missing", vnum, sm is not None, pm is not None)
            continue
        where = "mob %d" % vnum
        rep.text(sm["name"], pm.name, "mob-name", where)
        rep.text(sm["short_descr"], pm.short_descr, "mob-short_descr", where)
        rep.text(sm["long_descr"], pm.long_descr, "mob-long_descr", where)
        rep.text(sm["description"], pm.description, "mob-description", where)
        if sm["race"] != pm.race.name:
            rep.add("mob-race", where, sm["race"], pm.race.name)
        for f in ("act", "affected_by", "off_flags", "imm_flags", "res_flags", "vuln_flags", "form", "parts"):
            if sm[f] != bits(getattr(pm, f)):
                rep.add("mob-" + f, where, sm[f], bits(getattr(pm, f)))
        for f in (
            "alignment",
            "group",
            "level",
            "hitroll",
            "dam_type",
            "start_pos",
            "default_pos",
            "sex",
            "wealth",
            "size",
            "material",
        ):
            if sm[f] != getattr(pm, f):
                rep.add("mob-" + f, where, sm[f], getattr(pm, f))
        for sf, pf in (("hit", "hit_dice"), ("mana", "mana_dice"), ("damage", "dam_dice")):
            if sm[sf] != list(getattr(pm, pf)):
                rep.add("mob-" + pf, where, sm[sf], list(getattr(pm, pf)))
        if sm["ac"] != list(pm.armor):
            rep.add("mob-ac", where, sm["ac"], list(pm.armor))
        if sm["spec_fun"] != pm.spec_fun:
            rep.add("mob-spec_fun", where, sm["spec_fun"], pm.spec_fun)
        if (sm["pShop"] is None) != (pm.pShop is None):
            rep.add("mob-pShop", where, sm["pShop"] is not None, pm.pShop is not None)

    # Shops.
    shops = {vnum: mob.pShop for vnum, mob in instance.npc_templates.items() if mob.pShop}
    for keeper in sorted(set(stock.shops) | set(shops)):
        ss, ps = stock.shops.get(keeper), shops.get(keeper)
        if ss is None or ps is None:
            rep.add("shop-missing", keeper, ss is not None, ps is not None)
            continue
        for f in ("buy_type", "profit_buy", "profit_sell", "open_hour", "close_hour"):
            pv = getattr(ps, f)
            if f == "buy_type":  # the port keeps {slot: item type number}
                pv = [pv[i] for i in sorted(pv)]
            if ss[f] != pv:
                rep.add("shop-" + f, "shop %d" % keeper, ss[f], pv)

    # Objects.
    for vnum in sorted(set(stock.objs) | set(instance.item_templates)):
        so, po = stock.objs.get(vnum), instance.item_templates.get(vnum)
        if so is None or po is None:
            rep.add("obj-missing", vnum, so is not None, po is not None)
            continue
        where = "obj %d" % vnum
        for f in ("item_type", "level", "weight", "cost", "condition"):
            if so[f] != getattr(po, f):
                rep.add("obj-" + f, where, so[f], getattr(po, f))
        for f in ("name", "short_descr", "material"):
            rep.text(so[f], getattr(po, f), "obj-" + f, where)
        rep.text(so["description"], po.description, "obj-description", where)
        pext = int(po.extra_flags)
        if so["extra_flags"] != pext:
            rep.add("obj-extra_flags", where, so["extra_flags"], pext)
        pwear = int(po.wear_flags)
        if so["wear_flags"] != pwear:
            rep.add("obj-wear_flags", where, so["wear_flags"], pwear)
        sv, pv = list(so["value"]), list(po.value)
        if so["item_type"] == merc.ITEM_WEAPON:
            pv[0] = handler_item._WEAPON_CLASSES.get(pv[0], pv[0])
            pv[4] = int(pv[4] or 0)
        for i in range(5):
            s_i, p_i = sv[i], pv[i]
            if s_i is None and p_i in ("", None, "reserved"):
                continue
            if s_i != p_i:
                rep.add("obj-value-%s-%d" % (so["item_type"], i), where, s_i, p_i)
        saf = [(a["where"], a["location"], a["modifier"], a["bitvector"]) for a in so["affected"]]
        paf = [(a.where, a.location, a.modifier, a.bitvector) for a in po.affected]
        if saf != paf:
            if sorted(saf) == sorted(paf):
                rep.add("obj-affect-order", where, saf, paf)
            elif sorted(s for s in saf if s[0] == TO_OBJECT) == sorted(p for p in paf if p[0] == TO_OBJECT):
                rep.add("obj-affect-F-missing", where, saf, paf)
            else:
                rep.add("obj-affect-content", where, saf, paf)
        for a, b in zip(so["affected"], po.affected):
            if (a["type"], a["level"], a["duration"]) != (b.type, b.level, b.duration):
                rep.add(
                    "obj-affect-type-level-duration",
                    where,
                    (a["type"], a["level"], a["duration"]),
                    (b.type, b.level, b.duration),
                )
                break
        sed = [(k, d.replace("\n\r", "\n")) for k, d in so["extra_descr"]]
        ped = [(e.keyword, e.description) for e in po.extra_descr]
        if [k for k, _ in sed] != [k for k, _ in ped]:
            if sorted(k for k, _ in sed) == sorted(k for k, _ in ped):
                rep.add("obj-extra-descr-order", where, [k for k, _ in sed], [k for k, _ in ped])
            else:
                rep.add("obj-extra-descr-keywords", where, [k for k, _ in sed], [k for k, _ in ped])
        for k, d in sed:
            for pk, pd in ped:
                if pk == k:
                    rep.text(d, pd, "obj-extra-descr-text", where + " ed " + k)
                    break

    # Resets, in file order per area.
    for sa, pa in zip(stock.areas, port_areas):
        sres = stock.resets.get(sa["file"], [])
        pres = [(r.command, r.arg1, r.arg2, r.arg3, r.arg4) for r in pa.reset_list]
        if sres != pres:
            rep.add("resets", sa["file"], len(sres), len(pres))
            for i, (a, b) in enumerate(zip(sres, pres)):
                if a != b:
                    rep.add("reset-row", "%s #%d" % (sa["file"], i), a, b)
                    break

    # Helps and socials.
    from rom24 import merc as m
    from rom24.miniboa import colors, terminal

    phelps = list(m.help_list)
    for ph in phelps[len(stock.helps) :]:
        # The port's own helps (for its own commands) follow stock's.
        rep.add("help-port-only", "help %r" % ph.keyword, None, ph.keyword)
    for sh, ph in zip(stock.helps, phelps):
        w = "help %r" % sh["keyword"]
        if sh["keyword"] != ph.keyword or sh["level"] != ph.level:
            rep.add("help-keyword-level", w, (sh["level"], sh["keyword"]), (ph.level, ph.keyword))
            continue
        # The port's help text is read by its colour pass, so a literal
        # bracket that would read as a code is stored as "[[" or "]]"
        # (wave 4 Task 12: "[Hit Return to continue]", "[God]"). Compare
        # the text as the pass prints it, with colour codes off (the
        # default: colors.stock_text) and on (settings.COLOR_CODES), so a
        # raw "[R" in a help is flagged too.
        rep.text(sh["text"], colors.stock_text(ph.text), "help-text", w)
        coloured = terminal.color_convert(ph.text, "pyom", "ansi", codes=True)
        rep.text(sh["text"], coloured, "help-text-colour-codes", w)
    psoc = list(m.social_list)
    if [s["name"] for s in stock.socials] != [s.name for s in psoc]:
        rep.add("social-names", "socials", len(stock.socials), len(psoc))
    for ss, ps in zip(stock.socials, psoc):
        for f, v in ss.items():
            pv = getattr(ps, f, None)
            if v is None and pv in (None, ""):
                continue
            rep.text(v, pv, "social-" + f, ss["name"])


def main(argv: Sequence[str] | None = None) -> Report:
    """Compare stock's area files with the port's and print a count for each class of difference, with examples.
    Gives the Report."""
    ap = argparse.ArgumentParser()
    ap.add_argument("--examples", type=int, default=3)
    ap.add_argument("--class", dest="cls", default=None)
    args = ap.parse_args(argv)
    logging.disable(logging.CRITICAL)
    load_port()
    stock = StockWorld(Tables())
    stock.load_all()
    rep = Report()
    compare(stock, rep)
    for cls, rows in rep.classes.items():
        if args.cls and cls != args.cls:
            continue
        print("%-36s %5d" % (cls, len(rows)))
        n = len(rows) if args.cls else args.examples
        for where, s, p in rows[:n]:
            print("    %s: stock=%r port=%r" % (where, s, p))
    return rep


if __name__ == "__main__":
    main()
