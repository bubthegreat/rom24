"""settings.py makes its data dirs at import. Two servers that boot at
once on a fresh checkout (the differential harness starts several) both
see a dir missing, and the second makedirs used to raise FileExistsError
and kill that boot (parity wave 4, Task 9 fix round 1, finding M2).

The test runs settings.py's module code with its dirs pointed into a temp
dir that already exists, and with os.path.exists saying they do not: the
other boot made them between the check and the makedirs.
"""

import os
import runpy

from rom24 import settings


def test_a_dir_made_by_another_boot_after_the_check_does_not_raise(tmp_path, monkeypatch):
    tmp_path = tmp_path / "race"  # the root conftest uses tmp_path/players itself
    home = tmp_path / "home"
    dirs = {
        "PYROM_WORLD_DIR": tmp_path / "world",
        "PYROM_PLAYER_DIR": tmp_path / "players",
        "PYROM_SYSTEM_DIR": tmp_path / "system",
    }
    for name, path in dirs.items():
        monkeypatch.setenv(name, str(path))
    monkeypatch.setenv("HOME", str(home))
    raced = [home / "rom24", *dirs.values(), tmp_path / "world" / "instances"]
    for path in raced:
        path.mkdir(parents=True)

    real_exists = os.path.exists
    inside = str(tmp_path)

    def exists(path):
        # The other boot made every temp dir after this boot looked.
        if str(path).startswith(inside) and os.path.isdir(path):
            return False
        return real_exists(path)

    monkeypatch.setattr(os.path, "exists", exists)
    runpy.run_path(settings.__file__, run_name="settings_race_check")
    for path in raced:
        assert path.is_dir()


def test_the_log_dir_made_by_another_boot_after_the_check_does_not_raise(tmp_path, monkeypatch):
    """Fix round 2, M3: rom24/__init__.py makes ~/.rom24 the same way
    (exists, then makedirs). Its logging setup is skipped here, so the
    test's process keeps its own log handlers."""
    import logging.config

    import rom24

    home = tmp_path / "race-home"
    (home / ".rom24").mkdir(parents=True)
    monkeypatch.setenv("HOME", str(home))
    real_exists = os.path.exists
    inside = str(home)

    def exists(path):
        if str(path).startswith(inside) and os.path.isdir(path):
            return False
        return real_exists(path)

    monkeypatch.setattr(os.path, "exists", exists)
    monkeypatch.setattr(logging.config, "dictConfig", lambda config: None)
    runpy.run_path(rom24.__file__, run_name="rom24_race_check")
    assert (home / ".rom24").is_dir()


def _isolated_settings(tmp_path, monkeypatch, **env):
    """settings.py's values with the required dirs pointed into tmp_path
    (so this run makes nothing in the repo), plus any extra env given."""
    root = tmp_path / "isolated"
    monkeypatch.setenv("HOME", str(root / "home"))
    monkeypatch.setenv("PYROM_WORLD_DIR", str(root / "world"))
    monkeypatch.setenv("PYROM_PLAYER_DIR", str(root / "players"))
    monkeypatch.setenv("PYROM_SYSTEM_DIR", str(root / "system"))
    for name in ("PYROM_DOC_DIR", "PYROM_AREA_DIR"):
        monkeypatch.delenv(name, raising=False)
    for name, value in env.items():
        monkeypatch.setenv(name, value)
    return runpy.run_path(settings.__file__, run_name="settings_override_check")


def test_doc_dir_and_area_dir_default_when_their_overrides_are_unset(tmp_path, monkeypatch):
    """Fix round 2 (task review, Important 1's open part): DOC_DIR and
    AREA_DIR are not tracked by every checkout (`git ls-files
    src/data/docs` is empty), so a fresh clone's import-time makedirs
    would create them for real -- or crash, in a read-only checkout --
    unless something points them elsewhere. Each is now overridable the
    same way WORLD_DIR/PLAYER_DIR/SYSTEM_DIR are; left unset, each keeps
    today's default formula."""
    values = _isolated_settings(tmp_path, monkeypatch)
    assert values["DOC_DIR"] == os.path.join(values["DATA_DIR"], "docs")
    assert values["AREA_DIR"] == values["LEGACY_AREA_DIR"]


def test_doc_dir_and_area_dir_use_their_override_when_set(tmp_path, monkeypatch):
    doc_dir = tmp_path / "somewhere" / "docs"
    area_dir = tmp_path / "somewhere" / "area"
    values = _isolated_settings(
        tmp_path,
        monkeypatch,
        PYROM_DOC_DIR=str(doc_dir),
        PYROM_AREA_DIR=str(area_dir),
    )
    assert values["DOC_DIR"] == str(doc_dir)
    assert values["AREA_DIR"] == str(area_dir)
    assert doc_dir.is_dir()
    assert area_dir.is_dir()
