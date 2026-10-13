"""The object, shop, door, movement, follower and decay sweeps
(tools/difftest/scenarios/_shops.py, shops.py, objects.py,
doors_moves.py, followers.py and decay.py; parity wave 4, Task 15).

Pure Python: a recording session stands in for the two servers. The
checks that read the stock area files skip when the git-ignored stock
build is not there."""

import pytest

from tools.difftest.scenarios import _census, _shops, decay, doors_moves, followers, objects, shops

AREA_LST = _census.AREA_DIR / "area.lst"
needs_areas = pytest.mark.skipif(not AREA_LST.is_file(), reason="stock C build (area files) not present")

# Commands that set a wait state in stock (act_move.c move_char 188,
# do_pick 755, do_recall 1441; act_obj.c do_brandish 1978, do_zap 2089;
# act_comm.c do_save 1456, do_order 1686; magic.c do_cast).
LAG_WORDS = {
    "north",
    "south",
    "east",
    "west",
    "up",
    "down",
    "pick",
    "recall",
    "/",
    "brandish",
    "zap",
    "save",
    "order",
    "cast",
}

# merc.h ITEM_* numbers -> the type word of a new-format area file.
ITEM_WORDS = {
    1: "light",
    2: "scroll",
    3: "wand",
    4: "staff",
    5: "weapon",
    8: "treasure",
    9: "armor",
    10: "potion",
    11: "clothing",
    12: "furniture",
    13: "trash",
    15: "container",
    17: "drink",
    19: "food",
    22: "boat",
    30: "warp_stone",
    32: "gem",
    33: "jewelry",
}


class _Step:
    outputs = {}


class Recorder:
    def __init__(self):
        self.calls = []

    def make_imp(self, name):
        self.calls.append(("make_imp", name))

    def login(self, name, answers=()):
        self.calls.append(("login", name))

    def cmd(self, who, line):
        self.calls.append(("cmd", who, line))
        return _Step()

    def wait_out(self, who):
        self.calls.append(("wait", who))

    def step(self, n=1):
        self.calls.append(("step", n))

    def seed(self, n):
        self.calls.append(("seed", n))

    def rngcheck(self):
        self.calls.append(("rng",))


def _record(module):
    rec = Recorder()
    module.steps(rec)
    return rec.calls


def _scenarios():
    out = [objects, doors_moves, followers, decay]
    if AREA_LST.is_file():
        out.append(shops)  # shops.steps reads the shop list from the area files
    return out


@pytest.mark.parametrize("module", _scenarios(), ids=lambda m: m.__name__.rsplit(".", 1)[-1])
def test_every_lagging_command_is_waited_out(module):
    """Global Constraints, "Sweep scenarios wait out lag": the call right
    after a command that sets a wait state is that player's wait_out."""
    calls = _record(module)
    for index, call in enumerate(calls):
        if call[0] != "cmd" or call[2].split(" ", 1)[0] not in LAG_WORDS:
            continue
        who = call[1]
        assert calls[index + 1] == ("wait", who), (index, call, calls[index + 1])


@pytest.mark.parametrize("module", _scenarios(), ids=lambda m: m.__name__.rsplit(".", 1)[-1])
def test_each_scenario_seeds_after_its_logins_and_checks_the_rng(module):
    calls = _record(module)
    kinds = [call[0] for call in calls]
    first_seed = kinds.index("seed")
    # Diff Protocol step 1: the imp first, then the mortals, then the seed.
    assert kinds.index("make_imp") < kinds.index("login") < first_seed
    assert kinds.count("seed") >= 5
    assert kinds.count("rng") >= kinds.count("seed") // 4


@needs_areas
def test_every_stock_shop_is_found_with_its_room():
    found, obj_names = _shops.load_shops()
    assert len(found) == 62  # the #SHOPS lines of the stock area files
    for shop in found:
        assert shop.room is not None, shop
        assert shop.keyword, shop
        assert shop.keeper in shop.room_mobs
    hours = {shop.keeper for shop in found if (shop.open_hour, shop.close_hour) != (0, 23)}
    assert hours == set(shops.HOURS_SHOPS)


@needs_areas
def test_every_shop_gets_a_full_block():
    calls = _record(shops)
    found, _ = _shops.load_shops()
    rooms = [c[2] for c in calls if c[0] == "cmd" and c[1] == shops.IMP and c[2].startswith("transfer Shopper ")]
    for shop in found:
        assert "transfer Shopper %d" % shop.room in rooms
    lists = [c for c in calls if c == ("cmd", shops.SHOPPER, "list")]
    assert len(lists) >= 2 * len(found)


@needs_areas
def test_the_kit_objects_have_the_item_types_they_stand_for():
    types = {}
    for area in _census.load_areas():
        types.update(area.obj_types)
    for item_type, (vnum, _keyword) in shops.KIT.items():
        assert types[vnum] == ITEM_WORDS[item_type], (item_type, vnum)


def _rooms():
    """vnum -> (sector, {dir: (locks, to)}) from the stock area files."""
    rooms = {}
    for name in AREA_LST.read_text().split():
        if name == "$":
            break
        text = (_census.AREA_DIR / name).read_text(encoding="latin-1")
        for section, body in _census._sections(text):
            if section != "ROOMS":
                continue
            for vnum, entry in _census._entries(body):
                reader = _census._Reader(entry)
                reader.string()
                reader.string()
                reader.word()
                reader.word()
                sector = int(reader.word())
                exits = {}
                while True:
                    letter = reader.letter()
                    if letter in ("S", ""):
                        break
                    if letter in "HM":
                        reader.word()
                    elif letter in "CO":
                        reader.string()
                    elif letter == "D":
                        door = int(reader.word())
                        reader.string()
                        reader.string()
                        locks, _key, to = int(reader.word()), reader.word(), int(reader.word())
                        exits[door] = (locks, to)
                    elif letter == "E":
                        reader.string()
                        reader.string()
                rooms[vnum] = (sector, exits)
    return rooms


@needs_areas
def test_the_sector_moves_are_doorless_exits_one_per_sector_pair():
    rooms = _rooms()
    dirs = ("north", "east", "south", "west", "up", "down")
    pairs = set()
    for room, direction in doors_moves.SECTOR_MOVES:
        sector, exits = rooms[room]
        locks, to = exits[dirs.index(direction)]
        assert locks == 0, (room, direction)
        pairs.add((sector, rooms[to][0]))
    assert len(pairs) == len(doors_moves.SECTOR_MOVES)
