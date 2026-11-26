"""Shared steps for the world census (parity wave 4, Task 9).

Not a scenario itself (no ``steps``). The census scenarios
(``census_rooms_*``, ``census_mobs_*``, ``census_objs_*``) call it.

The world comes from the stock area files that the stock server boots
(``.superpowers/stock_c/area``, git-ignored), read in ``area.lst`` order.
Stock is the authority, so the census visits exactly what stock loads.

Stock has no ``rstat``, ``mstat``, ``ostat``, ``mload`` or ``oload`` in its
command table (interp.c): it reaches them through ``stat room``, ``stat
mob``, ``stat obj``, ``load mob`` and ``load obj`` (act_wiz.c do_stat and
do_load). The census types those, so both servers run the same command.

The imp turns on ``holylight`` first, so it sees dark rooms and invisible
or hidden mobs and objects (handler.c can_see, can_see_obj): the census
then shows everything a room holds.

Mobs and objects are made one at a time in a scratch room: room 1, "The
Void" (limbo.are). It has no exits (no mob can wander out), it is
NO_MOB (none wanders in), and no reset puts anything there.
"""

from __future__ import annotations

import pathlib
import re
from typing import TYPE_CHECKING, cast

from tools.stock_c import run as stock_run

if TYPE_CHECKING:
    from collections.abc import Collection, Iterator

    from tools.difftest.scenario import Session

AREA_DIR = stock_run.BUILD / "area"
SCRATCH_ROOM = 1
IMP = "Harnessimp"

ITEM_TAKE = "A"  # merc.h ITEM_TAKE (A), the first wear flag
ITEM_NOPURGE = "O"  # merc.h ITEM_NOPURGE (O), an extra flag
ACT_NOPURGE = "V"  # merc.h ACT_NOPURGE (V), a mob act flag

# The imp's own gear: do_outfit (act_wiz.c 239-290) wears the school
# banner, vest, sword (the census imp's weapon) and shield, and the nanny
# gives a map (comm.c, OBJ_VNUM_MAP). do_look checks carried objects
# before the room's extra descriptions (act_info.c 1116-1186), so the
# banner's and the map's own texts would hide a room's "banner" and
# "midgaard".
IMP_GEAR = ("banner", "vest", "sword", "shield")


class Area:
    file: str
    rooms: list[int]
    mobs: list[tuple[int, str]]
    objs: list[tuple[int, str, bool, bool]]
    mob_names: dict[int, str]
    mob_nopurge: set[int]
    obj_names: dict[int, str]
    obj_types: dict[int, str]
    shops: set[int]
    room_mobs: dict[int, list[int]]
    room_objs: dict[int, list[int]]
    put_into: set[int]
    room_eds: dict[int, list[str]]
    obj_eds: dict[int, list[str]]

    def __init__(self, file: str) -> None:
        self.file = file
        self.rooms = []  # vnums, in file order
        self.mobs = []  # (vnum, first keyword)
        self.objs = []  # (vnum, first keyword, takeable, nopurge)
        self.mob_names = {}  # vnum -> keyword list
        self.mob_nopurge = set()  # mob vnums with ACT_NOPURGE
        self.obj_names = {}  # vnum -> keyword list
        self.obj_types = {}  # vnum -> item type word
        self.shops = set()  # keeper mob vnums
        self.room_mobs = {}  # room vnum -> mob vnums of its 'M' resets, in order
        self.room_objs = {}  # room vnum -> obj vnums of its 'O' resets, in order
        self.put_into = set()  # obj vnums that a 'P' reset puts something in
        self.room_eds = {}  # room vnum -> extra-description keyword lists, file order
        self.obj_eds = {}  # obj vnum -> extra-description keyword lists, file order


def _sections(text: str) -> Iterator[tuple[str, str]]:
    """(section name, body) for each #SECTION of an area file."""
    marks = list(re.finditer(r"^#([A-Z]+)\b", text, re.M))
    for i, mark in enumerate(marks):
        end = marks[i + 1].start() if i + 1 < len(marks) else len(text)
        yield cast("str", mark.group(1)), text[mark.end() : end]  # group 1 always takes part in the match


def _entries(body: str) -> Iterator[tuple[int, str]]:
    """(vnum, text after the vnum line) for each #<vnum> entry; #0 ends."""
    marks = list(re.finditer(r"^#(\d+)\s*$", body, re.M))
    for i, mark in enumerate(marks):
        vnum = int(mark.group(1))
        if vnum == 0:
            break
        end = marks[i + 1].start() if i + 1 < len(marks) else len(body)
        yield vnum, body[mark.end() : end].lstrip("\n")


def _strings(entry: str, n: int) -> tuple[list[str], str]:
    """The first n ~-terminated strings of an entry, and the rest."""
    out = []
    rest = entry
    for _ in range(n):
        value, _, rest = rest.partition("~")
        out.append(value.strip())
    return out, rest


class _Reader:
    """Just enough of stock's fread_letter / fread_word / fread_string
    (db.c) to walk a room entry's blocks."""

    text: str
    at: int

    def __init__(self, text: str) -> None:
        self.text = text
        self.at = 0

    def _skip(self) -> None:
        while self.at < len(self.text) and self.text[self.at].isspace():
            self.at += 1

    def letter(self) -> str:
        self._skip()
        if self.at >= len(self.text):
            return ""
        self.at += 1
        return self.text[self.at - 1]

    def word(self) -> str:
        self._skip()
        start = self.at
        while self.at < len(self.text) and not self.text[self.at].isspace():
            self.at += 1
        return self.text[start : self.at]

    def string(self) -> str:
        self._skip()
        end = self.text.index("~", self.at)
        value = self.text[self.at : end]
        self.at = end + 1
        return value


def _room_eds(entry: str) -> list[str]:
    """The 'E' blocks of a room entry (db.c load_rooms 944-1003): name~,
    description~, three numbers, then letters until 'S'. Each 'E' block
    is keyword~ description~."""
    reader = _Reader(entry)
    reader.string()
    reader.string()
    for _ in range(3):
        reader.word()
    eds = []
    while True:
        letter = reader.letter()
        if letter in ("S", ""):
            return eds
        if letter in "HM":
            reader.word()
        elif letter in "CO":
            reader.string()
        elif letter == "D":
            reader.word()
            reader.string()
            reader.string()
            for _ in range(3):
                reader.word()
        elif letter == "E":
            eds.append(reader.string())
            reader.string()
        else:
            raise ValueError("room entry: unknown block %r" % letter)


def _obj_eds(rest: str) -> list[str]:
    """The 'E' blocks of an object entry, after its four strings (db2.c
    load_objects 452-525): the numeric lines, 'A' and 'F' lines, and
    'E' blocks of keyword~ description~."""
    reader = _Reader(rest)
    eds = []
    while True:
        line_start = reader.text.find("\n", reader.at)
        if line_start < 0:
            return eds
        reader.at = line_start + 1
        if reader.text[reader.at : reader.at + 1] == "E" and reader.text[reader.at + 1 : reader.at + 2] in ("\n", " "):
            reader.at += 1
            eds.append(reader.string())
            reader.string()


def ed_keyword(keywords: list[str], index: int) -> str:
    """A word that `look` resolves to extra description ``index`` of
    ``keywords`` (keyword lists in file order). Stock puts each 'E' block
    at the head of the list (db.c 983-984, db2.c 521-522), so
    get_extra_descr (handler.c) tries the LAST one in the file first, and
    is_name matches a word as a prefix of a keyword. So take the first
    word of this block that no later block's keyword starts with."""
    words = keywords[index].split()
    later = [w.lower() for kw in keywords[index + 1 :] for w in kw.split()]
    for word in words:
        if not any(other.startswith(word.lower()) for other in later):
            return word
    return words[0] if words else ""


def look_arg(word: str) -> str:
    """The `look` argument that reaches keyword ``word``. do_look reads
    "<n>.<name>" with number_argument (interp.c 663-683), which splits at
    the FIRST dot, so a keyword with a dot in it ("4.picture", room 9501)
    needs "1." in front."""
    return "1." + word if "." in word else word


def shadows(names: str, words: Collection[str]) -> bool:
    """True when `look <word>` for one of ``words`` would pick a mob with
    these names before the room's text: get_char_room uses is_name, which
    matches a word as a prefix of a name (handler.c)."""
    names = [n.lower() for n in names.split()]  # ty: ignore[invalid-assignment] rebinds the str parameter to its word list; no runtime change
    return any(name.startswith(word.lower()) for word in words for name in names)


def first_word(names: str) -> str:
    words = names.split()
    return words[0] if words else ""


def room_keyword(names: str) -> str:
    """A keyword that picks this mob or object in a room: stock's old
    area files start many name lists with "oldstyle", which most of them
    share, so take the next word there."""
    words = [w for w in names.split() if w.lower() != "oldstyle"]
    return words[0] if words else first_word(names)


def _resets(area: Area, body: str) -> None:
    """db.c load_resets: a letter, if_flag, arg1, arg2, arg3 (and arg4)."""
    for line in body.splitlines():
        fields = line.split("*", 1)[0].split()
        if len(fields) < 4 or fields[0] not in "MOPGED":
            continue
        try:
            arg1, arg3 = int(fields[2]), int(fields[4]) if len(fields) > 4 else 0
        except ValueError:
            continue
        if fields[0] == "M":
            area.room_mobs.setdefault(arg3, []).append(arg1)
        elif fields[0] == "O":
            area.room_objs.setdefault(arg3, []).append(arg1)
        elif fields[0] == "P":
            area.put_into.add(arg3)


def load_areas(area_dir: pathlib.Path = AREA_DIR) -> list[Area]:
    """Every area in area.lst order, with its rooms, mobs and objects."""
    area_dir = pathlib.Path(area_dir)
    areas = []
    for name in (area_dir / "area.lst").read_text().split():
        if name == "$":
            break
        area = Area(name)
        text = (area_dir / name).read_text(encoding="latin-1")
        for section, body in _sections(text):
            if section == "ROOMS":
                for vnum, entry in _entries(body):
                    area.rooms.append(vnum)
                    eds = _room_eds(entry)
                    if eds:
                        area.room_eds[vnum] = eds
            elif section == "MOBILES":
                for vnum, entry in _entries(body):
                    (names, _short, _long, _desc, _race), rest = _strings(entry, 5)
                    area.mobs.append((vnum, first_word(names)))
                    area.mob_names[vnum] = names
                    # db2.c load_mobiles: the act flags come first after race
                    act = rest.split()[0] if rest.split() else ""
                    if ACT_NOPURGE in act:
                        area.mob_nopurge.add(vnum)
            elif section == "OBJECTS":
                for vnum, entry in _entries(body):
                    (names, _short, _long, _material), rest = _strings(entry, 4)
                    # db.c load_objects: item_type extra_flags wear_flags
                    fields = rest.split()
                    extra = fields[1] if len(fields) > 1 else ""
                    wear = fields[2] if len(fields) > 2 else ""
                    area.objs.append((vnum, first_word(names), ITEM_TAKE in wear, ITEM_NOPURGE in extra))
                    area.obj_names[vnum] = names
                    area.obj_types[vnum] = fields[0] if fields else ""
                    eds = _obj_eds(rest)
                    if eds:
                        area.obj_eds[vnum] = eds
            elif section == "RESETS":
                _resets(area, body)
            elif section == "SHOPS":
                # db.c load_shops: the keeper vnum first on each line; 0 ends.
                for line in body.splitlines():
                    fields = line.split("*", 1)[0].split()
                    if fields and fields[0].isdigit() and int(fields[0]):
                        area.shops.add(int(fields[0]))
        areas.append(area)
    return areas


def area_seed(index: int) -> int:
    """A fixed seed for each area, so a reseed re-aligns the RNG."""
    return 9000 + index


def setup(s: Session, seed: int) -> None:
    """The census imp: made the stock way, with holy light on."""
    s.make_imp(IMP)
    s.seed(seed)
    s.rngcheck()
    s.cmd(IMP, "holylight")


def rooms(s: Session, files: Collection[str]) -> None:
    """For each listed area: reseed, then every room in file order:
    goto, look, exits, stat room.

    Then the room's resets, as far as a look shows them: for each mob an
    'M' reset puts in the room, `look <mob>` (its 'E' equipment, act_info.c
    show_char_to_char_1) and `stat mob <mob>` (its rolled stats, and its
    'G' carry count and weight); in a shop keeper's room, `list` (its 'G'
    wares); and `look in <obj>` for each 'O' object here that a 'P' reset
    fills, or that is a container. A mob that has wandered off gives the
    same "not here" line on both servers."""
    areas = load_areas()
    mob_names, obj_names, obj_types, shops, put_into = {}, {}, {}, set(), set()
    room_mobs, room_objs = {}, {}  # a reset may fill a room of another area
    for area in areas:
        mob_names.update(area.mob_names)
        obj_names.update(area.obj_names)
        obj_types.update(area.obj_types)
        shops |= area.shops
        put_into |= area.put_into
        for room, vnums in area.room_mobs.items():
            room_mobs.setdefault(room, []).extend(vnums)
        for room, vnums in area.room_objs.items():
            room_objs.setdefault(room, []).extend(vnums)
    for index, area in enumerate(areas):
        if area.file not in files or not area.rooms:
            continue
        s.seed(area_seed(index))
        for vnum in area.rooms:
            s.cmd(IMP, "goto %d" % vnum)
            s.cmd(IMP, "look")
            s.cmd(IMP, "exits")
            s.cmd(IMP, "stat room")
            seen = set()
            for mob in room_mobs.get(vnum, []):
                keyword = room_keyword(mob_names.get(mob, ""))
                if not keyword or keyword in seen:
                    continue
                seen.add(keyword)
                s.cmd(IMP, "look %s" % keyword)
                s.cmd(IMP, "stat mob %s" % keyword)
            if any(mob in shops for mob in room_mobs.get(vnum, [])):
                s.cmd(IMP, "list")
            seen = set()
            for obj in room_objs.get(vnum, []):
                keyword = room_keyword(obj_names.get(obj, ""))
                if keyword and keyword not in seen and (obj in put_into or obj_types.get(obj) == "container"):
                    seen.add(keyword)
                    s.cmd(IMP, "look in %s" % keyword)
        s.rngcheck()


def mobs(s: Session, files: Collection[str]) -> None:
    """For each mob index of the listed areas, in the scratch room:
    reseed, load mob, rngcheck, stat mob, purge it by name (a plain purge spares
    ACT_NOPURGE mobs, act_wiz.c 2560-2564)."""
    s.cmd(IMP, "goto %d" % SCRATCH_ROOM)
    for index, area in enumerate(load_areas()):
        if area.file not in files:
            continue
        for vnum, keyword in area.mobs:
            s.seed(vnum)
            s.cmd(IMP, "load mob %d" % vnum)
            s.rngcheck()  # create_mobile's draws, for this index alone
            s.cmd(IMP, "stat mob %s" % keyword)
            s.cmd(IMP, "purge %s" % keyword)


def objs(s: Session, files: Collection[str]) -> None:
    """For each object index of the listed areas, in the scratch room:
    reseed, load obj, rngcheck, stat obj, then clear it away. A takeable object
    goes to the imp's inventory (act_wiz.c do_oload), so the imp drops it
    first; a plain purge then extracts it. ITEM_NOPURGE objects stay."""
    s.cmd(IMP, "goto %d" % SCRATCH_ROOM)
    for index, area in enumerate(load_areas()):
        if area.file not in files:
            continue
        for vnum, keyword, takeable, nopurge in area.objs:
            s.seed(vnum)
            s.cmd(IMP, "load obj %d" % vnum)
            s.rngcheck()  # create_object's draws, for this index alone
            s.cmd(IMP, "stat obj %s" % keyword)
            if takeable and not nopurge:
                s.cmd(IMP, "drop %s" % keyword)
            if not nopurge:
                s.cmd(IMP, "purge")


# --- descriptions (fix round 1, finding M1) ------------------------------------
#
# stat room and stat obj print only the keywords of each extra description,
# and stat mob prints no description at all. These passes make every one
# of those texts appear: `look <keyword>` (act_info.c do_look 1199-1310:
# a character, then carried and room objects' extra descriptions, then the
# room's) and `look <mob>` (show_char_to_char_1, its description).


def strip_imp(s: Session) -> None:
    """In the scratch room: the imp takes off its gear and drops it with
    its map, and a purge removes them, so it carries nothing."""
    s.cmd(IMP, "goto %d" % SCRATCH_ROOM)
    for keyword in IMP_GEAR:
        s.cmd(IMP, "remove %s" % keyword)
    s.cmd(IMP, "drop all")
    s.cmd(IMP, "purge")


def room_descs(s: Session, files: Collection[str]) -> None:
    """For each listed area: reseed, then for each room with extra
    descriptions: goto, purge, and `look <keyword>` for each of them.

    do_look shows a mob, then a carried or room object, before the room's
    own extra descriptions (act_info.c 1110-1186). So the imp carries
    nothing (strip_imp), a plain purge clears the room's mobs and objects,
    and an ACT_NOPURGE mob that a reset puts in the room (a plain purge
    spares it, act_wiz.c 2560-2564) is purged by name when its name would
    catch one of the looks (shadows). ITEM_NOPURGE objects stay."""
    areas = load_areas()
    mob_names, nopurge, room_mobs = {}, set(), {}
    for area in areas:
        mob_names.update(area.mob_names)
        nopurge |= area.mob_nopurge
        for room, vnums in area.room_mobs.items():
            room_mobs.setdefault(room, []).extend(vnums)
    strip_imp(s)
    for index, area in enumerate(areas):
        if area.file not in files or not area.room_eds:
            continue
        s.seed(area_seed(index))
        for vnum in area.rooms:
            eds = area.room_eds.get(vnum)
            if not eds:
                continue
            s.cmd(IMP, "goto %d" % vnum)
            s.cmd(IMP, "purge")
            words = [ed_keyword(eds, i) for i in range(len(eds))]
            for mob in dict.fromkeys(room_mobs.get(vnum, [])):
                if mob in nopurge and shadows(mob_names[mob], words):
                    s.cmd(IMP, "purge %s" % room_keyword(mob_names[mob]))
            for word in words:
                s.cmd(IMP, "look %s" % look_arg(word))
        s.rngcheck()


def obj_descs(s: Session, files: Collection[str]) -> None:
    """For each listed area: reseed, then for each object index with extra
    descriptions, in the scratch room: load obj, `look <keyword>` for each
    extra description, then drop (if takeable) and purge, as objs()."""
    s.cmd(IMP, "goto %d" % SCRATCH_ROOM)
    for index, area in enumerate(load_areas()):
        if area.file not in files or not area.obj_eds:
            continue
        s.seed(area_seed(index))
        for vnum, keyword, takeable, nopurge in area.objs:
            eds = area.obj_eds.get(vnum)
            if not eds:
                continue
            s.cmd(IMP, "load obj %d" % vnum)
            for i in range(len(eds)):
                s.cmd(IMP, "look %s" % look_arg(ed_keyword(eds, i)))
            if takeable and not nopurge:
                s.cmd(IMP, "drop %s" % keyword)
            if not nopurge:
                s.cmd(IMP, "purge")
        s.rngcheck()


def mob_descs(s: Session, files: Collection[str]) -> None:
    """For each listed area: reseed, then for each mob index, in the
    scratch room: load mob, `look <mob>` (its description, condition and
    equipment), purge it by name."""
    s.cmd(IMP, "goto %d" % SCRATCH_ROOM)
    for index, area in enumerate(load_areas()):
        if area.file not in files or not area.mobs:
            continue
        s.seed(area_seed(index))
        for vnum, keyword in area.mobs:
            s.cmd(IMP, "load mob %d" % vnum)
            s.cmd(IMP, "look %s" % keyword)
            s.cmd(IMP, "purge %s" % keyword)
        s.rngcheck()
