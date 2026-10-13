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
    """vnum -> (sector, {dir: (locks, to)}, room flag letters) from the
    stock area files."""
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
                flags = _shops._flag_letters(reader.word())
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
                rooms[vnum] = (sector, exits, flags)
    return rooms


@needs_areas
def test_the_sector_moves_are_doorless_exits_one_per_sector_pair():
    rooms = _rooms()
    dirs = ("north", "east", "south", "west", "up", "down")
    pairs = set()
    for room, direction in doors_moves.SECTOR_MOVES:
        sector, exits, _flags = rooms[room]
        locks, to = exits[dirs.index(direction)]
        assert locks == 0, (room, direction)
        pairs.add((sector, rooms[to][0]))
    assert len(pairs) == len(doors_moves.SECTOR_MOVES)


# merc.h room flags a mortal cannot walk into, or that stop a move by
# themselves: PRIVATE (J), SOLITARY (L), IMP_ONLY (O), GODS_ONLY (P),
# HEROES_ONLY (Q), NEWBIES_ONLY (R), NOWHERE (T).
_CLOSED_ROOM = set("JLOPQRT")


@needs_areas
def test_the_sector_moves_cover_every_pair_the_stock_world_links():
    """Every (from sector, to sector) pair a doorless exit links between
    two rooms a mortal can walk, sector -1 aside (SECTOR_MINUS_ONE)."""
    rooms = _rooms()
    linked = set()
    for sector, exits, flags in rooms.values():
        for locks, to in exits.values():
            if locks or to not in rooms or sector < 0 or rooms[to][0] < 0:
                continue
            if _CLOSED_ROOM & set(flags) or _CLOSED_ROOM & set(rooms[to][2]):
                continue
            linked.add((sector, rooms[to][0]))
    dirs = ("north", "east", "south", "west", "up", "down")
    covered = {
        (rooms[room][0], rooms[rooms[room][1][dirs.index(direction)][1]][0])
        for room, direction in doors_moves.SECTOR_MOVES
    }
    assert covered == linked
    assert len(covered) == 70
    noswim = {
        (rooms[room][0], rooms[rooms[room][1][dirs.index(direction)][1]][0])
        for room, direction in doors_moves.NOSWIM_MOVES
    }
    assert noswim == {pair for pair in linked if 7 in pair}


@needs_areas
def test_every_kit_object_can_be_sold():
    """do_sell stops at "You can't let go of it." for a NODROP object
    (can_drop_obj) and at "looks uninterested" for a price of 0 (get_cost),
    so neither would reach get_cost's type match."""
    objs = _shops.load_objs()
    for item_type, (vnum, keyword) in shops.KIT.items():
        info = objs[vnum]
        assert info.cost > 0, (item_type, vnum)
        assert _shops.ITEM_NODROP not in info.extra, (item_type, vnum)
        assert "A" in info.wear, (item_type, vnum)  # ITEM_TAKE: the imp's load gives it to the imp
        assert keyword in info.names.split(), (item_type, vnum)


@needs_areas
def test_each_shop_buys_only_wares_its_list_shows():
    found, obj_names = _shops.load_shops()
    objs = _shops.load_objs()
    for shop in found:
        for vnum in shop.sale_wares:
            assert objs[vnum].cost * shop.profit_buy // 100 > 0
        rest = [v for v in shop.wares if v not in shop.sale_wares]
        for vnum in rest:
            assert objs[vnum].cost * shop.profit_buy // 100 <= 0 or _shops.ITEM_INVIS in objs[vnum].extra
    by_keeper = {shop.keeper: shop for shop in found}
    assert 5219 not in by_keeper[5311].sale_wares  # George's venison costs 0
    assert by_keeper[306].sale_wares == [3030]  # Luxan: the wild flowers cost 0
