"""Immortal commands, part 6: reboot as the last step (parity wave 4,
Task 16).

Stock ROM 2.4b6 has no copyover (no such command in interp.c), and its
reboot ends the server as shutdown does: act_wiz.c do_reboot 2005-2029
echoes "Reboot by <name>." when the rebooter's invis_level is below
LEVEL_HERO, sets merc_down, saves each connection's player (its
original body when switched: d->original ? d->original : d->character)
and closes every connection.

Players, in mud school's entrance (3700): the imp (Harnessimp, level
60), who is switched into mud school's leashed monster (3702) and
wizinvis when the reboot comes; Rebooter, advanced to level 59 (L1, the
level of reboot); and Mortal, a level-1 player. Rebooter reboots, so the
message shows, and the imp's save goes through d->original. Afterwards
the scenario's last step (s.final) waits for every connection to close.
"""

from __future__ import annotations

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from tools.difftest.scenario import Session

SEED = 2100
IMP = "Harnessimp"
REBOOTER = "Rebooter"
MORTAL = "Mortal"
MONSTER = 3702  # school.are "the monster": AB (npc, sentinel)


def steps(s: Session) -> None:
    """A rebooter and a mortal try reboot, the imp switches into a mob, and the rebooter's reboot is the last step."""
    s.make_imp(IMP)
    s.seed(SEED)
    s.rngcheck()
    s.login(REBOOTER)
    s.login(MORTAL)
    s.cmd(IMP, "advance rebooter 59")
    s.cmd(REBOOTER, "reboo")
    s.cmd(MORTAL, "reboot")
    s.cmd(IMP, "wizinvis")
    s.cmd(IMP, "load mob %d" % MONSTER)
    s.cmd(IMP, "switch monster")
    s.rngcheck()
    s.final(REBOOTER, "reboot")
