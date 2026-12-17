"""`at` by a character in no room does what stock does (wave 7, final fix wave).

Stock's room helpers take a NULL room without a crash:
- char_from_room (handler.c 1329-1333) logs "Char_from_room: NULL." and
  returns;
- char_to_room (handler.c 1380-1390) logs "Char_to_room: NULL." and puts
  the character in the temple (ROOM_VNUM_TEMPLE), if that room exists.

Stock do_at (act_wiz.c 892-911) calls char_from_room on the NULL room, runs
the command in the named room, then calls char_to_room with the NULL
original room. The port raised AttributeError at `original.get(ch)`.

No known path runs a command for a character in no room, so these tests
take the character out of its room by hand.
"""

import logging

from rom24 import instance, merc
from tests.gameplay.helpers import _room, make_pc, run

LOCATION = 3054


def _cleanup(*chars):
    for c in chars:
        if c.instance_id in instance.characters:
            c.extract(True)


def _bug_lines(caplog):
    return [r.getMessage() for r in caplog.records if r.levelno == logging.ERROR]


def test_at_from_no_room_runs_the_command_and_ends_in_the_temple(booted_world, caplog):
    pc = make_pc(name="Atnoroom", level=merc.ML)
    try:
        pc.in_room.get(pc)
        assert pc.in_room is None
        caplog.set_level(logging.ERROR)

        out = run(pc, "at %d look" % LOCATION)

        # The command ran in the named room.
        assert _room(LOCATION).name in out
        # Stock char_to_room's NULL branch: the temple.
        assert pc.in_room is _room(merc.ROOM_VNUM_TEMPLE)
        assert pc.instance_id not in _room(LOCATION).people
        assert _bug_lines(caplog) == ["Char_from_room: NULL.", "Char_to_room: NULL."]
    finally:
        _cleanup(pc)


def test_at_from_a_room_still_comes_back(booted_world, caplog):
    pc = make_pc(name="Atroom", level=merc.ML)
    start = pc.in_room
    try:
        caplog.set_level(logging.ERROR)
        out = run(pc, "at %d look" % LOCATION)
        assert _room(LOCATION).name in out
        assert pc.in_room is start
        assert _bug_lines(caplog) == []
    finally:
        _cleanup(pc)
