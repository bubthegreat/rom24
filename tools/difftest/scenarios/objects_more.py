"""Object paths that wave 4 left out (parity wave 5, Task 10).

Players: the imp (Harnessimp); Holder (a level-1 warrior, as created);
Taker (a level-20 warrior). They work in Limbo (limbo.are 2: no mob
lives in its area, and its only exit leads to a ROOM_NO_MOB room, so a
loaded mob stays).

Objects and mobs (stock areas):

- midgaard.are 3011 "a bread" (weight 10), 3050 "a raft" (weight 750),
  3032 "a bag" (a container: get_obj_number counts it 0);
- newthalos.are 9588 "a saddle" (furniture that can be taken; no stock
  furniture has a flag in value[2], so none can be sat, rested or slept
  on as stock ships it: the imp sets the saddle's v0, the number of
  users, and v2, SIT_ON | REST_ON | SLEEP_ON);
- shire.are 1107 "a chicken" (ACT_PET: handler.c can_carry_n and
  can_carry_w give a pet 0).

Sections (act_obj.c):

- give and weight (do_give 804-808): the imp gives Taker rafts until one
  is too heavy ("$N can't carry that much weight."), and Taker gives
  Holder rafts until one is too heavy for him; at a pet, a bread
  ("$N has $S hands full.", can_carry_n 0) and an empty bag, which counts
  0 items, so only its weight stops it;
- the carry-number limit (get_obj 102-107, do_give 798-802): Holder's
  dexterity is set to 3, so he carries MAX_WEAR + 2 * 3 + 1 = 26 items
  (handler.c can_carry_n 774-783), his starting gear among them; he
  picks up breads until the limit ("Bread: you can't carry that many
  items."), tries once more with one, and Taker then gives him one
  ("Holder has his hands full."); after he drops one, Taker's next gift
  goes through;
- furniture in use (get_obj 123-132, do_sacrifice 1786-1795): Holder sits
  on the saddle; Taker tries `get`, `get all` and `sacrifice`, and the
  imp `get` ("Holder appears to be using a saddle."); Holder sleeps on
  it and Taker tries again; then Holder wakes and stands, and Taker
  takes it.

Each section reseeds and ends with an rngcheck, then the imp's `stat
char` and the players' `inventory` show the state it left.
"""

from __future__ import annotations

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from tools.difftest.scenario import Session

IMP = "Harnessimp"
HOLDER = "Holder"
TAKER = "Taker"
SEED = 252000
LIMBO = 2
BREAD = 3011  # midgaard.are "a bread"
RAFT = 3050  # midgaard.are "a raft": weight 750
BAG = 3032  # midgaard.are "a bag"
SADDLE = 9588  # newthalos.are "a saddle": furniture, ITEM_TAKE
CHICKEN = 1107  # shire.are "a chicken": ACT_PET
SADDLE_FLAGS = 16 | 128 | 1024  # merc.h SIT_ON (E) | REST_ON (H) | SLEEP_ON (K)
BREADS = 27  # more than Holder can carry at all (26), whatever he holds already


def state(s: Session, *players: str) -> None:
    """Check the random numbers, then show each player's stats and inventory."""
    s.rngcheck()
    for who in players:
        s.cmd(IMP, "stat char %s" % who)
        s.cmd(who, "inventory")


def clean(s: Session) -> None:
    """Drop everything the players carry and purge the room."""
    for who in (HOLDER, TAKER):
        s.cmd(who, "drop all")
    s.cmd(IMP, "purge")


def section_give_weight(s: Session) -> None:
    """give and weight: rafts until one is too heavy, and a bread and a bag for a pet."""
    s.seed(SEED + 1)
    # Taker (level 20, strength 16: 165 * 10 + 20 * 25 = 2150) takes two
    # rafts; the imp's third is too heavy for him. Holder (level 1: 1675)
    # takes two from Taker; the third, once Taker has it, is too heavy.
    for _ in range(3):
        s.cmd(IMP, "load obj %d" % RAFT)
        s.cmd(IMP, "give raft %s" % TAKER)
    for _ in range(2):
        s.cmd(TAKER, "give raft %s" % HOLDER)
    s.cmd(IMP, "give raft %s" % TAKER)
    s.cmd(TAKER, "give raft %s" % HOLDER)
    s.cmd(IMP, "stat char %s" % HOLDER)
    # A pet carries nothing: a bread fails on the number, an empty bag
    # (0 items) on the weight.
    s.cmd(IMP, "load mob %d" % CHICKEN)
    s.cmd(IMP, "load obj %d" % BREAD)
    s.cmd(IMP, "give bread %s" % TAKER)
    s.cmd(IMP, "load obj %d" % BAG)
    s.cmd(IMP, "give bag %s" % TAKER)
    for line in ("give bread chicken", "give bag chicken", "give raft chicken"):
        s.cmd(TAKER, line)
    s.cmd(IMP, "purge chicken")
    state(s, HOLDER, TAKER)
    clean(s)


def section_carry_number(s: Session) -> None:
    """The carry-number limit: a holder with dexterity 3 picks up loaves, and the taker gives him more."""
    s.seed(SEED + 2)
    s.cmd(IMP, "set char %s dex 3" % HOLDER)
    s.cmd(IMP, "stat char %s" % HOLDER)
    for _ in range(BREADS):
        s.cmd(IMP, "load obj %d" % BREAD)
    s.cmd(IMP, "drop all.bread")
    s.cmd(HOLDER, "get all.bread")
    s.cmd(HOLDER, "get bread")
    s.cmd(TAKER, "get bread")
    s.cmd(TAKER, "give bread %s" % HOLDER)
    s.cmd(HOLDER, "drop bread")
    s.cmd(TAKER, "give bread %s" % HOLDER)
    state(s, HOLDER, TAKER)
    clean(s)


def section_furniture(s: Session) -> None:
    """Furniture: sit, rest and sleep on a saddle, its users, and who may take or sacrifice it."""
    s.seed(SEED + 3)
    s.cmd(IMP, "load obj %d" % SADDLE)
    s.cmd(IMP, "drop saddle")
    s.cmd(IMP, "set obj saddle v0 2")
    s.cmd(IMP, "set obj saddle v2 %d" % SADDLE_FLAGS)
    s.cmd(HOLDER, "sit saddle")
    for line in ("look", "get saddle", "get all", "sacrifice saddle"):
        s.cmd(TAKER, line)
    s.cmd(IMP, "get saddle")
    s.cmd(HOLDER, "sleep saddle")
    s.cmd(TAKER, "get saddle")
    s.cmd(HOLDER, "wake")
    s.cmd(HOLDER, "stand")
    s.cmd(TAKER, "get saddle")
    state(s, HOLDER, TAKER)
    clean(s)


def steps(s: Session) -> None:
    """Make the imp and two players in Limbo, then run each object section."""
    s.make_imp(IMP)
    s.login(HOLDER)
    s.login(TAKER)
    s.seed(SEED)
    for who in (IMP, HOLDER, TAKER):
        s.cmd(who, "scroll 0")
    s.cmd(IMP, "advance %s 20" % TAKER)
    s.cmd(IMP, "goto %d" % LIMBO)
    for who in (HOLDER, TAKER):
        s.cmd(IMP, "transfer %s %d" % (who, LIMBO))
    s.rngcheck()
    section_give_weight(s)
    section_carry_number(s)
    section_furniture(s)
