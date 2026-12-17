"""The other login paths (parity wave 4, Task 11).

The ``creation`` scenario makes characters and logs them back in. This
one walks the nanny's other branches, as stock comm.c nanny (1543-2134)
and its helpers run them:

- check_parse_name (2141-2244) refuses a reserved word, a clan name, an
  "Alan" name, a name too short or too long, one with a digit, one of
  only i and l, one with two capitals in a row, and a mob's keyword:
  "Illegal name, try another.\\n\\rName: " each time;
- a wrong password closes the connection (CON_GET_OLD_PASSWORD);
- `wizlock` refuses a mortal and `newlock` a new name (CON_GET_NAME),
  while an old name still logs in during the newlock;
- a second connection to a playing character (check_playing): "n" goes
  back to the name prompt, where an empty line closes it; "y" closes the
  first connection and takes the character over (CON_BREAK_CONNECT,
  check_reconnect);
- a hang-up leaves the character link-dead ("$n has lost $s link."), and
  the next login reconnects it (check_reconnect);
- `password` changes the password; the old one then fails;
- `delete` twice removes the pfile (act_comm.c do_delete), so the name
  is new again;
- `deny` (act_wiz.c do_deny) quits the victim, and the denied character
  is refused at the name ("You are denied access.");
- a new name keeps the case it was typed in, past its first letter
  (comm.c 1573), and the pfile's name comes back when it is typed in
  another case (load_char_obj).

The imp watches from the mud school's entrance (3700), where new
characters start, so the room messages are compared too. Each section
starts with its own seed and ends with an rngcheck.
"""

from __future__ import annotations

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from tools.difftest.scenario import Session

IMP = "Harnessimp"
SCHOOL = 3700  # ROOM_VNUM_SCHOOL
MORTAL = "Loginmort"
NEW_PASSWORD = "otherpw7"

ILLEGAL = [
    "Self",  # reserved (is_exact_name)
    "Rom",  # a clan name
    "Alanna",  # starts "Alan"
    "A",  # too short
    "Abcdefghijklm",  # 13 letters
    "Ab1",  # not a letter
    "Illi",  # only i and l
    "LOginmort",  # two capitals in a row (stock UPPERs only the first letter: comm.c 1573)
    "Fido",  # a mob's keyword (midgaard.are 3062 "fido dog")
]


def steps(s: Session) -> None:
    """Walk the nanny's login paths: refused names, a wrong password, wizlock and newlock, a second connection,
    and the rest listed in the module docstring.
    """
    s.make_imp(IMP)
    s.cmd(IMP, "goto %d" % SCHOOL)

    # check_parse_name, then a new character.
    s.seed(1300)
    s.login(MORTAL, answers={r"^By what name": ILLEGAL[0], r"^Name: *$": ILLEGAL[1:] + [MORTAL]})
    s.cmd(MORTAL, "quit")
    s.rngcheck()

    # A wrong password.
    s.seed(1301)
    s.login(MORTAL, password="wrongpass", closes=True)
    s.rngcheck()

    # Wizlock refuses a mortal; newlock a new name, not an old one.
    s.seed(1302)
    s.cmd(IMP, "wizlock")
    s.login(MORTAL, closes=True)
    s.cmd(IMP, "wizlock")
    s.cmd(IMP, "newlock")
    s.login("Brandnew", closes=True)
    s.login(MORTAL)
    s.cmd(IMP, "newlock")
    s.rngcheck()

    # Already playing: "n", then an empty name; then "y" takes over.
    s.seed(1303)
    s.login(MORTAL, player="Second", answers={r"connect anyway": "n", r"^Name: *$": ""}, closes=True)
    s.login(MORTAL, player="Third", answers={r"connect anyway": "y"})
    s.cmd("Third", "look")
    s.rngcheck()

    # A hang-up: link-dead, then a reconnect.
    s.seed(1304)
    s.drop("Third")
    s.cmd(IMP, "look")
    s.login(MORTAL)
    s.cmd(MORTAL, "look")
    s.rngcheck()

    # A new password; the old one then fails.
    s.seed(1305)
    s.cmd(MORTAL, "password harnesspw %s" % NEW_PASSWORD)
    s.cmd(MORTAL, "quit")
    s.login(MORTAL, closes=True)
    s.login(MORTAL, password=NEW_PASSWORD)
    s.rngcheck()

    # Deny: the victim quits, and is refused at the name.
    s.seed(1306)
    s.cmd(IMP, "deny %s" % MORTAL)
    s.step(2)
    s.login(MORTAL, password=NEW_PASSWORD, closes=True)
    s.rngcheck()

    # A name in mixed case: kept as typed, found again in another case.
    s.seed(1308)
    s.login("McDuck", answers={r"^By what name": "mcDuck"})
    s.cmd("McDuck", "who")
    s.cmd("McDuck", "quit")
    s.login("McDuck", answers={r"^By what name": "mcduck"})
    s.cmd("McDuck", "score")
    s.cmd("McDuck", "quit")
    s.rngcheck()

    # Delete: the pfile goes, and the name is new again.
    s.seed(1307)
    s.login("Deleteme")
    s.cmd("Deleteme", "delete now")
    s.cmd("Deleteme", "delete")
    s.cmd("Deleteme", "delete undo")
    s.cmd("Deleteme", "delete")
    s.cmd("Deleteme", "delete")
    s.step(2)
    s.login("Deleteme")
    s.cmd("Deleteme", "score")
    s.cmd("Deleteme", "quit")
    s.rngcheck()
