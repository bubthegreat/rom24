"""Area resets and mob movement match stock ROM 2.4b6.

Stock references: db.c area_update / reset_area (M/G/E/R handling, mob->zone),
update.c mobile_update (wander and scavenge odds) and char_update (wander home).
"""
from types import SimpleNamespace

import pytest

from helpers import _room, spawn_item, spawn_mob
from rom24 import db, instance, merc, update


def _reset(command, arg1, arg2=0, arg3=0, arg4=0):
    return SimpleNamespace(command=command, arg1=arg1, arg2=arg2, arg3=arg3, arg4=arg4)


# --- area_update cadence ------------------------------------------------------


@pytest.fixture
def lone_area(booted_world, monkeypatch):
    """Midgaard is the only area area_update sees; resets are recorded, not run."""
    area = _room(3014).in_area
    monkeypatch.setattr(instance, "areas", {area.instance_id: area})
    resets = []
    monkeypatch.setattr(db, "reset_area", lambda a: resets.append(a.age))
    return area, resets


def _tick_until_reset(resets, limit=40):
    for tick in range(1, limit + 1):
        db.area_update()
        if resets:
            return tick
    return None


def test_occupied_area_resets_at_age_15(lone_area, monkeypatch, discord):
    area, resets = lone_area
    monkeypatch.setattr(area, "age", 0)
    monkeypatch.setattr(area, "empty", False)
    monkeypatch.setattr(area, "player_chars", [-1])  # one player inside

    assert _tick_until_reset(resets) == 15
    assert 0 <= area.age <= 3
    assert area.empty is False  # players are still here
    assert discord.drain() == []


def test_empty_area_resets_at_age_31(lone_area, monkeypatch, discord):
    area, resets = lone_area
    monkeypatch.setattr(area, "age", 0)
    monkeypatch.setattr(area, "empty", True)  # no player since the last reset
    monkeypatch.setattr(area, "player_chars", [])

    assert _tick_until_reset(resets) == 31
    assert 0 <= area.age <= 3
    assert area.empty is True
    assert discord.drain() == []


def test_area_players_left_resets_at_age_3(lone_area, monkeypatch, discord):
    area, resets = lone_area
    monkeypatch.setattr(area, "age", 0)
    monkeypatch.setattr(area, "empty", False)  # visited, now unoccupied
    monkeypatch.setattr(area, "player_chars", [])

    assert _tick_until_reset(resets) == 3
    assert area.empty is True
    assert discord.drain() == []


def test_mud_school_age_is_13_after_reset(booted_world, monkeypatch, discord):
    school = _room(merc.ROOM_VNUM_SCHOOL).in_area
    monkeypatch.setattr(instance, "areas", {school.instance_id: school})
    monkeypatch.setattr(db, "reset_area", lambda a: None)
    monkeypatch.setattr(school, "age", 2)
    monkeypatch.setattr(school, "empty", False)
    monkeypatch.setattr(school, "player_chars", [])

    db.area_update()

    assert school.age == 15 - 2
    assert school.empty is False  # stock never marks the school empty
    assert discord.drain() == []


# --- reset_area ---------------------------------------------------------------


def _shopkeeper_resets(vnum):
    """The real M reset for shopkeeper ``vnum`` plus the G/E resets after it."""
    for area in instance.areas.values():
        resets = area.reset_list
        for i, reset in enumerate(resets):
            if reset.command == "M" and reset.arg1 == vnum:
                block = [reset]
                for following in resets[i + 1:]:
                    if following.command not in ("G", "E"):
                        break
                    block.append(following)
                return block
    raise LookupError(vnum)


def test_second_reset_gives_shopkeeper_no_duplicate_items(booted_world, discord):
    # New Ofcol's blacksmith (mob 604, room 603) has four G resets.
    resets = _shopkeeper_resets(604)
    assert [r.command for r in resets] == ["M", "G", "G", "G", "G"]
    area = SimpleNamespace(reset_list=resets, player_count=0)
    room = _room(resets[0].arg3)

    db.reset_area(area)  # first reset: the keeper exists and is stocked
    keeper = next(
        instance.characters[i] for i in room.people
        if instance.characters[i].is_npc() and instance.characters[i].vnum == 604
    )
    stock_before = list(keeper.inventory)

    db.reset_area(area)

    assert keeper.inventory == stock_before
    assert discord.drain() == []


def test_reset_mob_has_zone_set(booted_world, discord):
    room = _room(3014)
    vnum = 3062
    here = sum(
        1 for i in room.people
        if instance.characters[i].is_npc() and instance.characters[i].vnum == vnum
    )
    before = set(room.people)
    area = SimpleNamespace(reset_list=[_reset("M", vnum, 999, 3014, here + 1)], player_count=0)

    db.reset_area(area)

    new_ids = set(room.people) - before
    assert len(new_ids) == 1
    mob = instance.characters[new_ids.pop()]
    try:
        assert mob.zone == room.area == "Midgaard"
        assert discord.drain() == []
    finally:
        mob.extract(True)


def test_r_reset_shuffles_every_exit(booted_world, monkeypatch, discord):
    rand = next(
        r for a in instance.areas.values() for r in a.reset_list if r.command == "R"
    )
    room = _room(rand.arg1)
    assert rand.arg2 == 6
    original = list(room.exit)
    monkeypatch.setattr(room, "exit", list(original))
    # number_range(d0, 5) always picks 5: every exit moves up one slot and the
    # last exit wraps to slot 0.
    monkeypatch.setattr(db.random, "randint", lambda a, b: b)

    db.reset_area(SimpleNamespace(reset_list=[rand], player_count=0))

    assert room.exit == [original[5]] + original[:5]
    assert discord.drain() == []


# --- mobile_update odds -------------------------------------------------------


class _Bits:
    """Stand-in for random.getrandbits (stock number_bits) with scripted results."""

    def __init__(self, **script):
        self.script = {int(k[1:]): v for k, v in script.items()}
        self.calls = []

    def __call__(self, width):
        self.calls.append(width)
        return self.script[width]


@pytest.fixture
def walker(booted_world, monkeypatch):
    """A plain mob alone in Market Square; only it ticks, its area is occupied."""
    room = _room(3014)
    mob = spawn_mob(3068, room)
    mob.spec_fun = None
    for bit in (
        merc.ACT_SENTINEL, merc.ACT_SCAVENGER, merc.ACT_STAY_AREA,
        merc.ACT_OUTDOORS, merc.ACT_INDOORS,
    ):
        mob.act.rem_bit(bit)
    spawned = [mob]
    monkeypatch.setattr(instance, "characters", {mob.instance_id: mob})
    monkeypatch.setattr(mob.in_area, "empty", False)
    # The old port rolled randint for these checks; pin it to "yes".
    monkeypatch.setattr(update.random, "randint", lambda a, b: a)
    north = room.exit[merc.DIR_NORTH]
    assert north and north.to_room and not north.exit_info.is_set(merc.EX_CLOSED)
    yield SimpleNamespace(
        mob=mob, room=room, north_room=instance.rooms[north.to_room], spawned=spawned
    )
    # Clean up against the real character list, not the test's stand-in.
    monkeypatch.undo()
    for npc in spawned:
        if npc.instance_id in instance.npcs:
            instance.characters[npc.instance_id] = npc
            npc.extract(True)
        else:  # extracted mid-test while the stand-in list was active
            instance.characters.pop(npc.instance_id, None)


def test_mob_does_not_wander_when_number_bits_3_is_nonzero(walker, monkeypatch, discord):
    bits = _Bits(b3=1, b5=merc.DIR_NORTH)
    monkeypatch.setattr(update.random, "getrandbits", bits)

    update.npc_update()

    assert walker.mob.in_room is walker.room
    assert bits.calls == [3]
    assert discord.drain() == []


def test_mob_does_not_wander_when_door_roll_is_above_5(walker, monkeypatch, discord):
    bits = _Bits(b3=0, b5=6)
    monkeypatch.setattr(update.random, "getrandbits", bits)

    update.npc_update()

    assert walker.mob.in_room is walker.room
    assert bits.calls == [3, 5]
    assert discord.drain() == []


def test_mob_wanders_through_the_rolled_door(walker, monkeypatch, discord):
    bits = _Bits(b3=0, b5=merc.DIR_NORTH)
    monkeypatch.setattr(update.random, "getrandbits", bits)

    update.npc_update()

    assert walker.mob.in_room is walker.north_room
    assert bits.calls == [3, 5]
    assert discord.drain() == []


@pytest.mark.parametrize("roll, takes", [(1, False), (0, True)])
def test_scavenger_uses_number_bits_6(walker, monkeypatch, discord, roll, takes):
    mob = walker.mob
    mob.act.set_bit(merc.ACT_SENTINEL)
    mob.act.set_bit(merc.ACT_SCAVENGER)
    loot = spawn_item(3011, walker.room)  # bread: takeable
    loot.cost = 10 ** 9  # the most valuable thing in the room
    bits = _Bits(b6=roll)
    monkeypatch.setattr(update.random, "getrandbits", bits)

    try:
        update.npc_update()

        assert (loot.instance_id in mob.inventory) is takes
        assert bits.calls == [6]
        assert discord.drain() == []
    finally:
        if loot.instance_id in walker.room.items:
            loot.extract()


# --- char_update wander home --------------------------------------------------


def test_mob_at_home_does_not_wander_home(walker, discord):
    walker.mob.zone = walker.room.area  # as reset_area sets it

    update.char_update()

    assert walker.mob.instance_id in instance.npcs
    assert walker.mob.in_room is walker.room
    assert discord.drain() == []


def test_mob_away_from_home_wanders_home(walker, monkeypatch, discord):
    mob = walker.mob
    away = _room(603)  # New Ofcol
    mob.in_room.get(mob)
    away.put(mob)
    mob.zone = "Midgaard"
    other = spawn_mob(3068, away)
    walker.spawned.append(other)
    other.hit, other.max_hit = 1, 100
    monkeypatch.setattr(
        instance, "characters", {mob.instance_id: mob, other.instance_id: other}
    )

    update.char_update()

    assert mob.instance_id not in instance.npcs
    assert other.hit > 1  # the next character still got its tick
    assert discord.drain() == []
