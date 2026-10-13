"""Divergences the music sweep found (parity wave 4, Task 17;
docs/superpowers/audits/2026-10-12-diff-music.md).

song_update walks object_list for the jukeboxes (music.c 103:
``for (obj = object_list; ...)``), and create_object puts each new
object at the head of that list, so in one pass the newest jukebox
speaks first. The port walked instance.items oldest first.
"""

from helpers import _room, make_pc, spawn_item
from rom24 import merc, music

JUKEBOX_VNUM = 3200


def test_the_newest_jukebox_in_a_room_plays_first(booted_world, discord):
    pc = make_pc(name="Twojukes")
    room = _room(merc.ROOM_VNUM_SCHOOL)
    older = spawn_item(JUKEBOX_VNUM, room)
    newer = spawn_item(JUKEBOX_VNUM, room)
    try:
        # The older one is on song 1's first line, the newer one on song 0's.
        older.value[:] = [0, 1, -1, -1, -1]
        newer.value[:] = [0, 0, -1, -1, -1]
        pc.captured.clear()
        music.song_update()
        assert discord.drain() == []
        lines = [line for line in "".join(pc.captured).splitlines() if "bops" in line]
        assert lines == [
            "The juke bops: '%s'" % music.song_table[0].lyrics[0],
            "The juke bops: '%s'" % music.song_table[1].lyrics[0],
        ]
    finally:
        newer.extract()
        older.extract()
