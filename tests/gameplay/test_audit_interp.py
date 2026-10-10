"""Wave 3, Task 18: function-by-function audit of stock skills.c, healer.c,
scan.c, flags.c, interp.c, lookup.c, tables.c, alias.c, and the parts of
comm.c outside the nanny.

Each test pins one divergence the audit found against the stock C in
.superpowers/ref/rom24b6/src/. The audit table is
docs/superpowers/audits/2026-10-09-skills_interp_comm-audit.md.

RNG is pinned by monkeypatching game_utils.number_range where a roll
decides the outcome.
"""
import pytest

from helpers import _room, make_pc, run, spawn_item, spawn_mob
from rom24 import game_utils, instance, merc

ROOM = 3008  # The Defunct Reception: empty, lit, not safe
CITYGUARD = 3068


def _gone(*things):
    for thing in things:
        if thing is None:
            continue
        if getattr(thing, "is_item", False):
            if thing.instance_id in instance.items:
                thing.extract()
        elif thing.instance_id in instance.characters:
            thing.fighting = None
            thing.extract(True)


# --- interp.c number_argument (663-683) and mult_argument (687-709) --------


@pytest.mark.parametrize(
    "argument, expected",
    [
        ("2.guard", (2, "guard")),
        ("-1.guard", (-1, "guard")),  # atoi("-1")
        ("all.x", (0, "x")),  # atoi("all") is 0
        (".x", (0, "x")),  # atoi("") is 0
        ("2abc.x", (2, "x")),  # atoi stops at the first non-digit
        ("+3.x", (3, "x")),
        ("1.2.x", (1, "2.x")),  # the first dot splits
        ("x", (1, "x")),  # no dot: 1 and the whole argument
        ("", (1, "")),
    ],
)
def test_number_argument_reads_the_number_with_atoi(argument, expected):
    assert game_utils.number_argument(argument) == expected


@pytest.mark.parametrize(
    "argument, expected",
    [
        ("5*torch", (5, "torch")),
        ("+5*torch", (5, "torch")),  # atoi("+5")
        ("-2*torch", (-2, "torch")),
        ("x*torch", (0, "torch")),
        ("3a*torch", (3, "torch")),
        ("torch", (1, "torch")),
        ("", (1, "")),
    ],
)
def test_mult_argument_reads_the_number_with_atoi(argument, expected):
    assert game_utils.mult_argument(argument) == expected


def test_all_dot_and_negative_numbers_find_no_character(booted_world, discord):
    """handler.c get_char_room counts matches from 1, so number 0 (all.x)
    and -1 never match. The port read both as 1 and found the first one."""
    room = _room(ROOM)
    pc = make_pc(name="Numarg", room_vnum=ROOM)
    guard = spawn_mob(CITYGUARD, room)
    try:
        assert pc.get_char_room("1.cityguard") is guard
        assert pc.get_char_room("all.cityguard") is None
        assert pc.get_char_room("-1.cityguard") is None
        assert run(pc, "look all.cityguard") == "You do not see that here.\n"
        assert discord.drain() == []
    finally:
        _gone(guard, pc)
