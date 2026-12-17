"""World census, room extra descriptions (parity wave 4, Task 9 fix round 1, M1).

Every room with extra descriptions, in area.lst order, with a reseed
before each area: goto, then look <keyword> for each one
(_census.room_descs).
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
    """The census scenario: set up the imp with seed 301, then look at the extra descriptions of each room."""
    _census.setup(s, 301)
    _census.room_descs(s, AREAS)
