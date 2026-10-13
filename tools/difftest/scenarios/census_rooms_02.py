"""World census, rooms part 2 of 10 (parity wave 4, Task 9).

The imp visits every room of these stock areas in area.lst order: goto,
look, exits, stat room, with a reseed before each area (_census.rooms).
"""

from tools.difftest.scenarios import _census

AREAS = ["plains.are", "haon.are", "air.are", "arachnos.are", "astral.are"]


def steps(s):
    _census.setup(s, 102)
    _census.rooms(s, AREAS)
