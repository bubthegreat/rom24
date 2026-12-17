"""Ctx.act still reaches handler_game.act (wave 7 Task 11).

Task 11 moved prog_context's handler_game import into Ctx.act, to break
the prog_context -> handler_game -> ... -> prog_triggers import cycle.
No area registers a prog today, so no sweep runs Ctx.act. These tests pin
that it still emits through handler_game.act, with the same arguments.
"""

from rom24 import handler_game, merc
from rom24.prog_context import Ctx


def _record(monkeypatch):
    calls = []
    monkeypatch.setattr(handler_game, "act", lambda *args: calls.append(args))
    return calls


def test_act_emits_from_the_mob_at_the_actor(monkeypatch):
    calls = _record(monkeypatch)
    mob, actor = object(), object()
    Ctx(mob=mob, actor=actor).act("$n nods at $N.")
    assert calls == [("$n nods at $N.", mob, None, actor, merc.TO_ROOM)]


def test_act_emits_from_the_actor_with_no_mob(monkeypatch):
    calls = _record(monkeypatch)
    actor, target = object(), object()
    Ctx(actor=actor).act("$n looks at $N.", target)
    assert calls == [("$n looks at $N.", actor, None, target, merc.TO_ROOM)]


def test_act_with_no_mob_and_no_actor_emits_nothing(monkeypatch):
    calls = _record(monkeypatch)
    Ctx().act("nobody")
    assert calls == []
