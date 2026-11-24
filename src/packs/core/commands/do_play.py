import logging

logger = logging.getLogger(__name__)

from rom24 import comm
from rom24 import merc
from rom24 import game_utils
from rom24 import instance
from rom24 import music
from rom24 import api
from rom24.miniboa import terminal


def _find_juke(ch):
    for item_id in ch.in_room.items:
        item = instance.items[item_id]
        if item.item_type == merc.ITEM_JUKEBOX and ch.can_see_item(item):
            return item
    return None


def _do_list(ch, juke, remainder):
    # Stock: pop one more word; "artist" switches mode, anything else is
    # discarded and only what follows it is used as a filter (a stock quirk,
    # kept for parity).
    remainder, word = game_utils.read_word(remainder)
    artist = word == "artist"
    match = remainder != ""

    # Stock music.c 260-262: the short description as typed, then
    # capitalize(buf): every letter lowered, the first raised, ASCII
    # letters only (db.c 3241-3251; game_utils.capitalize).
    header = "%s has the following songs available:\n" % terminal.as_typed(juke.short_descr)
    # Stock builds the list in a BUFFER (music.c 250), one add a piece.
    out = game_utils.Buffer()
    out.add(game_utils.capitalize(header))
    if artist:
        for song in music.song_table:
            if not match or song.group.lower().startswith(remainder.lower()):
                out.add("%-39s %-39s\n" % (song.group, song.name))
    else:
        col = 0
        for song in music.song_table:
            if not match or song.name.lower().startswith(remainder.lower()):
                out.add("%-35s " % song.name)
                col += 1
                if col % 2 == 0:
                    out.add("\n")
        if col % 2 != 0:
            out.add("\n")
    comm.page_to_char(out.string, ch)


def do_play(ctx):
    ch = ctx.ch
    raw = ctx.arg

    if not raw:
        ch.send("Play what?\n")
        return

    remainder, word = game_utils.read_word(raw)

    juke = _find_juke(ch)
    if juke is None:
        ch.send("You see nothing to play.\n")
        return

    if word == "list":
        _do_list(ch, juke, remainder)
        return

    is_global = False
    working = raw
    if word == "loud":
        if not ch.is_immortal():
            ch.send("Only immortals can play music to the whole realm.\n")
            return
        working = remainder
        is_global = True

    if not working:
        ch.send("Play what?\n")
        return

    if is_global:
        full = music.channel_songs[music.MAX_GLOBAL] > -1
    else:
        full = juke.value[4] > -1
    if full:
        ch.send("The jukebox is full up right now.\n")
        return

    song_index = None
    for i, song in enumerate(music.song_table):
        if song.name.lower().startswith(working.lower()):
            song_index = i
            break

    if song_index is None:
        ch.send("That song isn't available.\n")
        return

    ch.send("Coming right up.\n")

    if is_global:
        for i in range(1, music.MAX_GLOBAL + 1):
            if music.channel_songs[i] < 0:
                if i == 1:
                    music.channel_songs[0] = -1
                music.channel_songs[i] = song_index
                break
    else:
        for i in range(1, 5):
            if juke.value[i] < 0:
                if i == 1:
                    juke.value[0] = -1
                juke.value[i] = song_index
                break


api.register("play", do_play, pos=merc.POS_RESTING, level=0, log=merc.LOG_NORMAL, show=1)
