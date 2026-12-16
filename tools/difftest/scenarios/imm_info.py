"""Immortal commands, part 1: the information and self commands (parity
wave 4, Task 16).

Stock's cmd_table (interp.c) lists every immortal command. This part
runs the ones that show information or change only the imp, each with
its usual argument forms (none, a player, a mob, an object, a room, and
bad input):

- wizhelp, imotd;
- stat (act_wiz.c do_stat 1038-1099) in each form: no argument, room,
  room <vnum>, obj, mob, char, the old way (a name, an object, a room
  vnum) and nothing found;
- vnum (do_vnum 1726-1762: obj, mob, char, skill, spell, both) and
  the not-found replies of mfind and ofind;
- owhere and mwhere (1866-1995), with and without a match;
- memory and sockets (by name and nobody);
- wiznet (49-150): toggle, on, off, status, show, an option, a bad
  option, and the events that later steps send to it;
- holylight, incognito and wizinvis (4231-4340), with a level, a bad
  level, and a mortal who looks and uses `who` (and `where` from the
  next room) in each state;
- poofin and poofout (436-496), then goto (918-978; seen and while
  wizinvis) and violate
  (980-1035), which show them, with a private room (Midgaard 3161,
  ROOM_PRIVATE: private once two people are in it);
- at (863-916) in each form;
- return when not switched, prefix and prefi (4343-4378; alias.c
  substitute_alias 48-57 puts the prefix before each line), smote
  (343-433).

The imp turns paging off (``scroll 0``) so long lists come whole. Each
section starts with its own seed and ends with an rngcheck.
"""

from __future__ import annotations

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from tools.difftest.scenario import Session

SEED = 1600
IMP = "Harnessimp"
VIEWER = "Viewer"
OTHER = "Otherone"
SCHOOL = 3700
TEMPLE = 3001
PRIVATE = 3161  # midgaard.are "Melancholy's Room", flags BCJS (J = ROOM_PRIVATE)
RABBIT = 3709  # school.are "the rabbit"


def steps(s: Session) -> None:
    """Run the immortal information and self commands in each argument form, with an rngcheck after each group."""
    s.make_imp(IMP)
    s.seed(SEED)
    s.rngcheck()
    s.login(VIEWER)
    s.login(OTHER)
    s.cmd(IMP, "scroll 0")
    s.cmd(IMP, "load mob %d" % RABBIT)
    s.cmd(IMP, "load obj 3700 1")
    s.rngcheck()

    # wizhelp, imotd, stat
    s.seed(SEED + 1)
    s.cmd(IMP, "wizhelp")
    s.cmd(IMP, "imotd")
    for line in (
        "stat",
        "stat room",
        "stat room %d" % TEMPLE,
        "stat room 99999",
        "stat obj",
        "stat obj mace",
        "stat obj nosuchthing",
        "stat mob",
        "stat mob rabbit",
        "stat char viewer",
        "stat mob nosuchone",
        "stat viewer",
        "stat mace",
        "stat rabbit",
        "stat %d" % TEMPLE,
        "stat nosuchthing",
    ):
        s.cmd(IMP, line)
    s.rngcheck()

    # vnum, owhere, mwhere, memory, sockets
    s.seed(SEED + 2)
    for line in (
        "vnum",
        "vnum obj mace",
        "vnum obj",
        "vnum obj nosuchthing",
        "vnum mob rabbit",
        "vnum char acolyte",
        "vnum mob nosuchone",
        "vnum skill fireball",
        "vnum spell sanctuary",
        "vnum skill nosuchskill",
        "vnum skill all",
        "vnum fido",
        "vnum nosuchthing",
        "owhere",
        "owhere mace",
        "owhere diploma",
        "owhere nosuchthing",
        "mwhere",
        "mwhere rabbit",
        "mwhere viewer",
        "mwhere nosuchone",
        "mwhere cityguard",
        "mwhere fido",
        "owhere sword",
        "owhere key",
        "memory",
        "sockets",
        "sockets viewer",
        "sockets nobody",
    ):
        s.cmd(IMP, line)
    s.rngcheck()

    # wiznet
    s.seed(SEED + 3)
    for line in (
        "wiznet",
        "wiznet",
        "wiznet status",
        "wiznet show",
        "wiznet on",
        "wiznet logins",
        "wiznet sites",
        "wiznet links",
        "wiznet prefix",
        "wiznet nosuchoption",
        "wiznet status",
    ):
        s.cmd(IMP, line)
    s.cmd(OTHER, "quit")
    s.login(OTHER)
    s.cmd(IMP, "wiznet prefix")
    s.cmd(IMP, "wiznet logins")
    s.cmd(IMP, "wiznet off")
    s.cmd(IMP, "wiznet status")
    s.cmd(IMP, "wiznet on")
    s.rngcheck()

    # holylight, incognito, wizinvis
    s.seed(SEED + 4)
    s.cmd(IMP, "holylight")
    s.cmd(IMP, "holylight")
    s.cmd(IMP, "incognito")
    s.cmd(VIEWER, "look")
    s.cmd(VIEWER, "who")
    s.cmd(IMP, "incognito")
    s.cmd(IMP, "incognito 1")
    s.cmd(IMP, "incognito 61")
    s.cmd(IMP, "incognito 20")
    s.cmd(VIEWER, "who")
    s.cmd(VIEWER, "north")
    s.wait_out(VIEWER)  # act_move.c move_char: WAIT_STATE(ch, 1)
    s.cmd(VIEWER, "who")
    s.cmd(VIEWER, "where")
    s.cmd(VIEWER, "south")
    s.wait_out(VIEWER)
    s.cmd(IMP, "incognito")
    s.cmd(IMP, "wizinvis")
    s.cmd(VIEWER, "look")
    s.cmd(VIEWER, "who")
    s.cmd(IMP, "say Can you hear me?")
    s.cmd(IMP, "wizinvis")
    s.cmd(IMP, "wizinvis 0")
    s.cmd(IMP, "wizinvis 70")
    s.cmd(IMP, "invis 5")
    s.cmd(VIEWER, "look")
    s.cmd(IMP, "invis")
    s.cmd(VIEWER, "look")
    s.rngcheck()

    # poofin, poofout, goto, violate
    s.seed(SEED + 5)
    s.cmd(IMP, "poofin")
    s.cmd(IMP, "poofout")
    s.cmd(IMP, "goto %d" % TEMPLE)
    s.cmd(IMP, "goto %d" % SCHOOL)
    s.cmd(IMP, "poofin arrives in a puff of smoke.")
    s.cmd(IMP, "poofin Harnessimp arrives in a puff of smoke.")
    s.cmd(IMP, "poofout Harnessimp leaves in a hurry.")
    s.cmd(IMP, "poofin")
    s.cmd(IMP, "poofout")
    s.cmd(IMP, "goto %d" % TEMPLE)
    s.cmd(IMP, "goto viewer")
    s.cmd(IMP, "wizinvis")
    s.cmd(IMP, "goto %d" % TEMPLE)
    s.cmd(IMP, "goto viewer")
    s.cmd(IMP, "wizinvis")
    s.cmd(IMP, "goto")
    s.cmd(IMP, "goto 99999")
    s.cmd(IMP, "goto nosuchplace")
    s.cmd(IMP, "goto rabbit")
    s.cmd(IMP, "goto %d" % PRIVATE)
    s.cmd(IMP, "violate %d" % SCHOOL)
    s.cmd(IMP, "transfer viewer %d" % PRIVATE)
    s.cmd(IMP, "transfer otherone %d" % PRIVATE)
    s.cmd(IMP, "goto %d" % PRIVATE)
    s.cmd(IMP, "goto viewer")
    s.cmd(IMP, "violate")
    s.cmd(IMP, "violate 99999")
    s.cmd(IMP, "violate %d" % PRIVATE)
    s.cmd(IMP, "look")
    s.cmd(IMP, "goto %d" % SCHOOL)
    s.cmd(IMP, "transfer viewer")
    s.cmd(IMP, "transfer otherone")
    s.rngcheck()

    # at
    s.seed(SEED + 6)
    s.cmd(IMP, "at")
    s.cmd(IMP, "at %d" % TEMPLE)
    s.cmd(IMP, "at %d look" % TEMPLE)
    s.cmd(IMP, "at 99999 look")
    s.cmd(IMP, "at nosuchplace look")
    s.cmd(IMP, "at viewer say At the viewer.")
    s.cmd(IMP, "at rabbit look")
    s.cmd(IMP, "at mace look")
    # An object in a room: "pit" also names the pitchforks and a pitch
    # black cloak (is_name takes a prefix), all carried, so the third
    # match in object_list is the donation pit in 3054.
    s.cmd(IMP, "at pit look")
    s.cmd(IMP, "at 3.pit look")
    s.cmd(IMP, "at %d north" % TEMPLE)
    s.wait_out(IMP)
    s.cmd(IMP, "look")
    s.cmd(IMP, "transfer viewer %d" % PRIVATE)
    s.cmd(IMP, "transfer otherone %d" % PRIVATE)
    s.cmd(IMP, "at %d look" % PRIVATE)
    s.cmd(IMP, "transfer viewer")
    s.cmd(IMP, "transfer otherone")
    s.cmd(IMP, "look")
    s.rngcheck()

    # return, prefix, smote
    s.seed(SEED + 7)
    s.cmd(IMP, "return")
    s.cmd(IMP, "prefi")
    s.cmd(IMP, "prefix")
    # A prefix follows the prompt (comm.c bust_a_prompt 1450-1451), so
    # the sentinel prompt no longer ends the line: these go with s.send.
    s.send(IMP, "prefix say", passes=2)
    s.send(IMP, "Hello with a prefix.", passes=2)
    s.send(IMP, "prefix emote", passes=2)
    s.send(IMP, "waves with a prefix.", passes=2)
    s.cmd(IMP, "prefix")
    s.cmd(IMP, "prefix")
    s.cmd(IMP, "smote")
    s.cmd(IMP, "smote waves.")
    s.cmd(IMP, "smote Harnessimp waves at Viewer.")
    s.cmd(IMP, "smote Harnessimp takes Viewer's hat and Otherone's coat.")
    # A name cut short at the end of the text: stock's match count
    # carries into the next listener (do_smote 348, "int matches = 0"
    # once, before the loop); the port resets it for each one (Global
    # Constraints: "`smote` resets its match count for each listener").
    s.cmd(IMP, "smote Harnessimp sees Viewer and Otherone near Oth")
    s.cmd(IMP, "smote Harnessimp sees Viewer and Otherone near Vie")
    s.cmd(VIEWER, "smote Viewer cannot.")
    s.rngcheck()
