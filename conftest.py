"""Repo-root pytest config: one world boot shared across every test tree.

``boot_db`` is not idempotent (a second call collides on instance ids from the
first), so the world must boot exactly once per session. This fixture lives at
the repo root — not under ``tests/`` — so the ``tests/`` suite and the per-area
tests under ``src/areas/<name>/tests/`` share the single boot instead of each
trying to boot their own. It also puts the gameplay helpers on ``sys.path`` so
area tests can ``from helpers import ...`` the same way the gameplay suite does.
"""
import os
import random
import sys

import pytest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "tests", "gameplay"))


@pytest.fixture(scope="session")
def booted_world():
    """Boot the ROM database exactly once for the entire test session.

    ``init_monitoring`` loads every command and spell module, binding the
    ``do_*`` methods onto ``Living`` (see ``interp.cmd_type``) — the live server
    does this in ``pyom()`` before the game loop, so tests must too.
    """
    from rom24 import db
    from rom24.hotfix import init_monitoring

    random.seed(1234)
    init_monitoring()
    db.boot_db()
    return db


@pytest.fixture(autouse=True)
def _no_repo_writes(tmp_path, monkeypatch):
    """No test may write into the tracked repo tree.

    Several commands write real files: ``save`` (and anything that calls
    ``Pc.save``/``Item.save``) writes under ``settings.PLAYER_DIR``; ``bug``
    and ``typo`` append to ``settings.BUG_FILE``/``settings.TYPO_FILE``
    (plain relative filenames, so they land wherever the process's cwd is);
    and ``dump`` (``do_dump.py``) writes a hardcoded ``mem.dmp`` relative to
    the cwd too. Left alone, the gameplay/smoke suite (which drives every
    registered command, including these) dirties ``src/data/players/...``,
    ``bug.txt``, ``typo.txt`` and ``mem.dmp`` in the owner's working tree.

    Redirect all of it to a throwaway ``tmp_path`` for every test: point the
    player-save directory and the bug/typo log paths at files under
    ``tmp_path``, then chdir into ``tmp_path`` so cwd-relative writes (like
    ``mem.dmp``) land there too instead of the repo root.
    """
    from rom24 import settings

    player_dir = tmp_path / "players"
    player_dir.mkdir(parents=True, exist_ok=True)

    monkeypatch.setattr(settings, "PLAYER_DIR", str(player_dir))
    monkeypatch.setattr(settings, "BUG_FILE", str(tmp_path / "bug.txt"))
    monkeypatch.setattr(settings, "TYPO_FILE", str(tmp_path / "typo.txt"))
    monkeypatch.chdir(tmp_path)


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
