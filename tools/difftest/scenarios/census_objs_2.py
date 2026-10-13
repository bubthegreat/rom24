"""World census, object indexes part 2 of 2 (parity wave 4, Task 9).

Every object index of these stock areas, one at a time in the scratch room,
with a reseed (the vnum) before each load (_census.objs).
"""

from tools.difftest.scenarios import _census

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


def steps(s):
    _census.setup(s, 212)
    _census.objs(s, AREAS)
