"""World census, rooms part 5 of 10 (parity wave 4, Task 9).

The imp visits every room of these stock areas in area.lst order: goto,
look, exits, stat room, with a reseed before each area (_census.rooms).
"""

from __future__ import annotations

from typing import TYPE_CHECKING

from tools.difftest.scenarios import _census

if TYPE_CHECKING:
    from tools.difftest.scenario import Session

AREAS = ["galaxy.are", "gnome.are", "grave.are", "grove.are", "hitower.are"]


def steps(s: Session) -> None:
    """The census scenario: set up the imp with seed 105, then visit every room of these areas."""
    _census.setup(s, 105)
    _census.rooms(s, AREAS)
