"""The difftest command line::

    uv run python -m tools.difftest run <scenario> [--seed N] [--report PATH]
        [--epoch N] [--timeout SECONDS] [--keep-temp] [--no-trace]

``<scenario>`` is a name in tools/difftest/scenarios or a path to a
scenario file. Both servers run in one temp dir, which is removed at the
end (unless --keep-temp). Every server is stopped on every path. After
the scenario's steps, the final drain runs (scenario.Session.drain),
unless the scenario's last step ended both servers (s.final).
Without --report, the report is a new file in the temp dir.

Each server writes its RNG draw trace, and every rngcheck compares the
two (scenario.Session.rngcheck). ``--no-trace`` turns the traces off, and
an rngcheck then compares the counts only.
"""

from __future__ import annotations

import argparse
import os
import pathlib
import shutil
import signal
import subprocess
import sys
import tempfile
import traceback
from typing import TYPE_CHECKING, NoReturn

from tools.difftest import allowlist, report, scenario, servers

if TYPE_CHECKING:
    from collections.abc import Sequence
    from types import FrameType

DEFAULT_SEED = 7
DEFAULT_EPOCH = 1700000000
REPO = pathlib.Path(__file__).resolve().parents[2]
PORT_SOURCES = ("src/rom24", "src/packs", "src/areas", "src/area")


def _git(*args: str) -> subprocess.CompletedProcess[str] | None:
    try:
        done = subprocess.run(["git", *args], cwd=REPO, capture_output=True, text=True, timeout=10)
    except (OSError, subprocess.SubprocessError):
        return None
    return done


def _port_version() -> str:
    head = _git("rev-parse", "--short", "HEAD")
    if head is None or head.returncode != 0:
        return "unknown"
    text = "git %s" % head.stdout.strip()
    # Everything the port runs from: code, packs and area data. Untracked
    # files count too (git diff leaves them out): a new area changes the world.
    dirty = _git("status", "--porcelain", "--", *PORT_SOURCES)
    if dirty is not None and dirty.returncode == 0 and dirty.stdout.strip():
        text += " + uncommitted changes in %s" % ", ".join(PORT_SOURCES)
    return text


def default_report_path(name: str) -> pathlib.Path:
    """A fresh file in the system temp dir, so a run without --report
    never leaves a stray file in the repo."""
    fd, path = tempfile.mkstemp(prefix="difftest-%s-" % name, suffix=".md")
    os.close(fd)
    return pathlib.Path(path)


def _raise_interrupt(signum: int, frame: FrameType | None) -> NoReturn:
    raise KeyboardInterrupt("signal %d" % signum)


def run_scenario(
    spec: str,
    seed: int = DEFAULT_SEED,
    report_path: str | os.PathLike[str] | None = None,
    *,
    epoch: int = DEFAULT_EPOCH,
    timeout: float = servers.STEP_TIMEOUT,
    keep_temp: bool = False,
    trace: bool = True,
) -> int:
    """Run one scenario and write its report. Returns the exit code."""
    name = scenario.scenario_name(spec)
    report_path = pathlib.Path(report_path) if report_path else default_report_path(name)
    run = report.RunRecord(scenario=name, seed=seed, epoch=epoch)
    run.info["Stock"] = "ROM 2.4b6 with tools/stock_c/patches (lockstep, ROM_HARNESS=1)"
    run.info["Port"] = _port_version()
    run.info["Rules"] = "same seed and epoch; both servers run the same passes; step cap %d" % scenario.STEP_CAP
    run.info["RNG trace"] = (
        "on: each rngcheck compares every draw since the last check (op, arguments, result, n)"
        if trace
        else "off (--no-trace): each rngcheck compares the counts only"
    )
    run.info["Client"] = (
        "raw telnet that answers no negotiation; IAC sequences and ANSI escapes stripped from the text, and "
        "each server's sequences compared per step with their place (a note, not a hunk)"
    )

    try:
        module = scenario.load(spec)
    except scenario.ScenarioError as exc:
        print("difftest: %s" % exc, file=sys.stderr)
        return 2

    tmp = pathlib.Path(tempfile.mkdtemp(prefix="difftest-"))
    started: dict[str, servers.StockServer | servers.PortServer] = {}
    session = None
    graceful = False
    try:
        for cls in (servers.StockServer, servers.PortServer):
            server = cls(tmp / cls.name, seed, epoch, timeout=timeout, trace=trace)
            started[cls.name] = server
            server.start()
        session = scenario.Session(started, run, timeout=timeout)
        module.steps(session)
        session.drain()
        graceful = True
    except servers.HarnessError as exc:
        run.failure = _failure(run, exc.server, exc.message)
    except scenario.ScenarioError as exc:
        run.failure = _failure(run, "runner", "scenario error: %s" % exc)
    except KeyboardInterrupt as exc:
        run.failure = _failure(run, "runner", "interrupted (%s)" % (exc or "Ctrl-C"))
    except Exception as exc:  # noqa: BLE001 - a scenario bug still gets a report and a clean stop
        traceback.print_exc()
        run.failure = _failure(run, "runner", "%s: %s" % (type(exc).__name__, exc))
    finally:
        if session is not None:
            if run.failure is not None:
                session.salvage()
            session.close()
        for server in started.values():
            code = server.stop(graceful=graceful)
            if graceful and code not in (0, None) and run.failure is None:
                run.failure = _failure(run, server.name, "server exited with code %s at shutdown" % code)
        if run.failure is not None:
            tails: list[str] = []
            for side in run.failure.server.split(" and "):
                if side in started:
                    tails.append("== %s ==\n%s" % (side, started[side].log_tail()))
            run.failure.log_tail = "\n".join(tails)
        if keep_temp:
            print("difftest: temp dir kept at %s" % tmp, file=sys.stderr)
        else:
            shutil.rmtree(tmp, ignore_errors=True)

    analysis = report.analyze(run, allowlist.ALLOWS)
    report_path.parent.mkdir(parents=True, exist_ok=True)
    report_path.write_text(report.render(run, analysis))
    summary = "difftest %s: exit %d: %d hunks not allowed (%d RNG TRACE), %d allowed" % (
        name,
        analysis.exit_code,
        len(analysis.unallowed),
        sum(1 for h in analysis.unallowed if h.hunk.kind == report.TRACE_KIND),
        len(analysis.allowed),
    )
    if analysis.drift_starts:
        summary += ", DRIFT START at step %s" % ", ".join(map(str, analysis.drift_starts))
    print("%s; report %s" % (summary, report_path))
    if run.failure is not None:
        print("difftest: HARNESS FAILURE at %s" % run.failure.line(), file=sys.stderr)
    return analysis.exit_code


def _failure(run: report.RunRecord, server: str, message: str) -> report.Failure:
    step = run.steps[-1] if run.steps else None
    return report.Failure(
        step_index=step.index if step else 0,
        step_label=step.label if step else "boot",
        server=server,
        message=message,
    )


def main(argv: Sequence[str] | None = None) -> int:
    """The command line of the differential test: `run <scenario>` plays one scenario on stock C and on the port.
    Gives the scenario run's exit code."""
    parser = argparse.ArgumentParser(prog="python -m tools.difftest", description="Run a differential scenario.")
    sub = parser.add_subparsers(dest="command", required=True)
    run_p = sub.add_parser("run", help="run one scenario on stock C and the port")
    run_p.add_argument("scenario", help="a name in tools/difftest/scenarios, or a path to a scenario .py file")
    run_p.add_argument("--seed", type=int, default=DEFAULT_SEED)
    run_p.add_argument("--epoch", type=int, default=DEFAULT_EPOCH)
    run_p.add_argument("--report", help="where to write the markdown report (default: a new file in the temp dir)")
    run_p.add_argument(
        "--timeout", type=float, default=servers.STEP_TIMEOUT, help="seconds to wait for each ack or read"
    )
    run_p.add_argument("--keep-temp", action="store_true", help="keep the servers' temp dir")
    run_p.add_argument(
        "--no-trace", action="store_true", help="no RNG draw traces: each rngcheck compares the counts only"
    )
    args = parser.parse_args(argv)
    signal.signal(signal.SIGTERM, _raise_interrupt)
    return run_scenario(
        args.scenario,
        args.seed,
        args.report,
        epoch=args.epoch,
        timeout=args.timeout,
        keep_temp=args.keep_temp,
        trace=not args.no_trace,
    )


if __name__ == "__main__":
    sys.exit(main())
