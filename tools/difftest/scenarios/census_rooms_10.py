"""World census, rooms part 10 of 10 (parity wave 4, Task 9).

The imp visits every room of these stock areas in area.lst order: goto,
look, exits, stat room, with a reseed before each area (_census.rooms).
"""

from __future__ import annotations

from typing import TYPE_CHECKING

from tools.difftest.scenarios import _census

if TYPE_CHECKING:
    from tools.difftest.scenario import Session

AREAS = ["redferne.are", "school.are", "smurf.are", "tohell.are", "trollden.are", "valley.are", "wyvern.are"]


def steps(s: Session) -> None:
    """Visit each room of AREAS with goto, look, exits and stat room (part 10 of 10)."""
    _census.setup(s, 110)
    _census.rooms(s, AREAS)
