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
    entry = re.compile(
        r'\{\s*"([^"]*)",\s*\{([^}]*)\},\s*\{[^}]*\},\s*(\w+),\s*(\w+),'
    )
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
        name: tuple(int(x) for x in lv.split(","))
        for name, lv in re.findall(r'\{\s*"([^"]*)",\s*\{([^}]*)\}', body)
    }
    for name, thief, warrior in skills.SKILLS:
        assert (thief, warrior) == levels[name][2:4], name


@pytest.mark.parametrize("module", [spells_10, spells_30, spells_51])
def test_each_cast_is_seeded_waited_out_and_counted(module):
    """After each seed, every cast is waited out before its caster types
    again, and an rngcheck comes before the next seed. A mortal's cast is
    followed at once by the imp's peace; the imp's own cast waits first."""
    recorder = Recorder()
    module.steps(recorder)
    calls = recorder.calls
    seeds = [i for i, c in enumerate(calls) if c[0] == "seed"] + [len(calls)]
    checked = 0
    for start, end in zip(seeds, seeds[1:]):
        block = calls[start:end]
        if len(block) < 2 or block[1][0] != "cmd" or not block[1][2].startswith("cast "):
            continue
        who = block[1][1]
        if who == _spells.IMP:
            assert block[2] == ("wait", who), block[1]
        else:
            assert block[2:4] == [("cmd", _spells.IMP, "peace"), ("wait", who)], block[1]
        assert ("rng",) in block, block[1]
        checked += 1
    assert checked > 50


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
    (comm.c 736-739). The keepalive sends each mortal an empty line."""
    recorder = Recorder()
    spells_51.steps(recorder)
    gaps = {who: 0 for who in (_spells.MAGE, _spells.CLERIC, _spells.OTHER)}
    worst = dict(gaps)
    calls = recorder.calls
    for i, call in enumerate(calls):
        for who in gaps:
            if call[0] in ("cmd", "wait") and call[1] == who:
                gaps[who] = 0
            elif call[0] == "seed" and calls[i + 1][0] == "cmd" and calls[i + 1][2].startswith("cast "):
                gaps[who] += 1  # one cast block
                worst[who] = max(worst[who], gaps[who])
    assert max(worst.values()) <= _spells.KEEPALIVE_EVERY


def test_the_skill_sweep_seeds_each_command_and_waits_it_out():
    recorder = Recorder()
    skills.steps(recorder)
    calls = recorder.calls
    for level in skills.LEVELS:
        assert ("cmd", skills.IMP, "advance %s %d" % (skills.THIEF, level)) in calls
    lines = {c[2] for c in calls if c[0] == "cmd" and c[1] in (skills.THIEF, skills.WARRIOR)}
    for line in ("backstab {m}", "bash {m}", "berserk", "dirt {m}", "disarm", "envenom bread", "kick",
                 "rescue Targo", "trip {m}", "hide", "sneak", "steal gold {m}", "pick box", "look Targo",
                 "zap {m}", "brandish", "recite scroll cap", "recall", "buy bag"):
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
    assert ("cmd", _spells.MAGE, "wake") in rest[restore:restore + 2]
