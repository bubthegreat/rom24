"""`term` on a character with no connection returns (wave 7, Task 16b).

`term` is a port command: it shows or sets the connection's terminal type,
columns and rows, all read through ch.desc. A mob has no connection, and a
mortal can make one run `term`: `order <pet> term`. The port then read
`ch.desc.terminal_type` on None and raised AttributeError, which the
command guard reports.

Stock has no `term`. A stock command that needs the connection returns at
once when ch->desc is NULL (do_switch, act_wiz.c 2191-2192; do_return,
act_wiz.c 2253-2254). So `term` does the same: a character with no
connection gets nothing, and nothing changes.
"""

from rom24 import handler_ch, instance
from rom24.flags import AffectFlag
from tests.gameplay.helpers import make_pc, run, spawn_mob

CITYGUARD = 3068


def _pet(owner):
    mob = spawn_mob(CITYGUARD, owner.in_room, level=1)
    mob.name = "termpet cityguard guard"
    handler_ch.add_follower(mob, owner)
    mob.affected_by |= AffectFlag.CHARM
    mob.captured = []
    mob.send = lambda text: mob.captured.append(text)
    return mob


def _cleanup(*chars):
    for c in chars:
        if c.instance_id in instance.characters:
            c.extract(True)


def test_an_ordered_pet_with_no_connection_shows_no_terminal(booted_world):
    owner = make_pc(name="Termowner", level=10)
    pet = _pet(owner)
    try:
        assert pet.desc is None
        out = run(owner, "order termpet term")
        assert "Ok.\n" in out
        assert pet.captured == []
    finally:
        _cleanup(pet, owner)


def test_an_ordered_pet_with_no_connection_sets_no_terminal(booted_world):
    owner = make_pc(name="Termowner", level=10)
    pet = _pet(owner)
    try:
        out = run(owner, "order termpet term rows 30 cols 100 vt100")
        assert "Ok.\n" in out
        assert pet.captured == []
        assert pet.desc is None
    finally:
        _cleanup(pet, owner)


def test_a_player_still_sees_the_terminal(booted_world):
    pc = make_pc(name="Termplayer", level=10)
    try:
        assert pc.desc is not None
        out = run(pc, "term")
        assert out == "Terminal Type is ANSI (80 columns, 24 rows)\n"
    finally:
        _cleanup(pc)
