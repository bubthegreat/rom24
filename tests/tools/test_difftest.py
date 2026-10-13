"""The differential runner (tools/difftest), parity wave 4 Task 8.

The runner plays one scenario on the patched stock C server and on the
Python port at the same time, in lockstep, with the same RNG seed, and
diffs their transcripts.

The first half of this file tests the parts that need no server: the
normalizer, the allowlist, the report and scenario loading. The second
half boots both real servers. Those tests carry the ``stock_c`` marker
and skip when the C build is missing.
"""

import os
import pathlib
import re
import signal
import subprocess
import sys
import time
import types

import pytest

from tools.difftest import allowlist, normalize, report, scenario, servers

REPO = pathlib.Path(__file__).resolve().parents[2]
STOCK_BINARY = REPO / ".superpowers" / "stock_c" / "src" / "rom"
PLAN = REPO / "docs" / "superpowers" / "plans" / "2026-10-12-parity-wave-4.md"
BACKLOG = REPO / "docs" / "superpowers" / "plans" / "2026-10-12-parity-wave-5-backlog.md"

IAC, SB, SE, WILL, WONT, DO, DONT, GA = 255, 250, 240, 251, 252, 253, 254, 249
ECHO, TTYPE, NAWS = 1, 24, 31


# --- normalize ---------------------------------------------------------------


def test_strip_iac_removes_every_negotiation_sequence():
    data = (
        b"Password: "
        + bytes([IAC, WILL, ECHO])
        + b"\n\r"
        + bytes([IAC, DO, TTYPE, IAC, DO, NAWS])
        + b"x"
        + bytes([IAC, SB, TTYPE, 1, IAC, SE])
        + b"<<20>> "
        + bytes([IAC, GA])
        + bytes([IAC, WONT, ECHO, IAC, DONT, NAWS])
    )
    assert normalize.strip_iac(data) == b"Password: \n\rx<<20>> "


def test_strip_iac_keeps_an_escaped_255_as_data():
    assert normalize.strip_iac(b"a" + bytes([IAC, IAC]) + b"b") == b"a\xffb"


def test_iac_filter_handles_a_sequence_split_across_reads():
    stream = normalize.IacFilter()
    out = stream.feed(b"one" + bytes([IAC]))
    out += stream.feed(bytes([WILL]))
    out += stream.feed(bytes([ECHO]) + b"two" + bytes([IAC, SB, NAWS, 0]))
    out += stream.feed(bytes([80, IAC]))
    out += stream.feed(bytes([SE]) + b"three")
    assert out == b"onetwothree"


def test_strip_ansi_removes_color_and_cursor_escapes():
    text = "\x1b[1;31mred\x1b[0m plain \x1b[2J\x1b[Hhome\x1b7"
    assert normalize.strip_ansi(text) == "red plain home"


@pytest.mark.parametrize(
    "raw, expected",
    [
        ("a\n\rb\n\r", "a\nb\n"),  # stock
        ("a\r\nb\r\n", "a\nb\n"),  # the port
        ("\n\r\n\r", "\n\n"),  # stock blank line
        ("\r\n\r\n", "\n\n"),  # the port's blank line
        ("a\nb", "a\nb"),
        ("a\rb", "a\rb"),  # a lone CR is kept: it may be a real difference
    ],
)
def test_fix_newlines_maps_both_line_ends_to_one_newline(raw, expected):
    assert normalize.fix_newlines(raw) == expected


def test_strip_greeting_drops_everything_before_by_what_name():
    text = "   ROM art\n  lots of it\nBy what name do you wish to be known? "
    assert normalize.strip_greeting(text) == "By what name do you wish to be known? "
    assert normalize.strip_greeting("no greeting here") == "no greeting here"


def test_normalize_runs_every_step_in_order():
    raw = b"\x1b[1mART\x1b[0m\r\n" + bytes([IAC, DO, TTYPE]) + b"By what name do you wish to be known? "
    assert normalize.normalize(raw, greeting=True) == "By what name do you wish to be known? "
    assert normalize.normalize("You smile.\n\r\n\r<<20>> ") == "You smile.\n\n<<20>> "


def test_trailing_spaces_go_only_where_both_servers_send_them():
    port = "same \nport only \nboth differ  \nend\n<<20>> "
    stock = "same \nport only\nboth differ \nend\n<<20>> "
    result = normalize.compare(port, stock)
    assert result.port_lines == ["same", "port only ", "both differ", "end", "<<20>>"]
    assert result.stock_lines == ["same", "port only", "both differ", "end", "<<20>>"]
    assert [(h.kind, h.port, h.stock) for h in result.hunks] == [("changed", ["port only "], ["port only"])]


def test_compare_finds_each_hunk_with_its_kind():
    port = "a\nb\nextra\nc\nd"
    stock = "a\nB\nc\nd\nstock tail"
    hunks = normalize.compare(port, stock).hunks
    assert [(h.kind, h.port, h.stock) for h in hunks] == [
        ("changed", ["b", "extra"], ["B"]),
        ("stock only", [], ["stock tail"]),
    ]
    assert normalize.compare("same\n", "same\n").hunks == []


# --- allowlist ---------------------------------------------------------------


def _hunk(port, stock, kind="changed"):
    return normalize.Hunk(kind, port.split("\n") if port else [], stock.split("\n") if stock else [])


def test_an_allow_must_quote_its_ruling():
    with pytest.raises(ValueError, match="quote"):
        allowlist.Allow("*", "x", "y", "the port does this on purpose")
    with pytest.raises(ValueError, match="regex"):
        allowlist.Allow("*", "(", "y", 'ruling: "Bans are by IP only."')
    allowlist.Allow("*", "x", "y", 'ruling: "Bans are by IP only."')


def test_an_allow_matches_by_scenario_glob_and_both_regexes():
    allow = allowlist.Allow("smoke*", r"^Port says", r"^Stock says", 'ruling: "Bans are by IP only."')
    hunk = _hunk("Port says hi", "Stock says hi")
    assert allowlist.find("smoke", hunk, [allow]) is allow
    assert allowlist.find("smoke-two", hunk, [allow]) is allow
    assert allowlist.find("login", hunk, [allow]) is None
    assert allowlist.find("smoke", _hunk("Port says hi", "Other"), [allow]) is None
    # An empty side is the empty string: "^$" matches it.
    only = allowlist.Allow("*", r"^extra$", r"^$", 'ruling: "Bans are by IP only."')
    assert allowlist.find("smoke", _hunk("extra", "", "port only"), [only]) is only


def _ruling_text():
    """The Global Constraints section of the plan, and the wave-5 backlog."""
    plan = PLAN.read_text()
    start = plan.index("## Global Constraints")
    end = plan.index("\n## ", start + 1)
    text = plan[start:end]
    if BACKLOG.is_file():
        text += BACKLOG.read_text()
    return " ".join(text.split())


def test_every_shipped_allow_quotes_a_real_ruling_or_backlog_item():
    rulings = _ruling_text()
    for allow in allowlist.ALLOWS:
        quotes = allowlist.quotes(allow.reason)
        assert quotes, allow
        for quote in quotes:
            assert " ".join(quote.split()) in rulings, "not a ruling: %r" % quote


# --- report ------------------------------------------------------------------


def _step(index, label, kind="cmd", who="Mort", port="", stock="", rng=None, passes=(1, 1)):
    step = report.StepRecord(index=index, label=label, kind=kind, who=who)
    step.outputs[who] = {"port": port, "stock": stock}
    step.passes = {"stock": passes[0], "port": passes[1]}
    step.total_passes = max(passes)
    if rng is not None:
        step.rng = {"stock": rng[0], "port": rng[1]}
    return step


def _run(*steps, failure=None):
    run = report.RunRecord(scenario="unit", seed=7, epoch=1700000000)
    run.steps.extend(steps)
    run.failure = failure
    return run


def test_report_marks_the_first_rng_divergence_after_each_seed_as_drift_start():
    run = _run(
        _step(1, "Imp: rngseed 5", kind="seed", who="Imp", port="<<20>> ", stock="<<20>> "),
        _step(2, "Imp: rngstat", kind="rng", who="Imp", rng=(3, 3)),
        _step(3, "Imp: rngstat", kind="rng", who="Imp", rng=(9, 8)),
        _step(4, "Imp: rngstat", kind="rng", who="Imp", rng=(12, 10)),
        _step(5, "Imp: rngseed 6", kind="seed", who="Imp"),
        _step(6, "Imp: rngstat", kind="rng", who="Imp", rng=(4, 5)),
    )
    analysis = report.analyze(run, allows=[])
    assert analysis.drift_starts == [3, 6]
    text = report.render(run, analysis)
    sections = _sections(text)
    assert "DRIFT START" in sections[3] and "DRIFT START" in sections[6]
    assert "DRIFT START" not in sections[2] + sections[4]
    assert "RNG calls stock 9, port 8" in sections[3]
    assert "9 / 8" in text  # the summary table: stock / port
    assert analysis.exit_code == 1


def _sections(text):
    """The report's per-step sections, by step number."""
    parts = re.split(r"^### Step (\d+)", text, flags=re.M)
    return {int(parts[i]): parts[i + 1] for i in range(1, len(parts), 2)}


def test_report_shows_both_outputs_side_by_side_only_when_they_differ():
    same = "You are carrying:\n     Nothing.\n\n<<20>> "
    run = _run(
        _step(1, "Mort: inventory", port=same, stock=same),
        _step(2, "Mort: look", port="The Temple\nA <b>.\n<<20>> ", stock="The Temple\nA bed.\n<<20>> "),
    )
    analysis = report.analyze(run, allows=[])
    text = report.render(run, analysis)
    step1, step2 = _sections(text)[1], _sections(text)[2]
    assert "<table>" not in step1 and "Same on both" in step1
    assert "<table>" in step2
    assert "A &lt;b&gt;." in step2, "HTML in the outputs is escaped"
    assert "-A bed." in step2 and "+A <b>." in step2  # the hunk, stock "-", port "+"
    assert "2.1" in text  # the hunk id in the triage table
    assert analysis.exit_code == 1


def test_report_shows_a_one_sided_trailing_space():
    run = _run(_step(1, "Mort: look", port="Hi \n<<1>> ", stock="Hi\n<<1>> "))
    text = report.render(run, report.analyze(run, allows=[]))
    assert "+Hi␠" in text
    assert not any(line.endswith(" ") for line in text.splitlines()), "the report has no raw trailing space"


def test_allowed_hunks_give_exit_code_zero_and_name_their_reason():
    allow = allowlist.Allow("uni*", r"<b>", r"bed", 'ruling: "Bans are by IP only."')
    run = _run(_step(1, "Mort: look", port="A <b>.\n<<20>> ", stock="A bed.\n<<20>> "))
    analysis = report.analyze(run, allows=[allow])
    assert analysis.exit_code == 0
    assert "Bans are by IP only." in report.render(run, analysis)


def test_rng_counts_can_be_allowed_too():
    allow = allowlist.Allow("*", r"RNG calls: 9", r"RNG calls: 8", 'backlog: "item 1"')
    run = _run(_step(1, "Imp: rngstat", kind="rng", who="Imp", rng=(8, 9)))
    assert report.analyze(run, allows=[allow]).exit_code == 0


def test_a_failure_names_the_step_and_the_server_and_gives_exit_code_two():
    failure = report.Failure(
        step_index=4, step_label="Mort: look", server="stock", message="server exited with code -9", log_tail="boom"
    )
    run = _run(_step(1, "Mort: look", port="x", stock="x"), failure=failure)
    analysis = report.analyze(run, allows=[])
    assert analysis.exit_code == 2
    text = report.render(run, analysis)
    assert "HARNESS FAILURE" in text
    assert "step 4 (Mort: look): stock: server exited with code -9" in text
    assert "boom" in text


def test_report_lists_passes_per_server():
    run = _run(_step(1, "Mort: look", port="a", stock="a", passes=(2, 1)))
    text = report.render(run, report.analyze(run, allows=[]))
    assert "stock 2, port 1" in text


# --- scenario loading --------------------------------------------------------


def test_load_finds_a_shipped_scenario_by_name():
    module = scenario.load("smoke")
    assert callable(module.steps)
    assert scenario.scenario_name("smoke") == "smoke"


def test_load_reads_a_scenario_file_by_path(tmp_path):
    path = tmp_path / "mine.py"
    path.write_text("def steps(s):\n    s.step(1)\n")
    module = scenario.load(str(path))
    calls = []
    module.steps(types.SimpleNamespace(step=calls.append))
    assert calls == [1]
    assert scenario.scenario_name(str(path)) == "mine"


def test_load_refuses_a_module_without_steps(tmp_path):
    path = tmp_path / "empty.py"
    path.write_text("x = 1\n")
    with pytest.raises(scenario.ScenarioError, match="steps"):
        scenario.load(str(path))
    with pytest.raises(scenario.ScenarioError, match="no scenario"):
        scenario.load("no_such_scenario")


def test_login_answers_match_only_the_last_line():
    rules = scenario.login_rules("Harness", "pw12345", {r"What is your race": "elf"})
    assert scenario.answer_for("blah\nWhat is your race (help for more information)? ", rules) == "elf"
    assert scenario.answer_for("Did I get that right, Harness (Y/N)? ", rules) == "y"
    assert scenario.answer_for("Password: ", rules) == "pw12345"
    assert scenario.answer_for("Your password was\nnot asked yet", rules) is None
    assert scenario.answer_for("[Hit Return to continue]\n", rules) == ""


def test_prompt_detectors():
    assert scenario.at_sentinel("You smile.\n\n<<20>> ")
    assert scenario.at_sentinel("<<-3>> ")
    assert not scenario.at_sentinel("<<20>> \nmore text")
    assert scenario.at_game_prompt("Welcome.\n\n<20hp 100m 100mv> ")
    assert scenario.at_pager("line\n[Hit Return to continue]\n")


# --- the session, with fake servers --------------------------------------------


class _FakeServer:
    def __init__(self, name):
        self.name = name
        self.port = 0
        self.passes = 0

    def send_steps(self, n):
        pass

    def wait_acks(self, n):
        self.passes += n


class _FakeClient:
    """Gets ``script[k]`` after pass k (1-based) of the current step."""

    def __init__(self, server, script):
        self.server = server
        self.script = dict(script)
        self.text = ""
        self.closed = False
        self.sent = []

    def send_line(self, line):
        self.sent.append(line)

    def pump(self, wait=0.0):
        self.text += self.script.pop(self.server.passes, "")

    def close(self):
        pass


def _session(stock_script, port_script, cap=200):
    servers = {"stock": _FakeServer("stock"), "port": _FakeServer("port")}
    run = report.RunRecord(scenario="unit", seed=1, epoch=0)
    s = scenario.Session(servers, run, timeout=1, cap=cap)
    s.players["Mort"] = {
        "stock": _FakeClient(servers["stock"], stock_script),
        "port": _FakeClient(servers["port"], port_script),
    }
    return s, run


def test_cmd_steps_both_servers_until_each_prompts_and_records_each_pass_count():
    s, run = _session({1: "You smile.\n\r\n\r<<20>> "}, {2: "You smile.\r\n\r\n<<20>> "})
    s.cmd("Mort", "smile")
    step = run.steps[-1]
    assert step.passes == {"stock": 1, "port": 2}
    assert step.total_passes == 2
    assert step.outputs["Mort"] == {"stock": "You smile.\n\n<<20>> ", "port": "You smile.\n\n<<20>> "}
    assert s.servers["stock"].passes == s.servers["port"].passes == 2, "both servers run the same passes"


def test_a_server_that_never_prompts_is_a_harness_failure_naming_it():
    s, run = _session({1: "<<20>> "}, {1: "You smile.\r\n"}, cap=5)
    with pytest.raises(servers.HarnessError) as caught:
        s.cmd("Mort", "smile")
    assert caught.value.server == "port"
    assert "no prompt in 5 passes" in caught.value.message
    assert run.steps[-1].passes == {"stock": 1, "port": None}


def test_rngcheck_needs_an_imp():
    s, _run = _session({}, {})
    with pytest.raises(scenario.ScenarioError, match="imp"):
        s.rngcheck()
    with pytest.raises(scenario.ScenarioError, match="not logged in"):
        s.cmd("Nobody", "look")


# --- end to end: both real servers --------------------------------------------

needs_stock_c = pytest.mark.skipif(
    not STOCK_BINARY.is_file(), reason="stock C build missing: run `uv run python tools/stock_c/build.py`"
)


def _pid_alive(pid):
    try:
        os.kill(pid, 0)
    except ProcessLookupError:
        return False
    # A zombie is dead for this purpose.
    stat = pathlib.Path("/proc/%d/stat" % pid)
    return not (stat.is_file() and stat.read_text().split(") ", 1)[1].startswith("Z"))


@pytest.fixture
def runner(tmp_path):
    """Run the CLI in a subprocess with its own TMPDIR. Scenario files
    write the server pids to ``pids``; teardown kills any still alive."""
    tmpdir = tmp_path / "tmp"
    tmpdir.mkdir()
    pids = tmp_path / "pids"

    def _run(scenario_text, *args, timeout=600):
        path = tmp_path / "scenario_under_test.py"
        path.write_text(scenario_text.replace("PIDS", repr(str(pids))))
        env = dict(os.environ, TMPDIR=str(tmpdir))
        start = time.monotonic()
        done = subprocess.run(
            [sys.executable, "-m", "tools.difftest", "run", str(path), *args],
            cwd=REPO,
            env=env,
            capture_output=True,
            text=True,
            timeout=timeout,
        )
        done.elapsed = time.monotonic() - start
        return done

    _run.tmpdir = tmpdir
    _run.pids = pids
    yield _run
    if pids.is_file():
        for pid in map(int, pids.read_text().split()):
            if _pid_alive(pid):
                os.kill(pid, signal.SIGKILL)


RECORD_PIDS = """
import pathlib
def record_pids(s):
    pathlib.Path(PIDS).write_text(" ".join(str(srv.proc.pid) for srv in s.servers.values()))
"""


def _assert_clean(runner):
    assert list(runner.tmpdir.iterdir()) == [], "the runner left temp files"
    for pid in map(int, runner.pids.read_text().split()):
        assert not _pid_alive(pid), "server pid %d is still running" % pid


@pytest.mark.stock_c
@needs_stock_c
def test_smoke_runs_to_the_end_and_writes_a_report(runner, tmp_path):
    text = (
        RECORD_PIDS
        + "from tools.difftest.scenarios import smoke\n\ndef steps(s):\n    record_pids(s)\n    smoke.steps(s)\n"
    )
    out = tmp_path / "smoke.md"
    done = runner(text, "--report", str(out))
    assert done.returncode in (0, 1), done.stdout[-2000:] + done.stderr[-3000:]
    body = out.read_text()
    assert "HARNESS FAILURE" not in body
    for label in (
        "login Harnessimp",
        "login Harnessmort",
        "Harnessmort: look",
        "Harnessmort: score",
        "Harnessmort: inventory",
        "Harnessimp: rngstat",
    ):
        assert label in body, label
    assert re.search(r"RNG calls stock \d+, port \d+", body)
    _assert_clean(runner)


KILL_STOCK = (
    RECORD_PIDS
    + """
def steps(s):
    record_pids(s)
    s.login("Harnessmort")
    s.servers["stock"].proc.kill()
    s.cmd("Harnessmort", "look")
"""
)


@pytest.mark.stock_c
@needs_stock_c
def test_a_killed_stock_server_gives_exit_two_naming_the_step_and_server(runner, tmp_path):
    out = tmp_path / "kill.md"
    done = runner(KILL_STOCK, "--report", str(out), "--timeout", "10")
    assert done.returncode == 2, done.stdout[-2000:] + done.stderr[-3000:]
    assert re.search(r"step \d+ \(Harnessmort: look\): stock: server exited", done.stderr), done.stderr[-3000:]
    body = out.read_text()
    assert "HARNESS FAILURE" in body and "Harnessmort: look" in body
    _assert_clean(runner)


STALL_PORT = (
    RECORD_PIDS
    + """
import os, signal, time
def steps(s):
    record_pids(s)
    s.login("Harnessmort")
    pathlib.Path(PIDS + ".stalled").write_text(repr(time.time()))
    os.kill(s.servers["port"].proc.pid, signal.SIGSTOP)
    s.cmd("Harnessmort", "look")
"""
)


@pytest.mark.stock_c
@needs_stock_c
def test_a_stalled_port_lockstep_socket_gives_exit_two_within_the_timeout(runner, tmp_path):
    out = tmp_path / "stall.md"
    timeout = 5
    done = runner(STALL_PORT, "--report", str(out), "--timeout", str(timeout))
    finished = time.time()
    assert done.returncode == 2, done.stdout[-2000:] + done.stderr[-3000:]
    assert re.search(r"step \d+ \(Harnessmort: look\): port: no lockstep ack", done.stderr), done.stderr[-3000:]
    stalled = float(pathlib.Path(str(runner.pids) + ".stalled").read_text())
    assert finished - stalled < timeout + 10, "the runner took %.1f s after the stall" % (finished - stalled)
    assert "HARNESS FAILURE" in out.read_text()
    _assert_clean(runner)
