"""The four port-extra toggles and COLOR_CODES each have an environment
switch (wave 4 final review Minor 3). Each one is read the way
PYROM_PROXY_PROTOCOL is: "1", "true" or "yes" turns it on, and anything
else, or unset, leaves it False. False gives stock text (Global
Constraints, owner ruling 2026-10-12).

Each case runs settings.py's module code afresh with runpy, so the real
settings module, which every other test reads, never changes.
"""

import runpy

import pytest

from rom24 import settings

SWITCHES = {
    "PYROM_SHOW_DAMAGE_NUMBERS": "SHOW_DAMAGE_NUMBERS",
    "PYROM_DETAILED_INVALID_COMMANDS": "DETAILED_INVALID_COMMANDS",
    "PYROM_LOOK_CONTAINER_SHOWS_CONTENTS": "LOOK_CONTAINER_SHOWS_CONTENTS",
    "PYROM_REMOVE_ALL": "REMOVE_ALL",
    "PYROM_COLOR_CODES": "COLOR_CODES",
}


def _fresh_settings(tmp_path, monkeypatch, **env):
    """settings.py's values with only the given switches set. Its data
    dirs point into tmp_path, so the run makes no dir in the repo."""
    root = tmp_path / "toggles"
    monkeypatch.setenv("HOME", str(root / "home"))
    monkeypatch.setenv("PYROM_WORLD_DIR", str(root / "world"))
    monkeypatch.setenv("PYROM_PLAYER_DIR", str(root / "players"))
    monkeypatch.setenv("PYROM_SYSTEM_DIR", str(root / "system"))
    monkeypatch.setenv("PYROM_DOC_DIR", str(root / "docs"))
    monkeypatch.setenv("PYROM_AREA_DIR", str(root / "area"))
    for name in SWITCHES:
        monkeypatch.delenv(name, raising=False)
    for name, value in env.items():
        monkeypatch.setenv(name, value)
    return runpy.run_path(settings.__file__, run_name="settings_toggle_check")


def test_every_switch_unset_leaves_every_toggle_off(tmp_path, monkeypatch):
    values = _fresh_settings(tmp_path, monkeypatch)
    for setting in SWITCHES.values():
        assert values[setting] is False, setting


@pytest.mark.parametrize("name", sorted(SWITCHES))
def test_a_switch_set_to_1_turns_on_only_its_own_toggle(tmp_path, monkeypatch, name):
    values = _fresh_settings(tmp_path, monkeypatch, **{name: "1"})
    for other, setting in SWITCHES.items():
        assert values[setting] is (other == name), setting


@pytest.mark.parametrize("value", ["1", "true", "yes"])
def test_the_on_words_match_proxy_protocol(tmp_path, monkeypatch, value):
    values = _fresh_settings(tmp_path, monkeypatch, PYROM_REMOVE_ALL=value)
    assert values["REMOVE_ALL"] is True


@pytest.mark.parametrize("value", ["", "0", "false", "no", "on", "TRUE", "2"])
def test_any_other_value_leaves_the_toggle_off(tmp_path, monkeypatch, value):
    values = _fresh_settings(tmp_path, monkeypatch, PYROM_REMOVE_ALL=value)
    assert values["REMOVE_ALL"] is False

