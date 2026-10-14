"""The movement and object sweeps that wave 4 left out
(tools/difftest/scenarios/moves_more.py and objects_more.py; parity wave
5, Task 10).

Pure Python: a recording session stands in for the two servers. The
checks that read the stock area files skip when the git-ignored stock
build is not there."""

import pytest

from tools.difftest.scenarios import _census, _shops, moves_more, objects_more

AREA_LST = _census.AREA_DIR / "area.lst"
needs_areas = pytest.mark.skipif(not AREA_LST.is_file(), reason="stock C build (area files) not present")

# Commands that set a wait state in stock (act_move.c move_char 188;
# magic.c do_cast 537).
LAG_WORDS = {"north", "south", "east", "west", "up", "down", "cast"}
SCENARIOS = (moves_more, objects_more)


class _Step:
    def __init__(self, outputs=None):
        self.outputs = outputs or {}
        self.note = ""


class Recorder:
    """Records the calls. ``stock(who, line)`` gives, for one command,
    {player: text the stock server seems to send that player}, or None."""

    def __init__(self, stock=None):
        self.calls = []
        self.steps = []
        self.stock = stock or (lambda who, line: None)

    def make_imp(self, name):
        self.calls.append(("make_imp", name))

    def login(self, name, answers=()):
        self.calls.append(("login", name))

    def cmd(self, who, line, label=None):
        self.calls.append(("cmd", who, line))
        texts = self.stock(who, line)
        step = _Step({player: {"stock": text} for player, text in texts.items()} if texts else None)
        self.steps.append(step)
        return step

    def wait_out(self, who):
        self.calls.append(("wait", who))

    def seed(self, n):
        self.calls.append(("seed", n))

    def rngcheck(self):
        self.calls.append(("rng",))


def _record(module, stock=None):
    rec = Recorder(stock)
    module.steps(rec)
    return rec


@pytest.mark.parametrize("module", SCENARIOS, ids=lambda m: m.__name__.rsplit(".", 1)[-1])
def test_every_lagging_command_is_waited_out(module):
    """Global Constraints, "Sweep scenarios wait out lag"."""
    calls = _record(module).calls
    for index, call in enumerate(calls):
        if call[0] == "cmd" and call[2].split(" ", 1)[0] in LAG_WORDS:
            assert calls[index + 1] == ("wait", call[1]), (index, call, calls[index + 1])


@pytest.mark.parametrize("module", SCENARIOS, ids=lambda m: m.__name__.rsplit(".", 1)[-1])
def test_each_scenario_seeds_after_its_logins_and_checks_the_rng(module):
    kinds = [call[0] for call in _record(module).calls]
    assert kinds.index("make_imp") < kinds.index("login") < kinds.index("seed")
    assert kinds.count("seed") >= 4
    last_seed = len(kinds) - 1 - kinds[::-1].index("seed")
    assert "rng" in kinds[last_seed:]  # the last section checks the RNG too


ENTER = (moves_more.WALKER, "enter gate")
CURSE = (moves_more.IMP, "cast curse %s" % moves_more.WATCHER)
ALTAR_LOOK = "You walk through a shimmering gate and find yourself somewhere else...\nBy the Temple Altar\n"
ELSEWHERE = "You walk through a shimmering gate and find yourself somewhere else...\nA Gravel Path on the Graveyard\n"
CURSED = "Harnessimp utters the words, 'curse'.\nYou feel unclean.\n"
SAVED = "Harnessimp utters the words, 'curse'.\n"


def _stock(buggy_at=None, cursed_at=1):
    """Stock text for Walker's enters (the try ``buggy_at`` lands
    elsewhere) and for the imp's curses at Onlooka (the try ``cursed_at``
    lands). Only the first enters belong to the GATE_BUGGY section."""
    count = {"enter": 0, "curse": 0}

    def stock(who, line):
        if (who, line) == ENTER:
            count["enter"] += 1
            return {who: ELSEWHERE if count["enter"] == buggy_at else ALTAR_LOOK}
        if (who, line) == CURSE:
            count["curse"] += 1
            return {moves_more.WATCHER: CURSED if count["curse"] == cursed_at else SAVED}
        return None

    return stock


def _enters_after_law(rec):
    """The calls of Walker's enters in the GATE_BUGGY section: they follow
    the law section's one enter."""
    enters = [i for i, c in enumerate(rec.calls) if c == ("cmd",) + ENTER]
    return enters[1:]


def test_the_buggy_gate_is_entered_until_stock_lands_elsewhere():
    """The GATE_BUGGY loop reads only the stock server's text: it stops at
    the first try where Walker did not reach 3054, and names the seed."""
    rec = _record(moves_more, _stock(buggy_at=4))  # the law section's enter is the first
    buggy = _enters_after_law(rec)[:3]
    assert [rec.calls[i - 1] for i in buggy] == [("seed", moves_more.BUGGY_SEED + n) for n in range(3)]
    assert rec.calls[buggy[2] + 1] == ("cmd", moves_more.WALKER, "look")
    noted = [step.note for step in rec.steps if "GATE_BUGGY" in step.note]
    assert noted == [
        "Task 10: GATE_BUGGY's 5%% branch (act_enter.c 108-109): with seed %d (try 3) "
        "stock sent Walker to get_random_room, not to 3054." % (moves_more.BUGGY_SEED + 2)
    ]


def test_the_buggy_gate_gives_up_with_a_note():
    rec = _record(moves_more, _stock(buggy_at=None))
    seeds = [c[1] for c in rec.calls if c[0] == "seed"]
    buggy = [n for n in seeds if moves_more.BUGGY_SEED <= n < moves_more.BUGGY_SEED + moves_more.BUGGY_TRIES]
    assert buggy == list(range(moves_more.BUGGY_SEED, moves_more.BUGGY_SEED + moves_more.BUGGY_TRIES))
    assert moves_more.BUGGY_SEED + moves_more.BUGGY_TRIES <= moves_more.CURSE_SEED  # the seed ranges do not meet
    assert any("GAVE UP after %d tries" % moves_more.BUGGY_TRIES in step.note for step in rec.steps)


def test_the_curse_is_cast_until_stock_shows_it_landed():
    rec = _record(moves_more, _stock(buggy_at=2, cursed_at=3))
    casts = [i for i, c in enumerate(rec.calls) if c == ("cmd",) + CURSE]
    assert len(casts) == 3
    assert [rec.calls[i - 1] for i in casts] == [("seed", moves_more.CURSE_SEED + n) for n in range(3)]


def _area_entries(section_name):
    for name in AREA_LST.read_text().split():
        if name == "$":
            break
        text = (_census.AREA_DIR / name).read_text(encoding="latin-1")
        for section, body in _census._sections(text):
            if section == section_name:
                yield from _census._entries(body)


def _rooms():
    """vnum -> (room flag letters, [exit locks], owner)."""
    rooms = {}
    for vnum, entry in _area_entries("ROOMS"):
        reader = _census._Reader(entry)
        reader.string()
        reader.string()
        reader.word()
        flags = _shops._flag_letters(reader.word())
        reader.word()
        locks = []
        owner = ""
        while True:
            letter = reader.letter()
            if letter in ("S", ""):
                break
            if letter in "HM":
                reader.word()
            elif letter == "C":
                reader.string()
            elif letter == "O":
                owner = reader.string()
            elif letter == "D":
                reader.word()
                reader.string()
                reader.string()
                locks.append(int(reader.word()))
                reader.word()
                reader.word()
            elif letter == "E":
                reader.string()
                reader.string()
        rooms[vnum] = (flags, locks, owner)
    return rooms


def _mobs():
    """vnum -> (act flag letters, level)."""
    mobs = {}
    for vnum, entry in _area_entries("MOBILES"):
        reader = _census._Reader(entry)
        for _ in range(5):
            reader.string()
        act = _shops._flag_letters(reader.word())
        reader.word()
        reader.word()
        reader.word()
        mobs[vnum] = (act, int(reader.word()))
    return mobs


@needs_areas
def test_the_rooms_have_the_flags_the_scenario_names():
    rooms = _rooms()
    assert "S" in rooms[moves_more.TEMPLE][0] and "S" in rooms[moves_more.ALTAR][0]  # ROOM_LAW
    assert "S" not in rooms[moves_more.LIMBO][0]
    assert "J" in rooms[moves_more.PRIVATE][0]  # ROOM_PRIVATE
    assert "L" in rooms[moves_more.SOLITARY][0]  # ROOM_SOLITARY


@needs_areas
def test_the_owned_room_is_the_only_one_with_an_owner():
    """db.c load_rooms 988-997 reads a room's "O" owner line: only
    newthalos.are 9710 has one in the stock areas."""
    rooms = _rooms()
    owned = {vnum: owner for vnum, (_flags, _locks, owner) in rooms.items() if owner}
    assert owned == {moves_more.OWNED: moves_more.OWNER}


@needs_areas
def test_no_stock_exit_has_ex_nopass():
    """db.c load_rooms 963-969: locks 3 and 4 give EX_NOPASS. No stock
    exit uses them, so pass door's NOPASS half cannot be reached."""
    locks = {lock for _flags, exits, _owner in _rooms().values() for lock in exits}
    assert locks <= {0, 1, 2}


@needs_areas
def test_the_mobs_and_objects_are_what_the_scenarios_say():
    mobs = _mobs()
    bull_act, bull_level = mobs[moves_more.BULL]
    assert "B" in bull_act and "F" in bull_act  # ACT_SENTINEL, ACT_AGGRESSIVE
    assert bull_level + 5 < 20  # it never attacks Onlooka (level 20) or the others
    assert "I" in mobs[objects_more.CHICKEN][0]  # ACT_PET
    objs = _shops.load_objs()
    saddle = objs[objects_more.SADDLE]
    assert saddle.item_type == "furniture" and "A" in saddle.wear  # ITEM_TAKE
    assert objs[objects_more.BAG].item_type == "container"
    assert objs[moves_more.GATE].item_type == "portal"
