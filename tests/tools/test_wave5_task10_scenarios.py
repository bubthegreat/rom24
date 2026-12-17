"""The movement and object sweeps that wave 4 left out
(tools/difftest/scenarios/moves_more.py and objects_more.py; parity wave
5, Task 10).

Pure Python: a recording session stands in for the two servers. The
checks that read the stock area files skip when the git-ignored stock
build is not there."""

import pytest

from tools.difftest.scenario import ScenarioError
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
    """Records the calls. ``stock(who, line, seed)`` gives, for one
    command, {player: text the stock server seems to send that player},
    or None; ``seed`` is the last seed the scenario set."""

    def __init__(self, stock=None):
        self.calls = []
        self.steps = []
        self.last_seed = None
        self.stock = stock or (lambda who, line, seed: None)

    def make_imp(self, name):
        self.calls.append(("make_imp", name))

    def login(self, name, answers=()):
        self.calls.append(("login", name))

    def cmd(self, who, line, label=None):
        self.calls.append(("cmd", who, line))
        texts = self.stock(who, line, self.last_seed)
        step = _Step({player: {"stock": text} for player, text in texts.items()} if texts else None)
        self.steps.append(step)
        return step

    def wait_out(self, who):
        self.calls.append(("wait", who))

    def seed(self, n):
        self.calls.append(("seed", n))
        self.last_seed = n

    def rngcheck(self):
        self.calls.append(("rng",))


ENTER = (moves_more.WALKER, "enter gate")
CURSE = (moves_more.IMP, "cast curse %s" % moves_more.WATCHER)
ALTAR_LOOK = "You walk through a shimmering gate and find yourself somewhere else...\nBy the Temple Altar\n"
ELSEWHERE = "You walk through a shimmering gate and find yourself somewhere else...\nThe end of the guarded hall\n"
FOLLOW = "Walker steps into a shimmering gate.\nYou follow Walker.\n"
CURSED = "Harnessimp utters the words, 'curse'.\nYou feel unclean.\n"
SAVED = "Harnessimp utters the words, 'curse'.\n"


def _stock(leader_at=0, follower_at=0, cursed_at=0, imp_only=()):
    """Stock text for the GATE_BUGGY tries and the curse tries, by try
    (0-based; None for never): on try ``leader_at`` Walker lands
    elsewhere, on try ``follower_at`` Sneaker does on his own roll, and
    on try ``cursed_at`` the curse lands. On a try in ``imp_only`` the
    cast sends text to the imp alone (as "You don't have enough mana."
    does). The defaults let every loop end at its first try."""

    def stock(who, line, seed):
        if (who, line) == ENTER and seed is not None and 0 <= seed - moves_more.BUGGY_SEED < moves_more.BUGGY_TRIES:
            n = seed - moves_more.BUGGY_SEED
            return {
                moves_more.WALKER: ELSEWHERE if n == leader_at else ALTAR_LOOK,
                moves_more.SNEAKER: FOLLOW + (ELSEWHERE if n == follower_at else ALTAR_LOOK),
            }
        if (who, line) == CURSE:
            n = seed - moves_more.CURSE_SEED
            if n in imp_only:
                return {moves_more.IMP: "You don't have enough mana.\n"}
            return {moves_more.WATCHER: CURSED if n == cursed_at else SAVED}
        return None

    return stock


def _record(module, stock=None):
    rec = Recorder(stock or _stock())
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


def _buggy_enters(rec):
    """The indexes of Walker's enters right after a GATE_BUGGY seed."""
    return [
        i
        for i, c in enumerate(rec.calls)
        if c == ("cmd",) + ENTER
        and rec.calls[i - 1][0] == "seed"
        and moves_more.BUGGY_SEED <= rec.calls[i - 1][1] < moves_more.BUGGY_SEED + moves_more.BUGGY_TRIES
    ]


LEADER_NOTE = (
    "Task 10: GATE_BUGGY's 5%% branch (act_enter.c 108-109): with seed %d (try %d) "
    "stock sent Walker to get_random_room, not to 3054."
)
FOLLOWER_NOTE = (
    "Task 10: GATE_BUGGY's 5%% branch on the follower's own roll (act_enter.c 108-109, by 190-191): "
    "with seed %d (try %d) stock sent Sneaker to get_random_room, not to 3054."
)


def test_the_buggy_gate_is_entered_until_stock_shows_both_rolls():
    """The GATE_BUGGY loop reads only the stock server's text: it goes on
    until Walker has landed elsewhere on one try and Sneaker on his own
    roll on one try, and names each seed in a note."""
    rec = _record(moves_more, _stock(leader_at=2, follower_at=4))
    buggy = _buggy_enters(rec)
    assert [rec.calls[i - 1] for i in buggy] == [("seed", moves_more.BUGGY_SEED + n) for n in range(5)]
    assert rec.calls[buggy[-1] + 1] == ("cmd", moves_more.WALKER, "look")
    noted = [step.note for step in rec.steps if "GATE_BUGGY" in step.note]
    assert noted == [
        LEADER_NOTE % (moves_more.BUGGY_SEED + 2, 3),
        FOLLOWER_NOTE % (moves_more.BUGGY_SEED + 4, 5),
    ]


def test_the_buggy_gate_notes_both_rolls_in_one_step():
    rec = _record(moves_more, _stock(leader_at=1, follower_at=1))
    assert len(_buggy_enters(rec)) == 2
    noted = [step.note for step in rec.steps if "GATE_BUGGY" in step.note]
    assert noted == [
        LEADER_NOTE % (moves_more.BUGGY_SEED + 1, 2) + " " + FOLLOWER_NOTE % (moves_more.BUGGY_SEED + 1, 2)
    ]


@pytest.mark.parametrize("leader_at, follower_at", [(None, 0), (0, None)], ids=["leader", "follower"])
def test_the_buggy_gate_fails_the_run_when_a_roll_never_shows(leader_at, follower_at):
    """A sweep that never shows the 5% branch has failed: the scenario
    raises ScenarioError (tools/difftest/__main__.py records it as a run
    failure) after BUGGY_TRIES tries."""
    rec = Recorder(_stock(leader_at=leader_at, follower_at=follower_at))
    with pytest.raises(ScenarioError, match="GATE_BUGGY"):
        moves_more.steps(rec)
    assert len(_buggy_enters(rec)) == moves_more.BUGGY_TRIES
    assert moves_more.BUGGY_SEED + moves_more.BUGGY_TRIES <= moves_more.CURSE_SEED  # the seed ranges do not meet


def _index(calls, call, start=0):
    """The index of ``call`` at or after ``start``. A missing call fails
    with the call named, not a bare ValueError."""
    try:
        return calls.index(call, start)
    except ValueError:
        raise AssertionError("the scenario never sends %r (from call %d on)" % (call, start)) from None


def _cmd(who, line):
    return ("cmd", who, line)


def test_the_pass_door_section_quaffs_before_the_walk_through_the_door():
    """section_pass_door: the first east is refused (a closed door), then
    Walker quaffs misty, and the second east goes through. Without the
    quaff that second east is the same refusal and the sweep would not
    reach the pass-door branch."""
    calls = _record(moves_more).calls
    east = _cmd(moves_more.WALKER, "east")
    quaff = _index(calls, _cmd(moves_more.WALKER, "quaff misty"))
    give = _index(calls, _cmd(moves_more.IMP, "give misty %s" % moves_more.WALKER))
    follow = _index(calls, _cmd(moves_more.SNEAKER, "follow %s" % moves_more.WALKER))
    refused = _index(calls, east)
    through = _index(calls, east, quaff)
    assert refused < give < quaff < follow < through
    assert _index(calls, _cmd(moves_more.WALKER, "affects")) == quaff + 1


def test_the_sneak_section_sneaks_before_the_sneaker_walks():
    calls = _record(moves_more).calls
    sneak = _index(calls, _cmd(moves_more.SNEAKER, "sneak"))
    skill = _index(calls, _cmd(moves_more.IMP, "set skill %s sneak 100" % moves_more.SNEAKER))
    walk = _index(calls, _cmd(moves_more.SNEAKER, "north"))
    assert skill < sneak < walk


def test_the_law_section_forces_the_bull_to_follow_before_walker_leaves():
    calls = _record(moves_more).calls
    load = _index(calls, _cmd(moves_more.IMP, "load mob %d" % moves_more.BULL))
    force = _index(calls, _cmd(moves_more.IMP, "force bull follow %s" % moves_more.WALKER))
    walk = _index(calls, _cmd(moves_more.WALKER, "up"))
    assert load < force < walk


def test_the_furniture_section_sits_on_the_saddle_before_the_taker_reacts():
    calls = _record(objects_more).calls
    flags = _index(calls, _cmd(objects_more.IMP, "set obj saddle v2 %d" % objects_more.SADDLE_FLAGS))
    sit = _index(calls, _cmd(objects_more.HOLDER, "sit saddle"))
    taker = _index(calls, _cmd(objects_more.TAKER, "get saddle"))
    assert flags < sit < taker
    assert _index(calls, _cmd(objects_more.HOLDER, "sleep saddle")) > sit


def _casts(rec):
    return [i for i, c in enumerate(rec.calls) if c == ("cmd",) + CURSE]


def test_the_curse_is_cast_until_stock_shows_it_landed():
    rec = _record(moves_more, _stock(cursed_at=2))
    casts = _casts(rec)
    assert [rec.calls[i - 1] for i in casts] == [("seed", moves_more.CURSE_SEED + n) for n in range(3)]


def test_a_cast_that_sends_onlooka_nothing_is_not_a_landed_curse():
    """A reply only the imp sees ("You don't have enough mana.") does not
    end the loop."""
    rec = _record(moves_more, _stock(cursed_at=2, imp_only=(0, 1)))
    assert len(_casts(rec)) == 3


def test_the_curse_fails_the_run_when_it_never_lands():
    rec = Recorder(_stock(cursed_at=None))
    with pytest.raises(ScenarioError, match="curse"):
        moves_more.steps(rec)
    assert len(_casts(rec)) == moves_more.CURSE_TRIES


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
    # Limbo is not ROOM_NO_RECALL: else do_enter 95-97 would print the
    # curse's "Something prevents you from leaving..." to anyone there.
    assert "N" not in rooms[moves_more.LIMBO][0]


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


def _flag_value(field):
    """db.c fread_flag: a number, or letters A-Z (bits 0-25) and a-z
    (bits 26 on)."""
    if field.lstrip("-").isdigit():
        return int(field)
    value = 0
    for letter in field:
        value |= 1 << (ord(letter) - ord("A") if letter.isupper() else 26 + ord(letter) - ord("a"))
    return value


def _furniture_values():
    """vnum -> the five values of each stock furniture object (db.c
    load_objects reads them with fread_flag: letters or a number)."""
    out = {}
    for vnum, entry in _area_entries("OBJECTS"):
        reader = _census._Reader(entry)
        for _ in range(4):
            reader.string()
        if reader.word() != "furniture":
            continue
        reader.word()
        reader.word()
        out[vnum] = [_flag_value(reader.word()) for _ in range(5)]
    return out


@needs_areas
def test_no_stock_furniture_can_be_sat_on_as_shipped():
    """No stock furniture has a flag in value[2] (SIT_ON and the rest), so
    do_sit, do_rest and do_sleep refuse it (act_move.c 1134-1141), and
    the saddle needs the imp's `set obj`. One has a nonzero v0 (sewer.are
    7306: 9)."""
    values = _furniture_values()
    assert len(values) == 13
    assert all(v[2] == 0 for v in values.values())
    assert values[objects_more.SADDLE] == [0, 0, 0, 0, 0]
    assert {vnum for vnum, v in values.items() if any(v)} == {7306}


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
