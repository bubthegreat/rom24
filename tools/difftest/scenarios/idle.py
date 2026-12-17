"""The idle lockstep sweep of the update loops (parity wave 4, Task 10).

One imp waits in a quiet room while both servers run 4,000 passes (about
16 game hours: PULSE_TICK is 240 passes, 60 seconds of 4), with an rngcheck
every 4 passes (3 idle passes, then the rngstat pass). Nothing but the
update loops draws in those passes: update.c update_handler runs
area_update, song_update, mobile_update, violence_update, weather_update,
char_update, obj_update and aggr_update, so the first count that differs
names the pulse whose update drew differently.

The quiet room is Midgaard's Park Entrance (3105): outdoors, so the imp
sees weather_update's messages, and ROOM_NO_MOB with no reset, so no mob
wanders in (update.c 447, mobile_update's wander test).

Then the census: the imp visits each room that an 'M' reset fills, in
stock area order, and `goto` shows it (act_wiz.c do_goto ends with
do_look "auto", the same text as a plain look for an imp without
COMM_BRIEF). After 4,000 passes of wandering, the mobs each room still
holds must be the same on both servers. Reseed per area, as the Task 9
census does, with an rngcheck at the end of each area.
"""

from __future__ import annotations

from typing import TYPE_CHECKING

from tools.difftest.scenarios import _census

if TYPE_CHECKING:
    import pathlib

    from tools.difftest.scenario import Session

IMP = _census.IMP
QUIET_ROOM = 3105
IDLE_SEED = 1010
IDLE_CHECKS = 1000  # 1000 x (3 + 1) = 4000 passes
IDLE_GAP = 3


def mob_rooms(area_dir: pathlib.Path = _census.AREA_DIR) -> list[tuple[int, _census.Area, list[int]]]:
    """(area index, area, [room vnums with an 'M' reset]) in area.lst order."""
    areas = _census.load_areas(area_dir)
    filled = set()  # a reset may fill a room of another area
    for area in areas:
        filled |= set(area.room_mobs)
    out = []
    for index, area in enumerate(areas):
        rooms = [vnum for vnum in area.rooms if vnum in filled]
        if rooms:
            out.append((index, area, rooms))
    return out


def steps(s: Session) -> None:
    """The imp waits in the quiet room for many passes with an rngcheck every few passes, then visits each room
    that an M reset fills.
    """
    s.make_imp(IMP)
    s.cmd(IMP, "goto %d" % QUIET_ROOM)
    s.seed(IDLE_SEED)
    s.rngcheck()
    for _ in range(IDLE_CHECKS):
        s.step(IDLE_GAP)
        s.rngcheck()
    for index, _area, rooms in mob_rooms():
        s.seed(_census.area_seed(index))
        for vnum in rooms:
            s.cmd(IMP, "goto %d" % vnum)
        s.rngcheck()
