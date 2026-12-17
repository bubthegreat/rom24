"""obj_update's item types, and the janitor, fido and thief spec_funs
(parity wave 4, Task 15).

Players: the imp (Harnessimp); Owner (a level-10 warrior who carries the
decaying objects); Victim (a level-51 warrior: the thief's mark, and no
aggressive mob below level 46 attacks it, update.c aggr_update).

obj_update (update.c 849-985) runs once a tick. Each object below gets
`set obj <name> timer 2` from the imp (act_wiz.c do_oset), so it decays at
the second tick. The cases, by item type and place:

- a fountain on the floor ("$p dries up."), a torch on the floor (the
  default "$p crumbles into dust."), a portal ("$p fades out of
  existence."), a potion Owner carries ("$p has evaporated from
  disuse.");
- a bag on the floor with a bread in it ("crumbles into dust"; the bread
  goes with it);
- a bread inside a box on the floor, and a potion inside a bag Owner
  carries: stock obj_to_obj sets in_room and carried_by to NULL
  (handler.c 1793-1810), so these decay with no message at all;
- a bread inside the donation pit (3010) at the altar: the same, so the
  pit check (update.c 943-944) never runs;
- a floating disc (limbo.are 23, a WEAR_FLOAT container) worn by Owner,
  with a bread in it ("flickers and vanishes, spilling its contents on the
  floor", to Owner and the room; the bread falls to the floor), and an
  empty one worn by Victim ("$p flickers and vanishes.");
- a ring a shop keeper carries (the grocer, 3002, after Owner sells it):
  no message, and the keeper gets cost / 5 silver (update.c 928-932).

Then the spec_funs (special.c), in Limbo with only the imp and Victim:
spec_janitor (850-873: drink containers, trash and anything under 10
silver, one a pulse; not a lantern or a fountain), spec_fido (758-785: a
mob corpse, its contents to the floor) and spec_thief (999-1046: number_bits
and number_range against Victim's coins). Each mob is flagged sentinel so
it stays (mobile_update's wander would take it away).
"""

from __future__ import annotations

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from tools.difftest.scenario import Session

IMP = "Harnessimp"
OWNER = "Owner"
VICTIM = "Victim"
SEED = 155000
LIMBO = 2
ALTAR = 3054
GROCER = 3010
PULSE_TICK = 240


def keepalive(s: Session) -> None:
    """Wait out each player's lag, so no one is dragged off by a timer or a mob."""
    for who in (OWNER, VICTIM):
        s.wait_out(who)


def timed(s: Session, vnum: int, keyword: str, timer: int = 2) -> None:
    """Load an object and set its timer, so it decays at the second tick."""
    s.cmd(IMP, "load obj %d" % vnum)
    s.cmd(IMP, "set obj %s timer %d" % (keyword, timer))


def section_decay(s: Session) -> None:
    """Objects that decay by item type and place: floor, carried, in a bag, in a box and in the donation pit."""
    s.seed(SEED + 1)
    s.cmd(IMP, "goto %d" % LIMBO)
    # Carried by Owner (first: do_put finds a bag on the floor before the
    # imp's own, handler.c get_obj_here).
    timed(s, 3083, "potion")
    s.cmd(IMP, "give potion %s" % OWNER)
    s.cmd(IMP, "load obj 3032")
    timed(s, 3084, "serious")  # "a potion of cure serious wounds"
    s.cmd(IMP, "put serious bag")
    s.cmd(IMP, "give bag %s" % OWNER)
    # On the floor.
    timed(s, 3135, "fountain")  # not takeable: load puts it in the room
    s.cmd(IMP, "load obj 3030")
    s.cmd(IMP, "drop torch")
    s.cmd(IMP, "set obj torch timer 2")
    timed(s, 25, "gate")  # limbo.are "a shimmering gate" (portal)
    s.cmd(IMP, "load obj 3032")  # a bag ...
    s.cmd(IMP, "load obj 3011")
    s.cmd(IMP, "put bread bag")
    s.cmd(IMP, "set obj bag timer 2")
    s.cmd(IMP, "drop bag")  # ... that decays with a bread in it
    s.cmd(IMP, "load obj 3033")  # a box ...
    timed(s, 3011, "bread")
    s.cmd(IMP, "put bread box")
    s.cmd(IMP, "drop box")  # ... with a decaying bread in it
    # Floating discs, worn: one holds a bread.
    for who in (OWNER, VICTIM):
        timed(s, 23, "disc")
        s.cmd(IMP, "set obj disc v0 100")
        s.cmd(IMP, "set obj disc v3 50")
        s.cmd(IMP, "give disc %s" % who)
        s.cmd(who, "wear disc")
    s.cmd(IMP, "load obj 3011")
    s.cmd(IMP, "give bread %s" % OWNER)
    s.cmd(OWNER, "put bread disc")
    # A disc on the floor and one Owner only carries, each with a bread:
    # stock's message reads CAN_WEAR(obj, ITEM_WEAR_FLOAT) (update.c 917),
    # but only a disc worn at WEAR_FLOAT saves its contents (951-979).
    # `set obj disc extra 0` clears ITEM_MELT_DROP, so the drop keeps it.
    for where in ("carried", "floor"):  # the floor one last: get_obj_here looks in the room first
        timed(s, 23, "disc")
        s.cmd(IMP, "set obj disc v0 100")
        s.cmd(IMP, "set obj disc v3 50")
        s.cmd(IMP, "set obj disc extra 0")
        s.cmd(IMP, "load obj 3011")
        s.cmd(IMP, "put bread disc")
        if where == "floor":
            s.cmd(IMP, "drop disc")
        else:
            s.cmd(IMP, "give disc %s" % OWNER)
    s.cmd(OWNER, "inventory")
    s.cmd(OWNER, "equipment")
    s.cmd(IMP, "look")
    # The pit.
    s.cmd(IMP, "goto %d" % ALTAR)
    timed(s, 3011, "bread")
    s.cmd(IMP, "put bread pit")
    s.cmd(IMP, "look in pit")
    # The grocer's ring: a keeper takes no gifts ("Sorry, you'll have to
    # sell that.", act_obj.c do_give 784-789), so Owner sells it. do_sell
    # keeps a timer the object already has (2923-2926). Not a lantern: the
    # grocer stocks those, and obj_to_keeper destroys a sold copy of an
    # ITEM_INVENTORY ware (2390-2394).
    s.cmd(IMP, "goto %d" % GROCER)
    s.cmd(IMP, "transfer %s %d" % (OWNER, GROCER))
    timed(s, 3043, "ring")  # "a ring of protection": treasure, cost 640
    s.cmd(IMP, "give ring %s" % OWNER)
    s.cmd(OWNER, "sell ring")
    s.cmd(IMP, "stat mob grocer")
    s.cmd(IMP, "transfer %s %d" % (OWNER, LIMBO))
    s.cmd(IMP, "goto %d" % LIMBO)
    s.rngcheck()
    for _ in range(2 * PULSE_TICK // 80 + 1):
        s.step(80)
        keepalive(s)
    s.rngcheck()
    s.cmd(IMP, "look")
    s.cmd(IMP, "look in box")
    s.cmd(OWNER, "inventory")
    s.cmd(OWNER, "equipment")
    s.cmd(OWNER, "look in bag")
    s.cmd(VICTIM, "equipment")
    s.cmd(IMP, "goto %d" % ALTAR)
    s.cmd(IMP, "look in pit")
    s.cmd(IMP, "goto %d" % GROCER)
    s.cmd(IMP, "stat mob grocer")
    s.cmd(IMP, "goto %d" % LIMBO)
    s.cmd(OWNER, "drop all")
    s.cmd(IMP, "purge")


def section_janitor(s: Session) -> None:
    """A janitor mob works over four steps on floor items, among them a fountain that cannot be taken."""
    s.seed(SEED + 2)
    s.cmd(IMP, "transfer %s 3001" % OWNER)  # out of the way of the mobs
    s.cmd(IMP, "load obj 3135")  # a fountain: not takeable
    for vnum, keyword in ((3031, "lantern"), (3011, "bread"), (3129, "cuffs"), (3001, "bottle")):
        s.cmd(IMP, "load obj %d" % vnum)
        s.cmd(IMP, "drop %s" % keyword)
    s.cmd(IMP, "load mob 3061")  # "the janitor"
    s.cmd(IMP, "flag mob janitor act + sentinel")
    for _ in range(4):
        s.step(10)
        s.rngcheck()
    s.cmd(IMP, "look")
    s.cmd(IMP, "stat mob janitor")
    s.cmd(IMP, "purge")


def section_fido(s: Session) -> None:
    """A beggar is slain with bread given, then a fido mob acts for three steps in the room."""
    s.seed(SEED + 3)
    s.cmd(IMP, "load mob 3065")  # the beggar
    s.cmd(IMP, "load obj 3011")
    s.cmd(IMP, "give bread beggar")
    s.cmd(IMP, "slay beggar")
    s.cmd(IMP, "look")
    s.cmd(IMP, "load mob 3062")  # "the beastly fido"
    s.cmd(IMP, "flag mob fido act + sentinel")
    for _ in range(3):
        s.step(10)
        s.rngcheck()
    s.cmd(IMP, "look")
    s.cmd(IMP, "purge")


def section_thief(s: Session) -> None:
    """A thief mob works on a victim with coins, awake and then asleep, with an rngcheck at each step."""
    s.seed(SEED + 4)
    s.cmd(IMP, "set char %s gold 1000" % VICTIM)
    s.cmd(IMP, "set char %s silver 1000" % VICTIM)
    s.cmd(IMP, "load mob 3005")  # "the thief": spec_thief, hidden and sneaking
    s.cmd(IMP, "flag mob thief act + sentinel")
    # At level 20 it takes up to UMIN(number_range(1, 20), 10) percent.
    s.cmd(IMP, "set char thief level 20")
    for _ in range(20):
        s.step(20)
        s.rngcheck()
        s.wait_out(VICTIM)
    s.cmd(VICTIM, "worth")
    s.cmd(IMP, "stat mob thief")
    # Asleep, the victim loses coins with no "discover" roll.
    s.cmd(VICTIM, "sleep")
    for _ in range(20):
        s.step(20)
        s.rngcheck()
    s.cmd(VICTIM, "wake")
    s.cmd(VICTIM, "worth")
    s.cmd(IMP, "stat mob thief")
    s.cmd(IMP, "purge")


def steps(s: Session) -> None:
    """Make the imp and two players, then run the decay, janitor, fido and thief sections."""
    s.make_imp(IMP)
    s.login(OWNER)
    s.login(VICTIM)
    s.seed(SEED)
    for who in (IMP, OWNER, VICTIM):
        s.cmd(who, "scroll 0")
    s.cmd(IMP, "holylight")  # the imp sees the hidden thief (stat, flag)
    s.cmd(IMP, "advance %s 10" % OWNER)
    s.cmd(IMP, "advance %s 51" % VICTIM)
    for who in (OWNER, VICTIM):
        s.cmd(IMP, "transfer %s %d" % (who, LIMBO))
    s.rngcheck()
    section_decay(s)
    keepalive(s)
    section_janitor(s)
    section_fido(s)
    keepalive(s)
    section_thief(s)
