"""The idle sweep with a mortal (parity wave 4, Task 10).

The ``idle`` scenario's imp reaches only part of the update loops: stock
update.c char_update skips the light, the idle timer, the void and the
conditions for an immortal (update.c 662-705: `ch->level <
LEVEL_IMMORTAL`), gain_condition returns at once for one (update.c
337-338), and aggr_update skips one (update.c 1016-1020). So here a new
mortal waits too, with no input at all for 4,000 passes, while the imp
runs rngstat every 4 passes. The imp sets the mortal up first, so each
of those paths draws or speaks within the 16 game hours:

- hit_gain and mana_gain draw for a PC below its maximum (update.c
  147-285): `set char` raises the mortal's maximums far above its points;
- conditions: low hunger, thirst and drunk give "You are hungry.",
  "You are thirsty." and "You are sober." (update.c 333-366);
- a torch with 7 hours left flickers and goes out (update.c 664-679);
- affects with different durations tick down, draw number_range(0, 4)
  each hour, and wear off with their messages (update.c 707-733); calm
  (on everyone in the room, the imp too) gives two affects of one type
  that end in the same hour, so the paf_next rule for the message runs
  (update.c 720-722);
- objects with a timer decay, one carried and three on the floor; two
  of them end in the same hour, so the order of their messages is the
  order obj_update walks object_list (newest first: db.c create_object
  prepends; decay is update.c 903-981);
- a fireproofed lantern on the floor: its affect ticks and draws in
  obj_update too, and wears off with its message (update.c 863-900);
- after 12 hours with no input, the mortal goes to the void (update.c
  684-699), and returns when it types again (comm.c stop_idling);
- aggr_update runs every pass for the mortal's room (update.c
  1003-1075): mud school's aggressive monster (3704, level 1, sentinel)
  sees the level-10 mortal and draws number_bits(1) each pass, but finds
  no victim (`ch->level >= vch->level - 5` fails), so there is no fight;
  the wimpy aggressive monster (3705) stops at ACT_WIMPY for an awake
  mortal and draws nothing.

The quiet room is the same as ``idle``'s: Midgaard's Park Entrance
(3105), outdoors, ROOM_NO_MOB, no reset. The imp casts at level 60 after
`set skill` (a warrior imp knows no spells: magic.c do_cast 322-330) and
waits out each cast's lag (Global Constraints: "Sweep scenarios wait
out lag"). Stock has no mset or sset in its command table: it reaches
them through `set char` and `set skill` (act_wiz.c do_set).
"""

from __future__ import annotations

from typing import TYPE_CHECKING

from tools.difftest.scenarios import _census

if TYPE_CHECKING:
    from tools.difftest.scenario import Session

IMP = _census.IMP
MORTAL = "Idler"
QUIET_ROOM = 3105
SETUP_SEED = 1020
IDLE_SEED = 1021
IDLE_CHECKS = 1000  # 1000 x (3 + 1) = 4000 passes
IDLE_GAP = 3

TORCH = 3030  # midgaard.are "a torch", light, 50 hours
LANTERN = 3031  # midgaard.are "a hooded brass lantern", light
BISCUIT = 3153  # midgaard.are "a biscuit", food
BREAD = 3011  # midgaard.are "a bread", food
ROLL = 3012  # midgaard.are "a cinnamon roll", food
DANISH = 3014  # midgaard.are "a blueberry danish", food
AGGRESSIVE = 3704  # school.are "the aggressive monster", level 1, sentinel
WIMPY = 3705  # school.are "the wimpy aggressive monster", level 1, sentinel

SPELLS = ["sanctuary", "bless", "haste", "'giant strength'", "armor"]


def steps(s: Session) -> None:
    """Set up a mortal and the imp as the module says, then let the mortal idle with no input while the imp checks
    the RNG count.
    """
    s.make_imp(IMP)
    s.login(MORTAL)
    s.seed(SETUP_SEED)
    s.cmd(IMP, "goto %d" % QUIET_ROOM)
    s.cmd(IMP, "transfer %s" % MORTAL)
    s.cmd(IMP, "advance %s 10" % MORTAL)
    # The imp: every spell at 100%, and the mana to cast them.
    s.cmd(IMP, "set skill %s all 100" % IMP)
    s.cmd(IMP, "set char %s mana 5000" % IMP)
    s.cmd(IMP, "restore %s" % IMP)
    # The mortal: far below its maximums, and nearly hungry, thirsty and sober.
    s.cmd(IMP, "set char %s hp 500" % MORTAL)
    s.cmd(IMP, "set char %s mana 500" % MORTAL)
    s.cmd(IMP, "set char %s move 500" % MORTAL)
    s.cmd(IMP, "set char %s hunger 2" % MORTAL)
    s.cmd(IMP, "set char %s thirst 3" % MORTAL)
    s.cmd(IMP, "set char %s drunk 2" % MORTAL)
    # A torch with 7 hours left, held by the mortal.
    s.cmd(IMP, "load obj %d" % TORCH)
    s.cmd(IMP, "set obj torch v2 7")
    s.cmd(IMP, "give torch %s" % MORTAL)
    s.cmd(IMP, "force %s hold torch" % MORTAL)
    # A biscuit that decays on the floor, and bread that decays in the
    # mortal's hands.
    s.cmd(IMP, "load obj %d" % BISCUIT)
    s.cmd(IMP, "set obj biscuit timer 4")
    s.cmd(IMP, "drop biscuit")
    s.cmd(IMP, "load obj %d" % BREAD)
    s.cmd(IMP, "set obj bread timer 6")
    s.cmd(IMP, "give bread %s" % MORTAL)
    # Two that end in the same hour: object_list order.
    s.cmd(IMP, "load obj %d" % ROLL)
    s.cmd(IMP, "set obj cinnamon timer 2")
    s.cmd(IMP, "drop cinnamon")
    s.cmd(IMP, "load obj %d" % DANISH)
    s.cmd(IMP, "set obj danish timer 2")
    s.cmd(IMP, "drop danish")
    for spell in SPELLS:
        s.cmd(IMP, "cast %s %s" % (spell, MORTAL))
        s.wait_out(IMP)
    s.cmd(IMP, "cast calm")
    s.wait_out(IMP)
    s.cmd(IMP, "load obj %d" % LANTERN)
    s.cmd(IMP, "cast fireproof lantern")
    s.wait_out(IMP)
    s.cmd(IMP, "drop lantern")
    s.cmd(IMP, "load mob %d" % AGGRESSIVE)
    s.cmd(IMP, "load mob %d" % WIMPY)
    s.rngcheck()
    s.seed(IDLE_SEED)
    s.rngcheck()
    for _ in range(IDLE_CHECKS):
        s.step(IDLE_GAP)
        s.rngcheck()
    # The mortal types again: back from the void, then its state.
    s.cmd(MORTAL, "score")
    s.cmd(MORTAL, "affects")
    s.cmd(MORTAL, "inventory")
    s.cmd(IMP, "look")
    s.rngcheck()
