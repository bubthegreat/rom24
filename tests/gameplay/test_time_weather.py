"""Tier 3: game clock and weather.

``weather_update`` was fully ported but never called from ``update_handler``
(the call site was commented out), so the game hour never advanced: day and
night stayed frozen and shop opening hours stuck at whatever the boot hour
was. These tests drive ``weather_update`` directly to pin its behavior
against stock ``update.c``.
"""
import pytest

from helpers import make_pc, _room, spawn_mob, run
from rom24 import handler_game, instance, merc, nanny, update


@pytest.fixture(autouse=True)
def _restore_clock_and_weather(monkeypatch):
    """weather_update moves the game clock and the weather. Put every field
    of time_info and weather_info back after each test."""
    for info in (handler_game.time_info, handler_game.weather_info):
        for field, value in vars(info).items():
            monkeypatch.setattr(info, field, value)


def _set_awake_outdoors(pc):
    """Make a descriptor look like a connected, playing client."""
    pc.desc.is_connected = lambda state: state is nanny.con_playing
    pc.position = merc.POS_STANDING


def test_dawn_message_to_awake_outdoor_player_only(monkeypatch, booted_world):
    outdoor_pc = make_pc(name="Outdoorsy", room_vnum=3005)  # The Temple Square
    indoor_pc = make_pc(name="Indoorsy", room_vnum=3700)  # mud school, ROOM_INDOORS

    _set_awake_outdoors(outdoor_pc)
    _set_awake_outdoors(indoor_pc)
    # Stock weather_update walks descriptor_list (update.c 590).
    monkeypatch.setattr(merc, "descriptor_list", [outdoor_pc.desc, indoor_pc.desc])

    monkeypatch.setattr(handler_game.time_info, "hour", 4)

    update.weather_update()

    assert handler_game.time_info.hour == 5
    assert "The day has begun." in "".join(outdoor_pc.captured)
    assert "The day has begun." not in "".join(indoor_pc.captured)


def test_dawn_message_excludes_a_sleeping_outdoor_player(monkeypatch, booted_world):
    """Task 10 brief item 1: stock update.c weather_update gates the
    message on `IS_OUTSIDE(ch) && IS_AWAKE(ch)`. A sleeping outdoor
    player is outdoors but not awake, so must not hear it."""
    awake_pc = make_pc(name="Wideawake", room_vnum=3005)  # The Temple Square
    sleeper = make_pc(name="Sleepyhead", room_vnum=3005)

    _set_awake_outdoors(awake_pc)
    _set_awake_outdoors(sleeper)
    sleeper.position = merc.POS_SLEEPING
    # Stock weather_update walks descriptor_list (update.c 590).
    monkeypatch.setattr(merc, "descriptor_list", [awake_pc.desc, sleeper.desc])

    monkeypatch.setattr(handler_game.time_info, "hour", 4)

    update.weather_update()

    assert "The day has begun." in "".join(awake_pc.captured)
    assert "The day has begun." not in "".join(sleeper.captured)


def test_hour_rolls_over_and_day_advances(monkeypatch, booted_world):
    monkeypatch.setattr(handler_game.time_info, "hour", 23)
    monkeypatch.setattr(handler_game.time_info, "day", 10)

    update.weather_update()

    assert handler_game.time_info.hour == 0
    assert handler_game.time_info.day == 11


def test_shopkeeper_respects_open_close_hours(monkeypatch, booted_world):
    # Keeper vnum 3006 (Midgaard reset 78) has open_hour=6, close_hour=22.
    room = _room(3049)
    spawn_mob(3006, room)
    pc = make_pc(name="Shopper", room_vnum=3049)

    monkeypatch.setattr(handler_game.time_info, "hour", 3)
    out = run(pc, "list")
    assert "closed" in out.lower(), "shop should refuse list outside open hours: %r" % out

    monkeypatch.setattr(handler_game.time_info, "hour", 10)
    out = run(pc, "list")
    assert "closed" not in out.lower(), "shop should accept list inside open hours: %r" % out


def test_update_handler_calls_weather_update(monkeypatch, booted_world, discord):
    """The actual root cause: the call site in update_handler was commented
    out, so the clock never advanced during real play even though
    weather_update() itself worked fine when called directly."""
    calls = []
    monkeypatch.setattr(update, "weather_update", lambda: calls.append(True))
    monkeypatch.setattr(update, "char_update", lambda: None)
    monkeypatch.setattr(update, "item_update", lambda: None)
    monkeypatch.setattr(update, "aggr_update", lambda: None)

    monkeypatch.setattr(update, "pulse_area", 999)
    monkeypatch.setattr(update, "pulse_npc", 999)
    monkeypatch.setattr(update, "pulse_violence", 999)
    monkeypatch.setattr(update, "pulse_point", 1)

    monkeypatch.setattr(update, "get_precise_time", lambda: 10_000)
    monkeypatch.setattr(update, "previous_pulse", 10_000 - merc.MILLISECONDS_PER_PULSE)

    update.update_handler()

    assert calls == [True], "update_handler never called weather_update"
    assert discord.drain() == []
