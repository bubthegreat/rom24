"""Divergences the music sweep found (parity wave 4, Task 17;
docs/superpowers/audits/2026-10-12-diff-music.md).

song_update walks object_list for the jukeboxes (music.c 99:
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


def test_the_global_song_reaches_a_sleeper_but_not_a_stunned_player(booted_world, discord, monkeypatch):
    """song_update sends each global line with act_new("$t", d->character,
    buf, NULL, TO_CHAR, POS_SLEEPING) (music.c 85-88): act_new skips a
    character below its min_pos (comm.c act_new), so a stunned player
    hears nothing, and a sleeping one hears the song. (Found by reading
    music.c; the sweep has no stunned listener.)"""
    from types import MethodType

    from rom24 import nanny

    monkeypatch.setattr(merc, "descriptor_list", [])
    monkeypatch.setattr(music, "channel_songs", [-1, 0] + [-1] * (music.MAX_GLOBAL - 1))

    class _Desc:
        def __init__(self, character):
            self.character = character
            self.original = None
            self.connected = MethodType(nanny.con_playing, self)

        def is_connected(self, state):
            return self.connected == MethodType(state, self)

        def send(self, text):
            self.character.captured.append(text)

    sleeper = make_pc(name="Dozer")
    sleeper.position = merc.POS_SLEEPING
    stunned = make_pc(name="Dazed")
    stunned.position = merc.POS_STUNNED
    for pc in (sleeper, stunned):
        pc.desc = _Desc(pc)
        merc.descriptor_list.append(pc.desc)
        pc.captured.clear()
    music.song_update()
    assert discord.drain() == []
    assert "Music: U2, Bullet the Blue Sky" in "".join(sleeper.captured)
    assert "Music:" not in "".join(stunned.captured)
