"""World census, mob indexes part 2 of 2 (parity wave 4, Task 9).

Every mob index of these stock areas, one at a time in the scratch room,
with a reseed (the vnum) before each load (_census.mobs).
"""

from __future__ import annotations

from typing import TYPE_CHECKING

from tools.difftest.scenarios import _census

if TYPE_CHECKING:
    from tools.difftest.scenario import Session

AREAS = [
    "hood.are",
    "limbo.are",
    "mahntor.are",
    "marsh.are",
    "mega1.are",
    "midennir.are",
    "mirror.are",
    "mobfact.are",
    "moria.are",
    "newthalos.are",
    "nirvana.are",
    "ofcol.are",
    "olympus.are",
    "pyramid.are",
    "quifael.are",
    "sewer.are",
    "redferne.are",
    "school.are",
    "smurf.are",
    "tohell.are",
    "trollden.are",
    "valley.are",
    "wyvern.are",
]


def steps(s: Session) -> None:
    """The census scenario: set up the imp with seed 202, then load and stat every mob index of these areas."""
    _census.setup(s, 202)
    _census.mobs(s, AREAS)
