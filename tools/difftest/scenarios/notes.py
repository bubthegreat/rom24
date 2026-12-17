"""Notes and boards across reboots (parity wave 4, Task 17).

Stock note.c keeps each board in a text file in its area dir (merc.h
NOTE_FILE "notes.not", IDEA_FILE, PENALTY_FILE, NEWS_FILE,
CHANGES_FILE); the port keeps JSON files in its system dir (Global
Constraints: "pfiles and areas are JSON"). The sweep compares what the
players see, on the first boot and after each reboot (s.final, then
s.restart on the same data).

Players: the imp (Harnessimp, level 60); Quillon (the sender, a level-1
mortal); Perusa and Witnessa (recipients); Clansa (clan rom, for
is_note_to's clan branch); Heraldo (level 53, ANGEL: news and penalty).
Everyone pages off (`scroll 0`).

Sections (note.c unless named):

- empty boards: read, list and show on every board; `penalty` for a
  mortal (interp.c 333: level L7);
- composing (parse_note 540-959; + 775-797, - 803-847, subject 849,
  to 865, clear 880, show 892, post 916): show and post with nothing in
  progress, `-` on an empty note, the post refusals (no recipient, no
  subject), to, subject (with a tilde: smash_tilde, 581), + and -, show,
  a second board's subcommands while a note is in progress, unknown
  subcommands ("format", "forward": `note forward` is omitted by
  ruling, and stock has none), post and send, clear;
- reading (583-691): unread, list with the N mark, read next, read N,
  read all, read past the end, read a word, read a lone sign (is_number,
  interp.c 640-656, takes it, and atoi reads 0), read a number with a
  trailing space (no number); is_note_to's branches (the recipient by
  name, all, immortal, the clan);
- removing (693-741): remove "-" (note 0), remove and delete with no
  number and too big a number, delete by a mortal (not L1: "You can't do that."), a delete
  by the imp, a recipient's remove (note_remove 395-416: the new list
  is built with one_argument), a sender's remove;
- the other boards: idea, news (ANGEL to write), changes (CREATOR to
  write), penalty (L7 command); unread's lines for each board and
  their plurals; catchup;
- "Note too long." (785-789): stock counts the text's "\\n\\r" line
  ends;
- quit and a new login: comm.c nanny 2129 runs do_unread, and the read
  stamps come back from the pfile (save.c 193-195, 1004-1012);
- reboot, then the same boards on the second boot (load_thread);
- reboot to a clock 15 days on: the notes have expired (load_notes 202
  and load_thread 261: 14 days) and the ideas have not (28 days); reboot
  to 29 days on: the old ideas are gone, and the note and idea posted at
  day 15 remain.

Each section reseeds and ends with an rngcheck.
"""

from __future__ import annotations

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from collections.abc import Iterable

    from tools.difftest.scenario import Session

SEED = 170000
EPOCH = 1700000000  # the runner's default epoch (tools/difftest/__main__.py)
DAY = 24 * 60 * 60
IMP = "Harnessimp"
SCRIBE = "Quillon"
READER = "Perusa"
WITNESS = "Witnessa"
CLANNER = "Clansa"
HERALD = "Heraldo"
PLAYERS = (SCRIBE, READER, WITNESS, CLANNER, HERALD)
BOARDS = ("note", "idea", "news", "changes")

# Each "+" line is 150 characters. Stock's text holds 152 per line
# ("\n\r"), so after 26 lines it holds 3952: the 27th line makes 4102,
# which is >= 4096 (note.c 785).
LONG_LINES = 26
LONG_WIDTH = 150


def _long_line(n: int) -> str:
    head = "Line %02d " % n
    return (head + "abcdefghijklmnopqrstuvwxyz" * 6)[:LONG_WIDTH]


def _write(s: Session, who: str, board: str, to: str, subject: str, lines: Iterable[str], post: str = "post") -> None:
    s.cmd(who, "%s to %s" % (board, to))
    s.cmd(who, "%s subject %s" % (board, subject))
    for line in lines:
        s.cmd(who, "%s + %s" % (board, line))
    s.cmd(who, "%s %s" % (board, post))


def _login_all(s: Session, players: Iterable[str]) -> None:
    for who in players:
        s.login(who)
        s.cmd(who, "scroll 0")


def section_empty(s: Session) -> None:
    """Empty boards: list, read, show and remove on every board, and penalty for a mortal and a hero."""
    s.seed(SEED + 1)
    for board in BOARDS:
        for line in ("", " list", " read", " show", " remove 0"):
            s.cmd(SCRIBE, board + line)
    s.cmd(SCRIBE, "penalty")
    s.cmd(HERALD, "penalty list")
    s.cmd(HERALD, "penalty read")
    s.cmd(SCRIBE, "unread")
    s.rngcheck()


def section_compose(s: Session) -> None:
    """Compose a note: the refusals, to, subject, +, -, show and post, and a second note in progress."""
    s.seed(SEED + 2)
    for line in (
        "note show",
        "note post",
        "note -",
        "note show",
        "note post",
        "note to %s %s" % (READER, WITNESS),
        "note post",
        "note subject Plans for the~weekend",
        "note + First line of the note.",
        "note + Second line, with a tilde~here.",
        "note + A line to take back.",
        "note show",
        "note -",
        "note show",
        "idea show",
        "idea post",
        "idea + An idea line.",
        "idea subject An idea",
        "idea to all",
        "idea -",
        "news show",
        "note format",
        "note forward 0 %s" % READER,
        "note bogus",
        "note post",
        "note show",
        "note list",
        "unread",
    ):
        s.cmd(SCRIBE, line)
    _write(s, SCRIBE, "note", "all", "For everyone", ["Hello, all."], post="send")
    _write(s, SCRIBE, "note", "rom", "Clan business", ["Rom only."])
    _write(s, SCRIBE, "note", "immortal", "To the gods", ["Immortals only."])
    s.cmd(SCRIBE, "note to %s" % READER)
    s.cmd(SCRIBE, "note subject Clear me")
    s.cmd(SCRIBE, "note + gone")
    s.cmd(SCRIBE, "note clear")
    s.cmd(SCRIBE, "note show")
    s.cmd(SCRIBE, "note clear")
    s.cmd(SCRIBE, "note list")
    s.rngcheck()


def section_read(s: Session) -> None:
    """unread, list and read in each player's turn, with number forms such as a bad word, - + ~ and a trailing space."""
    s.seed(SEED + 3)
    for line in (
        "unread",
        "note list",
        "note read",
        "note list",
        "note",
        "note read",
        "note read 1",
        "note read 7",
        "note read abc",
        "note read -",  # is_number takes a lone sign; atoi reads it as 0
        "note read +",
        "note read ~",  # smashed to "-" first
        "note read 0 ",  # a trailing space: no number
        "note read all",
        "note read n",
        "unread",
    ):
        s.cmd(READER, line)
    for line in ("unread", "note list", "note read", "note read", "note read 1"):
        s.cmd(CLANNER, line)
    for line in ("unread", "note list"):
        s.cmd(WITNESS, line)
    for line in ("unread", "note list", "note read 1"):
        s.cmd(IMP, line)
    for line in ("unread", "note list"):
        s.cmd(HERALD, line)
    s.rngcheck()


def section_remove(s: Session) -> None:
    """Delete the notes as the imp, a mortal and the recipients, with bad and good numbers."""
    s.seed(SEED + 4)
    s.cmd(IMP, "note remove -")  # note 0, For everyone: "all" stays, as the imp is not named
    s.cmd(IMP, "note delete")
    s.cmd(IMP, "note delete 9")
    s.cmd(IMP, "note delete 1")  # the imp's list: [0] For everyone, [1] To the gods
    s.cmd(IMP, "note list")
    s.cmd(SCRIBE, "note delete 0")  # a mortal: no delete branch
    s.cmd(SCRIBE, "note list")
    s.cmd(READER, "note remove")
    s.cmd(READER, "note remove 9")
    s.cmd(READER, "note remove 0")  # a recipient: only the name goes
    s.cmd(READER, "note list")
    s.cmd(WITNESS, "note read 0")
    s.cmd(SCRIBE, "note read 0")
    s.cmd(WITNESS, "note remove 1")  # "all": no name of Witnessa's to take out
    s.cmd(WITNESS, "note list")
    s.rngcheck()


def section_boards(s: Session) -> None:
    """The idea, news, changes and penalty boards: who may write, what each reader sees, and catchup."""
    s.seed(SEED + 5)
    # idea: anyone writes
    _write(s, SCRIBE, "idea", "all", "An idea", ["Let us build a tower."])
    s.cmd(READER, "unread")
    _write(s, SCRIBE, "idea", "all", "A second idea", ["And a moat."])
    _write(s, SCRIBE, "idea", "all", "A third idea", ["Take this one back."])
    s.cmd(READER, "unread")
    s.cmd(SCRIBE, "idea list")
    s.cmd(SCRIBE, "idea remove 2")  # the sender's remove takes the whole idea
    for line in ("idea list", "idea read", "idea", "idea read 5"):
        s.cmd(READER, line)
    # news: ANGEL (53) to write
    s.cmd(SCRIBE, "news + A mortal's news.")
    s.cmd(SCRIBE, "news to all")
    _write(s, HERALD, "news", "all", "Big news", ["The tower is built."])
    s.cmd(READER, "unread")
    _write(s, HERALD, "news", "all", "More news", ["The moat is dug."])
    s.cmd(READER, "unread")
    for line in ("news list", "news read", "news", "news"):
        s.cmd(READER, line)
    # changes: CREATOR (59) to write
    s.cmd(HERALD, "changes + A change.")
    s.cmd(HERALD, "changes subject x")
    _write(s, IMP, "changes", "all", "A change", ["Fixed a bug."])
    s.cmd(READER, "unread")
    _write(s, IMP, "changes", "all", "Another change", ["Fixed two bugs."])
    s.cmd(READER, "unread")
    for line in ("changes list", "changes read"):
        s.cmd(READER, line)
    # penalty: an L7 command
    _write(s, HERALD, "penalty", "immortal", "Quillon", ["Warned for spam."])
    s.cmd(IMP, "unread")
    _write(s, HERALD, "penalty", "immortal", "Perusa", ["Warned for noise."])
    s.cmd(IMP, "unread")
    s.cmd(HERALD, "unread")
    for line in ("penalty list", "penalty read", "penalty read 1"):
        s.cmd(IMP, line)
    s.cmd(READER, "penalty")
    # catchup
    s.cmd(READER, "unread")
    s.cmd(READER, "news catchup")
    s.cmd(READER, "unread")
    s.cmd(READER, "idea catchup")
    s.cmd(READER, "unread")
    s.cmd(READER, "note catchup")
    s.cmd(READER, "changes catchup")
    s.cmd(READER, "unread")
    s.cmd(READER, "news list")
    s.cmd(WITNESS, "unread")
    s.rngcheck()


def section_long(s: Session) -> None:
    """A note with more lines than the limit, then clear."""
    s.seed(SEED + 6)
    s.cmd(SCRIBE, "note to %s" % READER)
    s.cmd(SCRIBE, "note subject A long note")
    for n in range(1, LONG_LINES + 2):
        s.cmd(SCRIBE, "note + %s" % _long_line(n))
    s.cmd(SCRIBE, "note clear")
    s.rngcheck()


def section_relogin(s: Session) -> None:
    """Quit and log in again: the nanny's unread count and the notes written meanwhile."""
    s.seed(SEED + 7)
    s.cmd(READER, "quit")
    _write(s, SCRIBE, "note", READER, "While you were away", ["Welcome back."])
    _write(s, SCRIBE, "idea", "all", "An idea for later", ["A bridge."])
    _login_all(s, (READER,))  # the nanny's do_unread (comm.c 2129)
    s.cmd(READER, "note list")
    s.cmd(READER, "unread")
    s.rngcheck()


def section_after_reboot(s: Session) -> None:
    """After a reboot: each board listed again for each player, to see what the files kept."""
    s.login(IMP, imp=True)
    s.seed(SEED + 8)
    _login_all(s, PLAYERS)
    for who in (IMP,) + PLAYERS:
        for board in BOARDS:
            s.cmd(who, "%s list" % board)
    s.cmd(IMP, "penalty list")
    s.cmd(HERALD, "penalty list")
    # Perusa's remove was kept by the port only (ruling: "A recipient's
    # `note remove` persists."): stock's note list shows the note again
    # (above), and its recipient list is whole again.
    s.cmd(WITNESS, "note read 0")
    s.cmd(READER, "unread")
    s.cmd(READER, "idea read")
    _write(s, SCRIBE, "note", "all", "After the reboot", ["Still posting."])
    s.cmd(READER, "unread")
    s.rngcheck()


def section_day_15(s: Session) -> None:
    """Fifteen days on: load_thread drops notes older than 14 days."""
    s.login(IMP, imp=True)
    s.seed(SEED + 9)
    _login_all(s, (SCRIBE, READER))
    for who in (IMP, SCRIBE, READER):
        for board in BOARDS:
            s.cmd(who, "%s list" % board)
    s.cmd(IMP, "penalty list")
    _write(s, SCRIBE, "note", "all", "Day fifteen", ["A fresh note."])
    _write(s, SCRIBE, "idea", "all", "A fresh idea", ["A tower of ivory."])
    s.cmd(READER, "unread")
    s.rngcheck()


def section_day_29(s: Session) -> None:
    """Twenty-nine days on: the first ideas are older than 28 days."""
    s.login(IMP, imp=True)
    s.seed(SEED + 10)
    _login_all(s, (READER,))
    for who in (IMP, READER):
        for board in BOARDS:
            s.cmd(who, "%s list" % board)
    s.cmd(IMP, "penalty list")
    s.cmd(READER, "note read")
    s.cmd(READER, "idea read")
    s.rngcheck()


def steps(s: Session) -> None:
    """Make the imp and the players, then run each section in order."""
    s.make_imp(IMP)
    _login_all(s, PLAYERS)
    s.seed(SEED)
    s.cmd(IMP, "scroll 0")
    s.cmd(IMP, "advance %s 53" % HERALD)
    s.cmd(IMP, "guild %s rom" % CLANNER)
    s.rngcheck()
    section_empty(s)
    section_compose(s)
    section_read(s)
    section_remove(s)
    section_boards(s)
    section_long(s)
    section_relogin(s)
    s.final(IMP, "reboot")
    s.restart()
    section_after_reboot(s)
    s.final(IMP, "reboot")
    s.restart(epoch=EPOCH + 15 * DAY)
    section_day_15(s)
    s.final(IMP, "reboot")
    s.restart(epoch=EPOCH + 29 * DAY)
    section_day_29(s)
