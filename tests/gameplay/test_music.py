"""Wave 2 Task 14: jukebox and music (stock music.c).

song_update runs every PULSE_MUSIC from update_handler and advances two
separate queues sharing the same song_table: the global channel queue
(music.channel_songs) and each jukebox's own queue (item.value).

Owner decision (overrides stock): ``play loud`` is gated to immortals
(LEVEL_IMMORTAL). A mortal gets "Only immortals can play music to the whole
realm.".

Every test that spawns a jukebox into the shared school room extracts it
afterwards: ``do_play`` picks the *first* jukebox it finds in the room, so a
stale one left behind by an earlier test would shadow the one a later test
just spawned.
"""
from helpers import _room, make_pc, run, spawn_item

from rom24 import merc, music, update
from rom24.flags import CommFlag

JUKEBOX_VNUM = 3200
ROOM_VNUM = merc.ROOM_VNUM_SCHOOL


def test_load_songs_reads_sixteen_songs():
    music.load_songs()
    assert len(music.song_table) == 16
    song0 = music.song_table[0]
    assert song0.group == "U2"
    assert song0.name == "Bullet the Blue Sky"
    for song in music.song_table:
        for lyric in song.lyrics:
            assert lyric != "", "a lyric line must not be blank"
            assert lyric == lyric.lstrip(), "a lyric line must not have leading spaces"


def test_play_with_no_jukebox_in_room(booted_world):
    pc = make_pc(name="Tuneless")
    out = run(pc, "play bullet")
    assert "You see nothing to play." in out


def test_play_with_no_argument(booted_world):
    pc = make_pc(name="Quiet")
    room = _room(ROOM_VNUM)
    juke = spawn_item(JUKEBOX_VNUM, room)
    try:
        out = run(pc, "play")
        assert "Play what?" in out
    finally:
        juke.extract()


def test_play_list_shows_songs_in_two_columns(booted_world):
    pc = make_pc(name="Lister")
    room = _room(ROOM_VNUM)
    juke = spawn_item(JUKEBOX_VNUM, room)
    try:
        out = run(pc, "play list")
        assert "has the following songs available" in out
        assert "Bullet the Blue Sky" in out
        assert "With or Without You" in out
        # Two columns: strictly fewer printed lines than songs.
        assert out.count("\n") < 16
    finally:
        juke.extract()


def test_examine_juke_no_longer_crashes(booted_world):
    pc = make_pc(name="Examiner")
    room = _room(ROOM_VNUM)
    juke = spawn_item(JUKEBOX_VNUM, room)
    try:
        out = run(pc, "examine juke")
        assert "has the following songs available" in out
    finally:
        juke.extract()


def test_play_song_queues_and_song_update_announces_then_bops(booted_world, discord):
    pc = make_pc(name="Dancer")
    room = _room(ROOM_VNUM)
    juke = spawn_item(JUKEBOX_VNUM, room)
    try:
        out = run(pc, "play bullet")
        assert "Coming right up." in out
        assert juke.value[1] == 0  # song index 0 == Bullet the Blue Sky
        assert juke.value[0] == -1

        music.song_update()
        assert discord.drain() == []
        announce = "".join(pc.captured)
        assert "starts playing U2, Bullet the Blue Sky." in announce
        assert juke.value[0] == 0

        pc.captured.clear()
        music.song_update()
        assert discord.drain() == []
        bops = "".join(pc.captured)
        assert "bops: 'In the howling wind comes a stinging rain'" in bops
        assert juke.value[0] == 1
    finally:
        juke.extract()


def test_local_jukebox_queue_full_after_four_songs(booted_world):
    pc = make_pc(name="Queuer")
    room = _room(ROOM_VNUM)
    juke = spawn_item(JUKEBOX_VNUM, room)
    try:
        for prefix in ("bullet", "camarillo", "comfortably", "empire"):
            out = run(pc, "play " + prefix)
            assert "Coming right up." in out

        out = run(pc, "play imagine")
        assert "The jukebox is full up right now." in out
    finally:
        juke.extract()


def test_play_loud_refused_to_a_mortal(booted_world):
    pc = make_pc(name="Mortal", level=10)
    room = _room(ROOM_VNUM)
    juke = spawn_item(JUKEBOX_VNUM, room)
    try:
        out = run(pc, "play loud bullet")
        assert "Only immortals can play music to the whole realm." in out
        assert music.channel_songs[1] == -1, "the mortal's song must not have been queued"
    finally:
        juke.extract()


def test_play_loud_succeeds_for_an_immortal_and_broadcasts(booted_world, discord, monkeypatch):
    monkeypatch.setattr(merc, "descriptor_list", [])
    immortal = make_pc(name="Deity", level=60)
    room = _room(ROOM_VNUM)
    juke = spawn_item(JUKEBOX_VNUM, room)

    listener = make_pc(name="Listener")
    quiet_listener = make_pc(name="Hush")
    quiet_listener.comm |= CommFlag.QUIET
    nomusic_listener = make_pc(name="Earplugs")
    nomusic_listener.comm |= CommFlag.NOMUSIC

    from types import MethodType

    from rom24 import nanny

    class _ListenerDesc:
        def __init__(self, character):
            self.character = character
            self.original = None
            self.connected = MethodType(nanny.con_playing, self)

        def is_connected(self, state):
            return self.connected == MethodType(state, self)

        def send(self, text):
            self.character.captured.append(text)

    try:
        for listener_pc in (listener, quiet_listener, nomusic_listener):
            listener_pc.desc = _ListenerDesc(listener_pc)
            merc.descriptor_list.append(listener_pc.desc)

        out = run(immortal, "play loud bullet")
        assert "Coming right up." in out
        assert music.channel_songs[1] == 0

        music.song_update()
        assert discord.drain() == []

        assert "Music: U2, Bullet the Blue Sky" in "".join(listener.captured)
        assert "Music:" not in "".join(quiet_listener.captured)
        assert "Music:" not in "".join(nomusic_listener.captured)
    finally:
        juke.extract()


def test_global_queue_full_after_ten_songs(booted_world, monkeypatch):
    monkeypatch.setattr(merc, "descriptor_list", [])
    immortal = make_pc(name="Overlord", level=60)
    room = _room(ROOM_VNUM)
    juke = spawn_item(JUKEBOX_VNUM, room)
    try:
        prefixes = [s.name for s in music.song_table[:10]]
        for name in prefixes:
            out = run(immortal, "play loud " + name)
            assert "Coming right up." in out

        out = run(immortal, "play loud " + music.song_table[10].name)
        assert "The jukebox is full up right now." in out
    finally:
        juke.extract()


def test_update_handler_runs_the_real_song_update_through_its_guard(
    monkeypatch, booted_world, discord
):
    """Task 10 carry-in 6: drive the REAL music.song_update() (not a
    mock) through update.update_handler's own
    ``with boundary.guard("song_update"): music.song_update()``, with a
    real jukebox and the real global channel-song state, and assert both
    the in-game output and that nothing reached discord (no crash)."""
    monkeypatch.setattr(update, "weather_update", lambda: None)
    monkeypatch.setattr(update, "char_update", lambda: None)
    monkeypatch.setattr(update, "item_update", lambda: None)
    monkeypatch.setattr(update, "aggr_update", lambda: None)
    monkeypatch.setattr(update, "npc_update", lambda: None)
    monkeypatch.setattr(merc, "descriptor_list", [])

    pc = make_pc(name="Realguardlistener")
    room = _room(ROOM_VNUM)
    juke = spawn_item(JUKEBOX_VNUM, room)
    try:
        out = run(pc, "play bullet")
        assert "Coming right up." in out
        assert juke.value[1] == 0  # song index 0 == Bullet the Blue Sky
        assert juke.value[0] == -1

        monkeypatch.setattr(update, "pulse_area", 999)
        monkeypatch.setattr(update, "pulse_npc", 999)
        monkeypatch.setattr(update, "pulse_violence", 999)
        monkeypatch.setattr(update, "pulse_point", 999)
        monkeypatch.setattr(update, "pulse_music", 1)
        monkeypatch.setattr(update, "get_precise_time", lambda: 10_000)
        monkeypatch.setattr(
            update, "previous_pulse", 10_000 - merc.MILLISECONDS_PER_PULSE
        )

        update.update_handler()

        assert discord.drain() == []
        announce = "".join(pc.captured)
        assert "starts playing U2, Bullet the Blue Sky." in announce
        assert juke.value[0] == 0
    finally:
        juke.extract()


def test_update_handler_drives_song_update_every_pulse(monkeypatch, booted_world, discord):
    calls = []
    monkeypatch.setattr(music, "song_update", lambda: calls.append(True))
    monkeypatch.setattr(update, "weather_update", lambda: None)
    monkeypatch.setattr(update, "char_update", lambda: None)
    monkeypatch.setattr(update, "item_update", lambda: None)
    monkeypatch.setattr(update, "aggr_update", lambda: None)
    monkeypatch.setattr(update, "npc_update", lambda: None)

    monkeypatch.setattr(update, "pulse_area", 999)
    monkeypatch.setattr(update, "pulse_npc", 999)
    monkeypatch.setattr(update, "pulse_violence", 999)
    monkeypatch.setattr(update, "pulse_point", 999)
    monkeypatch.setattr(update, "pulse_music", 1)

    monkeypatch.setattr(update, "get_precise_time", lambda: 10_000)
    monkeypatch.setattr(update, "previous_pulse", 10_000 - merc.MILLISECONDS_PER_PULSE)

    update.update_handler()

    assert calls == [True]
    assert discord.drain() == []


# --- Final fix wave: a song index past the loaded songs ends the song. -------
# Stock's song_table is a fixed MAX_SONGS array; the port's holds only the
# loaded songs, so an index from len(song_table) up to MAX_SONGS raised
# IndexError on every music pulse. It is now treated like >= MAX_SONGS:
# the index goes to -1 and the song just ends.


def test_jukebox_song_past_the_loaded_songs_just_ends(booted_world, discord):
    assert len(music.song_table) < music.MAX_SONGS
    room = _room(ROOM_VNUM)
    juke = spawn_item(JUKEBOX_VNUM, room)
    try:
        juke.value[0] = -1
        juke.value[1] = len(music.song_table)

        music.song_update()

        assert juke.value[1] == -1
        assert discord.drain() == []
    finally:
        juke.extract()


def test_global_song_past_the_loaded_songs_just_ends(booted_world, monkeypatch, discord):
    assert len(music.song_table) < music.MAX_SONGS
    queue = [-1] * (music.MAX_GLOBAL + 1)
    queue[1] = len(music.song_table)
    monkeypatch.setattr(music, "channel_songs", queue)

    music.song_update()

    assert music.channel_songs[1] == -1
    assert discord.drain() == []
