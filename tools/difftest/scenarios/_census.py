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

import pathlib
import re

from tools.difftest import allowlist
from tools.stock_c import run as stock_run

AREA_DIR = stock_run.BUILD / "area"
SCRATCH_ROOM = 1
IMP = "Harnessimp"

ITEM_TAKE = "A"  # merc.h ITEM_TAKE (A), the first wear flag
ITEM_NOPURGE = "O"  # merc.h ITEM_NOPURGE (O), an extra flag


# Census hunks that a Global Constraints ruling covers. They live here,
# with the census, and join the runner's list when a census scenario
# starts (setup calls register_allows; the runner analyzes the run with
# allowlist.ALLOWS after the scenario's steps).
_OSTAT_BARE_LF = r"Adds (?:[a-z_ ]+ affect|[a-z_ ]+ weapon flags|[a-z_ ]+ object flag|immunity to [a-z_ ]+)\."
ALLOWS = [
    allowlist.Allow(
        "census_objs_*",
        [_OSTAT_BARE_LF],
        [_OSTAT_BARE_LF + "⏎LF"],
        "PORT-DESIGN. Stock do_ostat ends four of its affect lines with a bare \\n (act_wiz.c 1448-1460 and "
        "1491-1499: Adds <bit> affect, Adds <bits> weapon flags, Adds <bits> object flag, Adds immunity to <bits>). "
        'The ruling on line ends: "(for example act_wiz.c 1448-1499) is not copied".',
        kind="changed",
    ),
]


def register_allows():
    """Add the census Allows to the runner's list (once)."""
    for allow in ALLOWS:
        if allow not in allowlist.ALLOWS:
            allowlist.ALLOWS.append(allow)


class Area:
    def __init__(self, file):
        self.file = file
        self.rooms = []  # vnums, in file order
        self.mobs = []  # (vnum, first keyword)
        self.objs = []  # (vnum, first keyword, takeable, nopurge)
        self.mob_names = {}  # vnum -> keyword list
        self.obj_names = {}  # vnum -> keyword list
        self.obj_types = {}  # vnum -> item type word
        self.shops = set()  # keeper mob vnums
        self.room_mobs = {}  # room vnum -> mob vnums of its 'M' resets, in order
        self.room_objs = {}  # room vnum -> obj vnums of its 'O' resets, in order
        self.put_into = set()  # obj vnums that a 'P' reset puts something in


def _sections(text):
    """(section name, body) for each #SECTION of an area file."""
    marks = list(re.finditer(r"^#([A-Z]+)\b", text, re.M))
    for i, mark in enumerate(marks):
        end = marks[i + 1].start() if i + 1 < len(marks) else len(text)
        yield mark.group(1), text[mark.end() : end]


def _entries(body):
    """(vnum, text after the vnum line) for each #<vnum> entry; #0 ends."""
    marks = list(re.finditer(r"^#(\d+)\s*$", body, re.M))
    for i, mark in enumerate(marks):
        vnum = int(mark.group(1))
        if vnum == 0:
            break
        end = marks[i + 1].start() if i + 1 < len(marks) else len(body)
        yield vnum, body[mark.end() : end].lstrip("\n")


def _strings(entry, n):
    """The first n ~-terminated strings of an entry, and the rest."""
    out = []
    rest = entry
    for _ in range(n):
        value, _, rest = rest.partition("~")
        out.append(value.strip())
    return out, rest


def first_word(names):
    words = names.split()
    return words[0] if words else ""


def room_keyword(names):
    """A keyword that picks this mob or object in a room: stock's old
    area files start many name lists with "oldstyle", which most of them
    share, so take the next word there."""
    words = [w for w in names.split() if w.lower() != "oldstyle"]
    return words[0] if words else first_word(names)


def _resets(area, body):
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


def load_areas(area_dir=AREA_DIR):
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
                area.rooms = [vnum for vnum, _ in _entries(body)]
            elif section == "MOBILES":
                for vnum, entry in _entries(body):
                    (names,), _ = _strings(entry, 1)
                    area.mobs.append((vnum, first_word(names)))
                    area.mob_names[vnum] = names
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


def area_seed(index):
    """A fixed seed for each area, so a reseed re-aligns the RNG."""
    return 9000 + index


def setup(s, seed):
    """The census imp: made the stock way, with holy light on."""
    register_allows()
    s.make_imp(IMP)
    s.seed(seed)
    s.rngcheck()
    s.cmd(IMP, "holylight")


def rooms(s, files):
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


def mobs(s, files):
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


def objs(s, files):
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
