"""tools/new_pack.py: a new pack, plain and with a world of its own, made into
a folder outside the engine, boots with the engine's loader, and its own tests
pass there (a game of their own: a process with the pack on)."""

import json
import os
import subprocess
import sys

import pytest

from rom24 import packs, settings
from tools import new_pack

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def _run_its_tests(into, name, env_more=None):
    """The pack's own tests, with the pack on, as its README says to run them."""
    env = {**os.environ, "PYROM_PACKS": "core,%s" % name, "PYROM_EXTRA_PACKS_DIRS": str(into), **(env_more or {})}
    return subprocess.run(
        [
            sys.executable,
            "-m",
            "pytest",
            "--no-cov",
            "-q",
            "-p",
            "no:cacheprovider",
            "-p",
            "no:xdist",
            str(into / name / "tests"),
        ],
        cwd=ROOT,
        capture_output=True,
        text=True,
        env=env,
        check=False,
    )


@pytest.mark.parametrize("world", [False, True], ids=["plain", "world"])
def test_a_new_pack_boots_and_its_tests_pass(tmp_path, world):
    pack = new_pack.make("mygame", tmp_path, world=world)
    manifest = json.loads((pack / "pack.json").read_text())
    assert manifest["name"] == "mygame" and manifest["depends"] == ["core"]
    assert manifest.get("replaces", []) == (["areas"] if world else [])
    assert not [path for path in pack.rglob("*") if path.is_file() and "__PACK__" in path.read_text()]

    ran = _run_its_tests(tmp_path, "mygame")
    assert ran.returncode == 0, ran.stdout[-6000:] + ran.stderr[-2000:]
    last = ran.stdout.strip().splitlines()[-1]
    # In the game: the command, the hook, the race, the class, the spell, the
    # area and its prog; with a world, a new player made in the school.
    assert " passed" in last and "failed" not in last and "error" not in last
    assert "1 skipped" in last  # test_in_game.py: this process is the one with the pack on


def test_the_pack_is_found_in_an_extra_folder(tmp_path, monkeypatch):
    new_pack.make("mygame", tmp_path)
    monkeypatch.setattr(settings, "EXTRA_PACKS_DIRS", [str(tmp_path)])
    monkeypatch.setattr(settings, "PACKS", ["mygame"])
    assert [pack.name for pack in packs.active()] == ["core", "mygame"]
    monkeypatch.setattr(settings, "EXTRA_PACKS_DIRS", [])
    with pytest.raises(ValueError, match="names the pack 'mygame'"):
        packs.active()


def test_a_folder_named_twice_is_read_once(tmp_path, monkeypatch):
    new_pack.make("mygame", tmp_path)
    monkeypatch.setattr(settings, "EXTRA_PACKS_DIRS", [str(tmp_path), str(tmp_path) + "/", settings.PACKS_DIR])
    monkeypatch.setattr(settings, "PACKS", ["mygame"])
    assert packs.roots() == [settings.PACKS_DIR, str(tmp_path)]
    assert [pack.name for pack in packs.active()] == ["core", "mygame"]


def test_a_name_taken_in_an_extra_folder_is_refused(tmp_path, monkeypatch):
    elsewhere, into = tmp_path / "elsewhere", tmp_path / "packs"
    elsewhere.mkdir()
    into.mkdir()
    new_pack.make("mygame", elsewhere)
    monkeypatch.setattr(settings, "EXTRA_PACKS_DIRS", [str(elsewhere)])
    with pytest.raises(ValueError, match="already exists"):
        new_pack.make("mygame", into)


@pytest.mark.parametrize("name", ["", "my-game", "1game", "class", "_hidden", "two words"])
def test_a_name_that_is_no_identifier_is_refused(tmp_path, name):
    into = tmp_path / "packs"
    into.mkdir()
    with pytest.raises(ValueError, match="no valid name"):
        new_pack.make(name, into)
    assert list(into.iterdir()) == []


def test_a_name_that_is_taken_is_refused(tmp_path, capsys):
    into = tmp_path / "packs"
    into.mkdir()
    new_pack.make("mygame", into)
    with pytest.raises(ValueError, match="already exists"):
        new_pack.make("mygame", into)
    for taken in ("core", "kbk"):  # the engine's own packs
        assert new_pack.main([taken, "--into", str(into)]) == 2
        assert "a pack named %r already exists" % taken in capsys.readouterr().err
    assert sorted(path.name for path in into.iterdir()) == ["mygame"]
