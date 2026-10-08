"""Task 8 carry-in A: RNG-mapping sites that were out of range or crashed.

spec_nasty's steal/flee roll used ``random.randint(0, 2)`` where stock
switches on ``number_bits(2)`` (0..3): case 0 steals, case 1 flees, and the
*default* (2 **and** 3) does nothing. randint(0, 2) could never produce 3,
so "do nothing" fired 1-in-3 instead of stock's 2-in-4 (1-in-2).

spell_calm's ``random.randint(0, chance)`` could crash outright: stock's
number_range(0, chance) returns 0 (no draw at all) whenever chance <= 0,
but Python's randint requires low <= high and raises ValueError instead.

Round 2 (ruled into Task 8 scope): spec_nasty's fighting branch also did
``instance.characters[ch.fighting]``, a second, redundant lookup on top of
``Living.fighting``'s getter (which already resolves the stored id to the
live character object). Indexing ``instance.characters`` by that object
instead of an id ``KeyError``ed for every real victim, so a nasty mob
crashed the instant it was actually fighting someone (as opposed to just
standing near an eligible target). Fixed to the plain ``victim = ch.fighting``
spec_poison already uses correctly a few functions down. The tests below
now drive a real fight (``fight.set_fighting``) instead of working around
the crash by hand.
"""
import random

import pytest

from helpers import _room, make_pc, spawn_mob
from rom24 import fight, instance, merc, special


MOB_VNUM = 3068


@pytest.fixture
def limbo(booted_world):
    return _room(merc.ROOM_VNUM_LIMBO)


def _forbid_randint(monkeypatch):
    """Make spec_nasty's steal/flee roll fail loudly, not quietly, if it
    ever goes back to random.randint(0, 2). Patching only getrandbits left
    a regression to randint free to call the real, unpatched function and
    (depending on draw) pass by luck instead of failing deterministically.

    ``random`` is one shared module object, so this can't patch
    ``randint`` wholesale: do_flee's own number_door() roll
    (``random.randint(0, 5)``) runs in the same test (bits == 1 flees) and
    must still work. Only the specific (0, 2) call spec_nasty's old,
    too-narrow range used is forbidden; every other call falls through to
    the real randint.
    """
    real_randint = special.random.randint

    def _guarded(a, b):
        if (a, b) == (0, 2):
            raise AssertionError(
                "spec_nasty must roll via random.getrandbits(2), not "
                "random.randint(0, 2)"
            )
        return real_randint(a, b)

    monkeypatch.setattr(special.random, "randint", _guarded)


def test_spec_nasty_steal_roll_covers_the_full_number_bits_two_range(
    limbo, monkeypatch, discord
):
    """bits == 3 must be reachable and must fall through to "do nothing",
    exactly like bits == 2 (stock's switch default covers both)."""
    mugger = spawn_mob(MOB_VNUM, limbo, level=10)
    victim = make_pc(name="Pocketvictim", room_vnum=merc.ROOM_VNUM_LIMBO, level=10)
    fight.set_fighting(mugger, victim)
    fight.set_fighting(victim, mugger)
    starting_gold = victim.gold = 1000

    _forbid_randint(monkeypatch)
    monkeypatch.setattr(special.random, "getrandbits", lambda bits: 3)

    try:
        assert special.spec_nasty(mugger) is False
        assert victim.gold == starting_gold, "bits==3 must not steal"
        assert discord.drain() == []
    finally:
        fight.stop_fighting(mugger, True)


def test_spec_nasty_steal_roll_still_steals_on_bits_zero(limbo, monkeypatch, discord):
    """Sanity check: bits == 0 still steals 10% of the victim's gold
    (unchanged stock behavior), proving the fix did not just disable case 0."""
    mugger = spawn_mob(MOB_VNUM, limbo, level=10)
    victim = make_pc(name="Pocketvictim2", room_vnum=merc.ROOM_VNUM_LIMBO, level=10)
    fight.set_fighting(mugger, victim)
    fight.set_fighting(victim, mugger)
    victim.gold = 1000

    _forbid_randint(monkeypatch)
    monkeypatch.setattr(special.random, "getrandbits", lambda bits: 0)

    try:
        assert special.spec_nasty(mugger) is True
        assert victim.gold == 900
        assert discord.drain() == []
    finally:
        fight.stop_fighting(mugger, True)


def test_spec_nasty_steal_roll_flees_on_bits_one(limbo, monkeypatch, discord):
    """bits == 1 must flee (unchanged stock behavior): the mugger stops
    fighting, which is do_flee's job, not spec_nasty's to fake."""
    mugger = spawn_mob(MOB_VNUM, limbo, level=10)
    victim = make_pc(name="Pocketvictim3", room_vnum=merc.ROOM_VNUM_LIMBO, level=10)
    fight.set_fighting(mugger, victim)
    fight.set_fighting(victim, mugger)
    victim.gold = 1000

    _forbid_randint(monkeypatch)
    monkeypatch.setattr(special.random, "getrandbits", lambda bits: 1)

    try:
        assert special.spec_nasty(mugger) is True
        assert victim.gold == 1000, "bits==1 flees, it does not steal"
        assert discord.drain() == []
    finally:
        fight.stop_fighting(mugger, True)
        fight.stop_fighting(victim, True)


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


def test_spell_calm_ignores_idle_bystanders_level(monkeypatch, booted_world):
    """Round 2: spell_calm's chance-of-success loop (count/mlevel/high_level)
    must only sum characters who are actually fighting (magic.c spell_calm:
    the whole body sits inside ``if (vch->position == POS_FIGHTING)``), not
    every room occupant. A room with one low-level fighter and several idle
    high-level bystanders must compute mlevel from the fighter alone.

    ``in_room`` is a read-only property (no setter), so this test can't
    swap in a fake room to dodge whatever else is already in the real,
    session-shared Limbo room. Instead it replicates stock's
    position-gated sum, by hand, over whatever is actually in the room
    right now (this test's own idle bystanders plus any pre-existing
    residue), and pins the roll to exactly that value. A fixed
    implementation's own mlevel then equals the roll (``roll >= mlevel``
    trivially holds); a buggy one that also counts idle bystanders
    computes a strictly larger mlevel than this roll, so the fighter would
    stay locked in combat.
    """
    from rom24 import handler_magic

    room = _room(merc.ROOM_VNUM_LIMBO)
    caster = make_pc(name="Calmcaster", room_vnum=merc.ROOM_VNUM_LIMBO, level=20)
    fighter_a = make_pc(name="Calmfightera", room_vnum=merc.ROOM_VNUM_LIMBO, level=10)
    fighter_b = spawn_mob(MOB_VNUM, room, level=10)
    bystanders = [spawn_mob(MOB_VNUM, room, level=100) for _ in range(3)]

    fight.set_fighting(fighter_a, fighter_b)
    fight.set_fighting(fighter_b, fighter_a)

    count = 0
    mlevel = 0
    for vch_id in room.people:
        vch = instance.characters[vch_id]
        if vch.position == merc.POS_FIGHTING:
            count += 1
            mlevel += vch.level if vch.is_npc() else vch.level // 2
    monkeypatch.setattr(random, "randint", lambda a, b: mlevel)

    try:
        handler_magic.obj_cast_spell("calm", caster.level, caster, None, None)

        assert fighter_a.fighting is None, (
            "idle, high-level bystanders must not inflate mlevel and block "
            "the calm"
        )
        assert fighter_a.is_affected(merc.AFF_CALM)
        for bystander in bystanders:
            # unaffected by the chance roll either way: the *effect* loop
            # (unlike the chance loop) always applies to every occupant,
            # matching stock -- this is not what Round 2 changed.
            assert bystander.is_affected(merc.AFF_CALM)
    finally:
        fight.stop_fighting(fighter_a, True)
        fight.stop_fighting(fighter_b, True)
        caster.extract(True)
        fighter_a.extract(True)
        fighter_b.extract(True)
        for bystander in bystanders:
            bystander.extract(True)
