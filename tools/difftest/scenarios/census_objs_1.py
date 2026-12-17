"""World census, object indexes part 1 of 2 (parity wave 4, Task 9).

Every object index of these stock areas, one at a time in the scratch room,
with a reseed (the vnum) before each load (_census.objs).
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
    """Load each object index of AREAS, one at a time in the scratch room (part 1 of 2)."""
    _census.setup(s, 211)
    _census.objs(s, AREAS)
