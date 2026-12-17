"""Wave 3, Task 16: the db.c audit's fuzz step.

1. db.c owns three commands: areas, memory and dump. Each runs at levels
   1 and 60 with the odd arguments every audit uses. discord stays empty.
2. reset_area runs over every area three times. Nothing raises, discord
   stays empty, and the mob population is the one stock's 'M' reset rules
   give (db.c reset_area 1240-1293: no new mob once the index count
   reaches arg2, or once the room holds arg4 of it). The test replays
   those rules on counts taken from the world before the passes, and
   checks every mob index. Every 'O' reset's object lies in its room
   afterwards (db.c 1295-1320), unless a player is in the area.

The world is booted once per session, so the test puts back what the
resets change in the boot world: each room's exits (a 'D' reset sets door
bits, an 'R' reset shuffles them) and each container's lock value (a 'P'
reset copies its index's). The root conftest extracts the mobs and
objects the passes made.
"""

import collections

import pytest
from helpers import make_pc, run

from rom24 import db, instance, merc
from rom24.flags import ExitFlag

ARGS = ["", "x", "nosuchthing", "0", "-1", "99999", "all", "all.x", "2.x", "'a b'", "a" * 300]
COMMANDS = ["areas", "memory", "dump"]
PASSES = 3


@pytest.mark.parametrize("level", [1, 60])
def test_db_commands_survive_odd_input(discord, booted_world, level):
    pc = make_pc(name="Dbfuzzer%d" % level, level=level)
    try:
        for command in COMMANDS:
            for arg in ARGS:
                run(pc, ("%s %s" % (command, arg)).strip())
        assert discord.drain() == []
    finally:
        if pc.instance_id in instance.characters:
            pc.extract(True)


def _room(vnum):
    return instance.rooms[instance.instances_by_room[vnum][0]]


def _expected_mob_counts():
    """Replay stock's 'M' rules over PASSES passes, from today's counts."""
    total = collections.Counter({vnum: len(ids) for vnum, ids in instance.instances_by_npc.items()})
    in_room = collections.Counter()
    for room in instance.rooms.values():
        for ch_id in room.people:
            ch = instance.characters[ch_id]
            if ch.is_npc():
                in_room[(room.vnum, ch.vnum)] += 1
    for _ in range(PASSES):
        for area in instance.areas.values():
            for reset in area.reset_list:
                if reset.command != "M":
                    continue
                if reset.arg1 not in instance.npc_templates or reset.arg3 not in instance.room_templates:
                    continue
                if total[reset.arg1] >= reset.arg2:
                    continue
                if in_room[(reset.arg3, reset.arg1)] >= reset.arg4:
                    continue
                total[reset.arg1] += 1
                in_room[(reset.arg3, reset.arg1)] += 1
    return total


def test_reset_area_three_times_over_every_area(discord, booted_world):
    saved_exits = {
        room.instance_id: [(pexit, pexit.exit_info if pexit else None) for pexit in room.exit]
        for room in instance.rooms.values()
    }
    saved_locks = {
        item.instance_id: item.value[1] for item in instance.items.values() if item.item_type == merc.ITEM_CONTAINER
    }
    expected = _expected_mob_counts()
    before = sum(len(ids) for ids in instance.instances_by_npc.values())
    try:
        for _ in range(PASSES):
            for area in instance.areas.values():
                db.reset_area(area)

        assert discord.drain() == []
        # The passes after the boot reset still add mobs: one 'M' reset
        # makes at most one mob a pass, so a room that holds three gains
        # one a pass.
        assert sum(len(ids) for ids in instance.instances_by_npc.values()) > before
        for vnum in instance.npc_templates:
            assert len(instance.instances_by_npc.get(vnum, ())) == expected[vnum], vnum
        for area in instance.areas.values():
            if area.player_count > 0:
                continue
            for reset in area.reset_list:
                if reset.command == "O" and reset.arg1 in instance.item_templates:
                    room = _room(reset.arg3)
                    assert any(instance.items[i].vnum == reset.arg1 for i in room.items if i in instance.items), (
                        area.name,
                        reset.arg1,
                        reset.arg3,
                    )
    finally:
        for room_id, exits in saved_exits.items():
            room = instance.rooms[room_id]
            room.exit[:] = [pexit for pexit, _ in exits]
            for pexit, bits in exits:
                if pexit is not None:
                    pexit.exit_info = ExitFlag(bits)
        for item_id, lock in saved_locks.items():
            if item_id in instance.items:
                instance.items[item_id].value[1] = lock
