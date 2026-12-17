"""World census, mob descriptions, part 1 of 2 (parity wave 4, Task 9 fix round 1, M1).

Every mob index of these areas, in the scratch room, with a reseed
before each area: load mob, look <mob>, purge (_census.mob_descs).
"""

from __future__ import annotations

from typing import TYPE_CHECKING

from tools.difftest.scenarios import _census

if TYPE_CHECKING:
    from tools.difftest.scenario import Session

AREAS = [
    "immort.are",
    "ofcol2.are",
    "shire.are",
    "midgaard.are",
    "plains.are",
    "haon.are",
    "air.are",
    "arachnos.are",
    "astral.are",
    "canyon.are",
    "catacomb.are",
    "chapel.are",
    "daycare.are",
    "draconia.are",
    "dream.are",
    "drow.are",
    "thalos.are",
    "dwarven.are",
    "dylan.are",
    "eastern.are",
    "galaxy.are",
    "gnome.are",
    "grave.are",
    "grove.are",
    "hitower.are",
]


def steps(s: Session) -> None:
    """Load each mob of AREAS in the scratch room and look at it (part 1 of 2)."""
    _census.setup(s, 303)
    _census.mob_descs(s, AREAS)
