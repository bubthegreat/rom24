"""Age and death affects match stock ROM 2.4b6 - Task 6.

Stock references:
- merc.h GET_AGE: ``(int) (17 + (ch->played + current_time - ch->logon) / 72000)``.
- fight.c raw_kill: on a PC death, ``victim->affected_by = race_table[victim->race].aff``
  (a straight assignment, clearing any affect bit outside the race's base set),
  not an OR of the race bits onto whatever was already set.

Before this fix:
- ``state_checks.GET_AGE`` and ``handler_pc.Pc.get_age`` read the wall clock
  (``time.time()``) instead of the live game clock (``merc.current_time``), so
  age drifted with real time between saves instead of tracking played time.
- ``fight.raw_kill`` called ``victim.affected_by.set_bit(victim.race.aff)``,
  which ORs the race's affect bits onto whatever was already set instead of
  replacing it, so a non-race affect present at death survived raw_kill.

Tests use ``elf`` (race_table aff=512=AFF_INFRARED) so the race's base affect
is both non-zero and checkable.
"""
import time as time_mod

import pytest

from helpers import make_pc
from rom24 import fight, merc, state_checks


@pytest.fixture
def player_dir(tmp_path, monkeypatch):
    from rom24 import settings
    monkeypatch.setattr(settings, "PLAYER_DIR", str(tmp_path))
    return tmp_path


def _gone(pc):
    from rom24 import instance
    if pc.instance_id in instance.global_instances:
        pc.extract(True)


# --- age -------------------------------------------------------------------


def test_get_age_uses_live_game_clock_not_wall_clock(booted_world, monkeypatch):
    """17 + (played + (current_time - logon)) // 72000, stock's GET_AGE math,
    driven off merc.current_time - not time.time()."""
    pc = make_pc(name="Agewatcher")
    pc.played = 144_000  # exactly 2 "years" of played time
    pc.logon = 1_000
    monkeypatch.setattr(merc, "current_time", 1_000 + 72_000)  # +1 "year" elapsed

    assert pc.get_age() == 17 + (144_000 + 72_000) // 72000  # == 20

    # Even if the wall clock is wildly different from current_time, the age
    # must not move: it is driven off current_time only.
    monkeypatch.setattr(time_mod, "time", lambda: 9_999_999_999.0)
    assert pc.get_age() == 20


def test_state_checks_get_age_matches_stock_formula(booted_world, monkeypatch):
    pc = make_pc(name="Statscheckage")
    pc.played = 0
    pc.logon = 0
    monkeypatch.setattr(merc, "current_time", 72_000)  # 1 "year" elapsed

    assert state_checks.GET_AGE(pc) == 18


# --- death affects -----------------------------------------------------------


def test_raw_kill_resets_affected_by_to_exactly_the_race_base_affects(
    booted_world, player_dir, discord
):
    """Stock raw_kill assigns victim->affected_by = race_table[...].aff - a
    straight assignment, not an OR. Stock never sets affected_by from the
    race's base affects at character creation (db.c clear_char leaves it 0),
    so a fresh PC does not carry AFF_INFRARED until something else sets it;
    this test sets a non-race bit before death and checks it is gone after,
    while the race's own base affect (elf -> AFF_INFRARED) is present."""
    pc = make_pc(name="Racialdier", race="elf", room_vnum=3001, level=20)
    assert pc.race.aff == merc.AFF_INFRARED
    pc.affected_by.set_bit(merc.AFF_SNEAK)  # not part of elf's race affects
    assert not pc.affected_by.is_set(merc.AFF_INFRARED)
    assert pc.affected_by.is_set(merc.AFF_SNEAK)

    try:
        fight.raw_kill(pc)

        assert pc.affected_by.bits == merc.AFF_INFRARED
        assert pc.affected_by.is_set(merc.AFF_INFRARED)
        assert not pc.affected_by.is_set(merc.AFF_SNEAK)
        assert discord.drain() == []
    finally:
        _gone(pc)
