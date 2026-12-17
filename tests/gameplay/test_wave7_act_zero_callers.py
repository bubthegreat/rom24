"""The last four act callers pass None, not stock's 0, for a NULL arg
(wave 7, Task 16b).

Stock passes 0 for a NULL pointer in each of these calls:
- do_sacrifice (act_obj.c 1782): `act("$p is not an acceptable sacrifice.", ch, obj, 0, TO_CHAR);`
- do_tell (act_comm.c 865): `act("$E can't hear you.", ch, 0, victim, TO_CHAR);`
- do_tell (act_comm.c 872): `act("$E is not receiving tells.", ch, 0, victim, TO_CHAR);`
- damage (fight.c 843): `act("$n is DEAD!!", victim, 0, 0, TO_ROOM);`

The port passed 0 too. act treats 0 and None alike for these formats.
Each reads only $n, $p or $E, never the 0 arg: $p reads arg1, $E reads
arg2, and $n reads neither. So the port now passes None, the type act's
Phase 2 surface takes. The text each player sees must not change.

These tests read the bytes a real TelnetClient would put on the wire.
"""

import time
from types import SimpleNamespace

import pytest

from rom24 import fight, handler_game, instance, merc
from rom24.flags import CommFlag, WearFlag
from tests.gameplay.helpers import make_pc, spawn_item, spawn_mob
from tests.gameplay.wire import on_the_wire

RABBIT = 3709  # school.are "the rabbit": no spec_fun, no act triggers
SCHOOL = merc.ROOM_VNUM_SCHOOL  # mud school's entrance
BREAD = 3011  # midgaard "a bread": takeable, so the test clears its take bit


@pytest.fixture
def w(booted_world, monkeypatch):
    """An implementor and two mortals in mud school's entrance, each on a
    real TelnetClient, with a rabbit and a bread on the floor."""
    imp = make_pc(name="Zeroimp", level=60, room_vnum=SCHOOL)
    mort = make_pc(name="Zeromort", level=10, room_vnum=SCHOOL)
    watch = make_pc(name="Zerowatch", level=10, room_vnum=SCHOOL)
    mort.sex = merc.SEX_FEMALE
    monkeypatch.setattr(merc, "current_time", int(time.time()))
    mob = spawn_mob(RABBIT, imp.in_room)
    mob.name = "zeromob"
    bread = spawn_item(BREAD, imp.in_room)
    try:
        with on_the_wire(monkeypatch, imp, mort, watch, first_fileno=81) as (d_imp, d_mort, d_watch):
            yield SimpleNamespace(
                imp=imp, mort=mort, watch=watch, d_imp=d_imp, d_mort=d_mort, d_watch=d_watch, mob=mob, bread=bread
            )
    finally:
        if mob.instance_id in instance.characters:
            mob.extract(True)
        if bread.instance_id in instance.items:
            bread.extract()


@pytest.fixture
def act_calls(monkeypatch):
    """Every act call's (format, arg1, arg2)."""
    calls = []
    real = handler_game.act

    def spy(format, ch, arg1=None, arg2=None, *rest, **kw):
        calls.append((format, arg1, arg2))
        return real(format, ch, arg1, arg2, *rest, **kw)

    monkeypatch.setattr(handler_game, "act", spy)
    return calls


def _heard(d, who, command):
    d.send_buffer = ""
    who.interpret(command)
    return d.send_buffer


# --- sacrifice ------------------------------------------------------------


def _untakeable(w):
    w.bread.wear_flags &= ~WearFlag.TAKE
    assert not w.bread.wear_flags & WearFlag.TAKE


def test_an_untakeable_object_is_not_an_acceptable_sacrifice(w):
    _untakeable(w)
    assert "\r\nA bread is not an acceptable sacrifice.\r\n" in _heard(w.d_watch, w.watch, "sacrifice bread")


def test_sacrifice_passes_none_for_arg2(w, act_calls):
    _untakeable(w)
    w.watch.interpret("sacrifice bread")
    line = [c for c in act_calls if c[0] == "$p is not an acceptable sacrifice."]
    assert line == [("$p is not an acceptable sacrifice.", w.bread, None)]


# --- tell: a sleeper ------------------------------------------------------


def _asleep(w):
    w.mort.position = merc.POS_SLEEPING


def test_a_sleeper_cannot_hear_the_tell(w):
    _asleep(w)
    assert "\r\nShe can't hear you.\r\n" in _heard(w.d_watch, w.watch, "tell zeromort hello")


def test_tell_to_a_sleeper_passes_none_for_arg1(w, act_calls):
    _asleep(w)
    w.watch.interpret("tell zeromort hello")
    line = [c for c in act_calls if c[0] == "$E can't hear you."]
    assert line == [("$E can't hear you.", None, w.mort)]


# --- tell: quiet mode -----------------------------------------------------


def _quiet(w):
    w.mort.comm |= CommFlag.QUIET


def test_a_quiet_player_is_not_receiving_tells(w):
    _quiet(w)
    assert "\r\nShe is not receiving tells.\r\n" in _heard(w.d_watch, w.watch, "tell zeromort hello")


def test_tell_to_a_quiet_player_passes_none_for_arg1(w, act_calls):
    _quiet(w)
    w.watch.interpret("tell zeromort hello")
    line = [c for c in act_calls if c[0] == "$E is not receiving tells."]
    assert line == [("$E is not receiving tells.", None, w.mort)]


# --- damage: a death ------------------------------------------------------


def _kill(w):
    fight.damage(w.imp, w.mob, w.mob.hit + 20, merc.TYPE_UNDEFINED, merc.DAM_NONE, False)


def test_the_room_sees_the_rabbit_die(w):
    w.d_watch.send_buffer = ""
    _kill(w)
    assert "The rabbit is DEAD!!\r\n" in w.d_watch.send_buffer


def test_a_death_passes_none_for_both_args(w, act_calls):
    _kill(w)
    line = [c for c in act_calls if c[0] == "$n is DEAD!!"]
    assert line == [("$n is DEAD!!", None, None)]
