"""The immortal-command sweep (parity wave 4, Task 16): the runner's
scenario-final step, and the shape of the imm_* scenarios.

Pure Python: fake servers and clients stand in for the two real servers.
"""

import pytest

from tools.difftest import report, scenario, servers
from tools.difftest.scenarios import communication, imm_info, imm_punish, imm_reboot, imm_server, imm_switch, imm_world


class _FakeServer:
    """``exits_at``: a pass after which the process has already exited
    (None: it runs until the session waits for its exit).
    ``keeps_running``: it never exits by itself. ``code``: its exit
    status."""

    def __init__(self, name, code=0, game_dir=None):
        self.name = name
        self.port = 0
        self.passes = 0
        self.exits_at = None
        self.keeps_running = False
        self.code = code
        self.game_dir = game_dir
        self.sent = 0

    def send_steps(self, n):
        self.sent += n

    def wait_acks(self, n):
        self.passes += n

    def exit_status(self):
        if self.exits_at is not None and self.passes >= self.exits_at:
            return self.code
        return None

    def wait_exit(self, timeout):
        return None if self.keeps_running else self.code


class _FakeClient:
    """Gets ``script[k]`` after pass k of its server; the server closes
    the connection at pass ``closed_at``."""

    def __init__(self, server, script, closed_at=None):
        self.server = server
        self.script = dict(script)
        self.closed_at = closed_at
        self.text = ""
        self.closed = False
        self.sent = []
        self.sequences = []

    def send_line(self, line):
        self.sent.append(line)

    def pump(self, wait=0.0):
        self.text += self.script.pop(self.server.passes, "")
        if self.closed_at is not None and self.server.passes >= self.closed_at:
            self.closed = True

    def close(self):
        pass


def _session(players, cap=200):
    """``players`` maps a name to ((stock script, stock close pass), (port
    script, port close pass))."""
    fakes = {"stock": _FakeServer("stock"), "port": _FakeServer("port")}
    run = report.RunRecord(scenario="unit", seed=1, epoch=0)
    s = scenario.Session(fakes, run, timeout=1, cap=cap)
    for name, ((stock_script, stock_close), (port_script, port_close)) in players.items():
        s.players[name] = {
            "stock": _FakeClient(fakes["stock"], stock_script, stock_close),
            "port": _FakeClient(fakes["port"], port_script, port_close),
        }
    return s, run


def test_final_runs_passes_until_each_server_has_closed_every_connection():
    """Stock do_shutdown and do_reboot (act_wiz.c 2005-2062) set merc_down
    and close every socket; the pass is acked and the server exits
    (comm.c game_loop_unix: while (!merc_down)). A further pass would
    write to a dead server, so the step stops at the close."""
    shut = "Shutdown by Imp.\n\r\n\r"
    s, run = _session(
        {
            "Imp": (({1: shut}, 1), ({1: shut.replace("\n\r", "\r\n")}, 1)),
            "Mort": (({1: shut}, 1), ({1: shut.replace("\n\r", "\r\n")}, 1)),
        }
    )
    step = s.final("Imp", "shutdown")
    assert step.kind == "final" and step.label == "Imp: shutdown"
    assert s.players == {}, "every connection closed"
    assert step.passes == {"stock": 1, "port": 1}
    assert s.servers["stock"].passes == s.servers["port"].passes == 1
    assert step.outputs["Mort"]["stock"] == "Shutdown by Imp.\n\n[connection closed]\n"
    assert report.analyze(run, allows=[]).hunks == []


def test_after_final_the_drain_runs_no_pass_and_no_step_can_follow():
    s, run = _session({"Imp": (({}, 1), ({}, 1))})
    s.final("Imp", "reboot")
    assert s.drain() is None
    assert len(run.steps) == 1 and s.servers["stock"].passes == 1
    with pytest.raises(scenario.ScenarioError):
        s.step(1)


def test_a_server_that_closes_later_gets_a_timing_hunk_and_the_ended_one_runs_no_more_passes():
    s, run = _session({"Imp": (({}, 1), ({}, 2))})
    step = s.final("Imp", "shutdown")
    assert step.passes == {"stock": 1, "port": 2}
    assert s.servers["stock"].passes == 1 and s.servers["port"].passes == 2
    hunks = report.analyze(run, allows=[]).hunks
    assert [(h.hunk.kind, h.hunk.port, h.hunk.stock) for h in hunks] == [
        ("timing", ["ended at pass 2"], ["ended at pass 1"])
    ]


def test_a_server_that_closes_every_connection_but_keeps_running_is_a_harness_failure():
    """Review M5: closing the sockets is not enough; the server must exit
    (stock main() returns after game_loop_unix). One that keeps running
    is reported, not passed."""
    s, run = _session({"Imp": (({}, 1), ({}, 1))})
    s.servers["port"].keeps_running = True
    with pytest.raises(servers.HarnessError) as caught:
        s.final("Imp", "shutdown")
    assert caught.value.server == "port"
    assert "did not exit" in caught.value.message


def test_a_server_that_exits_before_closing_its_connections_gets_no_more_passes():
    """Review M5: check the process before each extra pass, so a dead
    server is named as dead, not as a lockstep fault."""
    s, run = _session({"Imp": (({}, 1), ({}, 3))})
    s.servers["port"].exits_at = 1
    with pytest.raises(servers.HarnessError) as caught:
        s.final("Imp", "shutdown")
    assert caught.value.server == "port"
    assert "exited" in caught.value.message and "before" in caught.value.message
    assert s.servers["port"].sent == 1, "no pass is sent to a server that has exited"


def test_final_notes_each_servers_exit_status():
    s, run = _session({"Imp": (({}, 1), ({}, 1))})
    step = s.final("Imp", "shutdown")
    assert "stock 0" in step.note and "port 0" in step.note


def test_files_compares_what_each_server_wrote_in_its_game_directory(tmp_path):
    """Review M4: dump writes mem.dmp, mob.dmp and obj.dmp in the
    server's working directory (stock db.c do_dump 2806, 2896 and 2911:
    fopen with a bare name); the step compares them by content."""
    s, run = _session({"Imp": (({}, None), ({}, None))})
    for side in ("stock", "port"):
        game_dir = tmp_path / side
        game_dir.mkdir()
        s.servers[side].game_dir = game_dir
        (game_dir / "mob.dmp").write_text("\nMobile Analysis\n#3000   1 active   0 killed     the wizard\n")
    (tmp_path / "port" / "mob.dmp").write_text("\nMobile Analysis\n#3000   2 active   0 killed     the wizard\n")
    step = s.files("mob.dmp", "obj.dmp")
    assert step.kind == "files" and step.label == "files: mob.dmp obj.dmp"
    assert s.servers["stock"].passes == 0, "no pass runs"
    hunks = report.analyze(run, allows=[]).hunks
    assert [(h.player, h.hunk.kind, h.hunk.port, h.hunk.stock) for h in hunks] == [
        (
            "mob.dmp",
            "changed",
            ["#3000   2 active   0 killed     the wizard"],
            ["#3000   1 active   0 killed     the wizard"],
        )
    ]
    assert step.outputs["obj.dmp"]["stock"] == step.outputs["obj.dmp"]["port"] == "[no file obj.dmp]\n"


def test_files_compares_a_file_that_has_another_name_on_the_port(tmp_path):
    """Wave 5 Task 12, the wave-5 ruling "bug and typo file names stay":
    stock writes bugs.txt and typos.txt (merc.h 2050-2051), the port
    bug.txt and typo.txt; a sweep compares the contents across the two
    names."""
    s, run = _session({"Imp": (({}, None), ({}, None))})
    for side in ("stock", "port"):
        (tmp_path / side).mkdir()
        s.servers[side].game_dir = tmp_path / side
    (tmp_path / "stock" / "bugs.txt").write_text("[    2] Pilgrim: a bug\n")
    (tmp_path / "port" / "bug.txt").write_text("[    2] Pilgrim: a bug\n")
    (tmp_path / "stock" / "typos.txt").write_text("[    2] Pilgrim: a typo\n")
    (tmp_path / "port" / "typo.txt").write_text("[    2] Pilgrim: another\n")
    step = s.files(("bugs.txt", "bug.txt"), ("typos.txt", "typo.txt"))
    assert step.kind == "files"
    assert step.label == "files: bugs.txt (port bug.txt) typos.txt (port typo.txt)"
    assert s.servers["stock"].passes == 0, "no pass runs"
    assert step.outputs["bugs.txt (port bug.txt)"] == {
        "stock": "[    2] Pilgrim: a bug\n",
        "port": "[    2] Pilgrim: a bug\n",
    }
    hunks = report.analyze(run, allows=[]).hunks
    assert [(h.player, h.hunk.port, h.hunk.stock) for h in hunks] == [
        ("typos.txt (port typo.txt)", ["[    2] Pilgrim: another"], ["[    2] Pilgrim: a typo"])
    ]


def test_files_reads_each_name_on_its_own_server_only(tmp_path):
    s, run = _session({"Imp": (({}, None), ({}, None))})
    for side in ("stock", "port"):
        (tmp_path / side).mkdir()
        s.servers[side].game_dir = tmp_path / side
    (tmp_path / "stock" / "bug.txt").write_text("stock's file of the port's name\n")
    (tmp_path / "port" / "bugs.txt").write_text("port's file of stock's name\n")
    step = s.files(("bugs.txt", "bug.txt"))
    assert step.outputs["bugs.txt (port bug.txt)"] == {
        "stock": "[no file bugs.txt]\n",
        "port": "[no file bug.txt]\n",
    }


def test_a_server_that_never_closes_its_connections_is_a_harness_failure():
    s, run = _session({"Imp": (({}, 1), ({}, None))}, cap=4)
    with pytest.raises(servers.HarnessError) as caught:
        s.final("Imp", "shutdown")
    assert caught.value.server == "port"
    assert "4 passes" in caught.value.message


# --- the imm_* scenarios -------------------------------------------------------

IMM_SCENARIOS = (imm_info, imm_punish, imm_world, imm_switch, imm_server, imm_reboot)

# Every cmd_table entry above LEVEL_HERO in stock interp.c (64-358), by
# name: the commands the sweep must type. The stock tree is git-ignored,
# so the list is kept here.
STOCK_IMMORTAL_COMMANDS = (
    "at goto guild sockets wizhelp advance dump trust violate allow ban deny disconnect flag freeze permban "
    "protect reboo reboot set shutdow shutdown wizlock force load newlock nochannels noemote noshout notell "
    "pecho pardon purge restore sla slay teleport transfer poofin poofout gecho holylight incognito invis log "
    "memory mwhere owhere peace penalty echo return snoop stat string switch wizinvis vnum zecho clone wiznet "
    "immtalk imotd : smote prefi prefix"
).split()


class Recorder:
    def __init__(self):
        self.calls = []

    def make_imp(self, name):
        self.calls.append(("make_imp", name))

    def login(self, name, answers=(), closes=False, player=None):
        self.calls.append(("login", name))

    def cmd(self, who, line):
        self.calls.append(("cmd", who, line))

    def send(self, who, line, passes=1):
        self.calls.append(("send", who, line))

    def final(self, who, line):
        self.calls.append(("final", who, line))

    def files(self, *names):
        self.calls.append(("files",) + names)

    def wait_out(self, who):
        self.calls.append(("wait", who))

    def step(self, n=1):
        self.calls.append(("step", n))

    def drop(self, who):
        self.calls.append(("drop", who))

    def seed(self, n):
        self.calls.append(("seed", n))

    def rngcheck(self):
        self.calls.append(("rng",))


def _recorded(module):
    recorder = Recorder()
    module.steps(recorder)
    return recorder.calls


def _typed_words(calls):
    words = set()
    for call in calls:
        if call[0] in ("cmd", "send", "final") and call[2]:
            line = call[2]
            words.add(":" if line.startswith(":") else line.split()[0])
            if line.startswith("at ") and len(line.split()) > 2:
                words.add(line.split()[2])  # the command that `at` runs
    return words


def test_the_sweep_types_every_stock_immortal_command():
    typed = set()
    for module in IMM_SCENARIOS + (communication,):  # Task 12 ran immtalk and ":"
        typed |= _typed_words(_recorded(module))
    assert [name for name in STOCK_IMMORTAL_COMMANDS if name not in typed] == []


def test_each_imm_scenario_seeds_after_the_imp_and_checks_the_rng_at_each_section_end():
    for module in IMM_SCENARIOS:
        calls = _recorded(module)
        assert calls[0] == ("make_imp", "Harnessimp"), module.__name__
        assert calls[1][0] == "seed", module.__name__
        seeds = [c[1] for c in calls if c[0] == "seed"]
        assert len(seeds) == len(set(seeds)), "each section has its own seed: %s" % module.__name__
        for index, call in enumerate(calls):
            if call[0] == "seed" and index > 1:
                assert calls[index - 1] == ("rng",), "%s: a section ends with an rngcheck" % module.__name__


def test_shutdown_and_reboot_are_each_the_last_step_of_their_scenario():
    for module, line in ((imm_server, "shutdown"), (imm_reboot, "reboot")):
        calls = _recorded(module)
        assert calls[-1][0] == "final" and calls[-1][2] == line
        assert [c for c in calls if c[0] == "final"] == [calls[-1]]
    for module in (imm_info, imm_punish, imm_world, imm_switch):
        assert not [c for c in _recorded(module) if c[0] == "final"], module.__name__


def test_a_shout_from_the_switched_body_is_waited_out():
    """Stock act_comm.c do_shout sets WAIT_STATE(ch, 12); the next line
    from that player must wait it out (Global Constraints "Sweep
    scenarios wait out lag")."""
    calls = _recorded(imm_switch)
    for index, call in enumerate(calls):
        if call[0] == "cmd" and call[2].startswith("shout "):
            assert calls[index + 1] == ("wait", call[1])


def test_lines_typed_while_a_prefix_is_set_go_with_send():
    """Stock comm.c bust_a_prompt 1450-1451 writes the prefix after the
    prompt, so the sentinel prompt no longer ends those steps."""
    calls = _recorded(imm_info)
    start = calls.index(("send", imm_info.IMP, "prefix say"))
    end = calls.index(("cmd", imm_info.IMP, "prefix"), start)
    assert all(c[0] == "send" for c in calls[start:end])


DIRECTIONS = ("north", "east", "south", "west", "up", "down")


def test_moves_and_kills_are_waited_out():
    """Stock act_move.c move_char 188 sets WAIT_STATE(ch, 1) and
    fight.c do_kill sets WAIT_STATE(ch, PULSE_VIOLENCE); the player's
    next line waits it out (Global Constraints "Sweep scenarios wait out
    lag")."""
    for module in IMM_SCENARIOS:
        calls = _recorded(module)
        for index, call in enumerate(calls):
            if call[0] != "cmd":
                continue
            words = call[2].split()
            moved = words[0] in DIRECTIONS or (words[0] == "at" and words[-1] in DIRECTIONS)
            if moved or words[0] == "kill":
                later = [c for c in calls[index + 1 :] if len(c) > 1 and c[1] == call[1]]
                assert later[:1] in ([], [("wait", call[1])]), "%s: %s" % (module.__name__, call)
