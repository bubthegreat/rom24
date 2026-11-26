"""World census, rooms part 4 of 10 (parity wave 4, Task 9).

The imp visits every room of these stock areas in area.lst order: goto,
look, exits, stat room, with a reseed before each area (_census.rooms).
"""

from __future__ import annotations

from typing import TYPE_CHECKING

from tools.difftest.scenarios import _census

if TYPE_CHECKING:
    from tools.difftest.scenario import Session

AREAS = ["drow.are", "thalos.are", "dwarven.are", "dylan.are", "eastern.are"]


def steps(s: Session) -> None:
    _census.setup(s, 104)
    _census.rooms(s, AREAS)
