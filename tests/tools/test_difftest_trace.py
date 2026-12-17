"""The RNG draw trace in the differential runner (parity wave 5 Task 1).

Each server writes one line per outermost draw (tools/stock_c/README.md,
"RNG trace"). At each rngcheck the runner compares the two traces from
the last check up to now. A difference is an ``RNG TRACE`` hunk, which no
Allow can cover. These tests need no server: they drive the session with
fake servers that write their traces by hand.
"""

import pathlib
import re
import time

import pytest

from tools.difftest import allowlist, normalize, report, scenario, servers
from tools.difftest.scenario import compare_traces

S = ["range 1 6 4 1 0x401a2b", "percent - - 37 1 0x401c00"]


def test_equal_traces_give_no_hunk():
    port = ["range 1 6 4 1 one_hit", "percent - - 37 1 damage"]
    assert compare_traces(S, port) is None


def test_a_different_bound_is_found_even_when_counts_agree():
    port = ["range 0 5 4 1 one_hit", "percent - - 37 1 damage"]
    found = compare_traces(S, port)
    assert found["index"] == 0


def test_a_missing_draw_is_found():
    port = ["range 1 6 4 1 one_hit"]
    assert compare_traces(S, port)["index"] == 1


def test_an_extra_port_draw_is_found():
    port = ["range 1 6 4 1 one_hit", "percent - - 37 1 damage", "bits 2 - 1 1 x"]
    assert compare_traces(S, port)["index"] == 2


def test_a_different_n_or_result_or_op_is_found():
    for port in (
        ["range 1 6 4 2 one_hit", S[1]],  # n
        ["range 1 6 5 1 one_hit", S[1]],  # result
        ["dice 1 6 4 1 one_hit", S[1]],  # op
    ):
        assert compare_traces(S, port)["index"] == 0


def test_the_hunk_holds_up_to_five_lines_each_side_of_the_first_difference():
    stock = ["range 1 %d 1 1 0x1" % i for i in range(2, 22)]
    port = list(stock)
    port[10] = "range 0 11 1 1 f"
    found = compare_traces(stock, port)
    assert found["index"] == 10
    assert found["stock"] == stock[5:16]
    assert found["port"] == port[5:16]
    found = compare_traces(stock, stock[:2])
    assert found["index"] == 2
    assert found["stock"] == stock[0:8] and found["port"] == stock[:2]


# --- the session --------------------------------------------------------------------


class _TraceServer:
    """A fake lockstep server whose trace the test writes by hand. Each
    pass appends the lines queued for it."""

    def __init__(self, name, path):
        self.name = name
        self.port = 0
        self.passes = 0
        self.trace_path = path
        path.write_text("")
        self.queued = {}  # pass -> lines

    def send_steps(self, n):
        pass

    def wait_acks(self, n):
        for _ in range(n):
            self.passes += 1
            lines = self.queued.pop(self.passes, [])
            if self.trace_path is None:
                continue
            with open(self.trace_path, "a") as out:
                out.write("".join(line + "\n" for line in lines))

    callers_error = None

    def resolve_callers(self, addresses):
        if self.callers_error is not None:
            return {}
        return {addr: "fn_%s" % addr[-2:] for addr in addresses}


class _ImpClient:
    """Answers rngstat with a count, and any other line with a prompt."""

    def __init__(self, server, counts):
        self.server = server
        self.text = ""
        self.closed = False
        self.counts = list(counts)
        self.pending = None

    def send_line(self, line):
        self.pending = line

    def pump(self, wait=0.0):
        if self.pending is None:
            return
        if self.pending == "rngstat":
            self.text += "RNG calls: %d\n\r<<20>> " % self.counts.pop(0)
        else:
            self.text += "<<20>> "
        self.pending = None

    def close(self):
        pass


def _trace_session(tmp_path, counts=((5, 5), (9, 9))):
    servers_ = {side: _TraceServer(side, tmp_path / ("%s.trace" % side)) for side in report.SIDES}
    run = report.RunRecord(scenario="unit", seed=1, epoch=0)
    s = scenario.Session(servers_, run, timeout=1)
    s.players["Imp"] = {
        side: _ImpClient(servers_[side], [pair[i] for pair in counts]) for i, side in enumerate(report.SIDES)
    }
    s.imp = "Imp"
    return s, run, servers_


def _write_boot(servers_, stock, port):
    servers_["stock"].trace_path.write_text("".join(line + "\n" for line in stock))
    servers_["port"].trace_path.write_text("".join(line + "\n" for line in port))


def test_the_hunk_says_why_callers_were_not_resolved(tmp_path):
    """resolve_callers gives an empty map when addr2line fails. The hunk
    then says why, so a missing function name is not a silent gap."""
    s, run, servers_ = _trace_session(tmp_path, counts=((2, 2),))
    servers_["stock"].callers_error = "addr2line not found"
    _write_boot(servers_, S, ["range 0 5 4 1 one_hit", "percent - - 37 1 damage"])
    s.rngcheck()
    text = report.render(run, report.analyze(run, allows=[]))
    assert "callers not resolved: addr2line not found" in text
    assert "fn_2b" not in text


def test_resolve_callers_reports_the_reason_when_addr2line_fails(tmp_path, monkeypatch):
    server = servers.StockServer(tmp_path / "stock", 7, 0)

    def missing(*args, **kwargs):
        raise FileNotFoundError("addr2line")

    monkeypatch.setattr(servers.subprocess, "run", missing)
    assert server.resolve_callers(["0x401a2b"]) == {}
    assert server.callers_error is not None and "addr2line" in server.callers_error

    class Done:
        returncode, stdout, stderr = 1, "", "no symbols\nmore"

    monkeypatch.setattr(servers.subprocess, "run", lambda *a, **k: Done())
    assert server.resolve_callers(["0x401a2b"]) == {}
    assert server.callers_error == "addr2line exited 1: no symbols"

    class Short:
        returncode, stdout, stderr = 0, "main\n", ""

    monkeypatch.setattr(servers.subprocess, "run", lambda *a, **k: Short())
    assert server.resolve_callers(["0x401a2b"]) == {}
    assert server.callers_error == "addr2line gave 1 lines for 1 addresses (wanted 2)"


def test_rngcheck_compares_the_traces_and_a_bound_difference_is_an_rng_trace_hunk(tmp_path):
    s, run, servers_ = _trace_session(tmp_path, counts=((2, 2),))
    _write_boot(servers_, S, ["range 0 5 4 1 one_hit", "percent - - 37 1 damage"])
    step = s.rngcheck()
    assert step.rng == {"stock": 2, "port": 2}, "the counts agree"
    assert step.trace["diff"]["index"] == 0
    analysis = report.analyze(run, allows=[])
    trace = [h for h in analysis.hunks if h.hunk.kind == report.TRACE_KIND]
    assert len(trace) == 1
    assert trace[0].allow is None
    assert analysis.exit_code == 1
    text = report.render(run, analysis)
    assert "RNG TRACE" in text
    assert "range 0 5 4 1 one_hit" in text and "range 1 6 4 1 0x401a2b" in text
    assert "fn_2b" in text, "the stock caller is resolved in the hunk"
    assert "boot" in text, "the hunk says where the first different draw came from"
    assert "1 trace" in text, "the summary counts trace hunks"


def test_equal_traces_add_no_hunk_and_the_report_gives_the_draw_counts(tmp_path):
    s, run, servers_ = _trace_session(tmp_path, counts=((2, 2),))
    _write_boot(servers_, S, ["range 1 6 4 1 one_hit", "percent - - 37 1 damage"])
    step = s.rngcheck()
    assert step.trace["diff"] is None
    assert step.trace["lines"] == {"stock": 2, "port": 2}
    assert step.trace["draws"] == {"stock": 2, "port": 2}
    analysis = report.analyze(run, allows=[])
    assert analysis.exit_code == 0
    assert "RNG trace: 2 draws in 2 lines on both" in report.render(run, analysis)


def test_each_rngcheck_compares_only_the_draws_since_the_last_one(tmp_path):
    s, run, servers_ = _trace_session(tmp_path)
    _write_boot(servers_, ["range 0 5 4 1 0x1"], ["range 1 6 4 1 boot_fn"])  # the boot differs
    first = s.rngcheck()
    assert first.trace["diff"]["index"] == 0
    # the next pass draws the same on both
    servers_["stock"].queued[servers_["stock"].passes + 1] = ["bits 2 - 1 1 0x2"]
    servers_["port"].queued[servers_["port"].passes + 1] = ["bits 2 - 1 1 hit"]
    second = s.rngcheck()
    assert second.trace["diff"] is None
    assert second.trace["lines"] == {"stock": 1, "port": 1}


def test_the_hunk_names_the_step_and_pass_of_the_first_different_draw(tmp_path):
    s, run, servers_ = _trace_session(tmp_path, counts=((3, 3),))
    _write_boot(servers_, ["mm - - 9 1 0x1"], ["mm - - 9 1 boot"])
    servers_["stock"].queued = {2: ["range 1 100 50 1 0x5"], 3: ["door - - 1 1 0x6"]}
    servers_["port"].queued = {2: ["range 0 99 49 1 saves_spell"], 3: ["door - - 1 1 f"]}
    s.step(3)
    step = s.rngcheck()
    assert step.trace["diff"]["index"] == 1
    assert step.trace["where"] == {"stock": "step 1 (`step 3`) pass 2", "port": "step 1 (`step 3`) pass 2"}


def test_rngcheck_without_traces_compares_only_the_counts(tmp_path):
    s, run, servers_ = _trace_session(tmp_path, counts=((2, 2),))
    for server in servers_.values():
        server.trace_path = None  # --no-trace
    step = s.rngcheck()
    assert step.trace is None
    assert report.analyze(run, allows=[]).exit_code == 0


def test_a_partial_last_line_waits_for_the_next_check(tmp_path):
    s, run, servers_ = _trace_session(tmp_path)
    servers_["stock"].trace_path.write_text("range 1 6 4 1 0x1\nbits 2")
    servers_["port"].trace_path.write_text("range 1 6 4 1 f\n")
    first = s.rngcheck()
    assert first.trace["diff"] is None and first.trace["lines"] == {"stock": 1, "port": 1}
    with open(servers_["stock"].trace_path, "a") as out:
        out.write(" - 1 1 0x2\n")
    with open(servers_["port"].trace_path, "a") as out:
        out.write("bits 2 - 1 1 g\n")
    second = s.rngcheck()
    assert second.trace["diff"] is None and second.trace["lines"] == {"stock": 1, "port": 1}


# --- no Allow covers a trace hunk -----------------------------------------------------


def test_no_allow_can_cover_a_trace_hunk():
    hunk = normalize.Hunk(report.TRACE_KIND, ["range 0 5 4 1 f"], ["range 1 6 4 1 0x1"])
    anything = allowlist.Allow(
        "*",
        [r".*"],
        [r".*"],
        'ruling: "The authenticator (TOTP) step is a port feature."',
    )
    assert anything.covers("unit", normalize.Hunk("changed", ["x"], ["y"]))
    assert allowlist.find("unit", hunk, [anything]) is None
    assert report.TRACE_KIND in allowlist.NEVER_ALLOWED


# --- the servers get their trace files --------------------------------------------------


def test_each_server_gets_a_trace_file_in_its_workdir_unless_the_trace_is_off(tmp_path, monkeypatch):
    seen = {}

    def fake_start(port, workdir, seed, epoch, lockstep_port, **kwargs):
        seen["stock"] = kwargs.get("rng_trace")
        raise RuntimeError("stop here")

    monkeypatch.setattr(servers.stock_run, "start", fake_start)
    stock = servers.StockServer(tmp_path / "stock", 7, 0)
    assert stock.trace_path == tmp_path / "stock" / "rngtrace.txt"
    stock.port, stock.lock_port = 1, 2
    with pytest.raises(RuntimeError):
        stock._launch()
    assert pathlib.Path(seen["stock"]).resolve() == stock.trace_path.resolve()

    port = servers.PortServer(tmp_path / "port", 7, 0)
    assert port.trace_path == tmp_path / "port" / "rngtrace.txt"
    captured = {}

    def fake_popen(cmd, **kwargs):
        captured.update(kwargs["env"])
        raise RuntimeError("stop here")

    monkeypatch.setattr(servers.subprocess, "Popen", fake_popen)
    port.port, port.lock_port = 1, 2
    with pytest.raises(RuntimeError):
        port._launch()
    assert captured["PYROM_RNG_TRACE"] == str(port.trace_path.resolve())

    off = servers.PortServer(tmp_path / "off", 7, 0, trace=False)
    assert off.trace_path is None
    captured.clear()
    off.port, off.lock_port = 1, 2
    with pytest.raises(RuntimeError):
        off._launch()
    assert "PYROM_RNG_TRACE" not in captured


def test_the_command_line_has_no_trace(monkeypatch):
    from tools.difftest import __main__ as cli

    seen = {}

    def fake_run(spec, seed, report_path, **kwargs):
        seen.update(kwargs)
        return 0

    monkeypatch.setattr(cli, "run_scenario", fake_run)
    cli.main(["run", "boot", "--no-trace"])
    assert seen["trace"] is False
    cli.main(["run", "boot"])
    assert seen["trace"] is True


# --- the stock patch itself (needs the C build) ----------------------------------------

BUILD_BINARY = pathlib.Path(__file__).resolve().parents[2] / ".superpowers" / "stock_c" / "src" / "rom"
TRACE_LINE_RE = re.compile(
    r"(?:mm - -|range -?\d+ -?\d+|percent - -|door - -|bits -?\d+ -|dice -?\d+ -?\d+|fuzzy -?\d+ -)"
    r" -?\d+ \d+ 0x[0-9a-f]+"
)


def _boot_stock(workdir, **kwargs):
    """Start stock in lockstep mode and wait until boot_db is done (it then
    waits for the controller). The caller kills it."""
    from tools.stock_c import run as stock_run

    proc = stock_run.start(servers.free_port(), workdir, 7, 1700000000, servers.free_port(), **kwargs)
    deadline = time.monotonic() + servers.BOOT_TIMEOUT
    while servers.READY not in (workdir / "rom.log").read_text(errors="replace"):
        if proc.poll() is not None or time.monotonic() > deadline:
            proc.kill()
            proc.wait()
            pytest.fail("stock never booted:\n%s" % (workdir / "rom.log").read_text(errors="replace")[-2000:])
        time.sleep(0.05)
    return proc


@pytest.mark.stock_c
@pytest.mark.skipif(not BUILD_BINARY.is_file(), reason="stock C build missing: run tools/stock_c/build.py")
def test_stock_writes_one_trace_line_per_outer_draw_from_the_first_draw_of_boot(tmp_path):
    trace = tmp_path / "rngtrace.txt"
    proc = _boot_stock(tmp_path / "stock", rng_trace=trace)
    try:
        lines = trace.read_text().splitlines()  # line-buffered: complete while the server waits
    finally:
        proc.kill()
        proc.wait()
    assert len(lines) > 1000
    bad = [line for line in lines if not TRACE_LINE_RE.fullmatch(line)]
    assert bad == []
    # boot_db's first draws after the seed set the weather (db.c 259-288)
    assert lines[0].split()[:5] == ["range", "1", "80", "10", "2"]
    server = servers.StockServer(tmp_path / "stock", 7, 0)
    names = server.resolve_callers([lines[0].split()[5]])
    assert names[lines[0].split()[5]].startswith("boot_db db.c")
    # create_mobile's dice(n, 1) makes no draw (db.c 3090-3094) and is still a line
    assert any(line.startswith("dice ") and line.split()[4] == "0" for line in lines)


@pytest.mark.stock_c
@pytest.mark.skipif(not BUILD_BINARY.is_file(), reason="stock C build missing: run tools/stock_c/build.py")
def test_stock_writes_no_trace_without_the_harness(tmp_path):
    """ROM_RNGTRACE alone does nothing: init_mm opens it only under
    ROM_HARNESS. run.start drops every ROM_* variable it does not set, so
    the binary is started here by hand, in the workdir run.start laid out."""
    import os
    import subprocess

    from tools.stock_c import run as stock_run

    workdir = tmp_path / "stock"
    layout = stock_run.start(servers.free_port(), workdir, None, None, None, harness=False)
    layout.kill()
    layout.wait()
    trace = tmp_path / "rngtrace.txt"
    env = {k: v for k, v in os.environ.items() if not k.startswith("ROM_")}
    env.update(TZ="UTC", ROM_RNGTRACE=str(trace))
    log = workdir / "plain.log"
    with open(log, "wb") as out:
        proc = subprocess.Popen(
            ["../src/rom", str(servers.free_port())], cwd=workdir / "area", env=env, stdout=out, stderr=out
        )
    try:
        deadline = time.monotonic() + servers.BOOT_TIMEOUT
        while "ROM is ready to rock" not in log.read_text(errors="replace"):
            assert proc.poll() is None and time.monotonic() < deadline, "stock never booted"
            time.sleep(0.05)
    finally:
        proc.kill()
        proc.wait()
    assert not trace.exists()


# --- wave 5 Task 2: the tail check, a missing file, one window start ----------------


def test_compare_traces_gives_the_window_start():
    stock = ["range 1 %d 1 1 0x1" % i for i in range(2, 22)]
    port = list(stock)
    port[10] = "range 0 11 1 1 f"
    assert compare_traces(stock, port)["first"] == 5
    port = list(stock)
    port[2] = "range 0 3 1 1 f"
    assert compare_traces(stock, port)["first"] == 0


def test_the_report_numbers_the_window_from_compare_traces_first():
    """report.py takes the window start from compare_traces; it keeps no
    TRACE_CONTEXT of its own."""
    assert not hasattr(report, "TRACE_CONTEXT")
    step = report.StepRecord(index=1, label="Imp: rngstat", kind="rng", who="Imp")
    step.trace = {
        "lines": {"stock": 9, "port": 9},
        "draws": {"stock": 9, "port": 9},
        "diff": {"index": 4, "first": 2, "stock": ["a 1 1 1 1 0x1"] * 3, "port": ["b 1 1 1 1 f"] * 3},
        "where": {"stock": "boot", "port": "boot"},
        "callers": {},
    }
    hunk = report.HunkResult("1.1", step, "Imp", normalize.Hunk(report.TRACE_KIND, [], []), None)
    text = "\n".join(report._trace_section(hunk, step.trace))
    assert "  3 a 1 1 1 1 0x1\n  4 a 1 1 1 1 0x1\n&gt; 5 a 1 1 1 1 0x1" in text


def test_the_final_drain_compares_the_draws_after_the_last_rngcheck(tmp_path):
    s, run, servers_ = _trace_session(tmp_path, counts=((1, 1),))
    _write_boot(servers_, ["mm - - 9 1 0x1"], ["mm - - 9 1 boot"])
    assert s.rngcheck().trace["diff"] is None
    servers_["stock"].queued = {servers_["stock"].passes + 3: ["range 1 100 50 1 0x5"]}
    servers_["port"].queued = {servers_["port"].passes + 3: ["range 0 99 49 1 saves_spell"]}
    step = s.drain()
    assert step.trace is not None, "the drain checks the trace tail"
    assert step.trace["diff"]["index"] == 0
    assert step.trace["where"]["port"] == "step %d (`final drain`) pass 3" % step.index
    analysis = report.analyze(run, allows=[])
    assert [h.hunk.kind for h in analysis.unallowed] == [report.TRACE_KIND]
    assert analysis.exit_code == 1


def test_the_final_drain_with_equal_tails_adds_no_hunk(tmp_path):
    s, run, servers_ = _trace_session(tmp_path, counts=((1, 1),))
    _write_boot(servers_, ["mm - - 9 1 0x1"], ["mm - - 9 1 boot"])
    s.rngcheck()
    servers_["stock"].queued = {servers_["stock"].passes + 2: ["bits 2 - 1 1 0x5"]}
    servers_["port"].queued = {servers_["port"].passes + 2: ["bits 2 - 1 1 hit"]}
    step = s.drain()
    assert step.trace["diff"] is None and step.trace["lines"] == {"stock": 1, "port": 1}
    assert report.analyze(run, allows=[]).exit_code == 0


def test_after_s_final_the_drain_still_compares_the_tail(tmp_path):
    """A scenario that ends with s.final runs no drain passes, but the
    draws made since the last rngcheck are still compared."""
    s, run, servers_ = _trace_session(tmp_path, counts=((1, 1),))
    _write_boot(servers_, ["mm - - 9 1 0x1"], ["mm - - 9 1 boot"])
    s.rngcheck()
    with open(servers_["stock"].trace_path, "a") as out:
        out.write("range 1 6 4 1 0x1\n")
    with open(servers_["port"].trace_path, "a") as out:
        out.write("range 0 5 4 1 f\n")
    s.ended = 1
    passes = {side: server.passes for side, server in servers_.items()}
    step = s.drain()
    assert step is not None and step.trace["diff"]["index"] == 0
    assert {side: server.passes for side, server in servers_.items()} == passes, "no pass runs after s.final"
    assert report.analyze(run, allows=[]).exit_code == 1


def test_after_s_final_with_the_trace_off_the_drain_does_nothing(tmp_path):
    s, run, servers_ = _trace_session(tmp_path, counts=((1, 1),))
    for server in servers_.values():
        server.trace_path = None
    s.ended = 1
    assert s.drain() is None


class _RestartServer(_TraceServer):
    """A trace server that can end and boot again: each boot writes a new
    trace file, as servers.Server.trace_path does."""

    def __init__(self, name, path):
        super().__init__(name, path)
        self.epoch, self.seed, self.boots = 0, 1, 1
        self.base = path

    def stop(self, graceful=False):
        return 0

    def start(self):
        self.boots += 1
        self.trace_path = self.base.with_name("%s.%d" % (self.base.name, self.boots))
        self.trace_path.write_text("")


def test_restart_compares_the_old_boots_tail_before_it_starts_new_files(tmp_path):
    servers_ = {side: _RestartServer(side, tmp_path / ("%s.trace" % side)) for side in report.SIDES}
    run = report.RunRecord(scenario="unit", seed=1, epoch=0)
    s = scenario.Session(servers_, run, timeout=1)
    s.players["Imp"] = {side: _ImpClient(servers_[side], [1]) for side in report.SIDES}
    s.imp = "Imp"
    _write_boot(servers_, ["mm - - 9 1 0x1"], ["mm - - 9 1 boot"])
    s.rngcheck()
    with open(servers_["stock"].trace_path, "a") as out:
        out.write("percent - - 37 1 0x1\n")
    with open(servers_["port"].trace_path, "a") as out:
        out.write("range 1 100 37 1 do_cast\n")
    s.ended = 1
    s.players.clear()
    step = s.restart()
    assert step.trace is not None and step.trace["diff"]["index"] == 0
    assert step.trace["where"]["stock"] != "?"
    assert report.analyze(run, allows=[]).exit_code == 1
    assert s._trace_read == {"stock": 0, "port": 0}, "the new boot's files are read from the start"


def test_a_missing_trace_file_is_a_harness_error(tmp_path):
    s, run, servers_ = _trace_session(tmp_path, counts=((1, 1),))
    servers_["port"].trace_path.unlink()
    with pytest.raises(servers.HarnessError) as caught:
        s.rngcheck()
    assert caught.value.server == "port"
    assert "trace" in caught.value.message


def test_a_missing_trace_file_at_a_pass_mark_is_a_harness_error(tmp_path):
    s, run, servers_ = _trace_session(tmp_path)
    servers_["stock"].trace_path.unlink()
    with pytest.raises(servers.HarnessError) as caught:
        s.step(1)
    assert caught.value.server == "stock"


def test_the_build_adds_only_no_pie_to_stocks_flags():
    """A fixed load address (-no-pie) is all addr2line needs: x86-64's
    __builtin_return_address(0) needs no frame pointer (Task 2: every
    boot caller resolves the same with and without it). Fewer flags move
    less of stock's undefined behavior."""
    from tools.stock_c import build

    assert build.PROF == "-O -g -no-pie"


@pytest.mark.stock_c
@pytest.mark.skipif(not BUILD_BINARY.is_file(), reason="stock C build missing: run tools/stock_c/build.py")
def test_the_stock_binary_has_a_fixed_load_address():
    import subprocess

    header = subprocess.run(["readelf", "-h", str(BUILD_BINARY)], capture_output=True, text=True).stdout
    assert re.search(r"Type:\s+EXEC", header), header
