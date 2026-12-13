"""Parity wave 5 Task 2: fight.c's and aggr_update's draws, op for op.

The RNG trace (rom24.rng_trace) names the function, the arguments and
the result of every draw. The port drew the same numbers as stock here
with another RNG function, so the counts agreed and only the trace
shows the difference:

- one_hit's d20 (fight.c 499): stock loops on number_bits(5) until the
  roll is below 20, one draw (one trace line) per try. The port drew
  number_range(0, 19), one line holding every try.
- check_assist (fight.c 156): stock's number_bits(1) == 0, the port's
  number_range(0, 1) == 0.
- aggr_update (update.c 1037): the same.
"""
import io

import pytest

from helpers import pin_bits_by_caller, _room, make_pc, spawn_item, spawn_mob
from rom24 import fight, game_utils, instance, merc, rng_trace, stock_rng, update
from rom24.flags import ActFlag, OffFlag

ROOM = 3008
MOB_VNUM = 3068
SWORD = 3022


@pytest.fixture
def trace(monkeypatch):
    buf = io.StringIO()
    monkeypatch.setattr(rng_trace, "out", buf)
    return buf


def own(buf, caller):
    return [line.split()[:5] for line in buf.getvalue().splitlines() if line.split()[5] == caller]


@pytest.fixture
def room(booted_world):
    room = _room(ROOM)
    yield room
    for cid in list(room.people):
        ch = instance.characters.get(cid)
        if ch is not None and ch.is_npc():
            ch.extract(True)


def test_one_hit_rolls_its_d20_as_number_bits_5_until_below_20(room, trace, monkeypatch):
    monkeypatch.setattr(fight, "damage", lambda *args, **kwargs: True)
    pc = make_pc(name="Swinger", room_vnum=ROOM, level=20)
    mob = spawn_mob(MOB_VNUM, room, level=20)
    pc.fighting, mob.fighting = mob, pc
    pc.position = mob.position = merc.POS_FIGHTING
    try:
        stock_rng.srandom(1)
        for _ in range(12):
            fight.one_hit(pc, mob, merc.TYPE_UNDEFINED)
    finally:
        pc.fighting = mob.fighting = None
        pc.extract(True)
    rolls = [line for line in own(trace, "swing_missed") if line[0] == "bits" and line[1] == "5"]
    assert len(rolls) >= 12
    assert not [line for line in own(trace, "one_hit") if line[:3] == ["range", "0", "19"]]
    assert all(line[4] == "1" for line in rolls), "one draw per line"
    retries = [i for i, line in enumerate(rolls) if int(line[3]) >= 20]
    assert retries, "seed 1 gives a roll of 20 or more"
    lines = own(trace, "one_hit")
    for i, line in enumerate(lines):
        if line[:2] == ["bits", "5"] and int(line[3]) >= 20:
            assert lines[i + 1][:2] == ["bits", "5"], "a roll of 20 or more is rolled again"


def test_check_assist_rolls_number_bits_1_for_an_assisting_mob(room, trace, monkeypatch):
    monkeypatch.setattr(fight, "multi_hit", lambda *args: None)
    pc = make_pc(name="Brawler", room_vnum=ROOM, level=20)
    attacker = spawn_mob(MOB_VNUM, room, level=10)
    helper = spawn_mob(MOB_VNUM, room, level=10)
    helper.off_flags |= OffFlag.ASSIST_ALL
    attacker.fighting, pc.fighting = pc, attacker
    try:
        stock_rng.srandom(2)
        fight.check_assist(attacker, pc)
    finally:
        attacker.fighting = pc.fighting = None
        pc.extract(True)
    # fight.check_assist asks hooks.assist; the trace names stock_check_assist by its C name.
    assert own(trace, "check_assist")[0][:3] == ["bits", "1", "-"]


def test_aggr_update_rolls_number_bits_1_for_an_aggressor(room, trace, monkeypatch):
    monkeypatch.setattr(fight, "multi_hit", lambda *args: None)
    monkeypatch.setattr(room.in_area, "empty", False)
    pc = make_pc(name="Wanderer", room_vnum=ROOM, level=10)
    mob = spawn_mob(MOB_VNUM, room, level=10)
    mob.act |= ActFlag.AGGRESSIVE
    mob.act &= ~ActFlag.WIMPY
    try:
        # Only these two in char_list for the update. The patch is undone
        # before the cleanup, so the player is extracted from the real
        # registries, while it is still in its room.
        with monkeypatch.context() as m:
            m.setattr(instance, "characters", {mob.instance_id: mob, pc.instance_id: pc})
            m.setattr(instance, "players", {pc.instance_id: pc}, raising=False)
            stock_rng.srandom(2)
            update.aggr_update()
    finally:
        pc.extract(True)
    lines = own(trace, "aggr_update")
    assert lines and lines[0][:3] == ["bits", "1", "-"]


def test_one_hit_unarmed_draws_number_range_even_when_its_bounds_cross(room, trace, monkeypatch):
    """fight.c 550: an unarmed hit is `number_range( 1 + 4 * skill/100,
    2 * ch->level/3 * skill/100)`, called even when the top is below the
    bottom (a level 1 fighter): number_range then returns the bottom with
    no draw, and the trace still has its line, "range 4 0 4 0". The port
    skipped the call (fight_events step 772)."""
    monkeypatch.setattr(fight, "damage", lambda *args, **kwargs: True)
    pin_bits_by_caller(monkeypatch, {"swing_missed": 19})
    pc = make_pc(name="Fister", room_vnum=ROOM, level=1)
    pc.learned["hand to hand"] = 75
    mob = spawn_mob(MOB_VNUM, room, level=1)
    pc.fighting, mob.fighting = mob, pc
    pc.position = mob.position = merc.POS_FIGHTING
    try:
        stock_rng.srandom(1)
        fight.one_hit(pc, mob, merc.TYPE_UNDEFINED)
    finally:
        pc.fighting = mob.fighting = None
        pc.extract(True)
    # the bottom is 1 + 4 * skill / 100 (skill is 20 + the weapon skill);
    # the top, 2 * 1 / 3 * skill / 100, is 0
    crossed = [line for line in own(trace, "one_hit") if line[0] == "range" and line[2] == "0"]
    assert len(crossed) == 1
    op, low, high, result, n = crossed[0]
    assert int(low) > 0 and result == low and n == "0"
