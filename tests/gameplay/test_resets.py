"""Area resets and mob movement match stock ROM 2.4b6.

Stock references: db.c area_update / reset_area (M/G/E/R handling, mob->zone),
update.c mobile_update (wander and scavenge odds) and char_update (wander home).
"""
import copy
import pathlib
import random
import re
from types import SimpleNamespace

import pytest

from helpers import _room, spawn_item, spawn_mob
from rom24 import db, handler_magic, instance, merc, update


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
    monkeypatch.setattr(random, "randint", lambda a, b: b)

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


def test_geared_e_reset_mob_wanders_home(walker, monkeypatch, discord):
    """Task 20: the wander-home extract_char frees each worn item once."""
    mob = walker.mob
    for vnum, wear in ((merc.OBJ_VNUM_SCHOOL_VEST, merc.WEAR_BODY),
                       (merc.OBJ_VNUM_SCHOOL_SHIELD, merc.WEAR_SHIELD)):
        db.g_e_reset(_reset("E", vnum, -1, wear), True, 0, mob)
    gear = [i for i in mob.equipped.values() if i]
    assert len(gear) == 2 and sorted(gear) == sorted(mob.inventory)
    away = _room(603)  # New Ofcol
    mob.in_room.get(mob)
    away.put(mob)
    mob.zone = "Midgaard"

    update.char_update()

    assert mob.instance_id not in instance.npcs
    assert not any(item_id in instance.items for item_id in gear)
    assert discord.drain() == []


# --- reset counts and world limits (Task 18) ------------------------------------
#
# Stock keeps pMobIndex->count / pObjIndex->count: create_mobile/create_object
# add one, extract_char/extract_obj take one away. reset_area checks them for
# the M world limit (arg2) and the G/E/P item limits.


def _live_npcs(vnum):
    return [instance.npcs[i] for i in instance.instances_by_npc.get(vnum, [])]


def _unused_mob_vnum():
    """A plain (non-shop) mob with no live instance, so a world limit of 1 is exact."""
    return next(
        vnum for vnum, tpl in instance.npc_templates.items()
        if not instance.instances_by_npc.get(vnum) and not tpl.pShop
    )


def _unused_item_vnum(item_type=None):
    return next(
        vnum for vnum, tpl in instance.item_templates.items()
        if not instance.instances_by_item.get(vnum)
        and (item_type is None or tpl.item_type == item_type)
    )


def _discard(mob):
    """Extract a reset mob, worn gear and all."""
    mob.extract(True)


def test_m_reset_world_limit_stops_a_wandered_mob_duplicating(booted_world, discord):
    vnum = _unused_mob_vnum()
    home, away = _room(3001), _room(3014)
    area = SimpleNamespace(reset_list=[_reset("M", vnum, 1, 3001, 1)], player_count=0)
    try:
        db.reset_area(area)
        [mob] = _live_npcs(vnum)
        assert mob.in_room is home
        home.get(mob)
        away.put(mob)  # it wandered off: the room limit no longer sees it

        db.reset_area(area)

        assert _live_npcs(vnum) == [mob]
        assert discord.drain() == []
    finally:
        for mob in _live_npcs(vnum):
            _discard(mob)


def test_m_reset_replaces_an_extracted_mob_exactly_once(booted_world, discord):
    vnum = _unused_mob_vnum()
    home = _room(3001)
    # World limit 1, room limit 2: only the world count can stop a second mob.
    area = SimpleNamespace(reset_list=[_reset("M", vnum, 1, 3001, 2)], player_count=0)
    try:
        db.reset_area(area)
        [first] = _live_npcs(vnum)
        first.extract(True)

        db.reset_area(area)
        db.reset_area(area)

        [second] = _live_npcs(vnum)
        assert second is not first
        assert second.in_room is home
        assert discord.drain() == []
    finally:
        for mob in _live_npcs(vnum):
            _discard(mob)


def test_g_reset_respects_the_item_world_limit(booted_world, monkeypatch, discord):
    mob_vnum, item_vnum = _unused_mob_vnum(), _unused_item_vnum()
    elsewhere = spawn_item(item_vnum, _room(3014))  # the one copy the limit allows
    monkeypatch.setattr(random, "randint", lambda a, b: b)  # number_range(0,4) != 0
    area = SimpleNamespace(
        reset_list=[_reset("M", mob_vnum, 1, 3001, 1), _reset("G", item_vnum, 1)],
        player_count=0,
    )
    try:
        db.reset_area(area)

        [mob] = _live_npcs(mob_vnum)
        assert mob.inventory == []
        assert instance.instances_by_item[item_vnum] == [elsewhere.instance_id]
        assert discord.drain() == []
    finally:
        for mob in _live_npcs(mob_vnum):
            _discard(mob)
        elsewhere.extract()


@pytest.fixture
def chest(booted_world):
    """A lone container in Market Square: P resets pick the first live copy."""
    box = spawn_item(_unused_item_vnum(merc.ITEM_CONTAINER), _room(3014))
    yield box
    box.extract()


def _p_reset(chest, item_vnum, limit, fill):
    return SimpleNamespace(
        reset_list=[_reset("P", item_vnum, limit, chest.vnum, fill)], player_count=0
    )


def test_p_reset_adds_nothing_to_a_full_container(chest, discord):
    item_vnum = _unused_item_vnum()
    for _ in range(2):
        spawn_item(item_vnum, chest)

    db.reset_area(_p_reset(chest, item_vnum, -1, 2))

    assert len(chest.inventory) == 2
    assert discord.drain() == []


def test_p_reset_fills_a_container_up_to_arg4(chest, discord):
    item_vnum = _unused_item_vnum()
    spawn_item(item_vnum, chest)

    db.reset_area(_p_reset(chest, item_vnum, -1, 3))

    assert len(chest.inventory) == 3
    assert discord.drain() == []


def test_p_reset_respects_the_item_world_limit(chest, monkeypatch, discord):
    item_vnum = _unused_item_vnum()
    elsewhere = spawn_item(item_vnum, _room(3014))
    monkeypatch.setattr(random, "randint", lambda a, b: b)  # number_range(0,4) != 0
    try:
        db.reset_area(_p_reset(chest, item_vnum, 1, 2))

        assert chest.inventory == []
        assert discord.drain() == []
    finally:
        elsewhere.extract()


@pytest.mark.parametrize("item_vnum, wear, slot", [
    (3043, merc.WEAR_FINGER_R, "right_finger"),  # a ring fits either finger
    (merc.OBJ_VNUM_SCHOOL_SHIELD, merc.WEAR_SHIELD, "off_hand"),
    (9225, merc.WEAR_HOLD, "held"),  # magic dust: equip_char never checks wear flags
])
def test_e_reset_equips_into_the_reset_wear_location(booted_world, discord, item_vnum, wear, slot):
    mob_vnum = _unused_mob_vnum()
    area = SimpleNamespace(
        reset_list=[_reset("M", mob_vnum, 1, 3001, 1), _reset("E", item_vnum, -1, wear)],
        player_count=0,
    )
    try:
        db.reset_area(area)

        [mob] = _live_npcs(mob_vnum)
        worn = {s: instance.items[i].vnum for s, i in mob.equipped.items() if i}
        assert worn == {slot: item_vnum}
        assert discord.drain() == []
    finally:
        for mob in _live_npcs(mob_vnum):
            _discard(mob)


def test_e_reset_never_replaces_what_the_mob_already_wears(booted_world, discord):
    mob_vnum, vest = _unused_mob_vnum(), merc.OBJ_VNUM_SCHOOL_VEST
    area = SimpleNamespace(
        reset_list=[
            _reset("M", mob_vnum, 1, 3001, 1),
            _reset("E", vest, -1, merc.WEAR_BODY),
            _reset("E", vest, -1, merc.WEAR_BODY),
        ],
        player_count=0,
    )
    try:
        db.reset_area(area)

        [mob] = _live_npcs(mob_vnum)
        # stock: obj_to_char, then equip_char refuses an occupied slot.
        # obj_to_char prepends, so the later vest is listed first.
        second, first = dict.fromkeys(mob.inventory)
        assert mob.equipped["body"] == first
        assert second not in mob.equipped.values()
        assert discord.drain() == []
    finally:
        for mob in _live_npcs(mob_vnum):
            _discard(mob)


def test_d_reset_sets_last(booted_world, monkeypatch, discord):
    room = _room(3014)
    door = room.exit[merc.DIR_NORTH]
    monkeypatch.setattr(door, "exit_info", copy.deepcopy(door.exit_info))

    last, _, _ = db.d_reset(_reset("D", 3014, merc.DIR_NORTH, 1), False, 0, None)

    assert last is True
    assert door.exit_info.is_set(merc.EX_CLOSED)
    assert discord.drain() == []


# --- number_percent ---------------------------------------------------------------
#
# Stock number_percent() returns 1..100. The port inlines it as random.randint;
# it rolled randint(1, 99), so a 100% chance could never miss.


def test_number_percent_can_roll_100(monkeypatch):
    rolls = []
    monkeypatch.setattr(random, "randint", lambda a, b: rolls.append((a, b)) or b)

    handler_magic.saves_dispel(10, 10, 5)  # one number_percent() roll

    assert rolls == [(1, 100)]


def test_no_percentile_roll_is_capped_at_99():
    src = pathlib.Path(db.__file__).parent.parent
    capped = sorted(
        str(path.relative_to(src)) for path in src.rglob("*.py")
        if re.search(r"randint\(1,\s*99\)", path.read_text())
    )
    assert capped == []
