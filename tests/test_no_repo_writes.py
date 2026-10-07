"""The ``_no_repo_writes`` autouse fixture (repo-root conftest.py) must keep
every test from writing into the tracked repo tree.

Commands like ``save``, ``bug``, ``typo`` and ``dump`` write real files during
normal play, and the gameplay/smoke suite drives all of them. Without
redirection those writes land in ``src/data/players/...``, ``bug.txt``,
``typo.txt`` and ``mem.dmp`` in the owner's working tree. These tests assert
the redirection is actually in effect, not just configured.
"""
import os

from helpers import make_pc, run


def test_settings_point_under_tmp_path(tmp_path):
    from rom24 import settings

    assert os.path.commonpath([settings.PLAYER_DIR, str(tmp_path)]) == str(tmp_path)
    assert os.path.commonpath([settings.BUG_FILE, str(tmp_path)]) == str(tmp_path)
    assert os.path.commonpath([settings.TYPO_FILE, str(tmp_path)]) == str(tmp_path)
    # do_dump's hardcoded "mem.dmp" is relative to the cwd, so cwd must be
    # redirected too.
    assert os.getcwd() == str(tmp_path)


def test_bug_command_does_not_touch_repo_file(booted_world, tmp_path):
    repo_bug_file = os.path.join(
        os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "bug.txt"
    )
    before = open(repo_bug_file).read() if os.path.isfile(repo_bug_file) else None

    pc = make_pc(name="WriteCheck", level=1)
    run(pc, "bug a smoke-test bug report")

    from rom24 import settings

    assert os.path.isfile(settings.BUG_FILE)
    assert "a smoke-test bug report" in open(settings.BUG_FILE).read()

    after = open(repo_bug_file).read() if os.path.isfile(repo_bug_file) else None
    assert after == before, "bug command wrote into the repo's bug.txt"


def test_typo_command_does_not_touch_repo_file(booted_world, tmp_path):
    repo_typo_file = os.path.join(
        os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "typo.txt"
    )
    before = open(repo_typo_file).read() if os.path.isfile(repo_typo_file) else None

    pc = make_pc(name="WriteCheck2", level=1)
    run(pc, "typo a smoke-test typo report")

    from rom24 import settings

    assert os.path.isfile(settings.TYPO_FILE)
    assert "a smoke-test typo report" in open(settings.TYPO_FILE).read()

    after = open(repo_typo_file).read() if os.path.isfile(repo_typo_file) else None
    assert after == before, "typo command wrote into the repo's typo.txt"


def test_save_command_does_not_touch_repo_player_dir(booted_world, tmp_path):
    from rom24 import settings

    pc = make_pc(name="WriteCheck3", level=1)
    run(pc, "save")

    pathname = os.path.join(settings.PLAYER_DIR, "w", "Writecheck3")
    assert os.path.isfile(os.path.join(pathname, "player.json"))
    assert str(tmp_path) in settings.PLAYER_DIR

    repo_player_dir = os.path.join(
        os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
        "src", "data", "players", "w", "Writecheck3",
    )
    assert not os.path.isdir(repo_player_dir), "save command wrote into the repo's player dir"
