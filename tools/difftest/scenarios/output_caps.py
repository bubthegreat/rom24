"""The two output limits, side by side (parity wave 6, Task 1d).

Stock has two output limits, and the port now has both:

- the 16384-character BUFFER (recycle.c add_buf 589-615, get_size
  509-520; wave 6 Task 1b): a piece is kept while the text so far, the
  piece and the closing NUL fit under 16384 characters. The first piece
  that does not fit is dropped, bug() logs "buffer overflow past size
  <n>" once, and every later piece is dropped too. The cut list is still
  shown, and the link stays open.
- the 32000-byte output close (comm.c write_to_buffer 1478-1494; wave 6
  Task 1): when the pending output and the new text would reach 32000
  characters, bug() logs "Buffer overflow. Closing." and close_socket
  closes the link, so the room hears "$n has lost $s link." (comm.c 992).

Players: the imp (Harnessimp) in mud school's entrance (3700,
ROOM_NO_MOB, indoors), and Witness, Afker and Stuckimp, who go one room
north (3757). The imp advances Stuckimp to 58, so it has mwhere, load,
string, clone and set.

Section A, the cut. Each list passes 16384 characters. Both servers must
cut it at the same add and keep the link. After each list, s.logs checks
that each server logged one "buffer overflow past size 16384".

1. mwhere (act_wiz.c do_mwhere 1967-1991) at scroll 0: the imp loads 225
   copies of Conan the Librarian (newthalos.are 9546: sentinel, no
   spec_fun, no reset; no other name in the world starts with "conan").
   Each line is one add of 74 characters, so 221 lines fit and the 222nd
   is the first piece dropped. Then the imp says a line: the link is open.
2. look in (act_info.c do_look 1095-1108, show_list_to_char 146-229) at
   scroll 0: a bag holds 129 breads that share one 126-character short
   description (string, then clone), and combine is off, so each object
   adds its text and then "\\n\\r". 127 lines of 128 characters fit, and
   the 128th text fits, but its "\\n\\r" does not: the cut falls inside a
   line.
3. The tell replay buffer at scroll 0: a tell to an AFK player goes into
   pcdata->buffer (act_comm.c do_tell 876-890); replay pages it and
   clears it (do_replay 250-266). Witness sends 67 tells of 252
   characters each; 65 fit. A second replay finds none.
4. The same at a normal scroll setting: `scroll 24`, which gives the 22
   lines a new character starts with (do_scroll keeps lines - 2, act_info.c
   582; PAGELEN, merc.h 121). The cut list is paged, and its cut is on the
   third page. The port keeps even pages (Global Constraints: "Paged text
   keeps even pages (backlog item 27)."), so pages 2 and 3 differ by
   hunks that the allowlist names.

Section B, the close, with a stuck reader.

- Stuckimp sets scroll 0, turns combine off, and builds a box of 77
  breads that share one 201-character short description, and drops it in
  3757. Reading as
  usual, it runs the two commands below, and the scenario checks their
  lengths in stock's text. Then it quits.
- It logs in again with a small SO_RCVBUF, and the session stops reading
  it (s.stall). Each pass it sends one of two commands, in turn: "mwhere
  conan" (16354 characters: the cut list) and "look in box" (15645
  characters: "A box holds:" and 77 lines of 203). Once a server's send
  buffer is full, the socket leaves the pass's out_set, so process_output
  does not run and adds no prompt (comm.c 788-800), and the pending
  output grows by one text a pass. Two texts in a row make exactly 31999
  characters, which stock keeps (31999 < 32000). The third text reaches
  32000, and stock closes the link. Witness and Afker, in the room, must
  hear "Stuckimp has lost his link." at the same pass on both servers. A
  close at 31999 would come one pass early.
- s.unstall reads the stuck connection to its end: both servers must have
  closed it. s.logs checks one "Buffer overflow. Closing." on each.
- Witness looks, and Stuckimp logs in again ("Reconnecting.").

Each section starts with its own seed and ends with an rngcheck.
"""

from __future__ import annotations

from typing import TYPE_CHECKING

from tools.difftest.normalize import BARE_LF
from tools.difftest.scenario import ScenarioError

if TYPE_CHECKING:
    from collections.abc import Iterable

    from tools.difftest.report import StepRecord
    from tools.difftest.scenario import Session

SEED = 360000
IMP = "Harnessimp"
WATCHER = "Witness"
AFKER = "Afker"
STUCK = "Stuckimp"
STUCK_LEVEL = 58  # SUPREME: mwhere (IM), load (L4), string and clone (L5), set (L2): interp.c 298-344

SCHOOL = 3700  # school.are "Entrance to Mud School": ROOM_NO_MOB, indoors; a new character starts here
SCHOOL_NAME = "Entrance to Mud School"
BREAD = 3011  # midgaard.are "a bread": food, no extra flags, takeable
BAG = 3032  # midgaard.are "a bag": holds 500 weight, items under 50
BOX = 3033  # midgaard.are "a box": holds 100 weight, items under 50

BUF_LIMIT = 16384  # recycle.c buf_size[]'s last size
OUTPUT_CAP = 32000  # comm.c write_to_buffer 1485
PAGELEN = 22  # merc.h 121: the lines a page a new character starts with (recycle.c new_char 322)
SCROLL_NORMAL = PAGELEN + 2  # do_scroll keeps lines - 2 (act_info.c 582), so `scroll 24` gives 22

OVERFLOW_LOG = r"buffer overflow past size \d+"  # recycle.c add_buf 611
CLOSE_LOG = r"Buffer overflow\. Closing\."  # comm.c write_to_buffer 1487
STILL_OPEN = "The link is still open."

# Section A.1
CONAN = 9546
CONAN_SHORT = "Conan the Librarian"
CONANS = 225
MWHERE = "mwhere conan"

# Section A.2
CUT_NAME = "zzcut"
CUT_OBJECTS = 129
LOOK_BAG = "look in bag"

# Sections A.3 and A.4
TELLS = 67
TELL_LENGTH = 230  # "tell afker " and this make 241 characters: under stock's 254 (comm.c read_from_buffer 1129)
REPLAY = "replay"

# Section B
BOX_NAME = "zzbox"
BOX_OBJECTS = 77
LOOK_BOX = "look in box"
STALL_RCVBUF = 2048  # Linux doubles it: a 4096-byte receive buffer
STALL_TRIES = 400  # passes the stuck reader may take before stock closes it
LOST_LINK = "%s has lost his link." % STUCK  # comm.c close_socket 992; a new character is male


def _text(words: str, length: int) -> str:
    """``words`` repeated to exactly ``length`` characters, ending in a
    letter or a full stop (a line's trailing spaces are not compared)."""
    text = ((words + " ") * (length // len(words) + 2))[:length].rstrip()
    return text + "." * (length - len(text))


CUT_SHORT = _text("a bread with a long label for the buffer cut test", 126)
BOX_SHORT = _text("a bread with an even longer label for the output close test", 201)


def tell_text(n: int) -> str:
    """The text of Witness's nth tell."""
    return _text("Tell %02d of the replay test, the quick brown fox jumps over the lazy dog" % n, TELL_LENGTH)


def tell_line(n: int) -> str:
    """The nth tell as do_tell adds it to Afker's buffer (act_comm.c
    886-888): "%s tells you '%s'\\n\\r"."""
    return "%s tells you '%s'\n\r" % (WATCHER, tell_text(n))


def mwhere_line(count: int) -> str:
    """One do_mwhere line (act_wiz.c 1976-1981) for a Conan in the school."""
    return "%3d) [%5d] %-28s [%5d] %s\n\r" % (count, CONAN, CONAN_SHORT, SCHOOL, SCHOOL_NAME)


def buffer_cut(pieces: Iterable[str]) -> str:
    """Stock's BUFFER over ``pieces``, one add_buf each (recycle.c
    589-615): a piece is kept while length + piece + 1 < 16384; from the
    first that is not, nothing is."""
    out = ""
    for piece in pieces:
        if len(out) + len(piece) + 1 >= BUF_LIMIT:
            break
        out += piece
    return out


def mwhere_text() -> str:
    """`mwhere conan` with CONANS Conans: the cut list."""
    return buffer_cut([mwhere_line(n) for n in range(1, CONANS + 1)])


def bag_text() -> str:
    """`look in bag` at scroll 0, combine off: act's "$p holds:" line,
    then the cut list (act_info.c 1106-1107)."""
    return "A bag holds:\n\r" + buffer_cut([CUT_SHORT, "\n\r"] * CUT_OBJECTS)


def box_text() -> str:
    """`look in box`: the act line and the whole list (it fits)."""
    return "A box holds:\n\r" + buffer_cut([BOX_SHORT, "\n\r"] * BOX_OBJECTS)


def _stock(step: StepRecord, who: str) -> str:
    return step.outputs.get(who, {}).get("stock", "")


def stock_length(step: StepRecord, who: str) -> int:
    """How long stock's text for a command was, counted as stock's
    write_to_buffer counts it: the step's text up to the "\\n\\r" that
    process_output writes before the prompt (comm.c 1271), with each
    line end as stock's two characters "\\n\\r" (normalize shows it as
    one "\\n")."""
    text = _stock(step, who)
    end = text.rfind("\n")
    if end < 0 or BARE_LF in text:
        raise ScenarioError("%s's text has no prompt line, or a bare line end: %r" % (who, text[-80:]))
    body = text[:end]
    return len(body) + body.count("\n")


def _fill(s: Session, who: str, name: str, short: str, count: int, container: int, word: str) -> None:
    """Give ``who`` ``count`` breads named ``name`` with the short
    description ``short`` and no weight, in a new container."""
    s.cmd(who, "load obj %d" % BREAD)
    s.cmd(who, "string obj bread name %s" % name)
    s.cmd(who, "string obj %s short %s" % (name, short))
    s.cmd(who, "set obj %s weight 0" % name)
    for _ in range(count - 1):
        s.cmd(who, "clone obj %s" % name)  # clone_object copies the name, short and weight (db.c 1979-1985)
    s.cmd(who, "load obj %d" % container)
    s.cmd(who, "put all.%s %s" % (name, word))


def _say(s: Session, who: str) -> None:
    s.cmd(who, "say %s" % STILL_OPEN)


def setup(s: Session) -> None:
    """Make the imp and three players, one with a stuck connection, and put the three in the room north."""
    s.make_imp(IMP)
    s.seed(SEED)
    for who in (WATCHER, AFKER, STUCK):
        s.login(who)
    s.cmd(IMP, "advance %s %d" % (STUCK.lower(), STUCK_LEVEL))
    for who in (WATCHER, AFKER, STUCK):
        s.cmd(who, "north")
        s.wait_out(who)  # act_move.c move_char 188: WAIT_STATE(ch, 1)
    s.cmd(IMP, "scroll 0")
    s.rngcheck()


def mwhere(s: Session) -> None:
    """mwhere past the 16384-character cut: the list is cut and the overflow is logged."""
    s.seed(SEED + 1)
    for _ in range(CONANS):
        s.cmd(IMP, "load mob %d" % CONAN)
    s.cmd(IMP, MWHERE)
    _say(s, IMP)
    s.logs(OVERFLOW_LOG)
    s.rngcheck()


def look_in(s: Session) -> None:
    """look in a bag whose list passes the cut."""
    s.seed(SEED + 2)
    _fill(s, IMP, CUT_NAME, CUT_SHORT, CUT_OBJECTS, BAG, "bag")
    s.cmd(IMP, "combine")  # "Long inventory selected.": one line an object
    s.cmd(IMP, LOOK_BAG)
    _say(s, IMP)
    s.logs(OVERFLOW_LOG)
    s.rngcheck()


def _tells(s: Session) -> None:
    """Afker goes AFK (its prompt is then "<AFK> ", not the sentinel, so
    its own lines go with s.send), gets the tells, and comes back."""
    s.send(AFKER, "afk")
    for n in range(1, TELLS + 1):
        s.cmd(WATCHER, "tell %s %s" % (AFKER.lower(), tell_text(n)))
    s.send(AFKER, "afk")


def replay(s: Session) -> None:
    """replay of tells that pass the cut, then replay again after the tells are cleared."""
    s.seed(SEED + 3)
    s.cmd(AFKER, "scroll 0")
    _tells(s)
    s.cmd(AFKER, REPLAY)
    _say(s, AFKER)
    s.cmd(AFKER, REPLAY)  # cleared (do_replay 265): "You have no tells to replay."
    s.logs(OVERFLOW_LOG)
    s.rngcheck()


def replay_paged(s: Session) -> None:
    """replay with paging on: page 1, then the pager's next pages."""
    s.seed(SEED + 4)
    s.cmd(AFKER, "scroll %d" % SCROLL_NORMAL)
    _tells(s)
    s.cmd(AFKER, REPLAY)  # page 1, then the pager line
    s.cmd(AFKER, "", label="%s: (empty line, page 2)" % AFKER)
    s.cmd(AFKER, "", label="%s: (empty line, page 3)" % AFKER)
    _say(s, AFKER)
    s.logs(OVERFLOW_LOG)
    s.rngcheck()


def stuck_box(s: Session) -> None:
    """A stuck player's box: the texts must be the sizes that cross 32000 characters on stock."""
    s.seed(SEED + 5)
    s.cmd(STUCK, "scroll 0")
    s.cmd(STUCK, "combine")  # "Long inventory selected.": one line an object
    _fill(s, STUCK, BOX_NAME, BOX_SHORT, BOX_OBJECTS, BOX, "box")
    s.cmd(STUCK, "drop box")
    for line, text in ((MWHERE, mwhere_text()), (LOOK_BOX, box_text())):
        got = stock_length(s.cmd(STUCK, line), STUCK)
        if got != len(text):
            raise ScenarioError(
                "stock's %r is %d characters, not %d: the two stuck texts no longer make %d"
                % (line, got, len(text), OUTPUT_CAP - 1)
            )
    s.cmd(STUCK, "quit")
    s.rngcheck()


def stuck_reader(s: Session) -> None:
    """A player that reads nothing is sent text until stock closes the link; the room then hears of it."""
    s.seed(SEED + 6)
    s.login(STUCK, rcvbuf=STALL_RCVBUF)
    s.stall(STUCK)
    for n in range(STALL_TRIES):
        step = s.send(STUCK, (MWHERE, LOOK_BOX)[n % 2])
        if LOST_LINK in _stock(step, WATCHER):
            break
    else:
        raise ScenarioError("stock never said %r in %d passes" % (LOST_LINK, STALL_TRIES))
    s.unstall(STUCK)
    s.logs(CLOSE_LOG)
    if STUCK in s.players:
        s.drop(STUCK)  # only when a server kept the connection open: the outcome hunk is already in unstall
    s.cmd(WATCHER, "look")
    s.login(STUCK)  # comm.c check_reconnect 2269: "Reconnecting."
    s.rngcheck()


def steps(s: Session) -> None:
    """Run each section of the output caps."""
    setup(s)
    mwhere(s)
    look_in(s)
    replay(s)
    replay_paged(s)
    stuck_box(s)
    stuck_reader(s)
