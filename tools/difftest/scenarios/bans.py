"""Site bans at login, and a permban across reboots (parity wave 4,
Task 17).

Task 16 swept the ban, permban and allow command forms with sites no
client connects from. Here the bans match a real connection. The
players connect from 127.0.0.2 (s.login source=): stock's gethostbyaddr
(comm.c new_descriptor 918-920) finds no name for it, so stock's host is
"127.0.0.2", the port's too (Global Constraints: "Hosts are IP
addresses"). The imp stays on 127.0.0.1, so no ban here matches its own
connection (the port's "Ban safety extras" never fire).

Players: the imp (Harnessimp, on wiznet with sites and logins on);
Regulara and Permitta, level-1 characters made from 127.0.0.1;
Permitta gets PLR_PERMIT (`flag char permitta plr permit`).

Sections (ban.c and comm.c):

- an unbanned login from 127.0.0.2: the wiznet sites line names it;
- BAN_ALL refuses the connection before the greeting (new_descriptor
  931-937), for each form stock matches: "127.0.0.2*" (BAN_SUFFIX: the
  host starts with it, check_ban 126-128), "*0.0.2" (BAN_PREFIX: the
  host ends with it, 122-124) and "*0.0.2*" (both flags; stock matches
  it by the BAN_PREFIX branch);
- the "Ban matching" ruling: an exact ban ("127.0.0.2") and "*0.0.2*"
  for a host with 0.0.2 only in its middle (127.0.0.25). Stock matches
  neither, the port matches both. The game is wizlocked here, so the
  stock connection that gets in closes at the name ("The game is
  wizlocked.", comm.c 1601-1610) and the login ends on both servers;
- BAN_NEWBIES (comm.c 1632-1638): a new name is refused, an old one
  gets in;
- BAN_PERMIT (comm.c 1593-1598): Regulara and a new name are refused,
  Permitta (PLR_PERMIT) gets in;
- a permban and a temporary ban, then a reboot and a second boot
  (s.restart): load_bans (ban.c 71-101) brings back only the permban,
  which still refuses a login; `allow` lifts it, and a third boot shows
  the lifted ban stays lifted (save_bans 43-69).

Each section reseeds and ends with an rngcheck.
"""

from __future__ import annotations

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from tools.difftest.scenario import Session

SEED = 172000
IMP = "Harnessimp"
REGULAR = "Regulara"
PERMITTED = "Permitta"
NEWCOMER = "Newcomera"  # a name with no pfile
HOST = "127.0.0.2"
MIDDLE = "127.0.0.25"  # "0.0.2" only in the middle


def _refused(s: Session, name: str, label: str, source: str = HOST) -> None:
    s.login(name, source=source, closes=True, player=label)


def _visit(s: Session, name: str, source: str = HOST) -> None:
    """An old character from ``source`` gets in, looks, and quits."""
    s.login(name, source=source)
    s.cmd(name, "quit")


def section_setup(s: Session) -> None:
    """Make the regular and the permitted player, give the permitted one PLR_PERMIT, and show that an unbanned
    login from 127.0.0.2 works.
    """
    for who in (REGULAR, PERMITTED):
        s.login(who)
    s.seed(SEED)
    for line in ("wiznet on", "wiznet sites", "wiznet logins"):
        s.cmd(IMP, line)
    s.cmd(IMP, "flag char %s plr permit" % PERMITTED.lower())
    s.cmd(IMP, "stat char %s" % PERMITTED.lower())
    for who in (REGULAR, PERMITTED):
        s.cmd(who, "quit")
    s.rngcheck()
    _visit(s, REGULAR)
    s.cmd(IMP, "ban")
    s.rngcheck()


def section_ban_all(s: Session) -> None:
    """Ban all of 127.0.0.2 in each of three site forms. Old and new characters are refused, then the ban is lifted."""
    s.seed(SEED + 1)
    for site, name in (("127.0.0.2*", "127.0.0.2"), ("*0.0.2", "0.0.2"), ("*0.0.2*", "0.0.2")):
        s.cmd(IMP, "ban %s" % site)
        s.cmd(IMP, "ban")
        _refused(s, REGULAR, "Refused")
        _refused(s, NEWCOMER, "Refusednew")
        s.cmd(IMP, "allow %s" % name)
    _visit(s, REGULAR)
    s.rngcheck()


def section_ruled_matches(s: Session) -> None:
    """Under wizlock, ban the exact host and a middle match (*0.0.2*) and check who is refused."""
    s.seed(SEED + 2)
    s.cmd(IMP, "wizlock")
    s.cmd(IMP, "ban %s" % HOST)
    _refused(s, REGULAR, "Exact")
    s.cmd(IMP, "allow %s" % HOST)
    s.cmd(IMP, "ban *0.0.2*")
    _refused(s, REGULAR, "Middle", source=MIDDLE)
    s.cmd(IMP, "allow 0.0.2")
    s.cmd(IMP, "wizlock")
    s.rngcheck()


def section_newbies(s: Session) -> None:
    """Ban 127.0.0.2* for newbies: a new character is refused and an old one gets in."""
    s.seed(SEED + 3)
    s.cmd(IMP, "ban 127.0.0.2* newbies")
    s.cmd(IMP, "ban")
    _refused(s, NEWCOMER, "Newbie")
    _visit(s, REGULAR)
    s.cmd(IMP, "allow 127.0.0.2")
    s.rngcheck()


def section_permit(s: Session) -> None:
    """Ban *0.0.2 for permit: a character without PLR_PERMIT is refused and the permitted one gets in."""
    s.seed(SEED + 4)
    s.cmd(IMP, "ban *0.0.2 permit")
    s.cmd(IMP, "ban")
    _refused(s, REGULAR, "Unpermitted")
    _refused(s, NEWCOMER, "Unpermittednew")
    _visit(s, PERMITTED)
    s.cmd(IMP, "allow 0.0.2")
    s.rngcheck()


def section_permban(s: Session) -> None:
    """Make permbans, reboot, and check that the bans still hold after the restart."""
    s.seed(SEED + 5)
    s.cmd(IMP, "permban 127.0.0.2*")
    s.cmd(IMP, "ban *0.0.2 newbies")
    s.cmd(IMP, "permban *.0.0.25 permit")
    s.cmd(IMP, "ban")
    s.rngcheck()
    s.final(IMP, "reboot")
    s.restart()
    s.login(IMP, imp=True)
    s.seed(SEED + 6)
    s.cmd(IMP, "ban")
    _refused(s, REGULAR, "Stillbanned")
    s.cmd(IMP, "allow 127.0.0.2")
    s.cmd(IMP, "ban")
    _visit(s, REGULAR)
    s.rngcheck()
    s.final(IMP, "reboot")
    s.restart()
    s.login(IMP, imp=True)
    s.seed(SEED + 7)
    s.cmd(IMP, "ban")
    _visit(s, REGULAR)
    _refused(s, REGULAR, "Unpermitted25", source=MIDDLE)
    _visit(s, PERMITTED, source=MIDDLE)
    s.rngcheck()


def steps(s: Session) -> None:
    """The scenario's steps: make the imp, then run each ban section in order."""
    s.make_imp(IMP)
    section_setup(s)
    section_ban_all(s)
    section_ruled_matches(s)
    section_newbies(s)
    section_permit(s)
    section_permban(s)
