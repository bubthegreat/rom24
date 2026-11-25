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

from __future__ import annotations

import logging
import os
from typing import TYPE_CHECKING, cast

logger = logging.getLogger(__name__)

from rom24 import merc
from rom24 import settings
from rom24 import instance
from rom24 import handler_ch
from rom24 import handler_game

if TYPE_CHECKING:
    from collections.abc import Iterable

    from rom24.handler_room import Room
    from rom24.living import Descriptor, Living

MAX_SONGS = 20
MAX_LINES = 100
MAX_GLOBAL = 10


class Song:
    group: str
    name: str
    lyrics: list[str]

    def __init__(self, group: str = "", name: str = "", lyrics: list[str] | None = None) -> None:
        self.group = group
        self.name = name
        self.lyrics = lyrics if lyrics is not None else []

    @property
    def lines(self) -> int:
        return len(self.lyrics)


song_table: list[Song] = []
channel_songs: list[int] = [-1] * (MAX_GLOBAL + 1)


def _next_nonblank(lines: list[str], idx: int) -> tuple[str | None, int]:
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


def load_songs() -> None:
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

        lyrics: list[str] = []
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


def _global_song_update() -> None:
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

    # Each descriptor on the list went through comm.init_descriptor, which
    # sets the Descriptor fields. A playing descriptor's character is a
    # Living: nanny's CharDummy lasts only until the password.
    for d in cast("Iterable[Descriptor]", merc.descriptor_list):
        if not d.is_connected(nanny.con_playing):
            continue
        victim = cast("Living", handler_ch.CH(d))
        if victim.comm.is_set(merc.COMM_NOMUSIC) or victim.comm.is_set(merc.COMM_QUIET):
            continue
        # Stock music.c 94: act_new("$t", d->character, buf, NULL, TO_CHAR,
        # POS_SLEEPING), which skips a character below sleeping.
        handler_game.act("$t", cast("Living", d.character), buf, None, merc.TO_CHAR, merc.POS_SLEEPING)


def _jukebox_song_update() -> None:
    # Stock music.c 99 walks object_list, which create_object fills at its
    # head: the newest object first (instance.items reversed, as obj_update).
    for item in reversed(list(instance.items.values())):
        # The item-type test: a jukebox's value[0..4] are numbers (its line and its queued songs, stock music.c song_update).
        if item.item_type != merc.ITEM_JUKEBOX or cast("int", item.value[1]) < 0:
            continue

        # An index past the loaded songs ends the song, as >= MAX_SONGS does.
        if cast("int", item.value[1]) >= MAX_SONGS or cast("int", item.value[1]) >= len(song_table):
            item.value[1] = -1
            continue

        # Find which room to play in: the item's direct room, or its direct
        # carrier's room. A jukebox nested inside a container is skipped.
        env = item.environment
        if env is not None and getattr(env, "is_room", False):
            room = cast("Room", env)  # only a Room sets is_room
        elif env is not None and getattr(env, "is_living", False):
            room = env.in_room
            if room is None:
                continue
        else:
            continue

        song = song_table[cast("int", item.value[1])]
        anchor = instance.characters[room.people[0]] if room.people else None

        if cast("int", item.value[0]) < 0:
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

        if cast("int", item.value[0]) >= MAX_LINES or cast("int", item.value[0]) >= song.lines:
            item.value[0] = -1
            item.value[1] = item.value[2]
            item.value[2] = item.value[3]
            item.value[3] = item.value[4]
            item.value[4] = -1
            continue

        line = song.lyrics[cast("int", item.value[0])]
        item.value[0] += 1  # ty: ignore[unsupported-operator] a jukebox's value[0..4] are numbers (its line and its queued songs, stock music.c song_update); a name raises TypeError, as before (a cast cannot be the target of +=)

        if anchor:
            handler_game.act("$p bops: '%s'" % line, anchor, item, None, merc.TO_ALL)


def song_update() -> None:
    _global_song_update()
    _jukebox_song_update()
