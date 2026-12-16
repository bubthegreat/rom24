"""The smoke scenario: log in an imp and a mortal, and run the basic
information commands on both servers.

The imp is made the stock way (create, quit, Levl 60, log in again). The
seed comes right after the imp's login, so the mortal's creation and
everything after it draw from the same generator state on both servers.

At the end the mortal saves. `save` sets a wait state (act_comm.c 1456,
4 * PULSE_VIOLENCE), so the scenario waits it out with `s.wait_out`,
which compares the wait length on both servers (Global Constraints:
"Sweep scenarios wait out lag").
"""

from __future__ import annotations

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from tools.difftest.scenario import Session

SEED = 1001


def steps(s: Session) -> None:
    """Log in an imp and a mortal, run the basic information commands on both, and have the mortal save."""
    s.make_imp("Harnessimp")
    s.seed(SEED)
    s.rngcheck()
    s.login("Harnessmort")
    for who in ("Harnessmort", "Harnessimp"):
        s.cmd(who, "look")
        s.cmd(who, "score")
        s.cmd(who, "inventory")
        s.rngcheck()
    s.cmd("Harnessmort", "save")
    s.wait_out("Harnessmort")
    s.rngcheck()
