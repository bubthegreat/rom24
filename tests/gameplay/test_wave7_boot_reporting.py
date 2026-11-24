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
import os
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


# --- Robustness 6: tabledump and tableload ----------------------------------
#
# Both are port-only immortal tools (owner rulings 2026-10-12; stock ROM
# 2.4b6 has neither). Each called a module, not the function inside it
# (database.write.write_tables(ch), database.read.read_tables(ch)), so
# each raised TypeError ("'module' object is not callable"), and the
# command guard reported it. Owner ruling for wave 7: a kept tool should
# work. Both stay in the smoke test's DENY list.


def _table_copy(table):
    """A shallow copy that keeps the order: a skill lookup takes the
    first prefix match in skill_table's order (const.sort_skill_table)."""
    return list(table.items()) if isinstance(table, dict) else list(table)


@pytest.fixture
def live_tables(booted_world):
    """Every table tabledump writes and tableload reloads, as it was
    before the test. tableload clears and refills the live tables in
    place, so each one is put back afterwards, with its original
    entries, for the tests after this one."""
    from rom24.database import tracker

    saved = [(tok.table, _table_copy(tok.table)) for tok in tracker.tables]
    yield {tok.name: _table_copy(tok.table) for tok in tracker.tables}
    for table, entries in saved:
        table.clear()
        if isinstance(table, dict):
            table.update(entries)
        else:
            table.extend(entries)


def _tables_now():
    from rom24.database import tracker

    return {tok.name: _table_copy(tok.table) for tok in tracker.tables}


def _entries(copies):
    """The tables in `copies` with each dict table's order dropped."""
    from rom24.database import tracker

    is_dict = {tok.name: isinstance(tok.table, dict) for tok in tracker.tables}
    return {name: dict(entries) if is_dict[name] else entries for name, entries in copies.items()}


def _implementor(name):
    from helpers import make_pc

    return make_pc(name=name, level=merc.ML)


def test_tabledump_writes_every_table_and_tableload_reads_it_back(
    live_tables, monkeypatch, tmp_path, discord
):
    """tabledump writes each table to <DATA_DIR>/<name>.json. Here
    DATA_DIR is a temporary folder: the test never writes into the real
    one. Then tableload, pointed at that folder, clears the live tables
    and reads them back from it. Every entry comes back unchanged.

    The order does not: write_table writes each table with its keys
    sorted (json sort_keys), so a flag table read from a dump is in
    name order. The live tableload reads the packs, not a dump, and
    keeps the boot's order (the next test)."""
    from helpers import run

    from rom24 import settings
    from rom24.database import tracker
    from rom24.database.read import read_tables

    real_data_dir = settings.DATA_DIR
    real_before = sorted(os.listdir(real_data_dir))
    dump = tmp_path / "data"
    monkeypatch.setattr(settings, "DATA_DIR", str(dump))
    imm = _implementor("Tabledumper")

    out = run(imm, "tabledump")

    names = [tok.name for tok in tracker.tables]
    assert out == "Dumping all tables.\nWriting tables\n" + "".join("\t%s\n" % n for n in names)
    assert sorted(os.listdir(dump)) == sorted("%s.json" % n for n in names)
    assert sorted(os.listdir(real_data_dir)) == real_before

    monkeypatch.setattr(read_tables, "_default_locs", lambda: [str(dump)])
    out = run(imm, "tableload")

    assert out == "Reloading all tables.Tables cleared. Rebuilding...\n"
    assert _entries(_tables_now()) == _entries(live_tables)
    assert discord.drain() == []


def test_tableload_reloads_the_live_tables_from_the_packs(live_tables, discord):
    """On the live server tableload reads every pack's data folder, as
    the boot does (read_tables._default_locs). It reads, and writes
    nothing. The tables it rebuilds are the ones the boot built, in the
    same order (a lookup by prefix takes the first match in order)."""
    from helpers import run

    imm = _implementor("Tableloader")

    out = run(imm, "tableload")

    assert out == "Reloading all tables.Tables cleared. Rebuilding...\n"
    assert _tables_now() == live_tables
    assert discord.drain() == []


# --- the wave-6 Task 3 minors -------------------------------------------------


def test_a_boot_failure_whose_flush_raises_still_fails_with_its_own_error(
    monkeypatch, discord, caplog
):
    """Task 3 minor: the "could not report" path was tested only with
    report_exception failing. Here the report is queued, and then the
    flush raises. The flush's error is logged. The boot's own error
    still leaves pyom.pyom(), not the flush's."""
    ran, reports = _stand_ins(monkeypatch)
    broke = RuntimeError("the boot broke")
    gone = OSError("the notify thread is gone")

    def boot_db():
        raise broke

    def flush(timeout):
        raise gone

    monkeypatch.setattr(comm.db, "boot_db", boot_db)
    monkeypatch.setattr(notify, "flush", flush)

    with pytest.raises(RuntimeError) as caught:
        pyom.pyom()

    assert caught.value is broke
    assert len(reports) == 1
    assert _boot_failed_lines(caplog) == ["Boot failed: the boot broke"]
    (logged,) = [r for r in caplog.records if r.getMessage() == "Could not report the boot failure."]
    assert logged.levelno == logging.WARNING
    assert logged.exc_info[1] is gone
    assert "may not have been delivered" not in caplog.text


def test_a_boot_failure_whose_flush_times_out_says_so(monkeypatch, discord, caplog):
    """A flush that runs out of time (notify.flush returns False) logs
    that the report may not have been delivered, and the boot's own
    error still leaves pyom.pyom()."""
    ran, reports = _stand_ins(monkeypatch)
    broke = RuntimeError("the boot broke")

    def boot_db():
        raise broke

    monkeypatch.setattr(comm.db, "boot_db", boot_db)
    monkeypatch.setattr(notify, "flush", lambda timeout: False)

    with pytest.raises(RuntimeError) as caught:
        pyom.pyom()

    assert caught.value is broke
    assert len(reports) == 1
    (logged,) = [
        r
        for r in caplog.records
        if r.getMessage() == "The boot failure report may not have been delivered."
    ]
    assert logged.levelno == logging.WARNING
    assert "Could not report the boot failure" not in caplog.text


def _pack_file(pack):
    from rom24 import settings

    return os.path.join(settings.PACKS_DIR, pack, "commands", "do_zzsame.py")


def _raised(run):
    try:
        run()
    except Exception as exc:  # noqa: BLE001 - the test inspects it
        return exc
    raise AssertionError("did not raise")


def test_two_packs_with_bad_files_of_one_name_are_two_reports(discord):
    """Task 3 minor: notify fingerprinted a file by its base name. Two
    packs that each ship a bad commands/do_zzsame.py, bad on the same
    line, shared one fingerprint, so only the first reached Discord. Now
    a file under PACKS_DIR is named by its path under it. That holds for
    a syntax error (fingerprinted by the file it names) and for an error
    raised while the file runs (fingerprinted by its frame)."""
    syntax = [
        _raised(lambda pack=pack: compile("x = (\n", _pack_file(pack), "exec"))
        for pack in ("zzalpha", "zzbeta")
    ]
    raised = [
        _raised(lambda pack=pack: exec(compile("raise RuntimeError('no')\n", _pack_file(pack), "exec"), {}))
        for pack in ("zzalpha", "zzbeta")
    ]

    assert [notify.fingerprint(exc) for exc in syntax + raised] == [
        "SyntaxError@zzalpha/commands/do_zzsame.py:1",
        "SyntaxError@zzbeta/commands/do_zzsame.py:1",
        "RuntimeError@zzalpha/commands/do_zzsame.py:1",
        "RuntimeError@zzbeta/commands/do_zzsame.py:1",
    ]
    for exc in syntax + raised:
        discord.notifier.report_exception(exc)
    assert len(discord.drain()) == 4


def _init_instance(monkeypatch, tmp_path, tracker):
    """Run db.init_instance (the boot's counter setup) with the tracker
    file holding `tracker`, and no pfile (PLAYER_DIR is this test's empty
    folder). The counter and not_to_instance (init_instance appends to
    it) are put back after the test. Returns the counter."""
    from rom24 import db, instance, settings

    monkeypatch.setattr(instance, "max_instance_id", instance.max_instance_id)
    monkeypatch.setattr(instance, "not_to_instance", list(instance.not_to_instance))
    path = tmp_path / "tracker.txt"
    path.write_text(tracker)
    monkeypatch.setattr(settings, "INSTANCE_NUM_FILE", str(path))
    db.init_instance()
    return instance.max_instance_id


@pytest.mark.parametrize("above", [7, 10**12])
def test_a_tracker_near_the_ceiling_warns_once(monkeypatch, tmp_path, caplog, above):
    """Task 3 minor: the warning that few ids are left checked only the
    highest id in the pfiles, not the instance tracker. A tracker within
    10**12 of the ceiling (a hand edit) gave no warning. Now
    init_instance warns once on the counter it ends with, whichever
    source set it."""
    from rom24 import db

    start = db.MAX_PFILE_ID - 10**12 + above

    assert _init_instance(monkeypatch, tmp_path, str(start)) == start

    warning = "The instance id counter starts at %d; the ceiling is %d, so %d ids are left." % (
        start,
        db.MAX_PFILE_ID,
        10**12 - above,
    )
    assert caplog.text.count(warning) == 1
    assert caplog.text.count("ids are left") == 1


def test_a_tracker_above_the_ceiling_warns_that_no_id_is_left(monkeypatch, tmp_path, caplog):
    """A tracker above the ceiling is a hand edit too. The counter keeps
    it (instancer() then refuses every new id), and the warning says no
    id is left, not a negative count."""
    from rom24 import db

    start = db.MAX_PFILE_ID + 5

    assert _init_instance(monkeypatch, tmp_path, str(start)) == start

    assert caplog.text.count(
        "The instance id counter starts at %d; the ceiling is %d, so 0 ids are left."
        % (start, db.MAX_PFILE_ID)
    ) == 1


def test_a_tracker_below_the_band_does_not_warn(monkeypatch, tmp_path, caplog):
    """MAX_PFILE_ID - 10**12 leaves exactly 10**12 ids: no warning."""
    from rom24 import db

    start = db.MAX_PFILE_ID - 10**12

    assert _init_instance(monkeypatch, tmp_path, str(start)) == start
    assert "ids are left" not in caplog.text
