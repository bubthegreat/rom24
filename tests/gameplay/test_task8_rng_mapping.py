"""Task 8 carry-in A: RNG-mapping sites that were out of range or crashed.

spec_nasty's steal/flee roll used ``random.randint(0, 2)`` where stock
switches on ``number_bits(2)`` (0..3): case 0 steals, case 1 flees, and the
*default* (2 **and** 3) does nothing. randint(0, 2) could never produce 3,
so "do nothing" fired 1-in-3 instead of stock's 2-in-4 (1-in-2).

spell_calm's ``random.randint(0, chance)`` could crash outright: stock's
number_range(0, chance) returns 0 (no draw at all) whenever chance <= 0,
but Python's randint requires low <= high and raises ValueError instead.
"""
import random

import pytest

from helpers import _room, make_pc, spawn_mob
from rom24 import instance, merc, special


MOB_VNUM = 3068


@pytest.fixture
def limbo(booted_world):
    return _room(merc.ROOM_VNUM_LIMBO)


def _fight(mugger, victim):
    """Put ``mugger`` in combat with ``victim`` for spec_nasty's "steal or
    flee" branch.

    Living.fighting's getter already resolves the stored id to the live
    character object (``instance.characters.get(self._fighting)``), but
    spec_nasty does ``instance.characters[ch.fighting]`` -- a second,
    redundant lookup that KeyErrors for every real victim, since dict keys
    there are instance ids, not character objects. That is a pre-existing
    bug outside Task 8's arithmetic/RNG scope (reported separately, not
    fixed here); this helper works around it by also registering the
    victim object itself as a key, so the test can reach the RNG roll this
    task does own.
    """
    mugger.position = merc.POS_FIGHTING
    mugger.fighting = victim.instance_id
    instance.characters[victim] = victim


def test_spec_nasty_steal_roll_covers_the_full_number_bits_two_range(
    limbo, monkeypatch
):
    """bits == 3 must be reachable and must fall through to "do nothing",
    exactly like bits == 2 (stock's switch default covers both)."""
    mugger = spawn_mob(MOB_VNUM, limbo, level=10)
    victim = make_pc(name="Pocketvictim", room_vnum=merc.ROOM_VNUM_LIMBO, level=10)
    _fight(mugger, victim)
    starting_gold = victim.gold = 1000

    monkeypatch.setattr(special.random, "getrandbits", lambda bits: 3)

    try:
        assert special.spec_nasty(mugger) is False
        assert victim.gold == starting_gold, "bits==3 must not steal"
    finally:
        mugger.fighting = None
        del instance.characters[victim]


def test_spec_nasty_steal_roll_still_steals_on_bits_zero(limbo, monkeypatch):
    """Sanity check: bits == 0 still steals 10% of the victim's gold
    (unchanged stock behavior), proving the fix did not just disable case 0."""
    mugger = spawn_mob(MOB_VNUM, limbo, level=10)
    victim = make_pc(name="Pocketvictim2", room_vnum=merc.ROOM_VNUM_LIMBO, level=10)
    _fight(mugger, victim)
    victim.gold = 1000

    monkeypatch.setattr(special.random, "getrandbits", lambda bits: 0)

    try:
        assert special.spec_nasty(mugger) is True
        assert victim.gold == 900
    finally:
        mugger.fighting = None
        del instance.characters[victim]


def test_spell_calm_zero_chance_does_not_crash(monkeypatch, booted_world):
    """A weak calm attempt against a much higher-level fight drives
    ``chance`` negative; stock's number_range(0, chance) degrades to a
    deterministic 0 instead of raising."""
    from rom24 import handler_magic

    room = _room(merc.ROOM_VNUM_LIMBO)
    caster = make_pc(name="Weakcalm", room_vnum=merc.ROOM_VNUM_LIMBO, level=1)
    brute = spawn_mob(MOB_VNUM, room, level=50)
    victim = make_pc(name="Calmbystander", room_vnum=merc.ROOM_VNUM_LIMBO, level=1)
    brute.position = merc.POS_FIGHTING
    victim.position = merc.POS_FIGHTING
    brute.fighting = victim.instance_id
    victim.fighting = brute.instance_id

    try:
        # Must not raise ValueError: randint(0, negative) is invalid, but
        # stock's number_range(0, chance) with chance < 0 just returns 0.
        handler_magic.obj_cast_spell("calm", caster.level, caster, None, None)
    finally:
        brute.fighting = None
        victim.fighting = None
