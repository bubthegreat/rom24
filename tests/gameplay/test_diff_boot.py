"""Parity wave 4, Task 9 (the boot-alignment sweep): stock's UMIN and UMAX
are macros, and a roll inside one runs twice.

merc.h 1801-1802::

    #define UMIN(a, b)  ((a) < (b) ? (a) : (b))
    #define UMAX(a, b)  ((a) > (b) ? (a) : (b))

The macro tests the argument and then evaluates the chosen argument again.
When that argument is a roll (number_fuzzy, dice), stock draws a second
time and returns the SECOND value. The port drew once, so the RNG drifted
at every boot reset. The owner ruled that the port copies stock's double
draw (the second value comes from the same distribution).

Each test pins the roll with a script of values, counts the draws and
checks which value is used.
"""

from types import SimpleNamespace

import pytest
from helpers import _room, spawn_mob

from rom24 import db, game_utils, instance, merc, object_creator

ROOM = 3008  # The Defunct Reception: empty, lit, not safe
CITYGUARD = 3068
VEST = merc.OBJ_VNUM_SCHOOL_VEST


class Script:
    """A roll that returns scripted values in order and counts its calls."""

    def __init__(self, *values):
        self.values = list(values)
        self.calls = []

    def __call__(self, *args):
        self.calls.append(args)
        return self.values.pop(0)


def _capture_levels(monkeypatch):
    """Record the level that create_item gets, and keep the item."""
    made = []
    real = object_creator.create_item

    def create_item(template, level, *args, **kwargs):
        item = real(template, level, *args, **kwargs)
        made.append((level, item))
        return item

    monkeypatch.setattr(object_creator, "create_item", create_item)
    return made


def _extract(made):
    for _, item in made:
        if item.instance_id in instance.items:
            item.extract()


# --- game_utils.c_umin / c_umax: the macros as stock runs them ---------------


def test_c_umin_rolls_again_when_the_roll_is_smaller():
    roll = Script(10, 12)
    assert game_utils.c_umin(roll, 50) == 12
    assert len(roll.calls) == 2


def test_c_umin_rolls_once_when_the_cap_is_smaller():
    roll = Script(51)
    assert game_utils.c_umin(roll, 50) == 50
    assert len(roll.calls) == 1


def test_c_umax_rolls_again_when_the_roll_is_larger():
    roll = Script(30, 7)
    assert game_utils.c_umax(20, roll) == 7
    assert len(roll.calls) == 2


def test_c_umax_rolls_once_when_the_fixed_value_is_larger():
    roll = Script(5)
    assert game_utils.c_umax(20, roll) == 20
    assert len(roll.calls) == 1


def test_c_umin_and_c_umax_take_plain_values_too():
    assert game_utils.c_umin(3, 4) == 3
    assert game_utils.c_umax(3, 4) == 4


# --- db.c reset_area -----------------------------------------------------------


@pytest.mark.parametrize(
    "fuzz, draws, level",
    [
        # 10 < 50: stock draws again and uses the second value.
        ((10, 11), 2, 11),
        # 51 is not < 50: stock uses LEVEL_HERO - 1 with one draw.
        ((51,), 1, merc.LEVEL_HERO - 1),
    ],
)
def test_o_reset_draws_number_fuzzy_as_the_umin_macro_does(booted_world, discord, monkeypatch, fuzz, draws, level):
    """db.c 1315-1316: create_object(pObjIndex, UMIN(number_fuzzy(level),
    LEVEL_HERO - 1))."""
    roll = Script(*fuzz)
    monkeypatch.setattr(game_utils, "number_fuzzy", roll)
    made = _capture_levels(monkeypatch)
    reset = SimpleNamespace(command="O", arg1=VEST, arg2=0, arg3=ROOM, arg4=0)
    area = SimpleNamespace(player_count=0)
    try:
        db.o_reset(area, reset, True, 20, None)
        assert len(roll.calls) == draws
        assert [lv for lv, _ in made] == [level]
        assert discord.drain() == []
    finally:
        _extract(made)


@pytest.mark.parametrize(
    "fuzz, draws, level",
    [
        ((19, 21), 2, 21),
        ((50,), 1, merc.LEVEL_HERO - 1),
    ],
)
def test_g_reset_draws_number_fuzzy_as_the_umin_macro_does(booted_world, discord, monkeypatch, fuzz, draws, level):
    """db.c 1433-1434: obj = create_object(pObjIndex, UMIN(number_fuzzy(level),
    LEVEL_HERO - 1)), for a 'G' or 'E' reset on a mob that keeps no shop."""
    mob = spawn_mob(CITYGUARD, _room(ROOM))
    roll = Script(*fuzz)
    monkeypatch.setattr(game_utils, "number_fuzzy", roll)
    made = _capture_levels(monkeypatch)
    reset = SimpleNamespace(command="G", arg1=VEST, arg2=-1, arg3=0, arg4=0)
    try:
        db.g_e_reset(reset, True, 20, mob)
        assert len(roll.calls) == draws
        assert [lv for lv, _ in made] == [level]
        assert discord.drain() == []
    finally:
        _extract(made)
        mob.extract(True)


# --- magic.c: dispel evil, dispel good, harm -----------------------------------


def _cast(monkeypatch, spell, level, victim_alignment, victim_hit, dice_values):
    """Cast ``spell`` at a cityguard with ``victim_hit`` hit points. The
    save fails and fight.damage is caught, so only ``dice`` draws."""
    from helpers import make_pc

    from rom24 import const, fight, handler_magic

    pc = make_pc(name="Umaxcaster", room_vnum=ROOM, level=level)
    mob = spawn_mob(CITYGUARD, _room(ROOM))
    mob.alignment = victim_alignment
    mob.hit = victim_hit
    roll = Script(*dice_values)
    monkeypatch.setattr(game_utils, "dice", roll)
    monkeypatch.setattr(handler_magic, "saves_spell", lambda *args: False)
    hits = []
    monkeypatch.setattr(fight, "damage", lambda ch, victim, dam, *args: hits.append(dam))
    try:
        const.skill_table[spell].spell_fun(spell, level, pc, mob, merc.TARGET_CHAR)
    finally:
        mob.extract(True)
        pc.extract(True)
    return roll, hits


@pytest.mark.parametrize(
    "spell, alignment",
    [("dispel evil", -1000), ("dispel good", 1000)],
)
def test_dispel_rolls_dice_again_when_the_roll_wins_umax(booted_world, discord, monkeypatch, spell, alignment):
    """magic.c 1973 and 2004: dam = UMAX(victim->hit, dice(level,4)) when
    victim->hit <= ch->level * 4. dice 30 beats hit 10, so stock rolls
    again and deals the second roll."""
    roll, hits = _cast(monkeypatch, spell, 20, alignment, 10, (30, 25))
    assert [args for args in roll.calls] == [(20, 4), (20, 4)]
    assert hits == [25]
    assert discord.drain() == []


@pytest.mark.parametrize(
    "spell, alignment",
    [("dispel evil", -1000), ("dispel good", 1000)],
)
def test_dispel_rolls_dice_once_when_hit_wins_umax(booted_world, discord, monkeypatch, spell, alignment):
    roll, hits = _cast(monkeypatch, spell, 20, alignment, 60, (30,))
    assert len(roll.calls) == 1
    assert hits == [60]
    assert discord.drain() == []


def test_harm_rolls_dice_again_when_hit_minus_roll_wins_umax(booted_world, discord, monkeypatch):
    """magic.c 2965: dam = UMAX(20, victim->hit - dice(1,4)). 80 - 1 beats
    20, so stock rolls again: 80 - 4 = 76."""
    roll, hits = _cast(monkeypatch, "harm", 30, 0, 80, (1, 4))
    assert roll.calls == [(1, 4), (1, 4)]
    assert hits == [76]
    assert discord.drain() == []


def test_harm_rolls_dice_once_when_twenty_wins_umax(booted_world, discord, monkeypatch):
    roll, hits = _cast(monkeypatch, "harm", 30, 0, 15, (2,))
    assert len(roll.calls) == 1
    assert hits == [20]
    assert discord.drain() == []
