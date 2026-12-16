"""Connection and help paths that wave 4 left out (parity wave 5, Task 11).

Five sections, each with its own seed and an rngcheck at its end:

1. ``sockets`` (act_wiz.c do_sockets 4045-4080) while connections sit at
   nanny prompts. Stock lists a descriptor only when d->character is set
   and can_see passes. At the name prompt d->character is NULL, so that
   connection is never listed. From CON_GET_NAME on, stock's
   d->character is the character load_char_obj read (comm.c 1581), so a
   connection at the password prompt (CON_GET_OLD_PASSWORD, 2), at the
   break-connect prompt (CON_BREAK_CONNECT, 15), at a new name's
   confirmation (CON_CONFIRM_NEW_NAME, 3) and at the race prompt
   (CON_GET_NEW_RACE, 6) are each listed, if the imp can see them. The
   port holds a nanny.CharDummy at the password and break-connect
   prompts (it loads the pfile only after the password). So can_see's
   branches (handler.c 2440-2488) are swept on such a connection: a
   lit room, a character saved invisible (no detect invis), saved
   sneaking (the sneak roll draws number_percent), detect hidden, a
   dark room (3129, ROOM_DARK, with the imp's banner off) and holylight.
   ``sockets <name>`` and a name no one has close the section. The
   break-connect "n" frees the loaded character and goes back to the
   name prompt (comm.c 1711-1719), and the password connection logs in
   (sockets shows it at CON_READ_MOTD, 14).
2. ``at <room> quit`` (act_wiz.c do_at 863-912): the imp quits from
   the mud school's entrance (3700), where a mortal stands. The mortal
   sees "$n has left the game." (act_comm.c do_quit 1415). do_at finds
   no ch on char_list and does not move it back, so the pfile keeps the
   room the imp quit in (save.c fwrite_char "Room"): the imp's next
   login starts in 3700.
3. The pager (comm.c page_to_char 2347-2365, show_string 2370-2420,
   process_output 1224-1225) with ``scroll`` set low (act_info.c
   do_scroll 538-583, every branch). A help of 12 lines ends on its
   second page; a 64-line help (ROM) is paged with an empty line (the
   next page), then ``c`` and then ``look`` (any other text drops the
   rest of the text; stock has no "continue" word, and the line is not
   run as a command). The port keeps even pages by ruling (backlog item
   27), so a second page that is not the last differs.
4. The pager at a nanny prompt: ``help prompt`` (31 lines) at the race
   prompt. do_help stops at the first match there (act_info.c
   1795-1798) and page_to_char pages it by the new character's 22
   lines (recycle.c new_char 322). The race prompt follows the first
   page, then the pager line. An empty line shows the rest (no prompt
   follows it: process_output prompts only CON_PLAYING); the second
   time, ``c`` drops the rest. Then an unknown word's help, and a race.
5. Autoquit (update.c char_update 628-629, 684-700, 824-836): three new
   mortals idle in Midgaard's Park Entrance (3105), one of them
   link-dead. At timer 12 each goes to the void (Limbo, 2); once its
   timer passes 30 it quits. Only one character quits per tick:
   ch_quit is the last character on char_list with timer > 30 (char_list
   is newest first, so the oldest login), and the autosave walk quits
   only that one. The scenario runs ``IDLE_GAP`` passes and an rngcheck
   at a time (in lockstep) until stock's text shows the event it waits
   for, and raises ScenarioError if it runs out of tries. The quitters'
   pfiles keep the room they left for the void (save.c fwrite_char
   "Room": was_in_room for a character in Limbo), so a new login starts
   there again.

The imp waits in Midgaard's temple (3001), a lit room. Stock has no
mset or sset: it sets skills with ``set skill`` (act_wiz.c do_set).
"""

from __future__ import annotations

from typing import TYPE_CHECKING

from tools.difftest.scenario import ScenarioError

if TYPE_CHECKING:
    from collections.abc import Sequence

    from tools.difftest.report import StepRecord
    from tools.difftest.scenario import Session

IMP = "Harnessimp"
TEMPLE = 3001  # Midgaard's temple: lit
DARK_ROOM = 3129  # midgaard.are "On the Concourse": ROOM_DARK, no reset that brings a light
SCHOOL = 3700  # ROOM_VNUM_SCHOOL: where a new character starts
PARK = 3105  # midgaard.are Park Entrance: outdoors, ROOM_NO_MOB, no reset
LIMBO = 2  # ROOM_VNUM_LIMBO: the void

SOCKETS_SEED = 1400
LIST_SEED = 1405
AT_SEED = 1401
PAGER_SEED = 1402
NANNY_PAGER_SEED = 1403
IDLE_SEED = 1404

# Section 1.
SOCKMORT = "Sockmort"  # a mortal with a pfile, at the password prompt
SOCKPLAY = "Sockplay"  # a mortal playing; a second connection waits at break-connect
SOCKHIDE = "Sockhide"  # saved invisible and sneaking, at the password prompt
SNEAK_TRIES = 10  # do_sneak succeeds when number_percent() < 100: 99 in 100
SNEAK_SEED = 140000  # + try
SNEAK_ROLLS = 20  # sockets with detect invis, until the sneak roll has both hidden and shown the sneaker

# Section 3.
PAGER = "Pagemort"
SHORT_HELP = "flee"  # help.are 0 FLEE: the keyword line and 11 lines, so 2 pages at scroll 10
LONG_HELP = "rom"  # rom.are -1 ROM: 64 lines

# Section 4.
NEWBIE = "Pagenew"

# Section 5.
IDLERS = ("Idleone", "Idletwo", "Idlethree")
LINKDEAD = "Idlethree"
IDLE_GAP = 60  # passes between rngchecks
VOID_TRIES = 70  # 70 x 60 passes = 17.5 ticks (PULSE_TICK 240): the void comes at the 12th
QUIT_TRIES = 100  # 100 x 60 passes = 25 more ticks: the quits come at about the 32nd, 33rd and 34th


def _stock(step: StepRecord, who: str) -> str:
    return step.outputs.get(who, {}).get("stock", "")


def sockets(s: Session) -> None:
    """Run `sockets` while connections sit at nanny prompts, and check which ones it lists and what the imp can
    see of each (invisible, sneaking, dark room, holylight).
    """
    s.seed(SOCKETS_SEED)
    s.cmd(IMP, "set skill %s all 100" % IMP)

    # A pfile for the password prompt, and one playing character.
    s.login(SOCKMORT)
    s.cmd(SOCKMORT, "quit")
    s.login(SOCKPLAY)

    # A pfile saved invisible and sneaking. The imp must still see it for
    # advance, set and the spell (each finds it with can_see), so the
    # sneak comes last.
    s.login(SOCKHIDE)
    s.cmd(IMP, "transfer %s" % SOCKHIDE)  # into the temple: the spell needs it in the room
    s.cmd(IMP, "advance %s 10" % SOCKHIDE)  # do_sneak needs level 10 for a warrior (const.c "sneak")
    s.cmd(IMP, "set skill %s sneak 100" % SOCKHIDE)
    cast = [s.cmd(IMP, "cast invis %s" % SOCKHIDE), s.wait_out(IMP)]
    if not any("You fade out of existence." in _stock(step, SOCKHIDE) for step in cast):
        raise ScenarioError("stock's invis did not land on %s" % SOCKHIDE)
    s.rngcheck()
    for attempt in range(SNEAK_TRIES):
        s.seed(SNEAK_SEED + attempt)
        s.cmd(SOCKHIDE, "sneak")
        s.wait_out(SOCKHIDE)
        if "sneak" in _stock(s.cmd(SOCKHIDE, "affects"), SOCKHIDE):
            break
    else:
        raise ScenarioError("stock's sneak never landed in %d tries" % SNEAK_TRIES)
    s.cmd(SOCKHIDE, "quit")

    s.rngcheck()

    s.seed(LIST_SEED)
    s.login(SOCKMORT, player="AtName", until=r"^By what name")
    s.login(SOCKMORT, player="AtPassword", until=r"^Password: *$")
    s.login(SOCKPLAY, player="AtBreak", until=r"connect anyway")
    s.login("Sockfresh", player="AtConfirm", until=r"^Did I get that right")
    s.login("Sockrace", player="AtRace", until=r"What is your race")
    s.login(SOCKHIDE, player="AtHide", until=r"^Password: *$")
    s.cmd(IMP, "sockets")
    s.cmd(IMP, "sockets sockmort")
    s.cmd(IMP, "sockets sockplay")
    s.cmd(IMP, "sockets sockfresh")
    s.cmd(IMP, "sockets nobody")
    s.rngcheck()

    # can_see on the waiting characters: invisible, then sneaking, then
    # detect hidden.
    s.cmd(IMP, "cast 'detect invis'")
    s.wait_out(IMP)
    # The sneak roll, until stock has both hidden and listed the sneaker.
    outcomes = set()
    for _ in range(SNEAK_ROLLS):
        outcomes.add("%s@" % SOCKHIDE in _stock(s.cmd(IMP, "sockets"), IMP))
        if outcomes == {True, False}:
            break
    else:
        raise ScenarioError("stock's sneak roll gave only %r in %d sockets" % (outcomes, SNEAK_ROLLS))
    s.rngcheck()
    s.cmd(IMP, "cast 'detect hidden'")
    s.wait_out(IMP)
    s.cmd(IMP, "sockets")
    s.rngcheck()

    # A dark room: the imp sees only itself, then everyone with holylight.
    s.cmd(IMP, "remove banner")
    s.cmd(IMP, "at %d sockets" % DARK_ROOM)
    s.cmd(IMP, "holylight")
    s.cmd(IMP, "at %d sockets" % DARK_ROOM)
    s.cmd(IMP, "holylight")
    s.cmd(IMP, "wear banner")

    # Break-connect "n": back to the name prompt, the character freed.
    s.send("AtBreak", "n", passes=2)
    s.cmd(IMP, "sockets")
    # The password: the pfile loads, and the motd waits (CON_READ_MOTD).
    s.send("AtPassword", "harnesspw", passes=2)
    s.cmd(IMP, "sockets")
    s.send("AtPassword", "", passes=2)
    s.cmd(IMP, "sockets sockmort")
    s.send("AtPassword", "quit", passes=2)
    for player in ("AtName", "AtBreak", "AtConfirm", "AtRace", "AtHide"):
        s.drop(player)
    s.cmd(IMP, "sockets")
    s.cmd(SOCKPLAY, "quit")
    s.rngcheck()


def at_quit(s: Session) -> None:
    """Have the imp quit with `at <room> quit`, and check what the mortal sees and where the imp logs in next."""
    s.seed(AT_SEED)
    s.login("Atwatch")  # a new character starts in the school's entrance
    s.cmd(IMP, "at %d look" % SCHOOL)  # at moves the imp back afterwards
    s.cmd(IMP, "look")
    s.cmd(IMP, "at %d quit" % SCHOOL)
    s.cmd("Atwatch", "look")
    s.login(IMP, imp=True)  # starts where it quit: 3700
    s.cmd(IMP, "look")
    s.cmd("Atwatch", "look")
    s.cmd("Atwatch", "quit")
    s.cmd(IMP, "goto %d" % TEMPLE)
    s.rngcheck()


def pager(s: Session) -> None:
    """Page through help with the `scroll` setting, with empty lines and with `c` at the pager prompt."""
    s.seed(PAGER_SEED)
    s.login(PAGER)
    s.cmd(PAGER, "scroll")
    s.cmd(PAGER, "scroll x")
    s.cmd(PAGER, "scroll 5")
    s.cmd(PAGER, "scroll 101")
    s.cmd(PAGER, "scroll 10")
    s.cmd(PAGER, "scroll")
    # Two pages, the second one the last.
    s.cmd(PAGER, "help %s" % SHORT_HELP)
    s.cmd(PAGER, "", label="%s: (empty line, the last page)" % PAGER)
    # A long help: the next page, then "c".
    s.cmd(PAGER, "help %s" % LONG_HELP)
    s.cmd(PAGER, "", label="%s: (empty line, page 2)" % PAGER)
    s.cmd(PAGER, "c", label="%s: c (at the pager)" % PAGER)
    # Any other text drops the rest, and is not run.
    s.cmd(PAGER, "help %s" % LONG_HELP)
    s.cmd(PAGER, "look", label="%s: look (at the pager)" % PAGER)
    s.cmd(PAGER, "look")
    s.cmd(PAGER, "scroll 0")
    s.cmd(PAGER, "scroll")
    s.cmd(PAGER, "help %s" % SHORT_HELP)
    s.cmd(PAGER, "quit")
    s.rngcheck()


def nanny_pager(s: Session) -> None:
    """Use help and the pager at the race prompt of character creation, then drop the connection."""
    s.seed(NANNY_PAGER_SEED)
    s.login(NEWBIE, until=r"What is your race")
    s.send(NEWBIE, "help prompt", passes=2)
    s.send(NEWBIE, "", passes=2)
    s.send(NEWBIE, "help prompt", passes=2)
    s.send(NEWBIE, "c", passes=2)
    s.send(NEWBIE, "help frobnicate", passes=2)
    s.send(NEWBIE, "help", passes=2)
    s.send(NEWBIE, "giant", passes=2)
    s.drop(NEWBIE)
    s.rngcheck()


def _idle_until(s: Session, wanted: Sequence[str], tries: int, what: str) -> None:
    """Run IDLE_GAP passes and an rngcheck at a time until stock's text
    for the imp holds every line in ``wanted``. Only stock's text is
    read. Out of tries is a ScenarioError, so a missed path never passes
    quietly."""
    seen = ""
    for _ in range(tries):
        for step in (s.step(IDLE_GAP), s.rngcheck()):
            seen += _stock(step, IMP)
        if all(line in seen for line in wanted):
            return
    missing = [line for line in wanted if line not in seen]
    raise ScenarioError("stock never showed %s in %d tries: %r" % (what, tries, missing))


def autoquit(s: Session) -> None:
    """Let idle players, one of them linkdead, reach the void and then autoquit, and check the messages."""
    s.seed(IDLE_SEED)
    s.cmd(IMP, "goto %d" % PARK)
    for name in IDLERS:
        s.login(name)
        s.cmd(IMP, "transfer %s" % name)
    s.drop(LINKDEAD)
    s.rngcheck()
    _idle_until(s, ["%s disappears into the void." % name for name in IDLERS], VOID_TRIES, "the void")
    s.cmd(IMP, "goto %d" % LIMBO)
    s.rngcheck()
    _idle_until(s, ["%s has left the game." % name for name in IDLERS], QUIT_TRIES, "the autoquits")
    s.cmd(IMP, "goto %d" % PARK)
    for name in (IDLERS[0], LINKDEAD):
        s.login(name)
        s.cmd(name, "look")
        s.cmd(name, "quit")
    s.rngcheck()


def steps(s: Session) -> None:
    """The scenario's steps: make the imp, then run each of the five sections."""
    s.make_imp(IMP)
    s.cmd(IMP, "goto %d" % TEMPLE)
    sockets(s)
    at_quit(s)
    pager(s)
    nanny_pager(s)
    autoquit(s)
