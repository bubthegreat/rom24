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

    def cmd(self, who, line, label=None):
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


# --- Wave 4 parked minors 11 and 12: the ware keywords and the gold --------
#
# Stock finds a ware by number_argument ("N.word": the Nth match, 1 when
# there is no dot) and is_name (one word: a prefix of a name, any case). It
# walks a list newest first: obj_to_char puts each new object at the head,
# so a keeper carries its G wares in the reverse of their reset order.
# get_obj_keeper counts a run of twins once (act_obj.c 2420-2448);
# get_obj_carry counts every object (handler.c).


def _stock_find(arg, carrying, obj_names, skip_twins):
    """The vnum that stock's object lookup returns for arg in carrying (a
    list of vnums, newest first), or None."""
    number, word = 1, arg
    if "." in arg:
        head, word = arg.split(".", 1)
        number = int(head)
    count, prev = 0, None
    for vnum in carrying:
        if skip_twins and vnum == prev:
            continue
        prev = vnum
        if any(name.lower().startswith(word.lower()) for name in obj_names.get(vnum, "").split()):
            count += 1
            if count == number:
                return vnum
    return None


def _block_starts(calls, room):
    """Where each shop_block for the shop in room starts: the shopper's
    transfer right after its gold and silver are set."""
    transfer = ("cmd", shops.IMP, "transfer %s %d" % (shops.SHOPPER, room))
    silver = ("cmd", shops.IMP, "set char %s silver 0" % shops.SHOPPER)
    return [i for i, call in enumerate(calls) if call == transfer and calls[i - 1] == silver]


NAMES = {1: "jerkin leather", 2: "jerkin hard leather", 3: "cap leather", 4: "cap"}


def test_a_unique_word_names_an_object_with_no_prefix():
    assert _shops.object_keyword(NAMES, 2, [3, 2, 1]) == "hard"
    assert _shops.object_keyword(NAMES, 3, [3, 2, 1]) == "cap"


def test_a_shared_word_gets_the_n_prefix_that_finds_it():
    """No word of 1 is unique: "jerkin" finds 2 first, so 1 is
    "2.jerkin". Of the shared words, the one with the smallest N wins."""
    assert _shops.object_keyword(NAMES, 1, [3, 2, 1]) == "2.jerkin"
    assert _shops.object_keyword(NAMES, 4, [3, 4]) == "2.cap"
    assert _shops.object_keyword(NAMES, 1, [1, 2, 3]) == "jerkin"  # the first match


def test_the_keeper_counts_a_run_of_twins_once_and_a_carrier_counts_each():
    assert _shops.object_keyword(NAMES, 1, [2, 2, 1], skip_twins=True) == "2.jerkin"
    assert _shops.object_keyword(NAMES, 1, [2, 2, 1]) == "3.jerkin"


@needs_areas
def test_every_shop_block_names_the_wares_it_means():
    """Parked minor 11: at 4 shops (3004, 3010, 9584, 10454) no word of a
    ware was unique, and `buy` fell back to a word that found another
    ware. Each `buy` and `buy 2*` must find its ware in the keeper's list,
    and `value` and `sell` the first ware in the shopper's pack (two of
    the second ware, then the first)."""
    found, obj_names = _shops.load_shops()
    calls = _record(shops)
    checked = set()
    for shop in found:
        if not shop.sale_wares:
            continue
        first = shop.sale_wares[0]
        second = shop.sale_wares[1] if len(shop.sale_wares) > 1 else first
        starts = _block_starts(calls, shop.room)
        assert starts, shop
        for at in starts:
            block = [c[2] for c in calls[at:] if c[0] == "cmd" and c[1] == shops.SHOPPER][:7]
            buys = [line for line in block if line.startswith("buy ")]
            assert len(buys) == 2, (shop, block)
            keeper = list(reversed(shop.visible_wares))
            assert _stock_find(buys[0][len("buy ") :], keeper, obj_names, True) == first, (shop, buys)
            assert buys[1].startswith("buy 2*"), (shop, buys)
            assert _stock_find(buys[1][len("buy 2*") :], keeper, obj_names, True) == second, (shop, buys)
            pack = [second, second, first]
            for verb in ("value", "sell"):
                line = next(line for line in block if line.startswith(verb + " "))  # the first ware's
                assert _stock_find(line[len(verb) + 1 :], pack, obj_names, False) == first, (shop, line)
        checked.add(shop.keeper)
    assert {3004, 3010, 9584, 10454} <= checked


@needs_areas
def test_the_shopper_can_afford_each_shops_buys():
    """Parked minor 12: with 400 gold the shopper could not afford
    Stanley's (10454) `buy 2*`. Each block now gives the shopper enough
    for the first ware and two of the second at full price (get_cost:
    cost * profit_buy / 100), and never less than 400 gold."""
    found, obj_names = _shops.load_shops()
    objs = _shops.load_objs()
    calls = _record(shops)
    for shop in found:
        starts = _block_starts(calls, shop.room)
        assert starts, shop
        for at in starts:
            gold_line = calls[at - 2]
            assert gold_line[2].startswith("set char %s gold " % shops.SHOPPER), (shop, gold_line)
            gold = int(gold_line[2].rsplit(" ", 1)[1])
            assert gold >= 400
            if shop.sale_wares:
                first = shop.sale_wares[0]
                second = shop.sale_wares[1] if len(shop.sale_wares) > 1 else first

                def price(vnum, shop=shop):
                    return objs[vnum].cost * shop.profit_buy // 100

                assert gold * 100 >= price(first) + 2 * price(second), shop
    stanley = next(shop for shop in found if shop.keeper == 10454)
    [at] = _block_starts(calls, stanley.room)
    assert calls[at - 2] == ("cmd", shops.IMP, "set char %s gold 1013" % shops.SHOPPER)
