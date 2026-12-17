"""KBK's answers to the engine points that a review changed."""

from helpers import _room

from rom24 import handler_game, merc


def test_a_rooms_joined_affect_adds_its_time_past_20_hours(booted_world):
    """KBK handler.c affect_join_room 4169-4189 adds the two durations; only
    a character's affect_join (1754-1757) keeps an old time past 20 hours."""
    room = _room(merc.ROOM_VNUM_TEMPLE)
    try:
        room.affect_join(handler_game.AFFECT_DATA(type="zzfog", level=30, duration=30))
        room.affect_join(handler_game.AFFECT_DATA(type="zzfog", level=30, duration=10))
        assert [paf.duration for paf in room.affected] == [40]
    finally:
        room.affect_strip("zzfog")
