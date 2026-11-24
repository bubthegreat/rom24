"""Parity wave 7 Task 4: boot, reporting and immortal tools (wave-7
backlog Robustness 6 and 9, and three wave-6 Task 3 minors).

Robustness 9: wave 6 wrapped only db.boot_db() (in comm.game_loop) in
lifecycle.on_boot_failure. That logs "Boot failed: ..." (CRITICAL),
reports the error to Discord (subsystem "boot"), flushes the report, and
lets the error go on. A failure in any other step before the game loop's
first pulse crashed with no report: the game port's bind, init_monitoring
(it loads the command and spell code), harness_init and lockstep_open.
On k8s that is a crash loop no one hears about. Now one wrap in
pyom.pyom() covers every step before the first pulse, and the wrap in
game_loop is gone. So each boot failure is reported exactly once.
"""
import errno
import logging
import signal
import sys
from types import SimpleNamespace

import pytest

from rom24 import comm, lifecycle, merc, notify, pyom, rng_trace

# Every step pyom.pyom() runs before the game loop, as the stand-ins
# below record them: the game port's bind, init_monitoring, the two
# signal handlers, then comm's boot (boot_db, the first instance save,
# the boot notice).
SETUP = ["bind", "init_monitoring", "signal", "signal"]
BOOT = ["boot_db", "save", "on_boot"]


def _stand_ins(monkeypatch):
    """Make pyom.pyom() safe to run in a test.

    Each step that would touch the OS or the shared test world is stood in
    for and records that it ran: the game port (a TelnetServer binds a
    real port), init_monitoring (it reloads every pack file), the signal
    handlers, db.boot_db (it is not idempotent), the instance save and
    the boot and shutdown notices. Every other step runs for real. The
    game loop ends before its first pulse (comm.done). Each report to
    Discord is counted, with its context, and still goes on to the
    `discord` fixture.

    Returns (ran, reports)."""
    ran, reports = [], []

    def server(port):
        ran.append("bind")
        return SimpleNamespace(port=port)

    real_report = notify.report_exception

    def counted(exc, **context):
        reports.append((exc, context))
        real_report(exc, **context)

    monkeypatch.setattr(sys, "path", list(sys.path))  # pyom() appends the cwd
    monkeypatch.delenv("PYROM_HARNESS", raising=False)
    monkeypatch.setattr(comm, "harness_epoch", comm.harness_epoch)
    monkeypatch.setattr(comm, "harness_passes", comm.harness_passes)
    monkeypatch.setattr(merc, "current_time", merc.current_time)  # tick_clock moves it
    monkeypatch.setattr(merc, "boot_time", merc.boot_time)
    monkeypatch.setattr(comm, "done", True)
    monkeypatch.setattr(pyom, "TelnetServer", server)
    monkeypatch.setattr(pyom, "init_monitoring", lambda: ran.append("init_monitoring"))
    monkeypatch.setattr(signal, "signal", lambda signum, handler: ran.append("signal"))
    monkeypatch.setattr(comm.db, "boot_db", lambda: ran.append("boot_db"))
    monkeypatch.setattr(comm.instance, "save", lambda: ran.append("save"))
    monkeypatch.setattr(lifecycle, "on_boot", lambda *a, **k: ran.append("on_boot"))
    monkeypatch.setattr(lifecycle, "on_shutdown", lambda *a, **k: ran.append("on_shutdown"))
    monkeypatch.setattr(notify, "report_exception", counted)
    return ran, reports


def _boot_failed_lines(caplog):
    return [
        r.getMessage()
        for r in caplog.records
        if r.levelno == logging.CRITICAL and r.getMessage().startswith("Boot failed: ")
    ]


def _one_boot_report(exc, reports, discord, caplog):
    """exc was reported once, as a boot failure: one report (subsystem
    "boot"), one Discord post, and one CRITICAL "Boot failed" line."""
    assert len(reports) == 1, reports
    reported, context = reports[0]
    assert reported is exc
    assert context == {"subsystem": "boot"}
    (post,) = discord.drain()
    assert post.startswith("🔴 **%s: %s**" % (type(exc).__name__, exc))
    assert "subsystem=boot" in post
    assert _boot_failed_lines(caplog) == ["Boot failed: %s" % exc]


def test_a_bind_failure_is_reported_once_and_still_fails(monkeypatch, discord, caplog):
    """The game port is taken (EADDRINUSE). miniboa's TelnetServer logs
    it and raises. That error must reach Discord once, and still end the
    process: nothing after the bind runs."""
    ran, reports = _stand_ins(monkeypatch)
    taken = OSError(errno.EADDRINUSE, "Address already in use")

    def bind(port):
        ran.append("bind")
        raise taken

    monkeypatch.setattr(pyom, "TelnetServer", bind)

    with pytest.raises(OSError) as caught:
        pyom.pyom()

    assert caught.value is taken
    assert ran == ["bind"]
    _one_boot_report(taken, reports, discord, caplog)


def test_a_harness_init_failure_is_reported_once_and_still_fails(
    monkeypatch, discord, caplog, tmp_path
):
    """Under PYROM_HARNESS=1, harness_init opens the RNG trace that
    PYROM_RNG_TRACE names. A path in a folder that does not exist makes
    that open raise. The error must reach Discord once, and still end the
    process: the boot never starts."""
    ran, reports = _stand_ins(monkeypatch)
    trace = tmp_path / "no-such-folder" / "rng.trace"
    monkeypatch.setenv("PYROM_HARNESS", "1")
    monkeypatch.delenv(comm.EPOCH_ENV, raising=False)
    monkeypatch.delenv(comm.LOCKSTEP_PORT_ENV, raising=False)
    monkeypatch.setenv(rng_trace.ENV, str(trace))
    monkeypatch.setattr(rng_trace, "out", None)

    with pytest.raises(FileNotFoundError) as caught:
        pyom.pyom()

    assert caught.value.filename == str(trace)
    assert ran == SETUP
    assert not trace.parent.exists()
    _one_boot_report(caught.value, reports, discord, caplog)


def test_a_boot_db_failure_is_reported_exactly_once(monkeypatch, discord, caplog):
    """db.boot_db() was the one step wave 6 wrapped. Now the wrap around
    all of the setup sees its error too. It must still be reported once,
    not once by each wrap."""
    ran, reports = _stand_ins(monkeypatch)
    broke = RuntimeError("the boot broke")

    def boot_db():
        ran.append("boot_db")
        raise broke

    monkeypatch.setattr(comm.db, "boot_db", boot_db)

    with pytest.raises(RuntimeError) as caught:
        pyom.pyom()

    assert caught.value is broke
    assert ran == SETUP + ["boot_db"]
    _one_boot_report(broke, reports, discord, caplog)


def test_a_clean_boot_reports_nothing_and_a_later_error_is_not_a_boot_failure(
    monkeypatch, discord, caplog
):
    """The wrap ends where the game loop starts. A clean boot runs every
    step once and reports nothing. An error from the game loop's own
    code (here its shutdown notice) is not a boot failure."""
    ran, reports = _stand_ins(monkeypatch)
    late = RuntimeError("after the boot")

    def on_shutdown(*args, **kwargs):
        ran.append("on_shutdown")
        raise late

    monkeypatch.setattr(lifecycle, "on_shutdown", on_shutdown)

    with pytest.raises(RuntimeError) as caught:
        pyom.pyom()

    assert caught.value is late
    assert ran == SETUP + BOOT + ["on_shutdown"]
    assert reports == []
    assert _boot_failed_lines(caplog) == []
    assert discord.drain() == []
