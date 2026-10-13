"""World census, mob descriptions, part 2 of 2 (parity wave 4, Task 9 fix round 1, M1).

Every mob index of these areas, in the scratch room, with a reseed
before each area: load mob, look <mob>, purge (_census.mob_descs).
"""

from tools.difftest.scenarios import _census

AREAS = ['hood.are', 'limbo.are', 'mahntor.are', 'marsh.are', 'mega1.are', 'midennir.are', 'mirror.are', 'mobfact.are', 'moria.are', 'newthalos.are', 'nirvana.are', 'ofcol.are', 'olympus.are', 'pyramid.are', 'quifael.are', 'sewer.are', 'redferne.are', 'school.are', 'smurf.are', 'tohell.are', 'trollden.are', 'valley.are', 'wyvern.are']


def steps(s):
    _census.setup(s, 304)
    _census.mob_descs(s, AREAS)
