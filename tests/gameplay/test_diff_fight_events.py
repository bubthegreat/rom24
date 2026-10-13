"""Divergences the combat event sweep found (tools/difftest/scenarios/
fight_events.py; parity wave 4, Task 14). Stock is ROM 2.4b6
(.superpowers/ref/rom24b6/src)."""

from helpers import make_pc
from rom24 import comm, instance

ROOM = 3008  # The Defunct Reception: empty, lit, indoors, not safe


def _gone(pc):
    if pc.instance_id in instance.characters:
        pc.fighting = None
        pc.extract(True)


# fight_events step 832 (`stat char Pardner` after the thief's link
# dropped in a fight): stock "Timer: 0", port "Timer: 1". Stock
# game_loop_unix resets the idle timer for every descriptor whose socket
# is readable (comm.c 736-738), and a socket at end of file is readable:
# the reset runs before read_from_descriptor fails and the link closes
# (739-746). The port skipped the reset for a client its poll had already
# found closed.


def test_a_hang_up_resets_the_idle_timer(booted_world, discord, connect, quiet_pulses):
    """comm.c 736-746: `d->character->timer = 0`, then the failed read
    saves the character and closes the socket, so the link-dead body
    starts its idle count from 0."""
    pc = make_pc(name="Hangerup", room_vnum=ROOM)
    d = connect(pc)
    try:
        pc.timer = 3
        d.active = False  # miniboa's poll read end of file
        comm.game_pulse()
        assert pc.desc is None  # the link is gone; the body stays
        assert pc.timer == 0
        assert discord.drain() == []
    finally:
        _gone(pc)
