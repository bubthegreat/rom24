"""Affects on rooms (handler_room.Room.affect_add and its kin), and the hooks
of a walk and of an object's end that a pack's room affects use. Stock has
no affects on rooms: with no pack, nothing changes and nothing is drawn."""

import pytest
from helpers import _room, make_pc, run, spawn_item

from rom24 import game_utils, handler_game, handler_room, hooks, instance, merc, registry, update
from rom24.flags import ExitFlag, RoomFlag

HEAD = "from rom24 import api\ntold = []\n"
DIRS = ("north", "east", "south", "west", "up", "down")


@pytest.fixture
def pack(booted_world, tmp_path):
    """pack(source, text): load a pack file. Gives back its `told` list."""
    sources = []

    def load(source, text):
        path = tmp_path / source.replace("/", "_")
        path.write_text(HEAD + text)
        registry.load(str(path), source)
        sources.append(source)
        import sys

        return sys.modules[registry._module_name(source)].told

    yield load
    registry.change([], gone=sources)


@pytest.fixture
def room(booted_world):
    """A room with no affects; whatever a test gives it is gone after."""
    here = _room(merc.ROOM_VNUM_TEMPLE)
    yield here
    for paf in here.affected[:]:
        here.affect_remove(paf)
    assert here not in handler_room.affected_rooms


@pytest.fixture
def walker(booted_world):
    ch = make_pc(name="Rawalker", level=50, room_vnum=3005)
    ch.move = ch.max_move = 1000
    yield ch
    if ch.instance_id in instance.characters:
        ch.extract(True)


def affect(sn, duration=3, **fields):
    return handler_game.AFFECT_DATA(type=sn, duration=duration, **fields)


def ways(room):
    """The open doors of the room to other rooms that lead back, and where."""
    found = []
    for door in range(6):
        pexit = room.exit[door]
        if pexit is None or not pexit.to_room or pexit.exit_info & (ExitFlag.CLOSED | ExitFlag.ISDOOR):
            continue
        other = instance.rooms[pexit.to_room]
        back = other.exit[merc.rev_dir[door]]
        if other is not room and back is not None and back.to_room == room.instance_id:
            found.append((door, other))
    return found


def a_way(room):
    return ways(room)[0]


def test_a_room_keeps_a_copy_and_its_bits(room):
    paf = affect("storm", where=merc.TO_ROOM_AFFECTS, bitvector=4, location=merc.APPLY_ROOM_MANA, modifier=-100)
    room.affect_add(paf)
    held = room.affected[0]
    assert held is not paf and held.packs is not paf.packs
    assert room.is_affected("storm") and room.is_affected(4) and not room.is_affected(8) and not room.is_affected("fog")
    assert room.affect_find("storm") is held and room.affect_find("fog") is None
    assert room.mana_rate == 0 and room in handler_room.affected_rooms
    room.affect_add(affect("fog", where=merc.TO_ROOM_AFFECTS, bitvector=4))
    assert room.affected[0].type == "fog"  # the newest first
    room.affect_remove(held)
    assert room.is_affected(4) and room.mana_rate == 100  # the fog gives the bit still
    room.affect_strip("fog")
    assert not room.affected and not room.affected_by and room not in handler_room.affected_rooms


def test_flags_heal_and_sector(room):
    flags, sector = room.room_flags, room.sector_type
    room.affect_add(
        affect("dark", where=merc.TO_ROOM_FLAGS, bitvector=RoomFlag.DARK, location=merc.APPLY_ROOM_HEAL, modifier=50)
    )
    room.affect_add(affect("sand", where=merc.TO_ROOM_CONST, bitvector=4, location=merc.APPLY_ROOM_SECT, modifier=1))
    assert room.room_flags & RoomFlag.DARK and room.heal_rate == 150 and room.sector_type == sector + 1
    assert not room.affected_by
    room.affect_strip("dark")
    room.affect_strip("sand")
    assert (room.room_flags, room.heal_rate, room.sector_type) == (flags, 100, sector)


def test_join_adds_to_the_old(room):
    room.affect_add(affect("storm", duration=4, level=10, modifier=2))
    room.affect_join(affect("storm", duration=3, level=21, modifier=1))
    assert [(p.level, p.duration, p.modifier) for p in room.affected] == [(15, 7, 3)]


def test_the_engine_counts_down_at_the_tick(pack, room, monkeypatch):
    told = pack(
        "a/one.py",
        "@api.hook(api.hooks.room_affect_ticked)\ndef t(room, paf):\n    told.append(('tick', paf.type, paf.duration))\n"
        "@api.hook(api.hooks.room_affect_ended)\ndef e(room, paf):\n    told.append(('end', paf.type, room.is_affected(paf.type)))\n",
    )
    assert hooks.room_affects_count_down("tick") and not hooks.room_affects_count_down("area")
    room.affect_add(affect("storm", duration=1))
    room.affect_add(affect("ward", duration=-1))
    monkeypatch.setattr(instance, "characters", {})
    for name in ("pulse_area", "pulse_npc", "pulse_violence", "pulse_point", "pulse_music"):
        monkeypatch.setattr(update, name, 2)
    monkeypatch.setattr(update, "pulse_area", 1)
    update.pulse_once()  # the area pulse alone: no count down
    assert told == [] and room.affected[1].duration == 1
    monkeypatch.setattr(update, "pulse_point", 1)
    update.pulse_once()
    assert told == [("tick", "storm", 1)] and room.affected[1].duration == 0
    monkeypatch.setattr(update, "pulse_point", 1)
    update.pulse_once()
    assert told == [("tick", "storm", 1), ("end", "storm", True)]
    assert [p.type for p in room.affected] == ["ward"]


def test_a_pack_counts_them_down_at_another_pulse(pack, room, monkeypatch):
    pack("a/one.py", "@api.hook(api.hooks.room_affects_count_down)\ndef when(kind):\n    return kind == 'area'\n")
    room.affect_add(affect("storm", duration=2))
    monkeypatch.setattr(instance, "characters", {})
    for name in ("pulse_npc", "pulse_violence", "pulse_point", "pulse_music"):
        monkeypatch.setattr(update, name, 2)
    monkeypatch.setattr(update, "pulse_area", 1)
    update.pulse_once()
    assert room.affected[0].duration == 1


def test_a_walk_with_no_pack_is_stocks(walker, monkeypatch):
    start = walker.in_room
    door, there = a_way(start)
    draws = []
    monkeypatch.setattr(game_utils, "number_range", lambda a, b: draws.append((a, b)) or a)
    assert hooks.move_direction(walker, door, there) == door
    assert not hooks.arrived(walker, start, there)
    run(walker, DIRS[door])
    assert walker.in_room is there and draws == []


def test_a_pack_turns_or_stops_a_walk(pack, walker):
    start = walker.in_room
    (typed, _), (door, there) = ways(start)[:2]
    told = pack(
        "a/one.py",
        "@api.hook(api.hooks.move_direction)\ndef turn(ch, door, to_room):\n"
        "    told.append(door)\n    if len(told) == 1:\n        ch.send('No.\\n')\n        return -1\n"
        "    return %d\n" % door,
    )
    assert run(walker, DIRS[typed]) == "No.\n" and walker.in_room is start and told == [typed]
    run(walker, DIRS[typed])  # sent by the other door
    assert walker.in_room is there and told == [typed, typed]


def test_a_pack_hears_the_arrival_and_the_end_of_a_walk(pack, walker):
    start = walker.in_room
    door, there = a_way(start)
    told = pack(
        "a/one.py",
        "@api.hook(api.hooks.arrived)\ndef came(ch, from_room, to_room):\n"
        "    told.append(('arrived', from_room.vnum, to_room.vnum))\n"
        "@api.hook(api.hooks.moved)\ndef went(ch, from_room, to_room):\n    told.append(('moved', from_room.vnum, to_room.vnum))\n",
    )
    run(walker, DIRS[door])
    assert told == [("arrived", start.vnum, there.vnum), ("moved", start.vnum, there.vnum)]


def test_an_arrival_may_end_the_walk(pack, walker):
    start = walker.in_room
    door, there = a_way(start)
    told = pack(
        "a/one.py",
        "@api.hook(api.hooks.arrived)\ndef came(ch, from_room, to_room):\n    return True\n"
        "@api.hook(api.hooks.moved)\ndef went(ch, from_room, to_room):\n    told.append(to_room)\n",
    )
    run(walker, DIRS[door])
    assert walker.in_room is there and told == []


def test_an_object_whose_timer_ends(pack, walker, monkeypatch):
    told = pack("a/one.py", "@api.hook(api.hooks.item_expired)\ndef gone(item):\n    told.append(item.short_descr)\n")
    item = spawn_item(3022, walker)
    item.timer = 1
    with monkeypatch.context() as only:
        only.setattr(instance, "items", {item.instance_id: item})
        update.item_update()
    assert told == [item.short_descr] and item.instance_id not in instance.global_instances
    instance.items.pop(item.instance_id, None)


def test_a_pack_hears_who_enters_and_leaves_a_room(pack, walker):
    start = walker.in_room
    door, there = a_way(start)
    told = pack(
        "a/one.py",
        "@api.hook(api.hooks.entered_room)\ndef came(ch, room):\n    told.append(('in', room.vnum))\n"
        "@api.hook(api.hooks.leaving_room)\ndef went(ch, room):\n    told.append(('out', room.vnum, ch.instance_id in room.people))\n",
    )
    run(walker, DIRS[door])
    assert told == [("out", start.vnum, True), ("in", there.vnum)]
