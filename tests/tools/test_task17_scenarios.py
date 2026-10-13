"""The wave-2 systems and persistence sweep (parity wave 4, Task 17): the
runner's second boot (s.restart), a login from another loopback address
(s.login source=), and the shape of the Task 17 scenarios.

Pure Python: fake servers and clients stand in for the two real servers,
except one test that opens a real loopback socket.
"""

import socket

import pytest

from tools.difftest import client as client_mod
from tools.difftest import report, scenario, servers


class _FakeServer:
    def __init__(self, name, epoch=1000, code=0):
        self.name = name
        self.port = 0
        self.passes = 0
        self.epoch = epoch
        self.seed = 7
        self.code = code
        self.calls = []
        self.started_epochs = []
        self.started_seeds = []

    def send_steps(self, n):
        pass

    def wait_acks(self, n):
        self.passes += n

    def exit_status(self):
        return None

    def wait_exit(self, timeout):
        return self.code

    def stop(self, graceful=True):
        self.calls.append(("stop", graceful))
        return self.code

    def start(self):
        self.calls.append(("start",))
        self.started_epochs.append(self.epoch)
        self.started_seeds.append(self.seed)
        return self


class _FakeClient:
    def __init__(self, server, script, closed_at=None):
        self.server = server
        self.script = dict(script)
        self.closed_at = closed_at
        self.text = ""
        self.closed = False
        self.sequences = []
        self.sent = []

    def send_line(self, line):
        self.sent.append(line)

    def pump(self, wait=0.0):
        self.text += self.script.pop(self.server.passes, "")
        if self.closed_at is not None and self.server.passes >= self.closed_at:
            self.closed = True

    def close(self):
        pass


def _ended_session():
    """A session whose only player's connections closed at s.final's
    first pass, so both servers have ended."""
    fakes = {"stock": _FakeServer("stock"), "port": _FakeServer("port")}
    run = report.RunRecord(scenario="unit", seed=7, epoch=1000)  # the fake servers' seed
    s = scenario.Session(fakes, run, timeout=1)
    s.players["Imp"] = {side: _FakeClient(fakes[side], {}, 1) for side in fakes}
    s.final("Imp", "reboot")
    return s, run


def test_restart_needs_an_ended_run():
    fakes = {"stock": _FakeServer("stock"), "port": _FakeServer("port")}
    s = scenario.Session(fakes, report.RunRecord(scenario="unit", seed=1, epoch=0), timeout=1)
    with pytest.raises(scenario.ScenarioError):
        s.restart()


def test_restart_boots_both_servers_again_and_steps_can_follow():
    s, run = _ended_session()
    for side in ("stock", "port"):
        s.servers[side].passes = 9  # nine passes ran: three seconds of the clock, rounded up
    step = s.restart()
    assert step.kind == "restart" and step.label == "restart"
    for side in ("stock", "port"):
        server = s.servers[side]
        assert server.calls == [("stop", True), ("start",)]
        assert server.started_epochs == [1003]
        assert server.passes == 0
    assert "epoch 1003" in step.note
    assert s.ended is None
    s.step(2)  # a step can follow now
    assert s.drain() is not None, "the final drain runs again after a restart"
    assert report.analyze(run, allows=[]).hunks == []


def test_restart_takes_the_same_given_epoch_on_both_servers():
    s, run = _ended_session()
    s.servers["stock"].passes, s.servers["port"].passes = 4, 8
    s.restart(epoch=5000)
    assert s.servers["stock"].started_epochs == s.servers["port"].started_epochs == [5000]


def test_restart_keeps_the_runs_seed_or_takes_a_new_one_on_both_servers():
    s, run = _ended_session()
    s.restart()
    assert s.servers["stock"].started_seeds == s.servers["port"].started_seeds == [7]
    assert "seed 7" in run.steps[-1].note
    s.players["Imp"] = {side: _FakeClient(s.servers[side], {}, 1) for side in ("stock", "port")}
    s.final("Imp", "reboot")
    s.restart(seed=4)
    assert s.servers["stock"].started_seeds == s.servers["port"].started_seeds == [7, 4]
    assert "seed 4" in run.steps[-1].note
    # A later restart with no seed goes back to the run's seed (finding 5).
    s.players["Imp"] = {side: _FakeClient(s.servers[side], {}, 1) for side in ("stock", "port")}
    s.final("Imp", "reboot")
    s.restart()
    assert s.servers["stock"].started_seeds == s.servers["port"].started_seeds == [7, 4, 7]


def test_the_default_epoch_is_the_same_on_both_servers_when_their_passes_differ():
    s, run = _ended_session()
    s.servers["stock"].passes, s.servers["port"].passes = 4, 8
    s.restart()
    assert s.servers["stock"].started_epochs == s.servers["port"].started_epochs == [1002]


def test_restart_reports_an_ended_run_that_exited_with_an_error():
    s, run = _ended_session()
    s.servers["port"].code = 1
    with pytest.raises(servers.HarnessError) as caught:
        s.restart()
    assert caught.value.server == "port"


class _RecordingClient:
    made = []

    def __init__(self, side, port, timeout, source=None):
        self.args = (side, port, timeout, source)
        _RecordingClient.made.append(self)
        self.text = "<<20>> "
        self.closed = False
        self.sequences = []

    def send_line(self, line):
        self.text += "\n\r<<20>> "  # the sentinel prompt that ends each command

    def pump(self, wait=0.0):
        pass

    def close(self):
        pass


def test_login_from_a_source_address_passes_it_to_each_client_and_names_it(monkeypatch):
    monkeypatch.setattr(scenario, "Client", _RecordingClient)
    _RecordingClient.made = []
    fakes = {"stock": _FakeServer("stock"), "port": _FakeServer("port")}
    run = report.RunRecord(scenario="unit", seed=1, epoch=0)
    s = scenario.Session(fakes, run, timeout=1)
    s.login("Banned", source="127.0.0.2")
    assert [c.args[3] for c in _RecordingClient.made] == ["127.0.0.2", "127.0.0.2"]
    assert run.steps[0].label == "login Banned from 127.0.0.2"
    assert s.imp is None


def test_login_as_the_imp_sets_the_sessions_imp(monkeypatch):
    monkeypatch.setattr(scenario, "Client", _RecordingClient)
    fakes = {"stock": _FakeServer("stock"), "port": _FakeServer("port")}
    s = scenario.Session(fakes, report.RunRecord(scenario="unit", seed=1, epoch=0), timeout=1)
    s.login("Harnessimp", imp=True)
    assert s.imp == "Harnessimp"


def test_a_client_with_a_source_connects_from_that_address():
    listener = socket.socket()
    listener.bind(("127.0.0.1", 0))
    listener.listen(1)
    try:
        conn = client_mod.Client("stock", listener.getsockname()[1], 2.0, source="127.0.0.2")
        accepted, address = listener.accept()
        accepted.close()
        conn.close()
    finally:
        listener.close()
    assert address[0] == "127.0.0.2"


# --- the Task 17 scenarios -------------------------------------------------------

from tools.difftest.scenarios import bans, music, notes, persist, weather  # noqa: E402

# Commands that set a wait state in stock (act_move.c move_char 188,
# do_recall 1441; act_comm.c do_save 1456; magic.c do_cast).
LAG_WORDS = {"north", "south", "east", "west", "up", "down", "recall", "save", "cast"}


class _Step:
    outputs = {}


class Recorder:
    def __init__(self):
        self.calls = []

    def make_imp(self, name):
        self.calls.append(("make_imp", name))

    def login(self, name, password=None, answers=(), closes=False, player=None, source=None, imp=False):
        self.calls.append(("login", name, closes, source, imp))

    def cmd(self, who, line):
        self.calls.append(("cmd", who, line))
        return _Step()

    def wait_out(self, who):
        self.calls.append(("wait", who))

    def step(self, n=1):
        self.calls.append(("step", n))
        return _Step()

    def seed(self, n):
        self.calls.append(("seed", n))

    def rngcheck(self):
        self.calls.append(("rng",))

    def final(self, who, line):
        self.calls.append(("final", who, line))

    def restart(self, epoch=None, seed=None):
        self.calls.append(("restart", epoch, seed))


def _record(module):
    rec = Recorder()
    module.steps(rec)
    return rec.calls


SCENARIOS = (notes, bans, music, persist, weather)


@pytest.mark.parametrize("module", SCENARIOS, ids=lambda m: m.__name__.rsplit(".", 1)[-1])
def test_every_lagging_command_is_waited_out(module):
    """Global Constraints, "Sweep scenarios wait out lag"."""
    calls = _record(module)
    for index, call in enumerate(calls):
        if call[0] != "cmd" or call[2].split(" ", 1)[0] not in LAG_WORDS:
            continue
        assert calls[index + 1] == ("wait", call[1]), (index, call, calls[index + 1])


@pytest.mark.parametrize("module", SCENARIOS, ids=lambda m: m.__name__.rsplit(".", 1)[-1])
def test_each_boot_logs_the_imp_in_and_seeds_before_its_checks(module):
    """Diff Protocol step 1, for every boot: the imp first, then a seed
    before any rngcheck; each section reseeds."""
    calls = _record(module)
    kinds = [call[0] for call in calls]
    assert kinds[0] == "make_imp"
    boots = [0] + [i for i, kind in enumerate(kinds) if kind == "restart"]
    for start, end in zip(boots, boots[1:] + [len(kinds)]):
        part = kinds[start:end]
        if "rng" not in part:
            continue
        assert part.index("seed") < part.index("rng")
        if start:
            imp_logins = [c for c in calls[start:end] if c[0] == "login" and c[4]]
            assert imp_logins, "the imp logs in again after the restart at %d" % start
    assert kinds.count("seed") >= 5


def test_the_notes_sweep_types_every_board_and_subcommand():
    lines = [call[2] for call in _record(notes) if call[0] == "cmd"]
    for board in ("note", "idea", "news", "changes", "penalty"):
        used = {line.split(" ", 2)[1] if " " in line else "" for line in lines if line.split(" ")[0] == board}
        for sub in ("list", "read", "to", "subject", "+", "post"):
            assert sub in used, (board, sub)
    note_subs = {line.split(" ", 2)[1] for line in lines if line.startswith("note ")}
    for sub in ("-", "format", "show", "clear", "remove", "delete", "catchup", "send", "forward"):
        assert sub in note_subs, sub
    assert "unread" in lines


def test_the_notes_sweep_reboots_to_each_expiry():
    restarts = [call for call in _record(notes) if call[0] == "restart"]
    assert [r[1] for r in restarts] == [None, notes.EPOCH + 15 * notes.DAY, notes.EPOCH + 29 * notes.DAY]


def test_the_bans_sweep_logs_in_from_the_banned_addresses():
    logins = [call for call in _record(bans) if call[0] == "login"]
    sources = {call[3] for call in logins}
    assert {bans.HOST, bans.MIDDLE} <= sources
    refused = [call for call in logins if call[2]]
    assert len(refused) >= 10


def _game_clock(epoch):
    """Stock db.c boot_db 260-269: the hour and month an epoch boots at."""
    lhour = (epoch - 650336715) // 60
    lday = lhour // 24
    return lhour % 24, (lday // 35) % 17


def test_the_weather_boots_at_hour_17_in_a_wet_and_a_dry_month():
    hour, month = _game_clock(weather.WET_EPOCH)
    assert hour == 17 and 9 <= month <= 16  # update.c 503-506: pressure pulled toward 985
    hour, month = _game_clock(weather.DRY_EPOCH)
    assert hour == 17 and month < 7  # range 1-80 at boot, pressure pulled toward 1015
    restarts = [call for call in _record(weather) if call[0] == "restart"]
    assert restarts == [
        ("restart", weather.WET_EPOCH, weather.WET_SEED),
        ("restart", weather.DRY_EPOCH, weather.DRY_SEED),
    ]
    steps = [call for call in _record(weather) if call[0] == "step"]
    assert sum(n for _, n in steps) >= 31 * 480  # PULSE_AREA: an empty area resets at age 31


def test_the_weather_seeds_give_the_stated_boot_skies():
    """Stock db.c boot_db 274-288: the first draw after the seed sets the
    pressure; <= 980 is lightning, > 1020 cloudless."""
    from rom24 import game_utils, stock_rng

    stock_rng.srandom(weather.WET_SEED)
    assert 960 + game_utils.number_range(1, 50) <= 980
    stock_rng.srandom(weather.DRY_SEED)
    assert 960 + game_utils.number_range(1, 80) > 1020


def test_the_persist_sweep_snapshots_three_times():
    calls = _record(persist)
    scores = [call for call in calls if call == ("cmd", persist.KEEPER, "score")]
    assert len(scores) == 3
    assert ("final", persist.IMP, "reboot") in calls
