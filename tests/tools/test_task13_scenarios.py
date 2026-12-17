"""The spell and skill sweeps (tools/difftest/scenarios/_spells.py,
spells_10.py, spells_30.py, spells_51.py and skills.py; parity wave 4,
Task 13). Pure Python: a recording session stands in for the two
servers. The table check reads stock const.c when the git-ignored
reference tree is there, and skips otherwise."""

import pathlib
import re

import pytest

from tools.difftest.scenarios import _spells, skills, spells_10, spells_30, spells_51

CONST_C = pathlib.Path(__file__).resolve().parents[2] / ".superpowers" / "ref" / "rom24b6" / "src" / "const.c"
TARGETS = {
    "TAR_CHAR_OFFENSIVE": _spells.OFF,
    "TAR_CHAR_DEFENSIVE": _spells.DEF,
    "TAR_CHAR_SELF": _spells.SELF,
    "TAR_OBJ_INV": _spells.OBJ,
    "TAR_OBJ_CHAR_DEF": _spells.OCD,
    "TAR_OBJ_CHAR_OFF": _spells.OCO,
    "TAR_IGNORE": _spells.IGN,
}


class Recorder:
    def __init__(self):
        self.calls = []

    def make_imp(self, name):
        self.calls.append(("make_imp", name))

    def login(self, name, answers=()):
        self.calls.append(("login", name))

    def cmd(self, who, line):
        self.calls.append(("cmd", who, line))

    def send(self, who, line, passes=1):
        self.calls.append(("send", who, line))

    def wait_out(self, who):
        self.calls.append(("wait", who))

    def step(self, n=1):
        self.calls.append(("step", n))

    def seed(self, n):
        self.calls.append(("seed", n))

    def rngcheck(self):
        self.calls.append(("rng",))


def _stock_spells():
    """(name, mage level, cleric level, target) for every spell in stock's
    skill_table (const.c), in table order."""
    src = CONST_C.read_text(encoding="latin-1")
    start = src.index("skill_table	[MAX_SKILL]")
    body = src[start : src.index("\n};", start)]
    entry = re.compile(r'\{\s*"([^"]*)",\s*\{([^}]*)\},\s*\{[^}]*\},\s*(\w+),\s*(\w+),')
    out = []
    for name, levels, fun, target in entry.findall(body):
        if fun in ("0", "spell_null"):
            continue
        mage, cleric = (int(x) for x in levels.split(",")[:2])
        out.append((name, mage, cleric, TARGETS[target]))
    return out


@pytest.mark.skipif(not CONST_C.is_file(), reason="stock reference tree not present")
def test_the_spell_table_is_stocks():
    assert _spells.SPELLS == _stock_spells()


@pytest.mark.skipif(not CONST_C.is_file(), reason="stock reference tree not present")
def test_the_skill_levels_are_stocks():
    """The thief and warrior columns of stock's skill_table (const.c)."""
    src = CONST_C.read_text(encoding="latin-1")
    start = src.index("skill_table	[MAX_SKILL]")
    body = src[start : src.index("\n};", start)]
    levels = {
        name: tuple(int(x) for x in lv.split(",")) for name, lv in re.findall(r'\{\s*"([^"]*)",\s*\{([^}]*)\}', body)
    }
    for name, thief, warrior in skills.SKILLS:
        assert (thief, warrior) == levels[name][2:4], name


def _main_casts(calls):
    """Indexes of the casts a block is about: right after a seed, and
    followed by the imp's peace (a mortal) or by the imp's own wait."""
    out = []
    for i, call in enumerate(calls[1:-1], 1):
        if call[0] == "cmd" and call[2].startswith("cast ") and calls[i - 1][0] == "seed":
            if calls[i + 1] == ("cmd", _spells.IMP, "peace"):
                out.append(i)
            elif call[1] == _spells.IMP and calls[i + 1][0] == "wait" and calls[i + 2] == ("cmd", _spells.IMP, "peace"):
                out.append(i)
    return out


@pytest.mark.parametrize("module", [spells_10, spells_30, spells_51])
def test_each_cast_is_seeded_waited_out_and_counted(module):
    """Each block's cast is seeded, waited out before its caster types
    again, counted by an rngcheck before the next seed, and followed by
    `stat char` for the caster. A mortal's cast is followed at once by the
    imp's peace."""
    recorder = Recorder()
    module.steps(recorder)
    calls = recorder.calls
    checked = 0
    for i in _main_casts(calls):
        who = calls[i][1]
        if who != _spells.IMP:
            assert calls[i + 1 : i + 3] == [("cmd", _spells.IMP, "peace"), ("wait", who)], calls[i]
        nxt = next((j for j in range(i + 1, len(calls)) if calls[j][0] == "seed"), len(calls))
        assert ("rng",) in calls[i:nxt], calls[i]
        assert ("cmd", _spells.IMP, "stat char %s" % who) in calls[i:nxt], calls[i]
        checked += 1
    assert checked > 50


@pytest.mark.parametrize("module", [spells_10, spells_30, spells_51, skills])
def test_every_reseed_follows_an_rngcheck(module):
    """Review minor 5: an rngcheck comes right before every reseed (the
    first seed after login aside), so draws made before a reseed, a
    set-up cast's too, are compared."""
    recorder = Recorder()
    module.steps(recorder)
    calls = recorder.calls
    seeds = [i for i, call in enumerate(calls) if call[0] == "seed"]
    assert len(seeds) > 50
    for i in seeds[1:]:
        assert calls[i - 1] == ("rng",), (i, calls[i - 3 : i + 2])


def test_blocks_with_a_setup_seed_it_on_its_own():
    """A block with a set-up (here cure blindness: the caster blinds
    itself first) seeds the set-up, checks it, then reseeds the cast."""
    recorder = Recorder()
    spells_10.steps(recorder)
    calls = recorder.calls
    at = calls.index(
        ("cmd", _spells.CLERIC, "cast blindness self"), calls.index(("cmd", _spells.CLERIC, "cast blindness"))
    )
    assert calls[at - 1][0] == "seed" and calls[at - 2] == ("rng",)
    cure = calls.index(("cmd", _spells.CLERIC, "cast 'cure blindness'"), at)
    assert calls[cure - 1][0] == "seed" and calls[cure - 2] == ("rng",)


@pytest.mark.parametrize("module", [spells_10, spells_30, spells_51])
def test_every_spell_known_at_the_level_is_cast(module):
    recorder = Recorder()
    module.steps(recorder)
    cast = {c[2] for c in recorder.calls if c[0] == "cmd" and c[2].startswith("cast ")}
    for name, _, _, _ in _spells.SPELLS:
        caster = _spells.caster_for(name, module.LEVEL)
        if caster is None and not (module.LEVEL == 51 and name in _spells.IMP_ONLY):
            continue
        assert any(line.startswith("cast %s" % _spells.quoted(name)) for line in cast), name


def test_offensive_spells_go_at_the_mob_another_player_self_and_nobody():
    lines = [c.arg for c in _spells.casts("acid blast", 51)]
    assert lines == [_spells.MOB_KW, _spells.OTHER, "self", ""]
    assert [c.mob for c in _spells.casts("acid blast", 51)] == [True, False, False, False]


def test_every_mortal_types_now_and_then():
    """Stock moves a player who typed nothing for 12 ticks to Limbo and
    quits it after 30 (update.c 684-699, 628); input resets the timer
    (comm.c 736-739). The keepalive sends each mortal an empty line at
    least every KEEPALIVE_EVERY cast blocks."""
    recorder = Recorder()
    spells_51.steps(recorder)
    calls = recorder.calls
    gaps = {who: 0 for who in (_spells.MAGE, _spells.CLERIC, _spells.OTHER)}
    worst = dict(gaps)
    casts = set(_main_casts(calls))
    for i, call in enumerate(calls):
        for who in gaps:
            if call[0] in ("cmd", "wait") and call[1] == who and i not in casts:
                gaps[who] = 0
            elif i in casts:
                gaps[who] += 1
                worst[who] = max(worst[who], gaps[who])
    assert max(worst.values()) <= _spells.KEEPALIVE_EVERY + 1


def test_the_skill_sweep_seeds_each_command_and_waits_it_out():
    recorder = Recorder()
    skills.steps(recorder)
    calls = recorder.calls
    for level in skills.LEVELS:
        assert ("cmd", skills.IMP, "advance %s %d" % (skills.THIEF, level)) in calls
    lines = {c[2] for c in calls if c[0] == "cmd" and c[1] in (skills.THIEF, skills.WARRIOR)}
    for line in (
        "backstab {m}",
        "bash {m}",
        "berserk",
        "dirt {m}",
        "disarm",
        "envenom bread",
        "kick",
        "rescue Targo",
        "trip {m}",
        "hide",
        "sneak",
        "steal gold {m}",
        "pick box",
        "look Targo",
        "zap {m}",
        "brandish",
        "recite scroll cap",
        "recall",
        "buy bag",
    ):
        assert line.format(m=_spells.MOB_KW) in lines, line
    for i, call in enumerate(calls):
        if call[0] == "cmd" and call[1] in (skills.THIEF, skills.WARRIOR) and calls[i - 1][0] == "seed":
            if call[2] in ("list",) or call[2].startswith(("buy", "sell", "value")):
                assert calls[i + 1 : i + 3] == [("wait", call[1]), ("rng",)]
            else:
                assert calls[i + 1 : i + 4] == [("cmd", skills.IMP, "peace"), ("wait", call[1]), ("rng",)], call


def test_a_caster_put_to_sleep_wakes_after_the_restore():
    """The sleep affect stops `wake` (act_move.c do_stand 1019-1024), and
    `restore room` strips it (act_wiz.c 2773): the wake must come after
    the restore, or the caster sleeps through every later cast."""
    recorder = Recorder()
    spells_30.steps(recorder)
    calls = recorder.calls
    at = calls.index(("cmd", _spells.MAGE, "cast sleep self"))
    rest = calls[at:]
    restore = rest.index(("cmd", _spells.IMP, "restore room"))
    assert ("cmd", _spells.MAGE, "wake") in rest[restore : restore + 2]


class _Step:
    def __init__(self, stock):
        self.outputs = {"Magus": {"stock": stock, "port": stock}}


class _Scripted(Recorder):
    """A recording session whose cast steps answer from a script: the
    stock text of the nth cast of a line."""

    def __init__(self, answers):
        super().__init__()
        self.answers = answers
        self.seen = {}

    def cmd(self, who, line):
        super().cmd(who, line)
        if line in self.answers:
            n = self.seen.get(line, 0)
            self.seen[line] = n + 1
            replies = self.answers[line]
            return _Step(replies[min(n, len(replies) - 1)])
        return _Step("<<30000>> ")

    def wait_out(self, who):
        super().wait_out(who)
        return _Step("<<30000>> ")

    def step(self, n=1):
        super().step(n)
        return _Step("")


def test_a_block_with_a_success_text_runs_again_until_stock_shows_it():
    """Review I2: a cast whose success path hangs on a roll runs again,
    with new seeds, until the stock server's output shows the text."""
    line = "cast 'cure blindness'"
    session = _Scripted({line: ["Spell failed.", "Spell failed.", "Your vision returns!"]})
    sweep = _spells.Sweep(session, 30, 1000)
    cast = _spells.casts("cure blindness", 30)[0]
    sweep.cast(_spells.CLERIC, "cure blindness", cast)
    assert session.seen[line] == 3
    assert session.calls.count(("cmd", _spells.CLERIC, "cast blindness self")) == 3


def test_a_block_gives_up_after_tries():
    line = "cast 'cure blindness'"
    session = _Scripted({line: ["Spell failed."]})
    sweep = _spells.Sweep(session, 30, 1000)
    sweep.cast(_spells.CLERIC, "cure blindness", _spells.casts("cure blindness", 30)[0])
    assert session.seen[line] == _spells.TRIES


def test_settle_waits_again_while_a_tick_message_ended_the_wait():
    """Review minor 2: a wait_out that brought more than the prompt (a
    tick's message) is followed by another."""

    class Ticky(_Scripted):
        def __init__(self):
            super().__init__({})
            self.waits = 0

        def wait_out(self, who):
            Recorder.wait_out(self, who)
            self.waits += 1
            return _Step("You feel less tired.\n<<30000>> " if self.waits == 1 else "<<30000>> ")

    session = Ticky()
    _spells.Sweep(session, 30, 1000).settle(_spells.MAGE)
    assert session.waits == 2


@pytest.mark.parametrize("module", [spells_30, spells_51])
def test_the_tick_section_poisons_a_target_with_no_plague_and_runs_eight_ticks(module):
    """Review I1: the plague branch blocks the poison tick on the same
    character (update.c 740-806), so the plague goes on the beggar and the
    poison on the cleric; two players at level 1 are the spread's victims,
    and (round 2, I2) HALF_SAVERS kittens stand at the spread's save
    level, so they save half the time; at least eight ticks of 240 passes
    run."""
    recorder = Recorder()
    module.steps(recorder)
    calls = recorder.calls
    start = calls.index(("cmd", _spells.IMP, "advance %s 1" % _spells.MAGE))
    tail = calls[start:]
    assert ("cmd", _spells.IMP, "advance %s 1" % _spells.OTHER) in tail
    assert ("cmd", _spells.IMP, "advance %s 1" % _spells.MAGE) in tail
    assert ("cmd", _spells.CLERIC, "cast plague %s" % _spells.MOB_KW) in tail
    assert ("cmd", _spells.CLERIC, "cast poison self") in tail
    assert ("cmd", _spells.CLERIC, "cast poison %s" % _spells.REMOTE_KW) not in tail
    half = {30: 19, 51: 35}[module.LEVEL]
    assert _spells.spread_save_level(module.LEVEL) == half
    kittens = [c for c in tail if c == ("cmd", _spells.IMP, "set char %s level %d" % (_spells.REMOTE_KW, half))]
    assert len(kittens) == _spells.HALF_SAVERS == 6
    assert ("cmd", _spells.CLERIC, "cast poison %s" % _spells.MOB_KW) not in tail
    passes = sum(call[1] for call in tail if call[0] == "step")
    assert passes >= _spells.TICKS * 240 == 1920


def test_calm_in_a_fight_runs_before_the_fightless_calm():
    """Review I2: AFF_CALM from one calm makes the next return at once."""
    first, second = _spells.casts("calm", 30)
    assert first.mob and first.setup and first.until
    assert not second.mob and not second.setup


def test_protection_good_strips_protection_evil_first():
    first = _spells.casts("protection good", 10)[0]
    assert first.setup == [("imp-cast", "cast cancellation {caster}")]
    assert first.until == ("You feel aligned with darkness.",)


def test_a_self_lightning_breath_waits_out_its_daze():
    """Review minor 4: the daze halves the next casts' skill."""
    self_cast = [c for c in _spells.casts("lightning breath", 51) if c.arg == "self"][0]
    assert self_cast.after == [("step", str(_spells.DAZE_PASSES))]


def test_dispel_magic_runs_until_a_buff_comes_off_the_mob():
    """Review round 2, I1: dispel magic's own check_dispel lines."""
    first = _spells.casts("dispel magic", 30)[0]
    assert first.mob and first.until == _spells.DISPEL_HITS


def test_ray_of_truth_has_an_evil_caster():
    """Review round 2, minor 3: "The energy explodes inside you!"."""
    evil = [c for c in _spells.casts("ray of truth", 51) if c.note == "an evil caster"]
    assert evil and evil[0].setup == [("imp", "set char {caster} align -1000")]


def test_a_give_up_is_noted_on_the_last_step():
    """Review round 2, minor 4."""

    class Noted(_Scripted):
        def cmd(self, who, line):
            step = super().cmd(who, line)
            step.note = ""
            self.last = step
            return step

    line = "cast 'cure blindness'"
    session = Noted({line: ["Spell failed."]})
    step = _spells.Sweep(session, 30, 1000).cast(
        _spells.CLERIC, "cure blindness", _spells.casts("cure blindness", 30)[0]
    )
    assert step.note.startswith("Task 13: GAVE UP after %d tries" % _spells.TRIES)


class _TickSession(_Scripted):
    """A scripted session for tick_section. Every step has a note. The
    cast lines answer from the script; each tick step's stock text is
    ``tick_text`` (the same for every step)."""

    def __init__(self, answers, tick_text=""):
        super().__init__(answers)
        self.tick_text = tick_text
        self.last = {}  # line -> the last step made for it
        self.steps = []

    def cmd(self, who, line):
        step = super().cmd(who, line)
        step.note = ""
        self.last[line] = step
        return step

    def step(self, n=1):
        Recorder.step(self, n)
        step = _Step(self.tick_text)
        step.note = ""
        self.steps.append(step)
        return step


PLAGUE = "cast plague %s" % _spells.MOB_KW
PLAGUE_LANDS = "The kitten screams in agony as plague sores erupt from its skin."
POISON_LANDS = "You feel very sick."
EVERY_TICK_TEXT = "\n".join(_spells.TICK_TEXTS)


def test_the_tick_section_notes_a_cast_that_never_lands():
    """Wave 4 parked minor 6: the for/else in tick_section. A cast whose
    landing text stock never shows runs TRIES times, and its last step
    gets the GAVE UP note. A cast that lands at once gets no note."""
    session = _TickSession({PLAGUE: ["Spell failed."], "cast poison self": [POISON_LANDS]}, EVERY_TICK_TEXT)
    _spells.tick_section(_spells.Sweep(session, 30, 1000))
    assert session.seen[PLAGUE] == _spells.TRIES
    assert session.last[PLAGUE].note == (
        "Task 13: GAVE UP after %d tries; stock never showed %r."
        % (_spells.TRIES, "screams in agony as plague sores erupt")
    )
    assert session.seen["cast poison self"] == 1
    assert session.last["cast poison self"].note == ""


def test_the_tick_section_notes_the_tick_cap():
    """Wave 4 parked minor 6: the tick cap. When stock never shows every
    TICK_TEXTS line, the ticks stop at TICK_CAP, and the last tick step
    names the lines that never came."""
    session = _TickSession({PLAGUE: [PLAGUE_LANDS], "cast poison self": [POISON_LANDS]}, "")
    _spells.tick_section(_spells.Sweep(session, 30, 1000))
    per_tick = _spells.TICK // _spells.TICK_STEP
    assert len(session.steps) == _spells.TICK_CAP * per_tick
    assert session.steps[-1].note == "Task 13: the ticks stopped at TICK_CAP without %s." % sorted(_spells.TICK_TEXTS)
    assert all(step.note == "" for step in session.steps[:-1])


def test_the_tick_section_stops_after_ticks_once_every_line_came():
    """With every TICK_TEXTS line seen, the ticks stop after TICKS ticks,
    and no step gets a note."""
    session = _TickSession({PLAGUE: [PLAGUE_LANDS], "cast poison self": [POISON_LANDS]}, EVERY_TICK_TEXT)
    _spells.tick_section(_spells.Sweep(session, 30, 1000))
    assert len(session.steps) == _spells.TICKS * (_spells.TICK // _spells.TICK_STEP)
    assert all(step.note == "" for step in session.steps)
    assert session.last[PLAGUE].note == "" and session.seen[PLAGUE] == 1
