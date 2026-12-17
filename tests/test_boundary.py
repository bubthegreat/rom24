"""Error boundaries: swallow, report, and count failures."""

import pytest

from rom24 import boundary


class _Clock:
    def __init__(self):
        self.now = 0.0

    def __call__(self):
        return self.now


def test_guard_swallows_reports_and_flags(discord):
    with boundary.guard("npc_update", room=3001) as g:
        raise RuntimeError("spec_fun broke")
    assert g.failed is True
    [post] = discord.drain()
    assert "RuntimeError: spec_fun broke" in post
    assert "subsystem=npc_update" in post and "room=3001" in post


def test_guard_without_error_is_silent(discord):
    with boundary.guard("npc_update") as g:
        pass
    assert g.failed is False
    assert discord.drain() == []


def test_guard_lets_continue_work_inside_loops(discord):
    seen = []
    for i in range(3):
        with boundary.guard("loop"):
            if i == 0:
                continue
            if i == 1:
                raise ValueError("one")
            seen.append(i)
    assert seen == [2]


def test_guard_does_not_swallow_keyboard_interrupt():
    with pytest.raises(KeyboardInterrupt):
        with boundary.guard("loop"):
            raise KeyboardInterrupt


def test_guard_survives_a_failing_notifier(monkeypatch):
    def broken(exc, **context):
        raise OSError("notify down")

    monkeypatch.setattr(boundary.notify, "report_exception", broken)
    with boundary.guard("loop") as g:
        raise RuntimeError("x")
    assert g.failed is True


def test_guard_records_into_the_breaker():
    with boundary.guard("loop"):
        raise RuntimeError("x")
    assert len(boundary.breaker._times) == 1


def test_guard_with_trips_false_reports_but_does_not_record(discord):
    # One player's or one entity's failure must never count toward a halt.
    with boundary.guard("command", trips=False) as g:
        raise RuntimeError("one player's bug")
    assert g.failed is True
    [post] = discord.drain()
    assert "RuntimeError: one player's bug" in post
    assert len(boundary.breaker._times) == 0


def test_game_loop_failures_trip_the_breaker():
    for _ in range(boundary.HALT_ERRORS + 1):
        with boundary.guard("game_loop"):
            raise RuntimeError("hot loop")
    assert boundary.breaker.tripped is True


def test_breaker_trips_on_more_than_limit_inside_window():
    clock = _Clock()
    b = boundary.CircuitBreaker(limit=50, window=10.0, clock=clock)
    for _ in range(50):
        clock.now += 0.1
        assert b.record() is False
    clock.now += 0.1
    assert b.record() is True
    assert b.tripped is True


def test_breaker_ignores_errors_spread_over_time():
    clock = _Clock()
    b = boundary.CircuitBreaker(limit=50, window=10.0, clock=clock)
    for _ in range(500):
        clock.now += 1.0  # one error per second: never more than 11 in a window
        b.record()
    assert b.tripped is False


def test_describe_entity():
    class Mob:
        short_descr = "the cityguard"
        vnum = 3060

    class Pc:
        short_descr = ""
        name = "Bub"
        vnum = None

    assert boundary.describe(Mob()) == "the cityguard (vnum 3060)"
    assert boundary.describe(Pc()) == "Bub"
    assert boundary.describe(None) is None


def test_describe_never_raises():
    class Extracted:
        @property
        def short_descr(self):
            raise RuntimeError("gone")  # getattr() defaults only cover AttributeError

    assert boundary.describe(Extracted()) == "<Extracted>"
