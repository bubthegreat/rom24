"""World census, mob descriptions, part 2 of 2 (parity wave 4, Task 9 fix round 1, M1).

Every mob index of these areas, in the scratch room, with a reseed
before each area: load mob, look <mob>, purge (_census.mob_descs).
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
    """The census scenario: set up the imp with seed 304, then look at every mob in these areas."""
    _census.setup(s, 304)
    _census.mob_descs(s, AREAS)
