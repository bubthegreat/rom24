"""Age and death affects match stock ROM 2.4b6 - Task 6.

Stock references:
- merc.h GET_AGE: ``(int) (17 + (ch->played + current_time - ch->logon) / 72000)``.
- comm.c CON_GET_NEW_RACE: at character creation, ``ch->affected_by =
  ch->affected_by|race_table[race].aff`` (an OR onto whatever is already set).
- save.c load_char_obj's "initialize race" block: the same OR,
  ``ch->affected_by = ch->affected_by|race_table[ch->race].aff``, re-applied
  on *every* pfile load (line 647).
- fight.c raw_kill: on a PC death, ``victim->affected_by = race_table[victim->race].aff``
  - a straight assignment, not an OR, so it clears any affect bit outside the
  race's base set instead of keeping it alongside the race bits.

Before this fix:
- ``state_checks.GET_AGE`` and ``handler_pc.Pc.get_age`` read the wall clock
  (``time.time()``) instead of the live game clock (``merc.current_time``), so
  age drifted with real time between saves instead of tracking played time.
- ``fight.raw_kill`` called ``victim.affected_by.set_bit(victim.race.aff)``,
  which ORs the race's affect bits onto whatever was already set instead of
  replacing it, so a non-race affect present at death survived raw_kill.
- ``handler_pc.Pc.load`` (via ``Pc.__init__``'s kwargs branch) never re-ORed
  the race's base affects back in, so a pfile saved without them (eg. one
  written before a race's aff bits existed, or before this fix) stayed
  without them forever, unlike stock's load_char_obj.

Tests use ``elf`` (race_table aff=512=AFF_INFRARED) so the race's base affect
is both non-zero and checkable, and ``human`` (aff=0) to check the no-op case.
"""
import time as time_mod

import pytest

from helpers import make_pc
from rom24 import fight, handler_pc, instance, merc, state_checks


@pytest.fixture
def player_dir(tmp_path, monkeypatch):
    from rom24 import settings
    monkeypatch.setattr(settings, "PLAYER_DIR", str(tmp_path))
    return tmp_path


def _gone(pc):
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
    straight assignment, not an OR. This differs from character creation
    (comm.c CON_GET_NEW_RACE) and every pfile load (save.c load_char_obj),
    which OR the race's base affects onto whatever is already set instead of
    replacing it - stock does seed the race's base affects at those two
    points, just not here.

    make_pc() builds a PC directly and skips nanny's creation flow, so the
    elf test PC below starts with affected_by == 0 (no AFF_INFRARED) - a
    fact about the test harness, not a stock claim. This test sets a
    non-race bit before death and checks it is gone after, while the race's
    own base affect (elf -> AFF_INFRARED) is present, which is what proves
    the assignment is a replace, not an OR."""
    pc = make_pc(name="Racialdier", race="elf", room_vnum=3001, level=20)
    assert pc.race.aff == merc.AFF_INFRARED
    pc.affected_by.set_bit(merc.AFF_SNEAK)  # not part of elf's race affects
    assert not pc.affected_by.is_set(merc.AFF_INFRARED)  # make_pc skips the creation-time OR
    assert pc.affected_by.is_set(merc.AFF_SNEAK)

    try:
        fight.raw_kill(pc)

        assert pc.affected_by.bits == merc.AFF_INFRARED
        assert pc.affected_by.is_set(merc.AFF_INFRARED)
        assert not pc.affected_by.is_set(merc.AFF_SNEAK)
        assert discord.drain() == []
    finally:
        _gone(pc)


# --- race affects re-seeded on load -----------------------------------------


def test_pc_load_reseeds_missing_race_affects(booted_world, player_dir):
    """Stock save.c load_char_obj's "initialize race" block ORs the race's
    base affects into affected_by on every load (line 647):
    ``ch->affected_by = ch->affected_by|race_table[ch->race].aff``. A pfile
    saved without the race's aff bit (eg. one saved by this test's make_pc,
    which skips nanny's creation-time OR) must have the bit re-ORed in on
    load."""
    pc = make_pc(name="Elfreloader", race="elf", level=10)
    assert pc.race.aff == merc.AFF_INFRARED
    assert not pc.affected_by.is_set(merc.AFF_INFRARED)
    try:
        pc.save(force=True)

        loaded = handler_pc.Pc.load("Elfreloader")
        try:
            assert loaded.affected_by.is_set(merc.AFF_INFRARED)
        finally:
            _gone(loaded)
    finally:
        _gone(pc)


def test_pc_load_with_no_race_affects_is_unchanged(booted_world, player_dir):
    """A race with aff == 0 (eg. human) ORs in nothing - an OR with 0 is a
    no-op - so the saved affected_by bits must come back exactly as they
    were saved."""
    pc = make_pc(name="Humanreloader", race="human", level=10)
    assert pc.race.aff == 0
    pc.affected_by.set_bit(merc.AFF_SNEAK)
    saved_bits = pc.affected_by.bits
    try:
        pc.save(force=True)

        loaded = handler_pc.Pc.load("Humanreloader")
        try:
            assert loaded.affected_by.bits == saved_bits
        finally:
            _gone(loaded)
    finally:
        _gone(pc)
