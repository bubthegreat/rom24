"""World census, object extra descriptions (parity wave 4, Task 9 fix round 1, M1).

Every object index with extra descriptions, in the scratch room, with a
reseed before each area: load obj, look <keyword> for each one, then
clear it away (_census.obj_descs).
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
    """Load each object of AREAS that has extra descriptions and look at each keyword."""
    _census.setup(s, 302)
    _census.obj_descs(s, AREAS)
