"""Music: the jukebox, its queue, and the global channel (parity wave 4,
Task 17).

Stock music.c: do_play (218-350), load_songs (158-216, music.txt: 16
songs), and song_update (45-154), which runs every PULSE_MUSIC (merc.h
146: 24 passes). The jukebox in the stock world is Midgaard's object 3200
("the juke"); db.c create_object (1906-1909) sets a new jukebox's five
values to -1, so it starts idle.

Players: the imp (Harnessimp) and Bopper (level 5) at the Temple of
Mota (3001), where the imp loads the jukebox; Listener, Muted (`music`
off: COMM_NOMUSIC) and Hushed (`quiet`) stay in mud school (3700).

Sections:

- no jukebox: "Play what?", "You see nothing to play.";
- the new jukebox: `play list` (two columns), `play list artist`, an
  artist filter, a name filter after the skipped word; a first play
  ("Coming right up.") and "$p starts playing";
- the imp empties the queue (`set obj juke v1 -1` ... `v4 -1`): "That
  song isn't available.", four plays ("Coming right up."), "full up";
  "$p starts playing <group>, <song>.", the lines, and the queue moving
  on when the imp ends a song (`set obj juke v0 99`: past its last
  line);
- the jukebox carried (`set obj juke wear 1`, then `get juke`): it plays
  in its carrier's room, and follows Bopper north; in a bag it plays
  nowhere (song_update's room test);
- two jukeboxes in one room: the order of their lines (song_update
  walks object_list, newest object first: 99);
- the global channel: the imp's `play loud` (ten songs fill
  channel_songs), "Music: <group>, <song>" and "Music: '<line>'" to
  everyone but Muted and Hushed; a full queue; Bopper's `play loud` (the
  port's "Only immortals can play music to the whole realm.": ruling
  "`play loud` is immortal-only"), and the lines across the end of a
  song.

Each section reseeds and ends with an rngcheck.
"""

from __future__ import annotations

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from tools.difftest.scenario import Session

SEED = 174000
IMP = "Harnessimp"
BOPPER = "Bopper"
LISTENER = "Listener"
MUTED = "Muted"
HUSHED = "Hushed"
TEMPLE = 3001
JUKEBOX = 3200
BAG = 3032
MUSIC = 24  # PULSE_MUSIC


def _idle(s: Session, juke: str = "juke") -> None:
    """The imp empties the jukebox's queue (do_oset "v0" ... "v4")."""
    for slot in range(5):
        s.cmd(IMP, "set obj %s v%d -1" % (juke, slot))


def section_none(s: Session) -> None:
    """play with no jukebox in the room."""
    s.seed(SEED + 1)
    for line in ("play", "play list", "play bullet", "play loud bullet"):
        s.cmd(BOPPER, line)
    s.rngcheck()


def section_new_jukebox(s: Session) -> None:
    """A new jukebox: play list and its filters, then the first play."""
    s.seed(SEED + 2)
    s.cmd(IMP, "load obj %d" % JUKEBOX)
    s.cmd(IMP, "stat obj juke")
    for line in (
        "look",
        "play list",
        "play list artist",
        "play list artist frank",
        "play list x c",
        "play list bullet",
        "play bullet",
    ):
        s.cmd(BOPPER, line)
    s.step(MUSIC * 3)
    s.cmd(IMP, "stat obj juke")
    s.rngcheck()


def section_queue(s: Session) -> None:
    """The jukebox queue: unknown and known songs, a full queue, and the queue moving on when a song ends."""
    s.seed(SEED + 3)
    _idle(s)
    s.step(MUSIC * 2)
    for line in ("play nosuchsong", "play bul", "play camarillo", "play c", "play b", "play bullet"):
        s.cmd(BOPPER, line)
    s.cmd(IMP, "stat obj juke")
    s.step(MUSIC * 4)
    s.cmd(IMP, "set obj juke v0 99")  # past the song's last line: the queue moves on
    s.step(MUSIC * 3)
    s.cmd(IMP, "stat obj juke")
    s.cmd(IMP, "set obj juke v0 99")
    s.step(MUSIC * 3)
    s.cmd(BOPPER, "play bullet")
    s.cmd(IMP, "stat obj juke")
    s.rngcheck()


def section_carried(s: Session) -> None:
    """A jukebox that a player carries, moves, and puts in a bag."""
    s.seed(SEED + 4)
    s.cmd(IMP, "set obj juke wear 1")  # ITEM_TAKE
    s.cmd(BOPPER, "get juke")
    s.step(MUSIC * 2)
    s.cmd(BOPPER, "north")
    s.wait_out(BOPPER)
    s.step(MUSIC * 2)
    s.cmd(BOPPER, "south")
    s.wait_out(BOPPER)
    s.cmd(IMP, "load obj %d" % BAG)
    s.cmd(IMP, "give bag %s" % BOPPER)
    s.cmd(BOPPER, "put juke bag")
    s.step(MUSIC * 3)
    s.cmd(BOPPER, "get juke bag")
    s.cmd(BOPPER, "drop juke")
    s.step(MUSIC * 2)
    s.rngcheck()


def section_two(s: Session) -> None:
    """Two jukeboxes in a room: play finds the newest first, and each queue runs on its own."""
    s.seed(SEED + 5)
    s.cmd(IMP, "load obj %d" % JUKEBOX)  # the second one, idle; do_play finds it first (room contents, newest first)
    s.cmd(BOPPER, "play camarillo")
    s.step(MUSIC * 4)
    s.cmd(IMP, "stat obj juke")
    s.cmd(IMP, "stat obj 2.juke")
    _idle(s, "juke")
    _idle(s, "2.juke")
    s.rngcheck()


def section_global(s: Session) -> None:
    """The global channel: play loud, with a player who has music off and one who has quiet on, until the queue is full."""
    s.seed(SEED + 6)
    s.cmd(MUTED, "music")
    s.cmd(HUSHED, "quiet")
    s.cmd(IMP, "play loud bullet")
    s.step(MUSIC * 3)
    for _ in range(9):
        s.cmd(IMP, "play loud c")
    s.cmd(IMP, "play loud bullet")  # channel_songs[MAX_GLOBAL] is taken
    s.cmd(BOPPER, "play loud bullet")
    s.cmd(BOPPER, "play loud")
    s.step(MUSIC * 4)
    s.cmd(LISTENER, "channels")
    s.cmd(MUTED, "channels")
    s.rngcheck()
    # Past the end of the first song (28 lines): the next one starts.
    s.seed(SEED + 7)
    for _ in range(8):
        s.step(MUSIC * 4)
        s.rngcheck()


def steps(s: Session) -> None:
    """Make the imp and the players, then run each music section."""
    s.make_imp(IMP)
    for who in (BOPPER, LISTENER, MUTED, HUSHED):
        s.login(who)
    s.seed(SEED)
    for who in (IMP, BOPPER, LISTENER, MUTED, HUSHED):
        s.cmd(who, "scroll 0")
    s.cmd(IMP, "advance %s 5" % BOPPER)
    s.cmd(IMP, "goto %d" % TEMPLE)
    s.cmd(IMP, "transfer %s %d" % (BOPPER, TEMPLE))
    s.rngcheck()
    section_none(s)
    section_new_jukebox(s)
    section_queue(s)
    section_carried(s)
    section_two(s)
    section_global(s)
