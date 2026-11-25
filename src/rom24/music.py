"""Jukebox and music: stock music.c.

Two separate queues share the same song table (``song_table``, loaded from
``music.txt`` by ``load_songs``):

- the global channel queue, ``channel_songs`` (11 ints: index 0 is the
  current line, indices 1-10 are the queue of up to 10 songs);
- each jukebox's own queue, held in the item's own ``value`` list (index 0
  is the current line, indices 1-4 are the queue of up to 4 songs).

``song_update`` runs every ``merc.PULSE_MUSIC`` from ``update.update_handler``
and advances both.
"""
import logging
import os

logger = logging.getLogger(__name__)

from rom24 import merc
from rom24 import settings
from rom24 import instance
from rom24 import handler_ch
from rom24 import handler_game

MAX_SONGS = 20
MAX_LINES = 100
MAX_GLOBAL = 10


class Song:
    def __init__(self, group="", name="", lyrics=None):
        self.group = group
        self.name = name
        self.lyrics = lyrics if lyrics is not None else []

    @property
    def lines(self):
        return len(self.lyrics)


song_table = []
channel_songs = [-1] * (MAX_GLOBAL + 1)


def _next_nonblank(lines, idx):
    """Return (raw_line, next_idx) for the next non-blank physical line, or
    (None, idx) at end of file. Mirrors fread_letter skipping whitespace and
    blank lines while looking for the next token."""
    n = len(lines)
    while idx < n:
        raw = lines[idx]
        idx += 1
        if raw.strip() == "":
            continue
        return raw, idx
    return None, idx


def load_songs():
    """Parse settings.LEGACY_AREA_DIR/music.txt into song_table, and reset
    channel_songs. A missing file logs a bug and leaves the table empty."""
    global song_table, channel_songs

    song_table = []
    channel_songs = [-1] * (MAX_GLOBAL + 1)

    path = os.path.join(settings.LEGACY_AREA_DIR, "music.txt")
    try:
        with open(path, "r") as fp:
            text = fp.read()
    except OSError:
        logger.error("BUG: Couldn't open music file, no songs available.")
        return

    lines = text.splitlines()
    idx = 0
    count = 0

    while count < MAX_SONGS:
        raw, idx = _next_nonblank(lines, idx)
        if raw is None:
            break
        first = raw.lstrip()
        if first.startswith("#"):
            break

        group = first.split("~", 1)[0]

        name_raw, idx = _next_nonblank(lines, idx)
        if name_raw is None:
            break
        name = name_raw.lstrip().split("~", 1)[0]

        lyrics = []
        while True:
            lyric_raw, idx = _next_nonblank(lines, idx)
            if lyric_raw is None:
                break
            candidate = lyric_raw.lstrip()
            if candidate.startswith("~"):
                break
            if len(lyrics) >= MAX_LINES:
                logger.error(
                    "BUG: Too many lines in a song -- limit is  %d.", MAX_LINES
                )
                break
            lyrics.append(candidate)

        song_table.append(Song(group=group, name=name, lyrics=lyrics))
        count += 1


def _global_song_update():
    global channel_songs

    # Stock's song_table is a fixed MAX_SONGS array; the port's holds only
    # the loaded songs. An index past them ends the song, like one past
    # MAX_SONGS does in stock.
    if channel_songs[1] >= MAX_SONGS or channel_songs[1] >= len(song_table):
        channel_songs[1] = -1

    if channel_songs[1] <= -1:
        return

    song = song_table[channel_songs[1]]
    if channel_songs[0] >= MAX_LINES or channel_songs[0] >= song.lines:
        channel_songs[0] = -1
        for i in range(1, MAX_GLOBAL):
            channel_songs[i] = channel_songs[i + 1]
        channel_songs[MAX_GLOBAL] = -1
        return

    if channel_songs[0] < 0:
        buf = "Music: %s, %s" % (song.group, song.name)
        channel_songs[0] = 0
    else:
        buf = "Music: '%s'" % song.lyrics[channel_songs[0]]
        channel_songs[0] += 1

    from rom24 import nanny  # local: nanny imports update, which imports this module

    for d in merc.descriptor_list:
        if not d.is_connected(nanny.con_playing):
            continue
        victim = handler_ch.CH(d)
        if victim.comm.is_set(merc.COMM_NOMUSIC) or victim.comm.is_set(merc.COMM_QUIET):  # ty: ignore[missing-union-attribute] a playing descriptor (con_playing, checked above) has a character; a None raises AttributeError, as before
            continue
        # Stock music.c 94: act_new("$t", d->character, buf, NULL, TO_CHAR,
        # POS_SLEEPING), which skips a character below sleeping.
        handler_game.act("$t", d.character, buf, None, merc.TO_CHAR, merc.POS_SLEEPING)


def _jukebox_song_update():
    # Stock music.c 99 walks object_list, which create_object fills at its
    # head: the newest object first (instance.items reversed, as obj_update).
    for item in reversed(list(instance.items.values())):
        if item.item_type != merc.ITEM_JUKEBOX or item.value[1] < 0:  # ty: ignore[unsupported-operator] a jukebox's value[0..4] are numbers (its line and its queued songs, stock music.c song_update); a name raises TypeError, as before
            continue

        # An index past the loaded songs ends the song, as >= MAX_SONGS does.
        if item.value[1] >= MAX_SONGS or item.value[1] >= len(song_table):  # ty: ignore[unsupported-operator] a jukebox's value[0..4] are numbers (its line and its queued songs, stock music.c song_update); a name raises TypeError, as before
            item.value[1] = -1
            continue

        # Find which room to play in: the item's direct room, or its direct
        # carrier's room. A jukebox nested inside a container is skipped.
        env = item.environment
        if env is not None and getattr(env, "is_room", False):
            room = env
        elif env is not None and getattr(env, "is_living", False):
            room = env.in_room
            if room is None:
                continue
        else:
            continue

        song = song_table[item.value[1]]
        anchor = instance.characters[room.people[0]] if room.people else None  # ty: ignore[missing-union-attribute] room is a Room here: only a Room sets is_room, and in_room gives a Room (the tests above)

        if item.value[0] < 0:  # ty: ignore[unsupported-operator] a jukebox's value[0..4] are numbers (its line and its queued songs, stock music.c song_update); a name raises TypeError, as before
            if anchor:
                handler_game.act(
                    "$p starts playing %s, %s." % (song.group, song.name),
                    anchor,
                    item,
                    None,
                    merc.TO_ALL,
                )
            item.value[0] = 0
            continue

        if item.value[0] >= MAX_LINES or item.value[0] >= song.lines:  # ty: ignore[unsupported-operator] a jukebox's value[0..4] are numbers (its line and its queued songs, stock music.c song_update); a name raises TypeError, as before
            item.value[0] = -1
            item.value[1] = item.value[2]
            item.value[2] = item.value[3]
            item.value[3] = item.value[4]
            item.value[4] = -1
            continue

        line = song.lyrics[item.value[0]]
        item.value[0] += 1  # ty: ignore[unsupported-operator] a jukebox's value[0..4] are numbers (its line and its queued songs, stock music.c song_update); a name raises TypeError, as before

        if anchor:
            handler_game.act("$p bops: '%s'" % line, anchor, item, None, merc.TO_ALL)


def song_update():
    _global_song_update()
    _jukebox_song_update()
