"""The idle sweeps (tools/difftest/scenarios/idle.py and idle_mortal.py,
parity wave 4, Task 10). Pure Python: a recording session stands in for
the two servers, and a small area file for the git-ignored stock areas."""

from tools.difftest.scenarios import idle, idle_mortal

AREA = """#AREA
mini.are~
Mini~
{ 5 10} Tester  A mini area~
100 199

#MOBILES
#100
guard~
a guard~
A guard is here.
~
A guard.
~
human~
B 0 0 0
1 0 1d1+1 1d1+1 1d1+1 pound
0 0 0 0
0 0 0 0
stand stand male 0
0 0 medium 0
#0

#ROOMS
#120
A room~
A room.
~
0 0 0
S
#121
An empty room~
Empty.
~
0 0 0
S
#122
A third room~
Third.
~
0 0 0
S
#0

#RESETS
M 0 100 1 122 1	* a guard
M 0 100 2 120 1	* a guard
S

#$
"""


class Recorder:
    """The scenario API, recording each call and counting lockstep passes:
    a command or rngcheck that is not lagged takes one pass."""

    def __init__(self):
        self.calls = []
        self.passes = 0

    def make_imp(self, name):
        self.calls.append(("make_imp", name))

    def login(self, name):
        self.calls.append(("login", name))

    def cmd(self, who, line):
        self.calls.append(("cmd", who, line))
        self.passes += 1

    def wait_out(self, who):
        self.calls.append(("wait", who))

    def seed(self, n):
        self.calls.append(("seed", n))
        self.passes += 1

    def rngcheck(self):
        self.calls.append(("rng",))
        self.passes += 1

    def step(self, n):
        self.calls.append(("step", n))
        self.passes += n


def test_mob_rooms_lists_each_room_an_m_reset_fills_in_file_order(tmp_path):
    (tmp_path / "area.lst").write_text("mini.are\n$\n")
    (tmp_path / "mini.are").write_text(AREA, encoding="latin-1")
    ((index, area, rooms),) = idle.mob_rooms(tmp_path)
    assert index == 0
    assert area.file == "mini.are"
    # Room order is the file's, not the resets'; the empty room is skipped.
    assert rooms == [120, 122]


def _idle_part(recorder, first_seed):
    """The calls from the idle seed to the last idle rngcheck."""
    start = recorder.calls.index(("seed", first_seed))
    idle_calls = recorder.calls[start:]
    end = 2 + 2 * idle.IDLE_CHECKS
    return idle_calls[:end]


def test_idle_runs_4000_passes_with_an_rngcheck_every_4(monkeypatch):
    """The brief: step 4,000 passes, with rngcheck every 4 passes."""
    monkeypatch.setattr(idle, "mob_rooms", lambda: [])
    recorder = Recorder()
    idle.steps(recorder)
    assert recorder.calls[:3] == [
        ("make_imp", idle.IMP),
        ("cmd", idle.IMP, "goto %d" % idle.QUIET_ROOM),
        ("seed", idle.IDLE_SEED),
    ]
    part = _idle_part(recorder, idle.IDLE_SEED)
    assert part[:2] == [("seed", idle.IDLE_SEED), ("rng",)]
    loop = part[2:]
    assert loop == [("step", 3), ("rng",)] * 1000
    passes = sum(call[1] if call[0] == "step" else 1 for call in loop)
    assert passes == 4000
    # The whole scenario, with no mob rooms to visit: the goto, the seed
    # and the first rngcheck take a pass each, then the 4,000-pass loop.
    # Nothing else runs (wave 4 parked minor 7: Recorder.passes is checked).
    assert recorder.passes == 3 + 4000


def test_idle_census_reseeds_per_area_and_visits_each_mob_room(monkeypatch):
    monkeypatch.setattr(idle, "mob_rooms", lambda: [(0, None, [3001, 3002]), (4, None, [3100])])
    recorder = Recorder()
    idle.steps(recorder)
    census = recorder.calls[-7:]
    assert census == [
        ("seed", 9000),
        ("cmd", idle.IMP, "goto 3001"),
        ("cmd", idle.IMP, "goto 3002"),
        ("rng",),
        ("seed", 9004),
        ("cmd", idle.IMP, "goto 3100"),
        ("rng",),
    ]


def test_idle_mortal_never_types_for_the_mortal_during_the_idle():
    """The mortal must send nothing while it idles: stock resets its idle
    timer on any input (comm.c 736-738), so the void would never come."""
    recorder = Recorder()
    idle_mortal.steps(recorder)
    part = _idle_part(recorder, idle_mortal.IDLE_SEED)
    assert part[2:] == [("step", 3), ("rng",)] * 1000
    assert ("login", idle_mortal.MORTAL) in recorder.calls
    # Each cast's lag is waited out before the imp's next command.
    for i, call in enumerate(recorder.calls):
        if call[0] == "cmd" and call[2].startswith("cast "):
            assert recorder.calls[i + 1] == ("wait", idle_mortal.IMP)
