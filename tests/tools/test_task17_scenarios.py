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
    run = report.RunRecord(scenario="unit", seed=1, epoch=1000)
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
