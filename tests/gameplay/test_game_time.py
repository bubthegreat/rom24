"""Live game time (`current_time`) - Task 19.

``merc.current_time`` started at 0 and was never updated, so every
played-time calculation (xp_compute's time_per_level, advance_level's
last_level, save's Plyd) ran against a fixed 0. Several modules also
star-import merc (`from rom24.merc import *`), which copies ``current_time``
at import time, so even updating ``merc.current_time`` alone would not
reach them.

Stock stamps ``current_time`` from the wall clock once per game-loop pass
(comm.c game_loop_unix). ``comm.game_loop`` itself can't run under pytest
(``db.boot_db()`` is not idempotent), so this tests the extracted
``comm.tick_clock()`` helper that the loop calls instead.

Every test uses names unique to itself (tests/gameplay/test_xp.py's
convention): make_pc's default room is shared across the whole test
session, so a generic name could collide with a leftover character from
another test file.
"""
import tempfile
import time as time_mod

import random

from helpers import make_pc, spawn_mob

from rom24 import comm, merc, fight, settings, handler_pc


def _pin_randint_low(monkeypatch):
    """Stock's number_range(a, b) is random.randint(a, b). Pin it to the low
    end of the range so xp_compute's output is a single deterministic value
    instead of a range."""
    monkeypatch.setattr(random, "randint", lambda a, b: a)


def test_tick_clock_sets_current_time_to_wall_clock(monkeypatch):
    """comm.tick_clock() stamps merc.current_time from time.time(), the way
    stock's game_loop_unix stamps it from gettimeofday() once per pass."""
    fixed = 1_700_000_000.0
    monkeypatch.setattr(time_mod, "time", lambda: fixed)
    # tick_clock() writes merc.current_time directly, not through
    # monkeypatch, so monkeypatch has nothing to undo unless we first put
    # it in charge of the attribute ourselves. Without this, the real
    # current_time (0, from merc.py's module-level default) would stay
    # clobbered at `fixed` for every test that runs after this one in the
    # same pytest session.
    monkeypatch.setattr(merc, "current_time", merc.current_time)

    result = comm.tick_clock()

    assert merc.current_time == int(fixed)
    assert result == merc.current_time


def test_login_stamps_logon_and_save_played_time_grows_with_real_time(
    booted_world, monkeypatch
):
    """Plyd (save.c fwrite_char) is ``played + (current_time - logon)``,
    recomputed fresh on every save without mutating ``ch->played`` itself.
    ``ch->logon`` is stamped from the live current_time at the moment a
    session starts (db.c clear_char / recycle.c); this port's equivalent is
    handler_pc.Pc.load(), the function nanny.py's login flow calls once a
    password checks out.

    Before the Task 19 fix, ``logon`` was never re-stamped at login (it
    stayed whatever the last save had, or 0 for a value that round-tripped
    through JSON), so played time never tracked real elapsed session time.
    """
    orig_dir = settings.PLAYER_DIR
    settings.PLAYER_DIR = tempfile.mkdtemp()
    try:
        monkeypatch.setattr(merc, "current_time", 50_000)
        pc = make_pc(name="Taskclockwatcher", level=5)
        pc.played = 0
        pc.save(force=True)  # create the pfile so Pc.load() below finds it

        # Simulate logging back in a while later.
        monkeypatch.setattr(merc, "current_time", 53_600)
        loaded = handler_pc.Pc.load("Taskclockwatcher")
        assert loaded is not None, "load returned nothing"
        assert loaded.logon == 53_600, (
            "login did not stamp logon from the live current_time"
        )

        # An hour passes in this new session, then the session saves again.
        monkeypatch.setattr(merc, "current_time", 53_600 + 3600)
        loaded.save(force=True)

        reloaded = handler_pc.Pc.load("Taskclockwatcher")
        assert reloaded is not None, "second load returned nothing"
        assert reloaded.played >= 3600, (
            "played time saved by save() did not grow with real time "
            f"elapsed since logon (got {reloaded.played})"
        )
    finally:
        settings.PLAYER_DIR = orig_dir


def test_xp_compute_reduces_for_low_played_time(booted_world, monkeypatch):
    """Stock's xp_compute scales xp down via time_per_level when played time
    this level is below the stock threshold (fight.c ~1948-1958: quarter
    hours per level, clamped to [2, 12]). A character who just logged on
    (played=0, logon=now) is below that threshold and gets reduced xp
    compared to one who has played long enough to hit the cap.

    Before the Task 19 fix, fight.py read ``current_time`` from its
    star-import of merc (a stale copy pinned at 0 from module load), so this
    reduction never tracked live, real played time.
    """
    _pin_randint_low(monkeypatch)
    current = 200_000
    monkeypatch.setattr(merc, "current_time", current)

    fresh = make_pc(name="Taskxpfresh", level=20)
    fresh.alignment = 0
    fresh.played = 0
    fresh.logon = current  # just logged on: current_time - logon == 0

    seasoned = make_pc(
        name="Taskxpseasoned", level=20, room_vnum=fresh.in_room.vnum
    )
    seasoned.alignment = 0
    seasoned.played = 0
    # Logged on 60 real hours ago: current_time - logon == 216_000s, well
    # past the 12-quarter-hour cap. Both characters have played=0, so this
    # elapsed-time difference is the *only* thing that can separate them -
    # it only shows up if xp_compute reads the live merc.current_time
    # instead of a stale copy pinned at 0.
    seasoned.logon = current - 216_000

    victim_fresh = spawn_mob(3068, fresh.in_room, level=20)
    victim_fresh.act.set_bit(merc.ACT_NOALIGN)
    victim_seasoned = spawn_mob(3068, seasoned.in_room, level=20)
    victim_seasoned.act.set_bit(merc.ACT_NOALIGN)

    xp_fresh = fight.xp_compute(fresh, victim_fresh, 21)
    xp_seasoned = fight.xp_compute(seasoned, victim_seasoned, 21)

    assert xp_fresh < xp_seasoned, (
        "low played time did not reduce xp the way stock's time_per_level "
        f"does (fresh={xp_fresh}, seasoned={xp_seasoned})"
    )
