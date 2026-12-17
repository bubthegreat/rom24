"""Autoquit, and area resets with a player present (parity wave 4, Task 11).

The Task 10 idle sweeps ran 4,000 passes. Two update paths need more:

- **Area resets with a player in the area.** Stock update.c area_update
  (once a PULSE_AREA, 480 passes) ages each area. An area with a player
  resets at age 15, one without at age 3, and any area at age 31. A
  player who walks into an empty area sets its age to 0 (handler.c
  char_to_room). After a reset the age is number_range(0, 3), the mud
  school's is 13, and an area left with no player is marked empty. So
  Midgaard, with the imp in it, resets 15 area pulses (7,200 passes)
  after the imp walks in. reset_room skips an 'O' reset while a player
  is in the area (db.c reset_room). The imp has `wiznet resets` on, so
  every area's reset message comes at its pass on both servers.
- **Autoquit.** Stock char_update (update.c 621-629, 828-834) quits a
  mortal whose idle timer is past 30, at the 32nd tick with no input
  (PULSE_TICK is 240 passes): the void at timer 12 (update.c 684-699),
  then do_quit, which saves and closes the connection. The mortal's last
  room is saved as the room it left for the void (save.c fwrite_char).

The mortal is a new level-1 character, moved by the imp to Midgaard's
temple (3001), where the imp waits. Then nothing but the imp's rngstat
(every 4 passes) runs for 8,400 passes. Then the mortal logs in again
(back in the temple), and the imp visits every Midgaard room with `goto`
(act_wiz.c do_goto ends with do_look "auto"), with holy light, so the
mobs and objects each room holds after the reset are compared.
"""

from __future__ import annotations

from typing import TYPE_CHECKING

from tools.difftest.scenarios import _census

if TYPE_CHECKING:
    import pathlib

    from tools.difftest.scenario import Session

IMP = _census.IMP
MORTAL = "Autoquitter"
TEMPLE = 3001  # Midgaard's temple
SETUP_SEED = 1200
IDLE_SEED = 1201
CENSUS_SEED = 1202
IDLE_CHECKS = 2100  # 2,100 x (3 + 1) = 8,400 passes: past the 7,200 of age 15 and the 32 ticks of autoquit
IDLE_GAP = 3
WIZNET = ["on", "resets", "logins", "newbies", "links", "sites"]


def midgaard_rooms(area_dir: pathlib.Path = _census.AREA_DIR) -> list[int]:
    """The room vnums of midgaard.are, or an empty list if the area is not found."""
    for area in _census.load_areas(area_dir):
        if area.file == "midgaard.are":
            return list(area.rooms)
    return []


def steps(s: Session) -> None:
    """The imp and a mortal idle in Midgaard while the imp checks the RNG count, to see area resets with a player
    present and autoquit.
    """
    s.make_imp(IMP)
    s.cmd(IMP, "holylight")
    for flag in WIZNET:
        s.cmd(IMP, "wiznet %s" % flag)
    s.seed(SETUP_SEED)
    s.cmd(IMP, "goto %d" % TEMPLE)
    s.login(MORTAL)
    s.cmd(IMP, "transfer %s" % MORTAL)
    s.rngcheck()
    s.seed(IDLE_SEED)
    s.rngcheck()
    for _ in range(IDLE_CHECKS):
        s.step(IDLE_GAP)
        s.rngcheck()
    # The autoquit saved the mortal: back in the temple, not in limbo.
    s.login(MORTAL)
    s.cmd(MORTAL, "look")
    s.cmd(MORTAL, "score")
    s.rngcheck()
    s.cmd(MORTAL, "quit")
    s.seed(CENSUS_SEED)
    for vnum in midgaard_rooms():
        s.cmd(IMP, "goto %d" % vnum)
    s.rngcheck()
