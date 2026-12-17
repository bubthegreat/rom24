"""Four commands pass None, not stock's 0, for act's or wiznet's NULL arg
(wave 7, Task 16a).

Stock passes 0 for a NULL pointer in each of these calls:
- do_recall (act_move.c 1414): `act("$n prays for transportation!", ch, 0, 0, TO_ROOM);`
- do_purge (act_wiz.c 2604): `act("$n disintegrates $N.", ch, 0, victim, TO_NOTVICT);`
- do_reply (act_comm.c 930): `act("$E can't hear you.", ch, 0, victim, TO_CHAR);`
- do_return (act_wiz.c 2272): `wiznet(buf, ch->desc->original, 0, WIZ_SWITCHES, ...);`

The port passed 0 too. act treats 0 and None alike for these formats:
each reads only $n, $N or $E, never the 0 arg ($p or $t). wiznet hands
its obj to act as arg1, and "$N returns from %s." reads no $p. So the
port now passes None, the type act's Phase 2 surface takes. The text
each player sees must not change.

These tests read the bytes a real TelnetClient would put on the wire.
"""

import time
from types import SimpleNamespace

import pytest
from helpers import make_pc, spawn_mob

from rom24 import handler_game, instance, merc
from tests.gameplay.wire import on_the_wire

RABBIT = 3709  # school.are "the rabbit": no spec_fun, no act triggers
SCHOOL = merc.ROOM_VNUM_SCHOOL  # mud school's entrance: recall works there


@pytest.fixture
def w(booted_world, monkeypatch):
    """An implementor, two mortals and a rabbit in mud school's entrance,
    each player on a real TelnetClient. A second implementor in the temple
    listens on wiznet."""
    imp = make_pc(name="Nullimp", level=60, room_vnum=SCHOOL)
    mort = make_pc(name="Nullmort", level=10, room_vnum=SCHOOL)
    watch = make_pc(name="Nullwatch", level=10, room_vnum=SCHOOL)
    wiz = make_pc(name="Nullwiz", level=60, room_vnum=merc.ROOM_VNUM_TEMPLE)
    mort.sex = merc.SEX_FEMALE
    monkeypatch.setattr(merc, "current_time", int(time.time()))
    mob = spawn_mob(RABBIT, imp.in_room)
    mob.name = "nullmob"
    mob.start_pos = mob.position
    try:
        with on_the_wire(monkeypatch, imp, mort, watch, wiz, first_fileno=71) as (d_imp, d_mort, d_watch, d_wiz):
            yield SimpleNamespace(
                imp=imp,
                mort=mort,
                watch=watch,
                wiz=wiz,
                d_imp=d_imp,
                d_mort=d_mort,
                d_watch=d_watch,
                d_wiz=d_wiz,
                mob=mob,
            )
    finally:
        if mob.instance_id in instance.characters:
            mob.extract(True)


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


@pytest.fixture
def wiznet_calls(monkeypatch):
    """Every wiznet call's (string, obj)."""
    calls = []
    real = handler_game.wiznet

    def spy(string, ch, obj, *rest, **kw):
        calls.append((string, obj))
        return real(string, ch, obj, *rest, **kw)

    monkeypatch.setattr(handler_game, "wiznet", spy)
    return calls


def _heard(d, who, command):
    d.send_buffer = ""
    who.interpret(command)
    return d.send_buffer


# --- recall ---------------------------------------------------------------


def test_the_room_sees_the_recaller_pray(w):
    assert "Nullmort prays for transportation!\r\n" in _heard(w.d_watch, w.mort, "recall")


def test_recall_passes_none_for_both_args(w, act_calls):
    w.mort.interpret("recall")
    pray = [c for c in act_calls if c[0] == "$n prays for transportation!"]
    assert pray == [("$n prays for transportation!", None, None)]


# --- purge ----------------------------------------------------------------


def test_the_room_sees_the_purge(w):
    assert "Nullimp disintegrates Nullmort.\r\n" in _heard(w.d_watch, w.imp, "purge nullmort")


def test_purge_passes_none_for_arg1(w, act_calls):
    w.imp.interpret("purge nullmort")
    line = [c for c in act_calls if c[0] == "$n disintegrates $N."]
    assert [(c[0], c[1]) for c in line] == [("$n disintegrates $N.", None)]


# --- reply ----------------------------------------------------------------


def _asleep(w):
    w.watch.reply = w.mort
    w.mort.position = merc.POS_SLEEPING


def test_a_sleeper_cannot_hear_the_reply(w):
    _asleep(w)
    assert "She can't hear you.\r\n" in _heard(w.d_watch, w.watch, "reply hello")


def test_reply_passes_none_for_arg1(w, act_calls):
    _asleep(w)
    w.watch.interpret("reply hello")
    line = [c for c in act_calls if c[0] == "$E can't hear you."]
    assert [(c[0], c[1]) for c in line] == [("$E can't hear you.", None)]


# --- return ---------------------------------------------------------------


def _switched(w):
    w.wiz.interpret("wiznet on")
    w.wiz.interpret("wiznet switches")
    w.imp.interpret("switch nullmob")
    assert w.mob.desc is w.d_imp


def test_wiznet_hears_the_return(w):
    _switched(w)
    assert "Nullimp returns from the rabbit.\r\n" in _heard(w.d_wiz, w.mob, "return")


def test_return_passes_none_for_wiznets_obj(w, wiznet_calls):
    _switched(w)
    w.mob.interpret("return")
    line = [c for c in wiznet_calls if c[0].startswith("$N returns from ")]
    assert line == [("$N returns from the rabbit.", None)]
