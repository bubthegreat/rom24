"""Task 8 fix round 2: items from the opus re-review of 1920826..824bd3a.

Item 4: plague spread crashed on a level-0 plague affect. char_update's
affect-decay loop ("spell strength fades with time") can lower a plague
affect to level 0. Both spread sites then build ``plague.level = 0 - 1 =
-1`` and roll ``random.randint(1, 2 * plague.level)``, which raises
ValueError. Stock rolls ``number_range(1, 2 * plague.level)`` there
(handler.c:1434 char_to_room, update.c:771 char_update), and number_range
returns its low bound, 1, for any empty range.

Item 10: do_steal's coin branch rolled ``random.randint(1, ch.level)``. An
NPC thief skips every failure check, so a level-0 NPC reached that roll
and crashed. Stock number_range(1, 0) returns 1.

Item 11 (found in round 2): fight.death_cry switched on number_range(0, 7).
Stock switches on number_bits(4) (0..15, fight.c:1552). Values 8..15 hit no
case, so stock keeps the plain death-cry message and drops no body part half
the time; the port dropped a part on every death.
"""
import random

from helpers import _room, make_pc, run, spawn_mob
from rom24 import fight, handler_game, handler_magic, instance, merc, update


def _level_zero_plague():
    return handler_game.AFFECT_DATA(
        where=merc.TO_AFFECTS,
        type="plague",
        level=0,
        duration=10,
        location=merc.APPLY_STR,
        modifier=-5,
        bitvector=merc.AFF_PLAGUE,
    )


def _gone(ch):
    if ch.instance_id in instance.characters:
        ch.extract(True)


def test_level_zero_plague_carrier_can_walk_into_a_room(
    monkeypatch, discord, booted_world
):
    """Room.put runs spread_plague for every plague carrier that enters a
    room, so a level-0 plague affect crashed plain movement. The bystander
    saves here, so only the duration roll is under test (see "Other bugs
    found" in task-8-report.md for what happens on entry when one fails)."""
    host = make_pc(name="Plaguewalker4", room_vnum=3001, level=10)
    host.affect_add(_level_zero_plague())
    host.move = 100
    start = host.in_room
    destination = instance.rooms[start.exit[merc.DIR_SOUTH].to_room]
    bystander = make_pc(name="Plaguebystander4", room_vnum=destination.vnum, level=10)
    monkeypatch.setattr(handler_magic, "saves_spell", lambda *a, **k: True)
    try:
        run(host, "south")

        assert host.in_room is destination
        assert discord.drain() == []
        assert not bystander.is_affected(merc.AFF_PLAGUE)
    finally:
        _gone(host)
        _gone(bystander)


def test_level_zero_plague_spread_uses_stock_number_range_duration(
    monkeypatch, booted_world
):
    """The spread itself: plague.level = 0 - 1 = -1, and stock
    number_range(1, 2 * -1) returns its low bound, 1, as the duration."""
    room = _room(merc.ROOM_VNUM_LIMBO)
    host = make_pc(name="Plaguecarrier4", room_vnum=merc.ROOM_VNUM_LIMBO, level=10)
    host.affect_add(_level_zero_plague())
    victim = make_pc(name="Plaguevictim4", room_vnum=merc.ROOM_VNUM_LIMBO, level=10)
    monkeypatch.setattr(handler_magic, "saves_spell", lambda *a, **k: False)
    monkeypatch.setattr(random, "getrandbits", lambda bits: 0)
    try:
        room.spread_plague(host)

        caught = next(a for a in victim.affected if a.type == "plague")
        assert caught.level == -1
        assert caught.duration == 1
    finally:
        _gone(host)
        _gone(victim)


def test_level_zero_plague_spreads_on_char_update_without_crashing(
    monkeypatch, discord, booted_world
):
    """char_update's plague block rolls the same duration as Room.put. A
    crash there is swallowed by boundary.guard and reported to discord."""
    host = make_pc(name="Plaguehost4", room_vnum=merc.ROOM_VNUM_LIMBO, level=10)
    host.max_hit = host.hit = 1000
    host.affect_add(_level_zero_plague())
    victim = make_pc(name="Plaguetarget4", room_vnum=merc.ROOM_VNUM_LIMBO, level=10)
    real_characters = instance.characters
    monkeypatch.setattr(
        instance,
        "characters",
        {host.instance_id: host, victim.instance_id: victim},
    )
    monkeypatch.setattr(update, "save_number", 0)
    monkeypatch.setattr(handler_magic, "saves_spell", lambda *a, **k: False)
    monkeypatch.setattr(random, "getrandbits", lambda bits: 0)
    try:
        update.char_update()

        assert discord.drain() == []
        assert victim.is_affected(merc.AFF_PLAGUE)
    finally:
        # Restore the real instance.characters first, so extract() removes
        # the two characters from it and not just from the stand-in dict.
        monkeypatch.setattr(instance, "characters", real_characters)
        _gone(host)
        _gone(victim)



def test_level_zero_npc_steals_coins_without_crashing(discord, booted_world):
    room = _room(merc.ROOM_VNUM_LIMBO)
    thief = spawn_mob(3062, room, level=0)  # fido
    mark = spawn_mob(3068, room, level=10)  # cityguard
    mark.gold, mark.silver = 600, 120
    thief_gold = thief.gold
    try:
        thief.interpret("steal coins cityguard")

        assert discord.drain() == []
        # stock: gold = victim->gold * number_range(1, 0) / MAX_LEVEL
        assert thief.gold - thief_gold == 600 * 1 // merc.MAX_LEVEL
        assert mark.silver == 120 - 120 * 1 // merc.MAX_LEVEL
    finally:
        _gone(thief)
        _gone(mark)


def test_death_cry_rolls_number_bits_four(monkeypatch, booted_world):
    room = _room(merc.ROOM_VNUM_LIMBO)
    corpse = spawn_mob(3068, room, level=10)  # cityguard: has PART_BRAINS
    assert corpse.parts.is_set(merc.PART_BRAINS)
    observer = make_pc(name="Deathcrywitness11", room_vnum=merc.ROOM_VNUM_LIMBO)
    items_before = set(room.items)
    # number_bits(4) == 8 matches no case. Any inclusive draw returns its
    # upper bound, so the old number_range(0, 7) would land on case 7
    # (brains) every time instead of passing by luck.
    monkeypatch.setattr(random, "getrandbits", lambda bits: 8)
    monkeypatch.setattr(random, "randint", lambda a, b: b)
    try:
        fight.death_cry(corpse)

        out = "".join(observer.captured)
        assert "death cry" in out
        assert "brains" not in out
        assert set(room.items) == items_before
    finally:
        _gone(corpse)
        _gone(observer)
