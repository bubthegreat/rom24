"""`scan <dir>` past an exit that leads to no room (wave 7, Task 16b).

Some exits lead to no room: the area gives vnum -1, and the port's
to_room is None (stock fix_exits leaves u1.to_room NULL). Stock do_scan
(scan.c 85-92) walks three rooms out:

    for (depth = 1; depth < 4; depth++)
    {
        if ((pExit = scan_room->exit[door]) != NULL)
        {
            scan_room = pExit->u1.to_room;
            scan_list(pExit->u1.to_room, ch, depth, door);
        }
    }

At depth 3, an exit to no room makes scan_room NULL, scan_list(NULL)
returns (scan.c 101), and the loop ends: the scan prints as usual. The
port looked the room up with instance.rooms[None] and raised KeyError.

At depth 1 or 2, stock's next pass reads NULL->exit (scan.c 87) and
crashes. The port can not copy a crash; it raises AttributeError at that
same read, which the command guard reports.

New Thalos: 9512 (the Southern Bridge) south is 9513, then 9511, then an
exit to no room. Miden'nir 3518 (the Fading Trail) east is an exit to no
room.
"""

import pytest

from rom24 import instance
from tests.gameplay.helpers import make_pc, run, spawn_mob

BRIDGE = 9512  # south: 9513, 9511, then an exit to no room
TRAIL = 3518  # east: an exit to no room
RABBIT = 3709


def _room(vnum):
    return instance.rooms[instance.instances_by_room[vnum][0]]


def _cleanup(*chars):
    for c in chars:
        if c.instance_id in instance.characters:
            c.extract(True)


def test_scan_ends_at_an_exit_to_no_room_three_rooms_out(booted_world):
    pc = make_pc(name="Scanner", level=10, room_vnum=BRIDGE)
    near = spawn_mob(RABBIT, _room(9513))
    far = spawn_mob(RABBIT, _room(9511))
    try:
        out = run(pc, "scan south")
        assert out.startswith("You peer intently south.\n")
        assert "the rabbit, nearby to the south.\n" in out
        assert "the rabbit, not far south.\n" in out
    finally:
        _cleanup(near, far, pc)


def test_scan_past_an_exit_to_no_room_one_room_out_still_fails(booted_world):
    """Stock reads NULL->exit on the next pass (scan.c 87) and crashes."""
    pc = make_pc(name="Scanner", level=10, room_vnum=TRAIL)
    try:
        with pytest.raises(AttributeError, match="'NoneType' object has no attribute 'exit'"):
            pc.interpret("scan east")
    finally:
        _cleanup(pc)


def test_scan_through_an_exit_to_an_unknown_room_id_raises_key_error(booted_world, monkeypatch):
    """An exit whose to_room id is in no instance.rooms entry raises KeyError.

    Stock has no such exit: to_room is a pointer (scan.c 89). The port
    looked the id up with instance.rooms[...] before wave 7, so a broken id
    raised KeyError, which the command guard reports. Task 16b's
    instance.rooms.get() made it None instead: the next pass raised
    AttributeError, and at depth 3 the scan just ended.
    """
    pc = make_pc(name="Scanner", level=10, room_vnum=BRIDGE)
    unknown = max(instance.rooms) + 1000
    try:
        monkeypatch.setattr(_room(BRIDGE).exit[2], "to_room", unknown)
        with pytest.raises(KeyError, match=str(unknown)):
            pc.interpret("scan south")
    finally:
        _cleanup(pc)
