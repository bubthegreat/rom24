"""lock, unlock, pick and freeze store the flag they change (stock's SET_BIT
and REMOVE_BIT on value[1] and act). Each test drives the real command, as a
player would.

Stock references: act_move.c do_lock / do_unlock / do_pick / has_key,
act_wiz.c do_freeze, interp.c interpret (the PLR_FREEZE check).
"""

import pytest
from helpers import _room, make_pc, run, spawn_item, spawn_mob

from rom24 import game_utils, handler_game, instance, merc
from rom24.flags import ContainerFlag, ExitFlag, PlrFlag, WeaponFlag

ROOM = 3008  # The Defunct Reception: no mobs, so no guard blocks a pick
DOOR_ROOM = 3110  # its west door leads to 3142, key 3120 (its east door is also "door")
BAG = 3032
PORTAL = 25
KEY = 3120  # an iron key


def _gone(*chars):
    for ch in chars:
        if ch is not None and ch.instance_id in instance.characters:
            ch.extract(True)


def _extract(*items):
    for item in items:
        if item is not None and item.instance_id in instance.items:
            item.extract()


def _locked_thing(kind, holder):
    """A closed, lockable bag (carried) or portal (in the room), keyed to KEY."""
    if kind == "bag":
        thing = spawn_item(BAG, holder)
        thing.value[1] = ContainerFlag.CLOSEABLE | ContainerFlag.CLOSED
        thing.value[2] = KEY
        return thing, "bag", ContainerFlag.LOCKED
    thing = spawn_item(PORTAL, holder.in_room)
    thing.value[1] = ExitFlag.ISDOOR | ExitFlag.CLOSED
    thing.value[4] = KEY
    return thing, "portal", ExitFlag.LOCKED


@pytest.mark.parametrize("kind", ["bag", "portal"])
def test_lock_then_unlock_object(discord, booted_world, kind):
    """act_move.c do_lock (573, 591) and do_unlock (681, 699):
    SET_BIT / REMOVE_BIT on obj->value[1]."""
    pc = make_pc(name="Locker%s" % kind.capitalize(), room_vnum=ROOM, level=10)
    key = spawn_item(KEY, pc)
    thing, word, locked = _locked_thing(kind, pc)
    try:
        out = run(pc, "lock %s" % word)
        assert "You lock" in out, out
        assert thing.value[1] & locked
        out = run(pc, "lock %s" % word)
        assert "It's already locked." in out
        out = run(pc, "unlock %s" % word)
        assert "You unlock" in out, out
        assert not thing.value[1] & locked
        out = run(pc, "unlock %s" % word)
        assert "It's already unlocked." in out
        assert discord.drain() == []
    finally:
        _extract(thing, key)
        _gone(pc)


@pytest.mark.parametrize("kind", ["bag", "portal"])
def test_pick_a_locked_object(monkeypatch, discord, booted_world, kind):
    """act_move.c do_pick (804, 827): REMOVE_BIT on obj->value[1]."""
    pc = make_pc(name="Picker%s" % kind.capitalize(), guild="thief", room_vnum=ROOM, level=10)
    pc.learned["pick lock"] = 100
    thing, word, locked = _locked_thing(kind, pc)
    thing.value[1] |= locked
    monkeypatch.setattr(game_utils, "number_range", lambda low, high: low)
    monkeypatch.setattr(game_utils, "number_percent", lambda: 1)  # do_pick's roll (act_move.c 768)
    try:
        out = run(pc, "pick %s" % word)
        assert "You pick the lock on" in out, out
        assert not thing.value[1] & locked
        assert discord.drain() == []
    finally:
        _extract(thing)
        _gone(pc)


def test_pick_checks_every_guard_before_picking(monkeypatch, discord, booted_world):
    """act_move.c do_pick (757-766): the guard loop covers the whole room
    before the roll. A strong awake mob anywhere in the room stops the
    pick, even when the picker is the room's first person."""
    room = _room(ROOM)
    guard = spawn_mob(3068, room, level=30)  # older arrival: after the picker
    pc = make_pc(name="Guardedpicker", guild="thief", room_vnum=ROOM, level=10)
    pc.learned["pick lock"] = 100
    assert room.people.index(pc.instance_id) < room.people.index(guard.instance_id)
    thing, word, locked = _locked_thing("bag", pc)
    thing.value[1] |= locked
    monkeypatch.setattr(game_utils, "number_range", lambda low, high: low)
    monkeypatch.setattr(game_utils, "number_percent", lambda: 1)  # do_pick's roll (act_move.c 768)
    try:
        out = run(pc, "pick %s" % word)
        assert "is standing too close to the lock." in out, out
        assert thing.value[1] & locked
        assert discord.drain() == []
    finally:
        _extract(thing)
        _gone(pc, guard)


@pytest.fixture
def west_door():
    """Room 3110's west door and the matching east door of 3142, with their
    exit_info saved and put back afterward (the world is shared)."""
    room = _room(DOOR_ROOM)
    pexit = room.exit[merc.DIR_WEST]
    other = instance.rooms[pexit.to_room]
    rev = other.exit[merc.rev_dir[merc.DIR_WEST]]
    saved = (pexit.exit_info, rev.exit_info)
    pexit.exit_info |= ExitFlag.CLOSED | ExitFlag.LOCKED
    rev.exit_info |= ExitFlag.CLOSED | ExitFlag.LOCKED
    yield pexit, rev
    pexit.exit_info, rev.exit_info = saved


def test_pick_a_locked_door_unlocks_both_sides(monkeypatch, discord, booted_world, west_door):
    """act_move.c do_pick (757-773, 834-861): look for guards over the whole
    room first, roll the skill once, then pick. The other side is unlocked
    too (pexit_rev, 856-861)."""
    pexit, rev = west_door
    pc = make_pc(name="Doorpicker", guild="thief", room_vnum=DOOR_ROOM, level=10)
    pc.learned["pick lock"] = 100
    monkeypatch.setattr(game_utils, "number_range", lambda low, high: low)
    monkeypatch.setattr(game_utils, "number_percent", lambda: 1)  # do_pick's roll (act_move.c 768)
    try:
        out = run(pc, "pick west")
        assert out.count("*Click*") == 1, out
        assert not pexit.exit_info & ExitFlag.LOCKED
        assert not rev.exit_info & ExitFlag.LOCKED
        assert discord.drain() == []
    finally:
        _gone(pc)


def test_unlock_then_lock_a_door_does_both_sides(discord, booted_world, west_door):
    """act_move.c do_unlock (705-733) and do_lock (597-625): the other side
    of the door follows (pexit_rev). pexit.to_room is a room id in the port,
    so it must be looked up before reading its exits."""
    pexit, rev = west_door
    pc = make_pc(name="Doorlocker", room_vnum=DOOR_ROOM, level=10)
    key = spawn_item(KEY, pc)
    try:
        out = run(pc, "unlock west")
        assert "*Click*" in out, out
        assert not pexit.exit_info & ExitFlag.LOCKED
        assert not rev.exit_info & ExitFlag.LOCKED
        out = run(pc, "lock west")
        assert "*Click*" in out, out
        assert pexit.exit_info & ExitFlag.LOCKED
        assert rev.exit_info & ExitFlag.LOCKED
        assert discord.drain() == []
    finally:
        _extract(key)
        _gone(pc)


def test_freeze_sets_plr_freeze_and_stops_commands(discord, booted_world):
    """act_wiz.c do_freeze (2884): SET_BIT(victim->act, PLR_FREEZE). Then
    interp.c interpret refuses every command: "You're totally frozen!"."""
    imm = make_pc(name="Freezeimm", room_vnum=ROOM, level=60)
    victim = make_pc(name="Freezevictim", room_vnum=ROOM, level=10)
    try:
        out = run(imm, "freeze Freezevictim")
        assert "FREEZE set." in out
        assert victim.act & PlrFlag.FREEZE
        assert run(victim, "look") == "You're totally frozen!\n"
        out = run(imm, "freeze Freezevictim")
        assert "FREEZE removed." in out
        assert not victim.act & PlrFlag.FREEZE
        assert run(victim, "look") != "You're totally frozen!\n"
        assert discord.drain() == []
    finally:
        _gone(imm, victim)


def test_a_negative_value_stays_the_number_stock_prints(booted_world, discord):
    """`set obj ... v1 -9` stores any number (act_wiz.c do_oset), and ostat
    prints it with %d. Opening and closing changes one bit of it."""
    imm = make_pc(name="Negvalue", level=merc.MAX_LEVEL, room_vnum=ROOM)
    bag = spawn_item(BAG, imm)
    bag.name = "zbag"
    sword = spawn_item(3022, imm)
    try:
        run(imm, "set obj zbag v1 -9")
        run(imm, "open zbag")
        assert bag.value[1] == -13
        run(imm, "close zbag")
        assert bag.value[1] == -9
        sword.value[4] = -1
        paf = handler_game.AFFECT_DATA(where=merc.TO_WEAPON, type="poison", bitvector=WeaponFlag.POISON)
        sword.affect_add(paf)
        assert sword.value[4] == -1
        sword.affect_remove(sword.affected[0])
        assert sword.value[4] == -129
        assert discord.drain() == []
    finally:
        imm.extract(True)
