"""The mortal-command sweep (tools/difftest/scenarios/mortal_more.py),
parity wave 5, Task 12.

Pure Python: a recording session stands in for the two servers."""

from tools.difftest.scenarios import mortal_more

M = mortal_more


class Recorder:
    def __init__(self):
        self.calls = []

    def make_imp(self, name):
        self.calls.append(("make_imp", name))

    def login(self, name, answers=(), player=None, until=None, imp=False):
        self.calls.append(("login", name))

    def cmd(self, who, line, label=None):
        self.calls.append(("cmd", who, line))

    def wait_out(self, who):
        self.calls.append(("wait", who))

    def seed(self, n):
        self.calls.append(("seed", n))

    def rngcheck(self):
        self.calls.append(("rng",))

    def files(self, *names):
        self.calls.append(("files",) + names)


def _calls():
    rec = Recorder()
    M.steps(rec)
    return rec.calls


# The lines that set a wait state in stock's transcript (fight.c do_murder
# 2711, do_kill 2645, do_backstab 2779; magic.c do_cast 537; healer.c
# do_heal 160), by (who, line, which use of that line).
LAGS = [
    (M.PILGRIM, "murder beggar", 0),
    (M.PILGRIM, "murder %s" % M.RIVAL, 1),  # the first is refused by is_safe
    (M.RIVAL, "cast summon %s" % M.PILGRIM, 0),
    (M.RIVAL, "cast summon %s" % M.PILGRIM, 1),
    (M.PILGRIM, "bs beggar", 1),  # the first finds the beggar hurt
    (M.PILGRIM, "hit beggar", 0),
    (M.PILGRIM, "heal light", 1),  # the first has no gold
    (M.PILGRIM, "heal mana", 0),
    (M.PILGRIM, "heal refresh", 0),
]


def test_every_lagging_command_is_waited_out():
    """Global Constraints, "Sweep scenarios wait out lag": the player's next
    call is a wait_out, and only the imp acts in between."""
    calls = _calls()
    for who, line, nth in LAGS:
        at = [i for i, call in enumerate(calls) if call == ("cmd", who, line)][nth]
        later = next(call for call in calls[at + 1 :] if call[0] in ("cmd", "wait") and call[1] != M.IMP)
        assert later == ("wait", who), (who, line, nth, later)


def test_each_section_seeds_first_and_checks_the_rng_last():
    calls = _calls()
    seeds = [i for i, call in enumerate(calls) if call[0] == "seed"]
    assert [calls[i][1] for i in seeds] == [M.SEED + n for n in range(13)]
    for i in seeds[1:]:
        assert calls[i - 1] == ("rng",), calls[i - 3 : i + 1]
    assert calls[-1] == ("rng",)


def test_bug_and_typo_files_are_compared_across_the_two_names():
    """Wave-5 ruling "bug and typo file names stay"."""
    calls = _calls()
    files = [call for call in calls if call[0] == "files"]
    assert files == [("files", ("bugs.txt", "bug.txt"), ("typos.txt", "typo.txt"))]
    at = calls.index(files[0])
    typed = [call[2] for call in calls[:at] if call[0] == "cmd"]
    assert any(line.startswith("bug ") for line in typed) and "bug" in typed
    assert any(line.startswith("typo ") for line in typed) and "typo" in typed


def test_the_sweep_types_every_command_the_audit_listed():
    words = {call[2].split()[0] if call[2][:1].isalnum() else call[2][:1] for call in _calls() if call[0] == "cmd"}
    listed = "hit areas bug compare consider count info read socials show typo alia brief combine compact delet"
    listed += " noloot nosummon outfit heal bs murde murder gain go qui rent '"
    assert set(listed.split()) <= words


def test_consider_checks_each_side_of_each_level_gap():
    """act_info.c do_consider 2348-2354: <= -10, -5, -2, 1, 4, 9."""
    for limit in (-10, -5, -2, 1, 4, 9):
        assert limit in M.CONSIDER_GAPS and limit + 1 in M.CONSIDER_GAPS
    calls = _calls()
    levels = [call[2] for call in calls if call[0] == "cmd" and call[2].startswith("set char beggar level ")]
    assert ["set char beggar level %d" % (M.PILGRIM_LEVEL + gap) for gap in M.CONSIDER_GAPS] == [
        line for line in levels if int(line.split()[-1]) not in (5, M.PILGRIM_LEVEL)
    ]
