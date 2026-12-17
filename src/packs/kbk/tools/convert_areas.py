"""Turn KBK's .are files into area folders.

    python src/packs/kbk/tools/convert_areas.py <kbk area folder> <new folder> [area ...]
    python src/packs/kbk/tools/convert_areas.py --check <kbk area folder>

The first form converts each area named (or every one of area.lst) to
<new folder>/<area>/, and the helps and socials to <new folder>/_global/. The
second converts all of them in memory, and compares how many rooms, mobs and so
on came out with a count of the source made another way.

area_fixes.json, beside this file, says what the pack takes beyond KBK's
files: the areas it loads that area.lst leaves out ("areas", after those of
the list), the exits it mends ("exits") and the helps it changes ("helps").
Each exit's fix names a room, an exit, what the exit was in KBK's file (null:
there was none), what it is now, and why. A help's names a keyword, a piece of
KBK's text, what takes its place, and why. A fix whose "was" no longer matches
stops the area, or the helps: the source changed, and the fix must be looked at
again.

It reads as KBK does (src/db.c fread_room, fread_mobile, fread_object,
load_resets, load_shops, load_helps; src/db2.c load_socials, load_improgs).
What KBK works out as it loads an object, the armor and the weight by material,
is worked out here. A word that KBK would report as a bug stops the area.

KBK's colour codes ("{R") are left out: the engine has its own, and they are off.
"""

from __future__ import annotations

import argparse
import dataclasses
import json
import os
import re
import struct
import sys
from typing import TYPE_CHECKING, Any, cast

if TYPE_CHECKING:
    import enum
    from collections.abc import Iterable, Sequence

_PACK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.dirname(_PACK)))
if __name__ == "__main__":
    os.environ.setdefault("ROM24_LOGGING_LEVEL", "WARNING")

from rom24 import (  # noqa: E402
    area_files,
    flags as F,  # noqa: E402, N812
    merc,
    packs,
)
from rom24.area_files import (  # noqa: E402
    AreaRow,
    ExitRow,
    HelpRow,
    MobRow,
    ObjectRow,
    ResetRow,
    RoomRow,
    ShopRow,
    SocialRow,
)

for _folder in ("flags", "sections"):  # the names this pack adds, and its part of a row
    packs.load_code(packs.folder_files(os.path.join(_PACK, _folder), "kbk/" + _folder))


class KbkError(ValueError):
    """The file says something KBK does not know. The text names the line."""


# --- KBK's readers (db.c) -----------------------------------------------------


class Reader:
    """Reads tokens in order from the text of one KBK .are file, as db.c's fread_* do. It keeps its place in `at`."""

    def __init__(self, name: str, text: str) -> None:
        self.name = name
        self.text = text.replace("\r", "")
        self.at = 0

    def error(self, what: str) -> KbkError:
        """A KbkError that names the file and the line the reader is at."""
        return KbkError("%s line %d: %s" % (self.name, self.text.count("\n", 0, self.at) + 1, what))

    def _skip_space(self) -> None:
        while self.text[self.at : self.at + 1].isspace():
            self.at += 1

    def letter(self) -> str:
        """Skip blanks and give the next character, or "" at the end."""
        self._skip_space()
        self.at += 1
        return self.text[self.at - 1 : self.at]

    def _match(self, pattern: str, what: str) -> str:
        self._skip_space()
        found = re.compile(pattern).match(self.text, self.at)
        if not found:
            raise self.error("expected %s, not %r" % (what, self.text[self.at : self.at + 20]))
        self.at = found.end()
        # One blank after a number or a word is read with it.
        if self.text[self.at : self.at + 1] == " ":
            self.at += 1
        return found[0]

    def number(self) -> int:
        """Read an integer. Parts joined with | are added up."""
        return sum(int(part) for part in self._match(r"[+-]?\d+(\|[+-]?\d+)*", "a number").split("|"))

    def flag(self) -> int:
        """Letters and numbers with | between: A is 1, B 2, ... Z, a, b ..."""
        total = 0
        for part in self._match(r"-?[A-Za-z]*\d*(\|[A-Za-z]*\d*)*", "flags").split("|"):
            found = cast("re.Match[str]", re.fullmatch(r"(-?)([A-Za-z]*)(\d*)", part))
            value = 0
            for letter in found[2]:
                value += 1 << (ord(letter) - ord("A") if letter.isupper() else ord(letter) - ord("a") + 26)
            # fread_flag goes on with the digits: "A1" is 1 * 10 + 1.
            for digit in found[3]:
                value = value * 10 + int(digit)
            total += -value if found[1] else value
        return total

    def word(self) -> str:
        """Read a word: one in quotes (single or double) without the quotes, or else up to the next blank."""
        self._skip_space()
        quote = self.text[self.at : self.at + 1]
        if quote in ("'", '"'):
            end = self.text.index(quote, self.at + 1)
            word, self.at = self.text[self.at + 1 : end], end + 1
            return word
        return self._match(r"\S+", "a word")

    def raw(self) -> str:
        """Up to the next ~. Blanks before it do not count."""
        self._skip_space()
        end = self.text.find("~", self.at)
        if end < 0:
            raise self.error("a text has no ~ at its end")
        found, self.at = self.text[self.at : end], end + 1
        return found

    def string(self) -> str:
        """The same without its color codes (comm.c color). "{{" is a brace,
        and "{/" and "{|" end the line. What is no code stays: "{ IMM }"."""
        return re.sub(
            r"\{([{/|*xufvDbcgmrwyBCGMRWY])", lambda code: {"{": "{", "/": "\n", "|": "\n"}.get(code[1], ""), self.raw()
        )

    def line(self) -> str:
        """The rest of the line."""
        end = self.text.find("\n", self.at)
        end = len(self.text) if end < 0 else end
        found, self.at = self.text[self.at : end], end + 1
        return found


# --- KBK's names ---------------------------------------------------------------

# Flags that the engine does not have (flags/flags.py), by KBK's bit. The
# others that KBK's tables name are the same here. A bit that no table names
# stays a bit ("bit_23").
_OWN: dict[type[enum.IntFlag], dict[int, str]] = {
    F.ActFlag: {3: "inner_guardian", 11: "no_track", 25: "outer_guardian", 30: "banker"},
    F.AffectFlag: {11: "looking_glass", 27: "waterbreathing", 30: "camouflage"},
    F.OffFlag: {22: "static_tracking", 23: "spam_murder", 25: "undead_drain", 26: "attack_evil", 27: "attack_good"},
    F.ImmFlag: {26: "sleep"},
    F.ExitFlag: {12: "nobash", 13: "nonobvious", 14: "current"},
    F.RoomFlag: {
        1: "no_newbie",
        4: "cabal",
        20: "no_gate",
        21: "consecrated",
        22: "no_summon",
        23: "no_consecrate",
        25: "no_alarm",
        27: "low_only",
        28: "no_magic",
    },
    F.ExtraFlag: {
        17: "fixed",
        18: "no_disarm",
        23: "metal",
        27: "corpse_no_animate",
        28: "hidden",
        29: "anti_neutral_ethos",
        30: "anti_chaotic",
        31: "maledicted",
    },
    F.WearFlag: {17: "brand", 18: "strap"},
}
_RESTRICT: Sequence[str] = (  # merc.h 1556-1588 *_ONLY, by bit (A is bit 0); Q is unused
    "human dwarf elf bard drow giant centaur troll draconian gnome warrior thief zealot paladin anti_paladin ranger "
    "bit_16 channeler assassin necromancer elementalist ancient arcana rager knight healer outlaw mage newbie bounty sylvan"
).split()
_SPECS: Sequence[str] = (  # merc.h, tables.c extended_flags
    "cheap_shot parting_blow assassin sword_spec axe_spec hth_spec dagger_spec spear_spec mace_spec whip_spec polearm_spec"
).split()
_CABALS: Sequence[str] = ["", *"ancient knight arcana rager outlaw empire bounty sylvan enforcer".split()]
_POSITIONS: Sequence[str] = (
    "dead,mortally wounded,incapacitated,stunned,sleeping,resting,sitting,fighting,standing".split(",")
)
_SIZES: Sequence[str] = "tiny small medium large huge giant".split()
_SEXES: Sequence[str] = "none male female either".split()
# const.c attack_table in order, as attack_lookup finds a word; then the name
# of the same attack in the tables here.
_ATTACKS: Sequence[str] = (
    "none slice stab slash whip claw blast pound crush grep bite pierce suction beating digestion charge slap punch "
    "wrath magic divine cleave scratch peck peckb chop sting smash shbite shockingbite flbite flamingbite frbite "
    "freezingbite acbite acidicbite chomp drain thrust slime shock thwack flame chill light nature defilement mental "
    "sound searing defile acidbite darkwrath rending asphyxiation infinite chaotic sflame"
).split()
_SAME_ATTACK = {
    "shockingbite": "shbite",
    "flamingbite": "flbite",
    "freezingbite": "frbite",
    "acidicbite": "acbite",
    "defile": "defilement",
    "acidbite": "acbite",
}
_LIQUIDS: Sequence[str] = (
    "water,beer,red wine,ale,dark ale,whisky,lemonade,firebreather,local specialty,slime mold juice,milk,tea,coffee,"
    "blood,salt water,coke,root beer,elvish wine,white wine,champagne,mead,rose wine,benedictine wine,vodka,"
    "cranberry juice,orange juice,absinthe,brandy,aquavit,schnapps,icewine,amontillado,sherry,framboise,rum,cordial"
).split(",")
_ITEM_TYPES: Sequence[str] = [*merc.item_type_number.values(), "skeleton", "instrument"]
_WEAPONS: Sequence[str] = "sword,mace,dagger,axe,spear,flail,whip,polearm,staff,hand to hand".split(",")
_WHERE = {
    "A": merc.TO_AFFECTS,
    "I": merc.TO_IMMUNE,
    "R": merc.TO_RESIST,
    "V": merc.TO_VULN,
    "O": merc.TO_OBJECT,
}
# KBK merc.h WEAR_*: the second weapon, a brand and what is strapped on are the
# pack's places (flags/progs2_wear_slots.py); stock's 18 floats.
_PACK_PLACES = {18: "dual_wield", 19: "brand", 20: "strapped"}


def _attack_numbers() -> dict[str, int]:
    """Each attack's number in core's and this pack's attack_table.json."""
    import json

    numbers: dict[str, int] = {}
    for pack in (os.path.join(os.path.dirname(_PACK), "core"), _PACK):
        with open(os.path.join(pack, "attack_table.json"), encoding="utf-8") as fp:
            numbers.update({row["name"]: int(number) for number, row in json.load(fp).items()})
    return numbers


_NUMBERS = _attack_numbers()


def _prefix(names: Iterable[str], word: str, default: str | None = None) -> str | None:
    """KBK's *_lookup: the first name that starts with the word."""
    return next((name for name in names if name.startswith(word.lower())), default)


def _attack(word: str) -> int:
    name = cast("str", _prefix(_ATTACKS, word, "none"))
    return _NUMBERS[_SAME_ATTACK.get(name, name)]


def _flags[T: enum.IntFlag](family: type[T], value: int) -> T:
    """KBK's bits as the flags here: its own ones by name."""
    own = _OWN.get(family, {})
    names = F.names(family)
    found = family(0)
    for bit in range(64):
        if value >> bit & 1:
            found |= names[own[bit]] if bit in own else family(1 << bit)
    return found


def _bits(names: Sequence[str], value: int) -> list[str]:
    return [names[bit] if bit < len(names) else "bit_%d" % bit for bit in range(64) if value >> bit & 1]


# --- one area ---------------------------------------------------------------------


@dataclasses.dataclass
class Area:
    """Everything read from one .are file: its area, rooms, mobiles, objects, resets, shops, helps, socials,
    special functions and progs.
    """

    name: str
    area: AreaRow | None = None
    rooms: list[RoomRow] = dataclasses.field(default_factory=list)
    mobiles: list[MobRow] = dataclasses.field(default_factory=list)
    objects: list[ObjectRow] = dataclasses.field(default_factory=list)
    resets: list[ResetRow] = dataclasses.field(default_factory=list)
    shops: list[ShopRow] = dataclasses.field(default_factory=list)
    helps: list[HelpRow] = dataclasses.field(default_factory=list)
    socials: list[SocialRow] = dataclasses.field(default_factory=list)
    specials: dict[int, str] = dataclasses.field(default_factory=dict)
    # ("I", vnum) to {trigger: KBK's function}; M is a mob, R a room.
    progs: dict[tuple[str, int], dict[str, str]] = dataclasses.field(default_factory=dict)


type _Row = dict[str, Any]


def parse(name: str, text: str, index: int = 0, materials: dict[str, list[int]] | None = None) -> Area:
    """Read one .are file."""
    read = Reader(name, text)
    found = Area(name)
    rooms: list[_Row] = []
    mobs: list[_Row] = []
    objects: list[_Row] = []
    while True:
        if read.letter() != "#":
            raise read.error("# not found")
        section = read.word()
        if section.startswith("$"):
            break
        if section == "AREADATA":
            found.area = _read_area(read, name, index)
        elif section == "ROOMDATA":
            _each(read, rooms, _read_room)
        elif section == "MOBDATA":
            _each(read, mobs, _read_mob)
        elif section == "OBJDATA":
            _each(read, objects, lambda read, vnum: _read_object(read, vnum, materials or {}))
        elif section == "RESETS":
            _read_resets(read, found.resets)
        elif section == "SHOPS":
            _read_shops(read, found.shops)
        elif section == "SPECIALS":
            _read_specials(read, found.specials)
        elif section == "IMPROGS":
            _read_progs(read, found.progs)
        elif section == "HELPS":
            _read_helps(read, found.helps)
        elif section == "SOCIALS":
            _read_socials(read, found.socials)
        else:
            raise read.error("bad section name %s" % section)
    for mob in mobs:
        mob["spec_fun"] = found.specials.get(mob["vnum"])
    for letter, rows in (("R", rooms), ("M", mobs), ("I", objects)):
        for row in rows:
            row["packs"].update({"progs": progs} if (progs := found.progs.get((letter, row["vnum"]))) else {})
            row["packs"] = {"kbk": row["packs"]} if row["packs"] else {}
    found.rooms = [RoomRow.model_validate(row) for row in rooms]
    found.mobiles = [MobRow.model_validate(row) for row in mobs]
    found.objects = [ObjectRow.model_validate(row) for row in objects]
    return found


def _each(read: Reader, rows: list[_Row], one: Any) -> None:  # noqa: ANN401 one of the readers below
    """load_rooms_new and its kin: "#<vnum>" and a row, until #0."""
    while True:
        if read.letter() != "#":
            raise read.error("# not found")
        vnum = read.number()
        if vnum == 0:
            return
        rows.append(one(read, vnum))


def _read_area(read: Reader, name: str, index: int) -> AreaRow:
    row: _Row = {"name": "New Area", "credits": "", "min_vnum": 0, "max_vnum": 0}
    held: _Row = {}
    while (word := read.word()) != "End":
        key = word.upper()
        if key == "NAME":
            row["name"] = read.string()
        elif key == "CREDITS":
            row["credits"] = read.raw()  # it starts with a brace: "{ 1 10}", "{R.I.P}"
        elif key == "BUILDERS":
            held["builders"] = read.string()
        elif key == "VNUMS":
            row["min_vnum"], row["max_vnum"] = read.number(), read.number()
        elif key == "SECURITY":
            held["security"] = read.number()
        elif key == "XPLORE":
            held["explore"] = bool(read.number())
        else:
            raise read.error("unknown word %s in #AREADATA" % word)
    return AreaRow(**row, file_name=name + ".are", index=index, packs={"kbk": held})


_DIRECTIONS = ("north", "east", "south", "west", "up", "down")


def _read_room(read: Reader, vnum: int) -> _Row:
    row: _Row = {
        "vnum": vnum,
        "name": "",
        "description": "",
        "sector_type": 0,
        "exits": {},
        "extra_descr": [],
        "packs": {},
    }
    while (word := read.word()) != "End":
        key = word.upper()
        if key == "NAME":
            row["name"] = read.string()
        elif key == "DESCR":
            row["description"] = read.string()
        elif key == "FLAGS":
            row["room_flags"] = _flags(F.RoomFlag, read.flag())
        elif key == "SECT":
            row["sector_type"] = read.number()
        elif key == "MHRATE":
            row["mana_rate"], row["heal_rate"] = read.number(), read.number()
        elif key == "CABAL":
            row["packs"]["cabal"] = _prefix(_CABALS[1:], read.word(), "")
        elif key == "EDESC":
            row["extra_descr"].insert(0, {"keyword": read.string(), "description": read.string()})
        elif key == "DOOR":
            door = read.number()
            if not 0 <= door <= 5:
                raise read.error("room %d has bad door number %d" % (vnum, door))
            text, keyword, bits, lock, to = read.string(), read.string(), read.flag(), read.number(), read.number()
            row["exits"][_DIRECTIONS[door]] = {
                "to": to,
                "description": text,
                "keyword": keyword,
                "key": lock,
                "flags": _flags(F.ExitFlag, bits),
            }
        else:
            raise read.error("unknown word %s in room %d" % (word, vnum))
    return row


def _dice(read: Reader) -> list[int]:
    found = re.fullmatch(r"(\d+)d(\d+)\+(-?\d+)", read.word())
    if not found:
        raise read.error("bad dice")
    return [int(number) for number in found.groups()]


def _read_mob(read: Reader, vnum: int) -> _Row:
    held: _Row = {}
    row: _Row = {
        "vnum": vnum,
        "name": "",
        "short_descr": "",
        "long_descr": "",
        "description": "",
        "race": "unique",
        "sex": 0,
        "level": 0,
        "act": F.ActFlag.NPC,
        "hit_dice": [0, 0, 0],
        "mana_dice": [0, 0, 0],
        "dam_dice": [0, 0, 0],
        "dam_type": 0,
        "armor": [0, 0, 0, 0],
        "start_pos": 0,
        "default_pos": 0,
        "size": 0,
        "packs": held,
    }
    texts = {
        "NAME": "name",
        "SHORT": "short_descr",
        "LONG": "long_descr",
        "DESCR": "description",
        "RACE": "race",
        "MATER": "material",
    }
    numbers = {"ALIGN": "alignment", "GROUP": "group", "LEVEL": "level", "HROLL": "hitroll", "GOLD": "wealth"}
    own = {"REGEN": "regen", "DMOD": "damage_percent", "AMOD": "attacks", "QUEST": "quest_credits"}
    families: dict[str, tuple[str, type[enum.IntFlag]]] = {
        "AFF": ("affected_by", F.AffectFlag),
        "OFF": ("off_flags", F.OffFlag),
        "IMM": ("imm_flags", F.ImmFlag),
        "RES": ("res_flags", F.ImmFlag),
        "VULN": ("vuln_flags", F.ImmFlag),
        "FORM": ("form", F.FormFlag),
        "PARTS": ("parts", F.PartFlag),
    }
    while (word := read.word()) != "End":
        key = word.upper()
        if key in texts:
            row[texts[key]] = read.string()
        elif key in numbers:
            row[numbers[key]] = read.number()
        elif key in own:
            held[own[key]] = read.number()
        elif key == "AFF" and len(read.text[read.at : read.text.find("\n", read.at)].split()) > 1:
            row["affected_by"] = _flags(F.AffectFlag, _bitmask(read))  # saved when it was a bitmask
        elif key in families:
            field, family = families[key]
            row[field] = _flags(family, read.flag())
        elif key == "ACT":
            row["act"] = _flags(F.ActFlag, read.flag()) | F.ActFlag.NPC
        elif key == "WSPEC":
            held["specs"] = _bits(_SPECS, read.flag())
        elif key == "ENHA":
            held["enhanced_percent"] = int(read.word().split(".")[0])
        elif key in ("HDICE", "MDICE", "DDICE"):
            row[{"H": "hit", "M": "mana", "D": "dam"}[key[0]] + "_dice"] = _dice(read)
        elif key == "DTYPE":
            row["dam_type"] = _attack(read.word())
        elif key == "AC":
            row["armor"] = [read.number() * 10 for _ in range(4)]
        elif key == "POS":
            row["start_pos"], row["default_pos"] = (_place(read, _POSITIONS, "position") for _ in range(2))
        elif key == "SEX":
            row["sex"] = _place(read, _SEXES, "sex")
        elif key == "SIZE":
            row["size"] = _place(read, _SIZES, "size")
        elif key == "CABAL":
            held["cabal"] = _prefix(_CABALS[1:], read.word(), "")
        else:
            raise read.error("unknown word %s in mob %d" % (word, vnum))
    return row


def _place(read: Reader, names: Sequence[str], what: str) -> int:
    word = read.word()
    name = _prefix(names, word)
    if name is None:
        raise read.error("no %s %r" % (what, word))
    return names.index(name)


def _skill(read: Reader) -> str:
    word = read.word()
    return "" if word in ("", "reserved", "0", "none") else word


def _read_object(read: Reader, vnum: int, materials: dict[str, list[int]]) -> _Row:
    held: _Row = {}
    row: _Row = {
        "vnum": vnum,
        "name": "",
        "short_descr": "",
        "description": "",
        "item_type": merc.ITEM_TRASH,
        "value": [0] * 5,
        "level": 0,
        "weight": 0,
        "cost": 0,
        "condition": 0,
        "affects": [],
        "extra_descr": [],
        "packs": held,
    }
    texts = {"NAME": "name", "SHORT": "short_descr", "DESCR": "description", "MAT": "material"}
    while (word := read.word()) != "End":
        key = word.upper()
        if key in texts:
            row[texts[key]] = read.string()
        elif key in ("LEVEL", "WEIGHT", "COST"):
            row[key.lower()] = read.number()
        elif key == "COND":
            row["condition"] = read.number()
        elif key == "WEAR":
            row["wear_flags"] = _flags(F.WearFlag, read.flag())
        elif key == "EXTRA":
            row["extra_flags"] = _flags(F.ExtraFlag, _bitmask(read))
        elif key == "RESTR":
            held["restrict"] = _bits(_RESTRICT, read.flag())
        elif key == "LIMIT":
            held["limit"] = read.number()
        elif key == "CABAL":
            held["cabal"] = read.number()
        elif key == "EDESC":
            row["extra_descr"].insert(0, {"keyword": read.string(), "description": read.string()})
        elif key == "AFFECT":
            where = read.letter()
            if where not in _WHERE:
                raise read.error("object %d: bad where %s on an affect" % (vnum, where))
            location, modifier = read.number(), read.number()
            bits = read.number() if where == "O" else read.flag()
            row["affects"].insert(
                0, {"location": location, "modifier": modifier, "level": 0, "where": _WHERE[where], "bitvector": bits}
            )
        elif key == "TYPE":
            _read_type(read, vnum, row)
        else:
            raise read.error("unknown word %s in object %d" % (word, vnum))
    for paf in row["affects"]:
        paf["level"] = row["level"]
    if materials:  # lookup.c find_material_by_name: one that the list lacks is "none"
        row["material"] = row.get("material", "").lower() if row.get("material", "").lower() in materials else "none"
        _weigh(row, materials[row["material"]])
    return row


def _bitmask(read: Reader) -> int:
    """newbit.c load_bitmask: how many masks, how many bits, then each mask:
    its place and its bits."""
    masks, _count = read.number(), read.number()
    value = 0
    for _ in range(masks):
        number, mask = read.number(), read.number()
        value |= (mask & 0xFFFFFFFF) << (32 * number)  # an int: its last bit is the sign
    return value


def _read_type(read: Reader, vnum: int, row: _Row) -> None:
    word = read.word()
    kind = _prefix(_ITEM_TYPES, word)
    if kind is None:
        raise read.error("object %d: no item type %r" % (vnum, word))
    if kind in ("skeleton", "instrument"):  # the engine has no such type
        row["packs"]["item_type"], kind = kind, merc.ITEM_TRASH
    row["item_type"] = kind
    if kind == merc.ITEM_WEAPON:
        weapon = _prefix(_WEAPONS, read.word(), "exotic")
        row["value"] = [weapon, read.number(), read.number(), _attack(read.word()), read.flag()]
    elif kind == merc.ITEM_CONTAINER:
        row["value"] = [read.number(), read.flag(), read.number(), read.number(), read.number()]
    elif kind in (merc.ITEM_DRINK_CON, merc.ITEM_FOUNTAIN):
        row["value"] = [
            read.number(),
            read.number(),
            _prefix(_LIQUIDS, read.word(), "water"),
            read.number(),
            read.number(),
        ]
    elif kind in (merc.ITEM_WAND, merc.ITEM_STAFF):
        row["value"] = [read.number(), read.number(), read.number(), _skill(read), read.number()]
    elif kind in (merc.ITEM_POTION, merc.ITEM_PILL, merc.ITEM_SCROLL):
        row["value"] = [read.number(), *(_skill(read) for _ in range(4))]
    else:
        row["value"] = [read.flag() for _ in range(5)]


# fread_object at "End": the armor of a place, and the weight of a thing.
_ARMOR = {
    F.WearFlag.FINGER: 0.667,
    F.WearFlag.NECK: 0.8,
    F.WearFlag.BODY: 1.466,
    F.WearFlag.HEAD: 1.067,
    F.WearFlag.LEGS: 0.933,
    F.WearFlag.FEET: 0.933,
    F.WearFlag.HANDS: 0.933,
    F.WearFlag.ARMS: 1.067,
    F.WearFlag.SHIELD: 2.50,
    F.WearFlag.ABOUT: 1.067,
    F.WearFlag.WAIST: 0.8,
    F.WearFlag.WRIST: 0.8,
}
_WEIGHT = {
    F.WearFlag.FINGER: 0.15,
    F.WearFlag.NECK: 0.4,
    F.WearFlag.BODY: 1,
    F.WearFlag.HEAD: 0.8,
    F.WearFlag.LEGS: 0.85,
    F.WearFlag.FEET: 0.7,
    F.WearFlag.HANDS: 0.6,
    F.WearFlag.ARMS: 0.8,
    F.WearFlag.SHIELD: 1.2,
    F.WearFlag.ABOUT: 0.8,
    F.WearFlag.WAIST: 0.4,
    F.WearFlag.WRIST: 0.5,
}
_WEAPON_WEIGHT = {
    "exotic": 0.6,
    "sword": 0.5,
    "dagger": 0.2,
    "spear": 0.65,
    "mace": 0.7,
    "axe": 0.7,
    "flail": 0.6,
    "whip": 0.4,
    "polearm": 0.8,
    "staff": 0.65,
    "hand to hand": 0.3,
}


def _float(value: float) -> float:
    """What a C float keeps of a number."""
    return cast("float", struct.unpack("f", struct.pack("f", value))[0])


def _weigh(row: _Row, material: list[int]) -> None:
    """``material``: how it protects from pierce, bash, slash and magic, and
    what it weighs, in percent (materials.lst)."""
    wear = row.get("wear_flags", F.WearFlag(0))
    strap = F.names(F.WearFlag)["strap"]
    places = {**_ARMOR, strap: 0.5}
    if row["item_type"] == merc.ITEM_ARMOR:
        cap = next((_float(places[place]) for place in reversed(places) if wear & place), 0.0)
        for number in range(4):
            protects = _float(_float(material[number]) / _float(100))
            slope = _float((cap * (-75.0 * protects)) / (1.5 * 51 * 51))
            row["value"][number] = int(_float(-1 * slope * row["level"] * row["level"]))
    weights = {**_WEIGHT, strap: 0.7}
    share = next((_float(weights[place]) for place in reversed(weights) if wear & place), _float(0.3))
    if row["item_type"] == merc.ITEM_WEAPON:
        share = _float(_WEAPON_WEIGHT[row["value"][0]])
        if row["value"][4] & F.WeaponFlag.TWO_HANDED:
            share = _float(share * 1.5)
    if row["item_type"] == merc.ITEM_BOAT:
        share = _float(share * 4)
    row["weight"] = int(_float(share * _float(_float(_float(material[4]) / _float(100)) * 30)))


def _read_resets(read: Reader, resets: list[ResetRow]) -> None:
    while (letter := read.letter()) != "S":
        if letter != "*":
            read.number()  # if_flag
            arg1, arg2 = read.number(), read.number()
            arg3 = 0 if letter in "GR" else read.number()
            arg4 = read.number() if letter in "PM" else 0
            if letter in "GE" and arg2 == 0:
                arg2 = -1  # no limit, for KBK (db.c 2510)
            slot = _PACK_PLACES.get(arg3, "") if letter == "E" else ""
            resets.append(ResetRow(command=cast("Any", letter), arg1=arg1, arg2=arg2, arg3=arg3, arg4=arg4, slot=slot))
        read.line()


def _read_shops(read: Reader, shops: list[ShopRow]) -> None:
    while keeper := read.number():
        numbers = [read.number() for _ in range(9)]
        shops.append(
            ShopRow(
                keeper=keeper,
                buy_type=numbers[:5],
                profit_buy=numbers[5],
                profit_sell=numbers[6],
                open_hour=numbers[7],
                close_hour=numbers[8],
            )
        )
        read.line()


def _read_specials(read: Reader, specials: dict[int, str]) -> None:
    while (letter := read.letter()) != "S":
        if letter == "M":
            vnum, name = read.number(), read.word()
            specials[vnum] = name
        elif letter != "*":
            raise read.error("letter %s not *MS" % letter)
        read.line()


def _read_progs(read: Reader, progs: dict[tuple[str, int], dict[str, str]]) -> None:
    while (letter := read.letter()) != "E":
        if letter in ("I", "M", "R"):
            vnum, trigger, name = read.number(), read.word(), read.word()
            progs.setdefault((letter, vnum), {})[trigger.removesuffix("_prog")] = name
        elif letter != "*":
            raise read.error("letter %s not *IMS" % letter)
        read.line()


def _read_helps(read: Reader, helps: list[HelpRow]) -> None:
    while True:
        level, keyword = read.number(), read.string()
        if keyword.startswith("$"):
            return
        helps.append(HelpRow(keyword=keyword, level=level, text=read.string()))


def _read_socials(read: Reader, socials: list[SocialRow]) -> None:
    fields = [name for name in SocialRow.model_fields if name != "name"]
    while (name := read.word()) != "#0":
        read.line()
        row: _Row = {"name": name}
        for field in fields:
            text = read.line().rstrip()
            if text == "#":
                break
            if text != "$":
                row[field] = text
        socials.append(SocialRow(**row))


# --- the pack's fixes ---------------------------------------------------------------

FIXES = os.path.join(os.path.dirname(os.path.abspath(__file__)), "area_fixes.json")


def read_fixes(path: str = FIXES) -> dict[str, Any]:
    """Load the pack's fixes file (area_fixes.json) as a dict."""
    with open(path, encoding="utf-8") as fp:
        found: dict[str, Any] = json.load(fp)
    return found


def apply_fixes(found: Area, fixes: list[dict[str, Any]]) -> list[dict[str, Any]]:
    """Mend the exits of the area's rooms that the fixes name. Returns the
    fixes used: a fix for a room of another area is not."""
    rooms = {room.vnum: at for at, room in enumerate(found.rooms)}
    used = []
    for fix in fixes:
        if fix["room"] not in rooms:
            continue
        at = rooms[fix["room"]]
        room = found.rooms[at]
        door = cast("ExitRow | None", getattr(room.exits, fix["exit"]))
        was = None if door is None else door.model_dump(mode="json")
        if (fix["was"] is None) != (was is None) or any(
            cast("dict[str, Any]", was)[field] != value for field, value in (fix["was"] or {}).items()
        ):
            raise KbkError(
                "%s: room %d %s is %r, not %r as the fix says" % (found.name, fix["room"], fix["exit"], was, fix["was"])
            )
        new = ExitRow.model_validate({**(was or {"to": None}), **fix["now"]})
        exits = room.exits.model_copy(update={fix["exit"]: new})
        found.rooms[at] = room.model_copy(update={"exits": exits})
        used.append(fix)
    return used


# --- files ---------------------------------------------------------------------------


def read_materials(folder: str) -> dict[str, list[int]]:
    """materials.lst: what comes after the line MATS."""
    with open(os.path.join(folder, "materials.lst"), encoding="latin-1", newline="") as fp:
        text = re.split(r"(?m)^MATS\b", fp.read(), maxsplit=1)[1]
    return {name.strip(): [int(n) for n in numbers.split()] for name, numbers in re.findall(r"([^~]+)~([\s\d]+)", text)}


def area_names(folder: str) -> list[str]:
    """The area names listed in the folder's area.lst, in order, without .are."""
    with open(os.path.join(folder, "area.lst"), encoding="latin-1", newline="") as fp:
        return [line.strip().removesuffix(".are") for line in fp if line.strip().endswith(".are")]


def login_screen(folder: str) -> str | None:
    """KBK's login screen, sys/login.txt beside the area folder, as KBK's
    boot makes it (db.c 1096-1113): each line of the file, and the last line
    break chopped off. None when there is no such file."""
    path = os.path.join(os.path.dirname(os.path.abspath(folder)), "sys", "login.txt")
    if not os.path.isfile(path):
        return None
    with open(path, encoding="latin-1") as fp:
        return fp.read().removesuffix("\n")


def with_login_screen(helps: list[HelpRow], screen: str | None) -> list[HelpRow]:
    """KBK db.c 1113: the login screen takes the place of the help GREETING
    (whose own text is "."), which is what a new connection sees."""
    if screen is None:
        return helps
    return [row.model_copy(update={"text": screen}) if row.keyword.lower() == "greeting" else row for row in helps]


def with_help_fixes(helps: list[HelpRow], fixes: list[dict[str, Any]]) -> list[HelpRow]:
    """Change the texts that the fixes name: ``now`` takes the place of
    ``was``, a piece of KBK's own text. A fix must fit one help, once. Its
    ``keywords``, if given, are the help's new ones (for the fixes after it
    too)."""
    helps = list(helps)
    for fix in fixes:
        found = [at for at, row in enumerate(helps) if row.keyword == fix["keyword"]]
        if len(found) != 1 or helps[found[0]].text.count(fix["was"]) != 1:
            raise KbkError("help %s: %r is not there once, as the fix says" % (fix["keyword"], fix["was"]))
        row = helps[found[0]]
        helps[found[0]] = row.model_copy(
            update={"keyword": fix.get("keywords", row.keyword), "text": row.text.replace(fix["was"], fix["now"])}
        )
    return helps


def read_file(folder: str, name: str, index: int, materials: dict[str, list[int]]) -> Area:
    """Read and parse one .are file of the folder. `index` is its place in area.lst."""
    with open(os.path.join(folder, name + ".are"), encoding="latin-1", newline="") as fp:
        return parse(name, fp.read(), index, materials)


def save(found: Area, folder: str) -> None:
    """Write an area's files."""
    os.makedirs(folder, exist_ok=True)
    area_files.save(os.path.join(folder, "area.json"), cast("AreaRow", found.area))
    for field in ("rooms", "mobiles", "objects", "resets", "shops"):
        area_files.save(os.path.join(folder, field + ".json"), getattr(found, field))


def count_source(text: str) -> dict[str, int]:
    """How many of each thing an .are file has, by patterns alone."""

    def part(name: str) -> str:
        found = re.search(r"(?ms)^#%s\b(.*?)(?=^#[A-Z$])" % name, text)
        return str(found[1]) if found else ""

    vnums = r"(?m)^#[1-9]\d*\s*$"
    counts = {
        name: len(re.findall(vnums, part(section)))
        for name, section in (("rooms", "ROOMDATA"), ("mobiles", "MOBDATA"), ("objects", "OBJDATA"))
    }
    counts["resets"] = len(re.findall(r"(?m)^[MOPGEDR] ", part("RESETS")))
    counts["shops"] = len(re.findall(r"(?m)^[1-9]\d*(?: +-?\d+){9}", part("SHOPS")))
    counts["specials"] = len(re.findall(r"(?m)^M ", part("SPECIALS")))
    counts["progs"] = len(re.findall(r"(?m)^[IMR] +\d", part("IMPROGS")))
    counts["helps"] = (
        len(
            re.findall(
                r"(?m)^-?\d+ [^~$][^~]*~",
                re.sub(r"(?s)~[^~]*~", lambda m: "~" + "\n" * m[0].count("\n") + "~", part("HELPS")),
            )
        )
        if part("HELPS")
        else 0
    )
    return counts


def _counts(found: Area) -> dict[str, int]:
    counts = {
        field: len(getattr(found, field))
        for field in ("rooms", "mobiles", "objects", "resets", "shops", "specials", "helps")
    }
    return {**counts, "progs": sum(len(one) for one in found.progs.values())}


def main(argv: list[str] | None = None) -> int:
    """Command line: convert KBK's .are files into area folders, or with --check only compare counts. Gives 1 if
    any area was not converted or a count differs, else 0.
    """
    parser = argparse.ArgumentParser(description="Turn KBK's .are files into area folders.")
    parser.add_argument("--check", action="store_true", help="convert all in memory and compare counts with the source")
    parser.add_argument("source", help="KBK's area folder; only read")
    parser.add_argument("new", nargs="?", help="where the area folders go")
    parser.add_argument(
        "areas", nargs="*", help="the areas to convert (default: all of area.lst, and area_fixes.json's)"
    )
    args = parser.parse_args(argv)
    if not args.check and not args.new:
        parser.error("where to?")
    materials = read_materials(args.source)
    fixes = read_fixes()
    names = area_names(args.source) + [name for name in fixes["areas"] if name not in area_names(args.source)]
    used: list[dict[str, Any]] = []
    wrong = 0
    total: dict[str, int] = {}
    helps: list[HelpRow] = []
    socials: list[SocialRow] = []
    for index, name in enumerate(names):
        if args.areas and name not in args.areas:
            continue
        try:
            found = read_file(args.source, name, index, materials)
            used += apply_fixes(found, fixes["exits"])
        except ValueError as exc:
            print("NOT CONVERTED %s: %s" % (name, exc), file=sys.stderr)
            wrong += 1
            continue
        helps += found.helps
        socials += found.socials
        counts = _counts(found)
        for kind, count in counts.items():
            total[kind] = total.get(kind, 0) + count
        if args.check:
            with open(os.path.join(args.source, name + ".are"), encoding="latin-1", newline="") as fp:
                want = count_source(fp.read())
            for kind, count in want.items():
                if counts[kind] != count:
                    print("%s: %d %s, and the source has %d" % (name, counts[kind], kind, count), file=sys.stderr)
                    wrong += 1
        elif found.area:
            save(found, os.path.join(args.new, name))
    if not args.areas:
        for fix in fixes["exits"]:
            if fix not in used:
                print(
                    "NOT USED: the fix of room %d %s: no area has the room" % (fix["room"], fix["exit"]),
                    file=sys.stderr,
                )
                wrong += 1
    if not args.check:
        if helps:
            helps = with_help_fixes(with_login_screen(helps, login_screen(args.source)), fixes["helps"])
        for file, rows in (("helps", helps), ("socials", socials)):
            if rows:
                os.makedirs(os.path.join(args.new, "_global"), exist_ok=True)
                area_files.save(os.path.join(args.new, "_global", file + ".json"), rows)
    print(", ".join("%s %d" % one for one in total.items()))
    return 1 if wrong else 0


if __name__ == "__main__":
    raise SystemExit(main())
