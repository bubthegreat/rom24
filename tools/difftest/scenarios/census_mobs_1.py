"""World census, mob indexes part 1 of 2 (parity wave 4, Task 9).

Every mob index of these stock areas, one at a time in the scratch room,
with a reseed (the vnum) before each load (_census.mobs).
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
    """The census scenario: set up the imp with seed 201, then load and stat every mob index of these areas."""
    _census.setup(s, 201)
    _census.mobs(s, AREAS)
