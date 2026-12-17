"""Immortal commands, part 5: the game-wide switches, the site bans, and
shutdown as the last step (parity wave 4, Task 16).

Players, in mud school's entrance (3700):

- the imp (Harnessimp, level 60);
- Lowgod, advanced to level 58 (L2: it can ban, and `allow` must refuse
  it a ban the imp set);
- Mortal, a level-1 player, and Farer one room down (3001).

The sections:

- wizlock and newlock (act_wiz.c 3121-3160) with their wiznet lines
  (Task 11 ran the refused logins);
- ban, permban and allow (ban.c 135-305): the empty list, each type
  (all, newbies, permit, an abbreviation, a bad type), the * prefix and
  suffix forms, "*" alone, a ban set again, the list, a higher power's
  ban, and allow with no argument, a site, and a site not banned. The
  sites are names no client here connects from (bans are by IP only in
  the port, and stock's host is "localhost": Global Constraints "Bans
  are by IP only" and "Hosts are IP addresses"), so no login is
  refused;
- log all. Lowgod's `wiznet secure` is refused ("No such option.":
  stock const.c 114 sets the secure option to L1, level 59), so only
  the imp is on wiznet secure; it sees each of Lowgod's LOG_ALWAYS
  commands, and every line while `log all` or `log mortal` is on, as
  "Log <name>: ..." (interp.c 438-445: wiznet at the logger's trust);
- reboo and shutdow (the "spell it out" replies);
- shutdown as the scenario's final step (s.final): stock act_wiz.c
  2037-2062 echoes "Shutdown by <name>." to every player, saves and
  closes every connection, and the server exits; the imp snoops Mortal
  then, so close_socket's "Your victim has left the game." runs too
  (comm.c 969-973).

Each section starts with its own seed and ends with an rngcheck.
"""

from __future__ import annotations

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from tools.difftest.scenario import Session

SEED = 2000
IMP = "Harnessimp"
LOWGOD = "Lowgod"
MORTAL = "Mortal"
FARER = "Farer"


def _section(s: Session, n: int) -> None:
    s.seed(SEED + n)


def steps(s: Session) -> None:
    """Run wizlock, newlock, the site bans, allow and log all, and end with shutdown."""
    s.make_imp(IMP)
    s.seed(SEED)
    s.rngcheck()
    for who in (LOWGOD, MORTAL, FARER):
        s.login(who)
    s.cmd(FARER, "down")
    s.wait_out(FARER)  # act_move.c move_char: WAIT_STATE(ch, 1)
    s.cmd(IMP, "advance lowgod 58")
    s.cmd(LOWGOD, "wiznet on")
    s.cmd(LOWGOD, "wiznet secure")
    s.cmd(IMP, "wiznet on")
    s.cmd(IMP, "wiznet secure")
    s.rngcheck()

    # wizlock, newlock
    _section(s, 1)
    s.cmd(IMP, "wizlock")
    s.cmd(IMP, "wizlock")
    s.cmd(IMP, "newlock")
    s.cmd(IMP, "newlock")
    s.cmd(LOWGOD, "newlock")
    s.cmd(LOWGOD, "newlock")
    s.rngcheck()

    # ban, permban, allow
    _section(s, 2)
    for line in (
        "ban",
        "allow",
        "allow nosuchsite.com",
        "ban badsite.com",
        "ban newbie.org newbies",
        "ban permit.net permit",
        "ban abbrev.net n",
        "ban bogus.net bogustype",
        "ban *.prefix.com",
        "ban suffix.*",
        "ban *middle*",
        "ban *",
        "ban **",
        "ban badsite.com newbies",
        "permban forever.com",
        "permban *.always.org all",
        "ban",
    ):
        s.cmd(IMP, line)
    s.cmd(LOWGOD, "ban badsite.com")
    s.cmd(LOWGOD, "allow forever.com")
    s.cmd(LOWGOD, "ban lowsite.com")
    s.cmd(LOWGOD, "ban")
    for line in (
        "allow lowsite.com",
        "allow badsite.com",
        "allow BADSITE.COM",
        "allow *.prefix.com",
        "allow prefix.com",
        "allow forever.com",
        "ban",
    ):
        s.cmd(IMP, line)
    s.cmd(LOWGOD, "permban nolevel.com")
    s.rngcheck()

    # log all
    _section(s, 3)
    s.cmd(IMP, "log all")
    s.cmd(MORTAL, "look")
    s.cmd(MORTAL, "say Logged.")
    s.cmd(IMP, "log mortal")
    s.cmd(IMP, "log all")
    s.cmd(MORTAL, "say Logged by name.")
    s.cmd(IMP, "log mortal")
    s.cmd(MORTAL, "say Not logged.")
    s.rngcheck()

    # the misspelled shutdown and reboot
    _section(s, 4)
    s.cmd(IMP, "reboo")
    s.cmd(IMP, "shutdow")
    s.cmd(LOWGOD, "shutdown")
    s.cmd(LOWGOD, "reboot")
    s.cmd(IMP, "snoop mortal")
    s.rngcheck()

    s.final(IMP, "shutdown")
