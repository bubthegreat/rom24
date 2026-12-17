"""Parity wave 5 Task 2: the spec_funs make stock's own draws.

The RNG trace (rom24.rng_trace) names the function, the arguments and
the result of every draw. Each spec_fun must call what stock special.c
calls. ``number_range(0, 2**k - 1)`` draws as ``number_bits(k)`` does,
and ``number_range(1, 100)`` as ``number_percent()`` does, so the draw
counts and the results agreed; only the trace shows the difference.

Each test patches ``rng_trace.out`` with a StringIO and reads the lines
the spec_fun itself wrote (the trace's caller field).
"""

import io

import pytest
from helpers import _room, make_pc, spawn_mob

from rom24 import instance, merc, rng_trace, special, stock_rng

MOB_VNUM = 3068  # the janitor: any mob runs a spec_fun called directly
ROOM = 3008  # The Defunct Reception: empty, lit, not safe


@pytest.fixture
def trace(monkeypatch):
    buf = io.StringIO()
    monkeypatch.setattr(rng_trace, "out", buf)
    return buf


def own(buf, caller):
    """[op, a, b, result] of each line the function ``caller`` drew."""
    return [line.split()[:4] for line in buf.getvalue().splitlines() if line.split()[5] == caller]


@pytest.fixture
def room(booted_world):
    room = _room(ROOM)
    yield room
    for cid in list(room.people):
        ch = instance.characters.get(cid)
        if ch is not None and ch.is_npc():
            ch.extract(True)


def _fight(mob, pc):
    mob.position = merc.POS_FIGHTING
    mob.fighting, pc.fighting = pc, mob


def _unfight(mob, pc):
    mob.fighting = pc.fighting = None
    mob.position = merc.POS_STANDING


def test_adept_picks_with_number_bits_1_and_casts_with_number_bits_4(room, trace):
    """special.c 486: number_bits(1) == 0 picks the victim; special.c 494:
    switch (number_bits(4)) picks the spell."""
    adept = spawn_mob(MOB_VNUM, room)
    pc = make_pc(name="Novice", room_vnum=ROOM, level=5)
    try:
        stock_rng.srandom(11)
        for _ in range(12):
            special.spec_cast_adept(adept)
    finally:
        pc.extract(True)
    lines = own(trace, "spec_cast_adept")
    assert {tuple(line[:3]) for line in lines} == {("bits", "1", "-"), ("bits", "4", "-")}
    # each pick (bits 1 is 0) is followed by the spell's bits 4
    for i, line in enumerate(lines):
        if line[:2] == ["bits", "1"] and line[3] == "0":
            assert lines[i + 1][:2] == ["bits", "4"]


@pytest.mark.parametrize(
    "spec, stock_line",
    [
        ("spec_cast_cleric", "special.c 553"),
        ("spec_cast_judge", "special.c 604"),
        ("spec_cast_mage", "special.c 633"),
        ("spec_cast_undead", "special.c 685"),
    ],
)
def test_caster_picks_its_victim_with_number_bits_2(room, trace, spec, stock_line):
    """`victim->fighting == ch && number_bits( 2 ) == 0` (%s)."""
    mob = spawn_mob(MOB_VNUM, room, level=30)
    pc = make_pc(name="Target", room_vnum=ROOM, level=50)
    pc.max_hit = pc.hit = 100000
    _fight(mob, pc)
    try:
        stock_rng.srandom(3)
        for _ in range(6):
            getattr(special, spec)(mob)
    finally:
        _unfight(mob, pc)
        pc.extract(True)
    picks = [line for line in own(trace, spec) if line[:2] != ["bits", "4"]]
    assert picks and {tuple(line[:3]) for line in picks} == {("bits", "2", "-")}, stock_line


def test_thief_tries_each_player_with_number_bits_5(room, trace):
    """special.c 1014: `number_bits( 5 ) != 0` skips a player."""
    thief = spawn_mob(MOB_VNUM, room, level=20)
    pc = make_pc(name="Mark", room_vnum=ROOM, level=10)
    try:
        stock_rng.srandom(5)
        for _ in range(8):
            special.spec_thief(thief)
    finally:
        pc.extract(True)
    lines = own(trace, "spec_thief")
    assert lines and lines[0][:3] == ["bits", "5", "-"]
    assert all(line[:2] != ["range", "0"] or line[2] != "31" for line in lines)


def test_poison_bites_on_number_percent(room, trace):
    """special.c 987: `number_percent( ) > 2 * ch->level`."""
    snake = spawn_mob(MOB_VNUM, room, level=5)
    pc = make_pc(name="Prey", room_vnum=ROOM, level=50)
    pc.max_hit = pc.hit = 100000
    _fight(snake, pc)
    try:
        stock_rng.srandom(9)
        special.spec_poison(snake)
    finally:
        _unfight(snake, pc)
        pc.extract(True)
    assert own(trace, "spec_poison")[0][:3] == ["percent", "-", "-"]
