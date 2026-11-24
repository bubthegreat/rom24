"""The snoop-o-rama on a switched immortal (tools/difftest/scenarios/
snoop_switch.py), parity wave 6, Task 7 (wave-6 backlog, Tests and
harness 23).

Pure Python: a recording session stands in for the two servers. These
tests pin the scenario's shape: the snooped immortal is below the
snooper (stock do_snoop 2149-2154 needs more trust than the victim, and
get_trust reads a switched body's trust from the immortal in it,
handler.c 705-708), the snoop starts before the switch and outlives the
return, and each section is seeded and checked. The last tests read the
committed report: each branch the task claims printed its own text
(Diff Protocol step 7)."""

import pathlib
import re

import pytest

from tools.difftest import scenario
from tools.difftest.scenarios import snoop_switch

SW = snoop_switch


class Recorder:
    def __init__(self):
        self.calls = []

    def make_imp(self, name):
        self.calls.append(("make_imp", name))

    def login(self, name, answers=(), player=None, until=None, imp=False, rcvbuf=None):
        self.calls.append(("login", name))

    def cmd(self, who, line, label=None):
        self.calls.append(("cmd", who, line, label))

    def wait_out(self, who):
        self.calls.append(("wait", who))

    def seed(self, n):
        self.calls.append(("seed", n))

    def rngcheck(self):
        self.calls.append(("rng",))


def _calls():
    rec = Recorder()
    SW.steps(rec)
    return rec.calls


def _at(calls, who, line):
    """The index of the one call with no label of its own that sends
    ``line`` as ``who``."""
    found = [i for i, call in enumerate(calls) if call == ("cmd", who, line, None)]
    assert len(found) == 1, (who, line, found)
    return found[0]


def test_each_section_seeds_first_and_checks_the_rng_last():
    calls = _calls()
    seeds = [i for i, call in enumerate(calls) if call[0] == "seed"]
    assert [calls[i][1] for i in seeds] == [SW.SEED + n for n in range(6)]
    assert calls[:2] == [("make_imp", SW.IMP), ("seed", SW.SEED)]  # seeded right after the imp's login
    for i in seeds[1:]:
        assert calls[i - 1] == ("rng",), calls[i - 3 : i + 1]
    assert calls[-1] == ("rng",)


def test_the_snooped_immortal_is_below_the_snooper():
    """do_snoop 2149: get_trust(victim) >= get_trust(ch) fails. The sweep's
    imp is level 60 (scenario.IMP_LEVEL), so Lowgod is advanced lower."""
    calls = _calls()
    assert SW.LOWGOD_LEVEL < scenario.IMP_LEVEL
    advance = _at(calls, SW.IMP, "advance lowgod %d" % SW.LOWGOD_LEVEL)
    assert advance < _at(calls, SW.IMP, "snoop lowgod")


def test_the_snoop_starts_before_the_switch_and_outlives_the_return():
    calls = _calls()
    order = [
        _at(calls, SW.IMP, "snoop lowgod"),
        _at(calls, SW.LOWGOD, "say Before the switch."),
        _at(calls, SW.LOWGOD, "switch wimpy"),
        _at(calls, SW.LOWGOD, "say A monster speaks."),
        _at(calls, SW.TALKER, "say Hello, monster."),
        _at(calls, SW.IMP, "snoop wimpy"),
        _at(calls, SW.LOWGOD, "say Snooped through the body."),
        _at(calls, SW.LOWGOD, "return"),
        _at(calls, SW.LOWGOD, "say Back in my own body."),
    ]
    assert order == sorted(order)
    # The imp cancels its first snoop once, before Lowgod's unsnooped line,
    # and not again until the return has been seen.
    cancels = [i for i, call in enumerate(calls) if call[:3] == ("cmd", SW.IMP, "snoop self")]
    assert len(cancels) == 2
    assert order[4] < cancels[0] < _at(calls, SW.LOWGOD, "say Nobody snoops this.") < order[5]
    assert cancels[1] > order[-1]


def test_the_trust_gate_reads_the_switched_body_of_the_imp():
    """Lowgod (58) tries to snoop the monster while the imp (60) is
    switched into it."""
    calls = _calls()
    switch = _at(calls, SW.IMP, "switch 2.monster")
    assert switch < _at(calls, SW.LOWGOD, "snoop 2.monster") < _at(calls, SW.IMP, "return")


# -- the committed report: each claimed branch printed its own text ---------------

REPORT = (
    pathlib.Path(__file__).resolve().parents[2] / "docs" / "superpowers" / "audits" / "2026-10-14-diff-snoop_switch.md"
)
STEP_RE = re.compile(r"^### Step \d+: `(?P<label>.*)`$", re.M)


def _sections():
    """(label, text) for each step of the committed report, in order."""
    text = REPORT.read_text()
    heads = list(STEP_RE.finditer(text))
    ends = [m.start() for m in heads[1:]] + [text.index("\n## Triage")]
    return [(m["label"], text[m.end() : end]) for m, end in zip(heads, ends)]


# (step label, text that only the claimed branch prints)
PRESENT = [
    # comm.c 1292-1294 before the switch: the immortal's own name
    ("Harnessimp: snoop lowgod", "Ok."),
    ("Lowgod: say Before the switch.", "Lowgod> You say 'Before the switch.'"),
    # 1292-1293 while switched: d->character is the mob, read when the
    # output goes out, so switch's own "Ok." already names the body
    ("Lowgod: switch wimpy", "monster wimpy> Ok."),
    ("Lowgod: look", "monster wimpy> Entrance to Mud School"),
    ("Lowgod: say A monster speaks.", "monster wimpy> You say 'A monster speaks.'"),
    ("Talker: say Hello, monster.", "monster wimpy> Talker says 'Hello, monster.'"),
    # do_snoop through the body: no descriptor on the switched immortal,
    # and the body's trust is Lowgod's 58 (handler.c get_trust 707-708)
    ("Harnessimp: snoop self", "Cancelling all snoops."),
    ("Harnessimp: snoop lowgod (switched)", "No descriptor to snoop."),
    ("Harnessimp: snoop wimpy", "Ok."),
    ("Lowgod: say Snooped through the body.", "monster wimpy> You say 'Snooped through the body.'"),
    # return: the original is back in d->character before the output goes
    ("Lowgod: return", "Lowgod> You return to your original body."),
    ("Lowgod: say Back in my own body.", "Lowgod> You say 'Back in my own body.'"),
    # the trust gate reads the imp's 60 through its body; the wimpy
    # monster has no link after the return
    ("Lowgod: snoop 2.monster", "You failed."),
    ("Lowgod: snoop wimpy", "No descriptor to snoop."),
]

# (step label, text that must not be there)
ABSENT = [
    ("Lowgod: say Nobody snoops this.", "> You say 'Nobody snoops this.'"),
    ("Lowgod: switch wimpy", "Lowgod> "),
    ("Lowgod: say A monster speaks.", "Lowgod> "),
    ("Lowgod: return", "monster wimpy> "),
]


def test_the_report_is_clean():
    assert "| Result | exit 0: 0 hunks not allowed (0 timing, 0 trace)," in REPORT.read_text()


@pytest.mark.parametrize("label, text", PRESENT)
def test_the_report_shows_each_branch_by_its_own_text(label, text):
    assert any(label == got and text in body for got, body in _sections()), (label, text)


@pytest.mark.parametrize("label, text", ABSENT)
def test_the_report_has_no_wrong_name(label, text):
    bodies = [body for got, body in _sections() if got == label]
    assert len(bodies) == 1 and text not in bodies[0], (label, text)
