"""`clone` by a character in no room does what stock does (wave 7, final fix wave).

Stock do_clone (act_wiz.c 2419) calls char_to_room with the cloner's room.
For a cloner in no room that is NULL, and char_to_room (handler.c
1380-1390) logs "Char_to_room: NULL." and puts the clone in the temple
(ROOM_VNUM_TEMPLE), if that room exists. The port raised AttributeError
at `ch.in_room.put(clone)` instead.

Only a mob cloning itself gets there: any prefix of "character" or
"mobile", then "self" (get_char_room returns ch for "self"; any other name
walks the NULL room first). A mob with an immortal's trust stands in for
an immortal switched into a mob. No known path runs a command for a
character in no room, so these tests take the mob out of its room by hand.
"""

import logging

from rom24 import instance, merc
from tests.gameplay.helpers import _room, spawn_mob

CITYGUARD = 3068
LOCATION = 3054


def _cleanup(*chars):
    for c in chars:
        if c.instance_id in instance.characters:
            c.extract(True)


def _bug_lines(caplog):
    return [r.getMessage() for r in caplog.records if r.levelno == logging.ERROR]


def _cloner():
    # A mob with an immortal's trust stands in for an immortal switched into
    # a mob: only a mob can clone itself ("You can only clone mobiles.").
    mob = spawn_mob(CITYGUARD, _room(LOCATION), level=1)
    mob.trust = merc.ML
    mob.captured = []
    mob.send = lambda text: mob.captured.append(text)
    instance.characters[mob.instance_id] = mob
    return mob


def _clones_in(room, vnum, besides):
    return [
        instance.characters[i]
        for i in room.people
        if instance.characters[i].vnum == vnum and instance.characters[i] not in besides
    ]


def test_clone_self_from_no_room_puts_the_clone_in_the_temple(booted_world, caplog):
    temple = _room(merc.ROOM_VNUM_TEMPLE)
    already = _clones_in(temple, CITYGUARD, [])
    mob = _cloner()
    made = []
    try:
        mob.in_room.get(mob)
        caplog.set_level(logging.ERROR)
        # Any prefix of character or mobile, then self, reaches the line.
        for command in ("clone mob self", "clone c self"):
            mob.captured.clear()
            mob.interpret(command)
            new = _clones_in(temple, CITYGUARD, already + made)
            assert len(new) == 1
            made += new
            # act() sends nothing for a character in no room (stock act_new,
            # comm.c 2455-2456).
            assert mob.captured == []
        assert mob.in_room is None
        assert _bug_lines(caplog) == ["Char_to_room: NULL.", "Char_to_room: NULL."]
    finally:
        _cleanup(mob, *made)


def test_clone_self_from_a_room_puts_the_clone_there(booted_world, caplog):
    mob = _cloner()
    room = mob.in_room
    made = []
    try:
        caplog.set_level(logging.ERROR)
        mob.interpret("clone mob self")
        made = _clones_in(room, CITYGUARD, [mob])
        assert len(made) == 1
        assert _bug_lines(caplog) == []
    finally:
        _cleanup(mob, *made)
