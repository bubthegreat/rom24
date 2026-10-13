"""World census, rooms part 7 of 10 (parity wave 4, Task 9).

The imp visits every room of these stock areas in area.lst order: goto,
look, exits, stat room, with a reseed before each area (_census.rooms).
"""

from tools.difftest.scenarios import _census

AREAS = ["mirror.are", "mobfact.are", "moria.are"]


def steps(s):
    _census.setup(s, 107)
    _census.rooms(s, AREAS)
