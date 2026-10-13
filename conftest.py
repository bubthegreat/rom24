"""Repo-root pytest config: one world boot shared across every test tree.

``boot_db`` is not idempotent (a second call collides on instance ids from the
first), so the world must boot exactly once per session. This fixture lives at
the repo root — not under ``tests/`` — so the ``tests/`` suite and the per-area
tests under ``src/areas/<name>/tests/`` share the single boot instead of each
trying to boot their own. It also puts the gameplay helpers on ``sys.path`` so
area tests can ``from helpers import ...`` the same way the gameplay suite does.
"""
import logging
import os
import pathlib
import random
import sys
import tempfile
import warnings

import pytest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "tests", "gameplay"))

# The warning class lives in helpers, an importable module. pytest-xdist
# rebuilds a worker's warning on the controller by importing the class's
# module by name: "conftest" there is tests/conftest.py, not this file, so
# a class defined here could not be found (wave-4 backlog item 39).
from helpers import BootWorldChangedWarning, seed_rng  # noqa: E402


@pytest.fixture(scope="session")
def booted_world(tmp_path_factory):
    """Boot the ROM database exactly once for the entire test session.

    ``init_monitoring`` loads every command and spell module, binding the
    ``do_*`` methods onto ``Living`` (see ``interp.cmd_type``) — the live server
    does this in ``pyom()`` before the game loop, so tests must too.

    ``db.boot_db()`` itself writes a real file before returning:
    ``update.instance_number_save()`` (piggybacked at the end of boot, and
    again every area pulse) writes ``settings.INSTANCE_NUM_FILE`` —
    ``src/data/world/instances/instance_tracker.txt`` by default. Boot is
    session-scoped and runs once, before any function-scoped fixture gets a
    turn, so the per-test ``_no_repo_writes`` fixture below can't redirect it
    in time. Redirect it here instead, before ``db.boot_db()`` runs. Pre-touch
    the tmp file first: ``db.init_instance()`` (called from ``boot_db``) opens
    it append-then-read, the same "create it if it's not there yet" dance
    ``settings.py`` does at import time for the real file, so the redirected
    path needs to exist up front too.

    ``boot_db()`` also calls ``notes.load_notes()`` (Task 12), which reads
    ``settings.SYSTEM_DIR/notes/*.json`` — the owner's real note boards by
    default. Redirect ``SYSTEM_DIR`` here too, before boot, for the same
    reason: the per-test ``_no_repo_writes`` fixture runs too late for this
    one-time session boot.

    ``db.init_instance()`` counts instance ids on from the highest id any
    pfile in ``settings.PLAYER_DIR`` holds (wave 4 Task 17). Point
    ``PLAYER_DIR`` at an empty tmp dir before boot too, so the test world's
    ids start at 1 and never depend on the owner's untracked pfiles.
    test_audit_save_fuzz.py reads copies of the real pfiles on purpose; it
    names that folder itself.
    """
    from rom24 import db, settings
    from rom24.hotfix import init_monitoring

    instance_num_file = tmp_path_factory.mktemp("world") / "instance_tracker.txt"
    instance_num_file.touch()
    settings.INSTANCE_NUM_FILE = str(instance_num_file)

    system_dir = tmp_path_factory.mktemp("system")
    settings.SYSTEM_DIR = str(system_dir)

    settings.PLAYER_DIR = str(tmp_path_factory.mktemp("players"))

    # Boot draws its rolls (the weather, every reset) from the stock
    # generator, which boot_db seeds itself (db.init_mm, as stock init_mm).
    # Seed it 1234 through the harness switch, so the shared world is the
    # same in every run; Python's random gets 1234 for anything else.
    random.seed(1234)
    init_monitoring()
    with pytest.MonkeyPatch.context() as mp:
        mp.setenv("PYROM_HARNESS", "1")
        mp.setenv("PYROM_RNG_SEED", "1234")
        db.boot_db()
    return db


@pytest.fixture(autouse=True)
def _seed_rng(request):
    """Seed the game's RNG for each test from its node id.

    Every game roll (game_utils.number_range, number_percent, number_bits,
    the specs, create_mobile...) draws from the stock generator
    (``rom24.stock_rng``, glibc random()); a few port extras (the greeting
    art) draw from the module-level ``random``. Both are seeded.
    Without a seed per test, a test's rolls depend on how many draws the
    tests before it made, so a roll could pass in one file order and fail
    in another (Task 8: test_recited_scroll_stores_spell_name failed in
    reverse order on a shared roll of 100). helpers.seed_rng does it, from
    helpers.seed_digest: a stable hash of PYROM_TEST_SEED_SALT and the node
    id, so each test's seed is the same in every order and every run, and
    a run with another salt gives every test other rolls.
    """
    seed_rng(request.node.nodeid)


@pytest.fixture(autouse=True)
def _no_repo_writes(tmp_path, monkeypatch):
    """No test may write into the tracked repo tree.

    Several commands write real files: ``save`` (and anything that calls
    ``Pc.save``/``Item.save``) writes under ``settings.PLAYER_DIR``; ``bug``
    and ``typo`` append to ``settings.BUG_FILE``/``settings.TYPO_FILE``
    (plain relative filenames, so they land wherever the process's cwd is);
    ``dump`` (``do_dump.py``) writes a hardcoded ``mem.dmp`` relative to the
    cwd too; and the area-update pulse (``update.instance_number_save``, see
    ``update_handler``) writes ``settings.INSTANCE_NUM_FILE`` whenever a test
    drives it directly. Left alone, the gameplay/smoke suite (which drives
    every registered command, including these) dirties
    ``src/data/players/...``, ``bug.txt``, ``typo.txt``, ``mem.dmp`` and
    ``src/data/world/instances/instance_tracker.txt`` in the owner's working
    tree.

    Redirect all of it to a throwaway ``tmp_path`` for every test: point the
    player-save directory, the bug/typo log paths and the instance-number
    file at paths under ``tmp_path``, then chdir into ``tmp_path`` so
    cwd-relative writes (like ``mem.dmp``) land there too instead of the repo
    root. ``INSTANCE_NUM_FILE`` is also redirected (to a session tmp dir) in
    ``booted_world`` above, since boot itself writes it before this
    function-scoped fixture ever runs; this re-patch just keeps any
    mid-test pulse redirected to that same safe family of paths too.
    """
    _redirect_repo_writes(monkeypatch, tmp_path)


def _redirect_repo_writes(monkeypatch, tmp_path):
    """Point every file the game writes at ``tmp_path`` (see _no_repo_writes)."""
    from rom24 import settings

    player_dir = tmp_path / "players"
    player_dir.mkdir(parents=True, exist_ok=True)

    monkeypatch.setattr(settings, "PLAYER_DIR", str(player_dir))
    monkeypatch.setattr(settings, "BUG_FILE", str(tmp_path / "bug.txt"))
    monkeypatch.setattr(settings, "TYPO_FILE", str(tmp_path / "typo.txt"))
    monkeypatch.setattr(settings, "SHUTDOWN_FILE", str(tmp_path / "shutdown.txt"))
    monkeypatch.setattr(settings, "INSTANCE_NUM_FILE", str(tmp_path / "instance_tracker.txt"))
    system_dir = tmp_path / "system"
    system_dir.mkdir(parents=True, exist_ok=True)
    monkeypatch.setattr(settings, "SYSTEM_DIR", str(system_dir))
    monkeypatch.chdir(tmp_path)


@pytest.fixture(autouse=True)
def _reset_notes_state():
    """``notes.boards`` is module-level in-memory board state (the note,
    idea, penalty, news and changes spools). Reset it before and after every
    test so one test's posted note cannot leak into the next."""
    from rom24 import notes

    notes.boards = {t: [] for t in notes.ALL_TYPES}
    yield
    notes.boards = {t: [] for t in notes.ALL_TYPES}


@pytest.fixture(autouse=True)
def _reset_music_state():
    """``music.channel_songs`` is module-level global queue state (the global
    jukebox channel). Reset it before every test so one test's queued song
    cannot leak into the next."""
    from rom24 import music

    music.channel_songs = [-1] * (music.MAX_GLOBAL + 1)
    yield
    music.channel_songs = [-1] * (music.MAX_GLOBAL + 1)


@pytest.fixture(autouse=True)
def _reset_ban_state():
    """``ban.ban_list`` is module-level in-memory ban-list state. Reset it
    before and after every test so one test's ban cannot leak into the
    next."""
    from rom24 import ban

    ban.ban_list.clear()
    yield
    ban.ban_list.clear()


@pytest.fixture(autouse=True)
def _reset_log_all(monkeypatch):
    """``settings.LOGALL`` is stock's global fLogAll: "log all" flips it, and
    interpret then logs (and wiznets) every command. Put it back after
    every test, so a test that runs "log all" (the command smoke test
    does) cannot leak it into the next."""
    from rom24 import settings

    monkeypatch.setattr(settings, "LOGALL", settings.LOGALL)
    yield


@pytest.fixture(autouse=True)
def _isolate_reporting(monkeypatch):
    """No test may post to a real Discord webhook, even if the shell exports one,
    and no test inherits another test's circuit-breaker count."""
    from rom24 import boundary, notify

    monkeypatch.delenv(notify.WEBHOOK_ENV, raising=False)
    monkeypatch.setattr(boundary, "breaker", boundary.CircuitBreaker())
    notify.reset()
    yield
    notify.reset()


@pytest.fixture(autouse=True)
def _snapshot_live_objects(request):
    """Record every registered game-object id before the test runs.

    The booted world is shared by the whole session, so a mob, item or
    player a test makes and never extracts stays in its room for every
    later test (Task 10 carry-ins 8 and 11: leftover cityguards in the
    school room broke ``switch cityguard``; leftover bags and swords
    changed what ``get`` found). ``pytest_runtest_teardown`` below extracts
    whatever is new once the test's fixtures are torn down.

    ``booted_world`` is session-scoped, so pytest sets it up before this
    function-scoped fixture: the snapshot already holds the whole boot.
    A world that is not booted yet has nothing to protect, and a boot later
    in the test must not count as new, so then there is no snapshot.
    """
    from rom24 import instance
    from helpers import live_ids

    request.node._live_ids_before = live_ids() if instance.rooms else None
    request.node._boot_world_before = _boot_world() if instance.rooms else None


@pytest.hookimpl(wrapper=True)
def pytest_runtest_teardown(item, nextitem):
    """After every fixture of the test is torn down, extract each character
    and item the test made and left behind (``helpers.extract_new_objects``:
    the production extract path; already-extracted objects are skipped;
    never raises).

    It runs after teardown, not inside a fixture, so every monkeypatch the
    test made (registries, act, descriptor lists, ...) is already undone
    and extraction sees the real game. Extraction itself writes no files
    and posts nothing, but it runs with the same file redirect and Discord
    isolation as a test, in case some path ever does.
    """
    try:
        return (yield)
    finally:
        before = item.__dict__.pop("_live_ids_before", None)
        if before is not None:
            _extract_leftovers(before)
        boot = item.__dict__.pop("_boot_world_before", None)
        if boot is not None:
            _check_boot_world(item, boot)


def _extract_leftovers(before):
    """Never raises: a teardown error must not fail or hide a test result."""
    from helpers import extract_new_objects
    from rom24 import notify

    try:
        with tempfile.TemporaryDirectory() as tmp, pytest.MonkeyPatch.context() as mp:
            _redirect_repo_writes(mp, pathlib.Path(tmp))
            mp.delenv(notify.WEBHOOK_ENV, raising=False)
            notify.reset()
            try:
                extract_new_objects(before)
            finally:
                notify.reset()
    except Exception:
        logging.getLogger(__name__).exception("test isolation: cleanup failed")


def _boot_world():
    """Where every boot-world character and object is, and each
    character's gold and silver, before a test runs.

    At the start of a test the registries hold only the boot world:
    pytest_runtest_teardown extracts whatever the test before made.
    """
    from rom24 import instance

    return {
        "chars": {
            cid: (getattr(ch, "_environment", None), ch.gold, ch.silver, getattr(ch, "vnum", None))
            for cid, ch in instance.characters.items()
        },
        "items": {
            iid: (getattr(it, "_environment", None), getattr(it, "vnum", None))
            for iid, it in instance.items.items()
        },
    }


def _describe(kind, oid, vnum):
    return "%s %d (vnum %s)" % (kind, oid, vnum)


def _check_boot_world(item, boot):
    """Put every boot-world character's gold and silver back, then warn
    (BootWorldChangedWarning) about each boot-world character or object
    the test moved or destroyed. Never raises.

    The coins go back with no warning: buying and selling move coins into
    and out of the shopkeepers, which are boot mobs, and stock do_sell
    (act_obj.c 2887-2892) reads a keeper's wealth, so a leak would change
    later tests. This replaces the per-file _keeper_wealth fixtures.

    A move or a loss is only reported, as a warning (it starts that way):
    the test that did it should clean up after itself.
    """
    from rom24 import instance

    try:
        moved, lost = [], []
        for cid, (room_id, gold, silver, vnum) in boot["chars"].items():
            ch = instance.characters.get(cid)
            if ch is None:
                lost.append(_describe("character", cid, vnum))
                continue
            ch.gold, ch.silver = gold, silver
            if getattr(ch, "_environment", None) != room_id:
                moved.append(
                    "%s from %s to %s" % (_describe("character", cid, vnum), room_id, ch._environment)
                )
        for iid, (holder, vnum) in boot["items"].items():
            obj = instance.items.get(iid)
            if obj is None:
                lost.append(_describe("item", iid, vnum))
            elif getattr(obj, "_environment", None) != holder:
                moved.append("%s from %s to %s" % (_describe("item", iid, vnum), holder, obj._environment))
        if moved or lost:
            shown = (["moved " + m for m in moved] + ["destroyed " + d for d in lost])[:8]
            warnings.warn(
                BootWorldChangedWarning(
                    "%s changed the boot world: %d moved, %d destroyed: %s"
                    % (item.nodeid, len(moved), len(lost), "; ".join(shown))
                )
            )
    except Exception:
        logging.getLogger(__name__).exception("test isolation: boot-world check failed")
