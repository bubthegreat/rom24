"""The connection and help sweep (tools/difftest/scenarios/connections.py)
and the help lines added to the creation sweep (parity wave 5, Task 11).

Pure Python: a recording session stands in for the two servers. The
checks that read the stock area files skip when the git-ignored stock
build is not there."""

import pytest

from tools.difftest.scenario import ScenarioError
from tools.difftest.scenarios import _census, _shops, _stock_text, connections, creation

AREA_LST = _census.AREA_DIR / "area.lst"
needs_areas = pytest.mark.skipif(not AREA_LST.is_file(), reason="stock C build (area files) not present")

# Commands that set a wait state in stock (magic.c do_cast 537; act_move.c
# do_sneak: skill_table beats 12).
LAG_WORDS = {"cast", "sneak"}

C = connections
SOCKETS_HIDE = (C.IMP, "sockets")


class _Step:
    def __init__(self, outputs=None):
        self.outputs = outputs or {}
        self.note = ""


class Recorder:
    """Records the calls. ``stock(kind, who, line, n)`` gives, for one
    step, {player: the text the stock server seems to send}, or None: for
    ``cmd`` and ``wait`` steps ``n`` is how many times that same (who,
    line) ran before; for ``step`` and ``rng`` steps, how many idle steps
    ran before."""

    def __init__(self, stock=None):
        self.calls = []
        self.seen = {}
        self.idles = 0
        self.stock = stock or (lambda kind, who, line, n: None)

    def _step(self, kind, who, line):
        key = (kind, who, line)
        n = self.idles if kind in ("step", "rng") else self.seen.get(key, 0)
        self.seen[key] = self.seen.get(key, 0) + 1
        texts = self.stock(kind, who, line, n)
        return _Step({player: {"stock": text} for player, text in texts.items()} if texts else None)

    def make_imp(self, name):
        self.calls.append(("make_imp", name))

    def login(self, name, answers=(), player=None, until=None, imp=False):
        self.calls.append(("login", name, player, until))

    def cmd(self, who, line, label=None):
        self.calls.append(("cmd", who, line))
        return self._step("cmd", who, line)

    def wait_out(self, who):
        self.calls.append(("wait", who))
        return self._step("wait", who, "")

    def send(self, who, line, passes=1):
        self.calls.append(("send", who, line))

    def drop(self, who):
        self.calls.append(("drop", who))

    def step(self, n=1):
        self.calls.append(("step", n))
        step = self._step("step", None, None)
        self.idles += 1
        return step

    def seed(self, n):
        self.calls.append(("seed", n))

    def rngcheck(self):
        self.calls.append(("rng",))
        return self._step("rng", None, None)


def _stock(sneak_at=0, invis=True, rolls=(False, True), void_at=12, quit_at=(32, 33, 34)):
    """Stock text by step: sneak lands on try ``sneak_at`` (None: never);
    the invis cast lands when ``invis``; sockets with detect invis lists
    the sneaker on the nth roll as ``rolls[n]`` (the last value repeats);
    every idler goes to the void at idle step ``void_at`` and the idlers
    quit at the idle steps in ``quit_at``."""

    def stock(kind, who, line, n):
        if (kind, who, line) == ("cmd", C.SOCKHIDE, "affects"):
            return {C.SOCKHIDE: "Spell: invisibility\nSpell: sneak\n" if n == sneak_at else "Spell: invisibility\n"}
        if (kind, who, line) == ("cmd", C.IMP, "cast invis %s" % C.SOCKHIDE):
            return {C.SOCKHIDE: "You fade out of existence.\n"} if invis else {C.IMP: "You don't see that here.\n"}
        if (kind, who, line) == ("cmd",) + SOCKETS_HIDE:
            # The first sockets runs before detect invis: the sneaker is hidden.
            if n == 0:
                return {C.IMP: "[  5  0] Harnessimp@localhost\n1 user\n"}
            listed = rolls[min(n - 1, len(rolls) - 1)]
            return {C.IMP: ("[ 14  2] Sockhide@localhost\n" if listed else "") + "[  5  0] Harnessimp@localhost\n"}
        if kind == "step" and n == void_at:
            return {C.IMP: "".join("%s disappears into the void.\n" % name for name in C.IDLERS)}
        if kind == "step" and n in quit_at:
            return {C.IMP: "%s has left the game.\n" % C.IDLERS[quit_at.index(n)]}
        return None

    return stock


def _record(stock=None):
    rec = Recorder(stock or _stock())
    C.steps(rec)
    return rec


def test_every_lagging_command_is_waited_out():
    """Global Constraints, "Sweep scenarios wait out lag"."""
    calls = _record().calls
    for index, call in enumerate(calls):
        if call[0] == "cmd" and call[2].split(" ", 1)[0] in LAG_WORDS:
            assert calls[index + 1] == ("wait", call[1]), (index, call, calls[index + 1])


def test_each_section_seeds_first_and_checks_the_rng_last():
    calls = _record().calls
    kinds = [call[0] for call in calls]
    assert kinds.index("make_imp") < kinds.index("seed") < kinds.index("login")
    for seed in (C.SOCKETS_SEED, C.LIST_SEED, C.AT_SEED, C.PAGER_SEED, C.NANNY_PAGER_SEED, C.IDLE_SEED):
        at = calls.index(("seed", seed))
        later_seeds = [i for i in range(at + 1, len(calls)) if kinds[i] == "seed"]
        end = later_seeds[0] if later_seeds else len(calls)
        assert "rng" in kinds[at:end], seed
    assert kinds[-1] == "rng"


def test_connections_wait_at_each_nanny_prompt():
    """sockets runs while connections sit at the name, password,
    break-connect, new-name and race prompts (login's until=)."""
    waits = {call[2] or call[1]: call[3] for call in _record().calls if call[0] == "login" and call[3]}
    assert waits == {
        "AtName": r"^By what name",
        "AtPassword": r"^Password: *$",
        "AtBreak": r"connect anyway",
        "AtConfirm": r"^Did I get that right",
        "AtRace": r"What is your race",
        "AtHide": r"^Password: *$",
        C.NEWBIE: r"What is your race",
    }


def test_the_sneak_is_tried_until_stock_shows_it():
    rec = _record(_stock(sneak_at=2))
    sneaks = [i for i, c in enumerate(rec.calls) if c == ("cmd", C.SOCKHIDE, "sneak")]
    assert [rec.calls[i - 1] for i in sneaks] == [("seed", C.SNEAK_SEED + n) for n in range(3)]
    assert rec.calls[sneaks[-1] + 3] == ("cmd", C.SOCKHIDE, "quit")


def test_a_sneak_that_never_lands_fails_the_run():
    rec = Recorder(_stock(sneak_at=None))
    with pytest.raises(ScenarioError, match="sneak never landed"):
        C.steps(rec)
    assert rec.calls.count(("cmd", C.SOCKHIDE, "sneak")) == C.SNEAK_TRIES


def test_an_invis_that_does_not_land_fails_the_run():
    with pytest.raises(ScenarioError, match="invis did not land"):
        C.steps(Recorder(_stock(invis=False)))


def test_the_invis_and_the_setup_come_before_the_sneak():
    """advance, set and the spell find the target with can_see, so they
    must run while it is not sneaking."""
    calls = _record().calls
    first_sneak = calls.index(("cmd", C.SOCKHIDE, "sneak"))
    for line in ("advance %s 10", "set skill %s sneak 100", "cast invis %s"):
        assert calls.index(("cmd", C.IMP, line % C.SOCKHIDE)) < first_sneak


def _sockets_with_detect_invis(rec):
    start = rec.calls.index(("cmd", C.IMP, "cast 'detect invis'"))
    hidden = ("cmd", C.IMP, "cast 'detect hidden'")
    end = rec.calls.index(hidden) if hidden in rec.calls else len(rec.calls)
    return [c for c in rec.calls[start:end] if c == ("cmd",) + SOCKETS_HIDE]


def test_sockets_runs_until_the_sneak_roll_has_hidden_and_shown_the_sneaker():
    rec = _record(_stock(rolls=(True, True, False)))
    assert len(_sockets_with_detect_invis(rec)) == 3


def test_a_sneak_roll_that_never_hides_fails_the_run():
    rec = Recorder(_stock(rolls=(True,)))
    with pytest.raises(ScenarioError, match="sneak roll"):
        C.steps(rec)
    assert len(_sockets_with_detect_invis(rec)) == C.SNEAK_ROLLS


def test_the_idle_loops_wait_for_the_void_then_the_quits():
    rec = _record()
    idle = [c for c in rec.calls if c[0] == "step"]
    assert all(c == ("step", C.IDLE_GAP) for c in idle)
    assert len(idle) == 35  # quit_at's last step (34) is the 35th
    goto_limbo = rec.calls.index(("cmd", C.IMP, "goto %d" % C.LIMBO))
    assert len([c for c in rec.calls[:goto_limbo] if c[0] == "step"]) == 13  # the void at step 12
    # An rngcheck after every idle step.
    for index, call in enumerate(rec.calls):
        if call[0] == "step":
            assert rec.calls[index + 1] == ("rng",)


@pytest.mark.parametrize(
    "stock, what",
    [(_stock(void_at=None), "the void"), (_stock(quit_at=(32, 33)), "the autoquits")],
    ids=["no void", "a quit missing"],
)
def test_an_idle_event_that_never_comes_fails_the_run(stock, what):
    rec = Recorder(stock)
    with pytest.raises(ScenarioError, match=what):
        C.steps(rec)


def test_the_idle_loops_read_only_stocks_text():
    """A port-only line never ends a loop: the recorder gives only
    stock's side, and the loop reads only "stock"."""
    rec = Recorder(_stock())
    real = rec._step

    def port_only(kind, who, line):
        step = real(kind, who, line)
        if kind in ("step", "rng"):
            for out in step.outputs.values():
                out["port"] = out.pop("stock")
        return step

    rec._step = port_only
    with pytest.raises(ScenarioError, match="the void"):
        C.steps(rec)


def test_the_pager_answers_stock_reads():
    """An empty line (the next page), "c" and other text (each drops the
    rest), in game and at the race prompt."""
    calls = _record().calls
    pager = [c[2] for c in calls if c[0] == "cmd" and c[1] == C.PAGER]
    assert pager[:6] == ["scroll", "scroll x", "scroll 5", "scroll 101", "scroll 10", "scroll"]
    assert pager[6:13] == ["help flee", "", "help rom", "", "c", "help rom", "look"]
    assert pager[-4:] == ["scroll 0", "scroll", "help flee", "quit"]
    nanny = [c[2] for c in calls if c[0] == "send" and c[1] == C.NEWBIE]
    assert nanny == ["help prompt", "", "help prompt", "c", "help frobnicate", "help", "giant"]


def test_creation_asks_for_help_at_the_race_prompt_and_the_customize_menu():
    by_name = {spec[0]: spec for spec in creation.CHARACTERS}
    race = by_name["Giantwarrior"][7][r"What is your race"]
    assert race[:3] == ["help", "help giant", "help frobnicate"]
    custom = by_name["Dwarfwarrior"][6]
    at = custom.index("help bash")
    assert custom[at + 1 : at + 6] == ["help", "help combat", "help giant", "help prompt", "help frobnicate"]


# --- the stock area files -------------------------------------------------------


def _room_flags():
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
                rooms[vnum] = _shops._flag_letters(reader.word())
    return rooms


def _help_lines(word):
    """The output lines of `help <word>` as stock builds it for the first
    match: the keyword line (level >= 0) and the text."""
    for path in _stock_text._area_files():
        text = path.read_text(errors="replace")
        start = text.find("#HELPS")
        while start >= 0:
            at = start + len("#HELPS")
            while True:
                level, at = _stock_text._fread_number(text, at)
                keywords, at = _stock_text._fread_string(text, at)
                if keywords.startswith("$"):
                    break
                body, at = _stock_text._fread_string(text, at)
                if word.upper() in [k.upper() for k in _stock_text.keyword_words(keywords)]:
                    return (1 if level >= 0 else 0) + body.count("\n")
            start = text.find("#HELPS", at)
    return None


@needs_areas
def test_the_rooms_the_sweep_uses():
    rooms = _room_flags()
    assert "A" in rooms[C.DARK_ROOM]  # ROOM_DARK
    assert "C" in rooms[C.PARK]  # ROOM_NO_MOB
    assert C.LIMBO in rooms


@needs_areas
def test_the_helps_the_pager_shows():
    """scroll 10 pages 8 lines (act_info.c do_scroll: lines - 2): FLEE
    ends on its second page, ROM runs past two; a new character's 22
    lines (recycle.c new_char) page PROMPT at the race prompt."""
    assert 8 < _help_lines(C.SHORT_HELP) <= 15
    assert _help_lines(C.LONG_HELP) > 16
    assert _help_lines("prompt") > 22
