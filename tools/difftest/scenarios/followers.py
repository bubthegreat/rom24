"""Followers, groups, split, pets and orders (parity wave 4, Task 15).

Players: the imp (Harnessimp); Lodestar (a level-20 warrior with haggle at
60%); Friend (level 20) and Third (level 5), who follow it.

Sections (act_comm.c unless named):

- follow (1462-1544): no argument, nobody, self, a second follow, nofollow
  (act_info.c do_nofollow, die_follower), following someone who refuses;
  followers walking after their leader (act_move.c move_char 215-233);
- group (1696-1785): the list, nobody, add, remove, the leader itself, a
  follower's own group, someone who does not follow ("$N isn't following
  you.", the imp);
- split (1787-1905): every refusal, silver, gold and both, the remainders,
  a charmed member left out, alone;
- pets (act_obj.c do_list and do_buy 2502-2614, the pet-shop branches) in
  Midgaard (3031, kennel 3032) and New Thalos (9621, kennel 9706): list,
  buy with a name, haggle, too poor, too low a level, a second pet, the
  neck tag;
- order (1609-1694): every refusal, one pet, `all`, a delete, the wait
  state; an order the pet refuses (do_follow 1482-1486 answers "But you'd
  rather follow $N!" to the pet, which has no descriptor; the master sees
  "Ok."); a pet in the group list, following its master, recalling
  with it (act_move.c do_recall 1463-1464);
- the pet across save, quit and a new login: stock save.c fwrite_pet and
  fread_pet (the port's pet_persist), then `stat mob` of the pet,
  `group` and an order. Before the save the pet's level, alignment,
  silver, hitroll, damroll and saving throw (frenzy and bless) differ from
  its prototype, so fwrite_pet's conditional lines (save.c 330-397) are
  written and read back. Its exp stays 0: no stock path gives an NPC exp
  (fight.c group_gain skips NPCs, and do_mset has no exp field);
- a pet ordered out of its master's room refuses (move_char 96-101 sends
  "What?  And leave your beloved master?" to the pet, which has no
  descriptor; the master sees only "Ok."), so it stays and is saved and
  comes back at the next login; a pet left in another room when its owner
  quits is not saved and is lost (save.c 149-150): Third's eagle, left in
  the New Thalos pet shop;
- the charmed skip (update.c mobile_update 386-387): Midgaard's janitor,
  flagged charmed with nothing to follow, leaves trash on the floor for
  two ticks; uncharmed, it picks it up (special.c spec_janitor 850-873).

Each section reseeds and ends with an rngcheck; every move and order is
waited out.
"""

from __future__ import annotations

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from tools.difftest.scenario import Session

IMP = "Harnessimp"
LEADER = "Lodestar"
FRIEND = "Friend"
THIRD = "Third"
SEED = 154000
LAGS = ("north", "south", "east", "west", "up", "down", "order", "recall", "save")
PET_SHOP = 3031
PET_SHOP_THALOS = 9621  # do_buy's "hack to make new thalos pets work": the kennel is 9706
START = 3001  # the Temple of Mota
JANITOR_ROOM = 3014  # midgaard "Market Square": the janitor (3061) is reset at 3065 and wanders


def run(s: Session, who: str, line: str) -> None:
    """Send one line from a player, and wait out the lag if its command word causes one."""
    s.cmd(who, line)
    if line.split(" ", 1)[0] in LAGS:
        s.wait_out(who)


def everyone_waits(s: Session) -> None:
    """Wait out the lag of the leader, the friend and the third player."""
    for who in (LEADER, FRIEND, THIRD):
        s.wait_out(who)


def section_follow(s: Session) -> None:
    """follow and nofollow: the refusals, a second follow, and followers that walk after the leader."""
    s.seed(SEED + 1)
    for line in ("follow", "follow nobody", "follow self", "follow %s" % LEADER):
        run(s, LEADER, line)
    run(s, FRIEND, "follow %s" % LEADER)
    run(s, FRIEND, "follow %s" % LEADER)
    run(s, LEADER, "nofollow")
    run(s, FRIEND, "follow %s" % LEADER)
    run(s, LEADER, "nofollow")
    run(s, FRIEND, "follow %s" % LEADER)
    run(s, THIRD, "follow %s" % LEADER)
    run(s, FRIEND, "follow self")
    run(s, FRIEND, "follow %s" % LEADER)
    run(s, LEADER, "south")
    everyone_waits(s)
    run(s, FRIEND, "rest")
    run(s, LEADER, "north")
    everyone_waits(s)
    run(s, FRIEND, "stand")
    run(s, FRIEND, "north")
    everyone_waits(s)
    s.rngcheck()


def section_group(s: Session) -> None:
    """group: the list, adding, removing, and the refusals."""
    s.seed(SEED + 2)
    for line in (
        "group",
        "group nobody",
        "group %s" % FRIEND,
        "group %s" % FRIEND,
        "group %s" % FRIEND,
        "group %s" % THIRD,
        "group %s" % LEADER,
        "group %s" % IMP,
        "group",
    ):
        run(s, LEADER, line)
    run(s, FRIEND, "group %s" % THIRD)
    run(s, FRIEND, "group")
    run(s, THIRD, "group")
    s.rngcheck()


def section_split(s: Session) -> None:
    """split: each refusal, then silver, gold and both, the remainders, and a charmed member left out."""
    s.seed(SEED + 3)
    s.cmd(IMP, "set char %s gold 100" % LEADER)
    s.cmd(IMP, "set char %s silver 100" % LEADER)
    for line in (
        "split",
        "split 0",
        "split 0 0",
        "split -5",
        "split 5 -1",
        "split 1000",
        "split 0 1000",
        "split 100",
        "split 0 50",
        "split 31 7",
        "split 2",
        "split abc",
        "worth",
    ):
        run(s, LEADER, line)
    run(s, FRIEND, "worth")
    run(s, THIRD, "worth")
    run(s, THIRD, "split 1")
    run(s, LEADER, "group %s" % FRIEND)
    run(s, LEADER, "group %s" % THIRD)
    run(s, LEADER, "split 10")
    run(s, LEADER, "group %s" % FRIEND)
    run(s, LEADER, "group %s" % THIRD)
    s.rngcheck()


def section_pets(s: Session) -> None:
    """Pet shops: list, buy with a name, haggle, too poor, too low a level, a second pet and the neck tag."""
    s.seed(SEED + 4)
    for who in (LEADER, FRIEND, THIRD):
        s.cmd(IMP, "transfer %s %d" % (who, PET_SHOP))
    s.cmd(IMP, "goto %d" % PET_SHOP)
    s.cmd(IMP, "set skill %s haggle 60" % LEADER)
    s.cmd(IMP, "set char %s gold 0" % LEADER)
    s.cmd(IMP, "set char %s silver 0" % LEADER)
    for line in ("list", "list wolf", "buy", "buy nothing", "buy wolf", "sell wolf", "value wolf"):
        run(s, LEADER, line)
    s.cmd(IMP, "set char %s gold 20" % LEADER)
    run(s, THIRD, "buy rottweiler")
    s.cmd(IMP, "set char %s gold 20" % THIRD)
    run(s, THIRD, "buy rottweiler")
    run(s, LEADER, "buy wolf Rover")
    run(s, LEADER, "buy puppy")
    run(s, LEADER, "worth")
    run(s, LEADER, "look")
    run(s, LEADER, "look rover")  # do_buy's neck tag (2597-2601)
    run(s, LEADER, "list")
    s.cmd(IMP, "stat mob rover")
    s.rngcheck()

    # Orders (do_order): refusals, one pet, all, a delete, an order the pet
    # cannot follow.
    s.seed(SEED + 5)
    for line in (
        "order",
        "order rover",
        "order nobody sit",
        "order self sit",
        "order %s sit" % FRIEND,
        "order rover delete",
        "order rover sit",
        "order all stand",
        "order rover follow %s" % FRIEND,
        "order rover group",
        "order all say woof",
    ):
        run(s, LEADER, line)
    run(s, FRIEND, "order rover sit")
    run(s, LEADER, "group rover")
    run(s, LEADER, "group")
    run(s, LEADER, "group %s" % FRIEND)
    run(s, LEADER, "split 9")
    run(s, LEADER, "group %s" % FRIEND)
    # The pet follows its master; it recalls with it (do_recall 1463-1464).
    run(s, LEADER, "south")  # the pet shop's only exit
    everyone_waits(s)
    run(s, LEADER, "look")
    run(s, LEADER, "recall")
    run(s, LEADER, "look")
    s.cmd(IMP, "goto %d" % START)
    s.rngcheck()

    # New Thalos: do_buy's kennel is 9706, not 9622.
    s.seed(SEED + 6)
    s.cmd(IMP, "transfer %s %d" % (THIRD, PET_SHOP_THALOS))
    s.cmd(IMP, "set char %s gold 200" % THIRD)
    s.cmd(IMP, "advance %s 30" % THIRD)
    for line in ("list", "buy eagle", "buy tiger", "look", "group"):
        run(s, THIRD, line)
    s.cmd(IMP, "transfer %s %d" % (THIRD, START))
    s.rngcheck()


def section_persist(s: Session) -> None:
    """The pet across save, quit and a new login (save.c fwrite_pet and
    fread_pet; comm.c nanny CON_READ_MOTD puts it in the room)."""
    s.seed(SEED + 7)
    s.cmd(IMP, "set skill %s all 100" % IMP)
    s.cmd(IMP, "set char %s mana 30000" % IMP)
    s.cmd(IMP, "restore %s" % IMP)
    s.cmd(IMP, "cast armor rover")
    s.wait_out(IMP)
    s.cmd(IMP, "cast 'giant strength' rover")
    s.wait_out(IMP)
    # Hitroll, damroll and saving throw away from the prototype (frenzy:
    # magic.c spell_frenzy; bless: spell_bless), then level, alignment and
    # money (act_wiz.c do_mset).
    s.cmd(IMP, "cast frenzy rover")
    s.wait_out(IMP)
    s.cmd(IMP, "cast bless rover")
    s.wait_out(IMP)
    s.cmd(IMP, "set char rover level 12")
    s.cmd(IMP, "set char rover align 350")
    s.cmd(IMP, "set char rover silver 3")
    s.cmd(IMP, "set char rover gold 7")
    s.cmd(IMP, "stat mob rover")
    run(s, LEADER, "save")
    run(s, LEADER, "quit")
    s.cmd(IMP, "look")
    s.login(LEADER)
    s.cmd(LEADER, "scroll 0")
    run(s, LEADER, "look")
    run(s, LEADER, "group")
    run(s, LEADER, "look rover")
    s.cmd(IMP, "stat mob rover")
    run(s, LEADER, "order rover sit")
    run(s, LEADER, "order rover stand")
    run(s, LEADER, "north")
    run(s, LEADER, "south")
    s.rngcheck()
    # Quitting again with the pet in another room; and Third with its pet.
    s.seed(SEED + 8)
    run(s, LEADER, "order rover south")
    run(s, LEADER, "quit")
    s.login(LEADER)
    s.cmd(LEADER, "scroll 0")
    run(s, LEADER, "look")
    run(s, THIRD, "quit")
    s.login(THIRD)
    s.cmd(THIRD, "scroll 0")
    run(s, THIRD, "look")
    run(s, THIRD, "group")
    s.rngcheck()


def section_charm_skip(s: Session) -> None:
    """A charmed janitor, with trash and a bottle on the floor, runs for steps; then it is not charmed and runs again."""
    s.seed(SEED + 9)
    s.cmd(IMP, "goto %d" % JANITOR_ROOM)
    s.cmd(IMP, "purge")
    s.cmd(IMP, "load mob 3061")  # midgaard "the janitor": spec_janitor
    s.cmd(IMP, "flag mob janitor act + sentinel")
    s.cmd(IMP, "flag mob janitor aff + charm")
    s.cmd(IMP, "load obj 3129")  # "a pair of hand cuffs": trash
    s.cmd(IMP, "drop cuffs")
    s.cmd(IMP, "load obj 3001")  # "a bottle of beer": a drink container
    s.cmd(IMP, "drop bottle")
    for _ in range(3):
        s.step(160)
        everyone_waits(s)
        s.rngcheck()
    s.cmd(IMP, "look")
    s.cmd(IMP, "stat mob janitor")
    s.cmd(IMP, "flag mob janitor aff - charm")
    for _ in range(3):
        s.step(80)
        everyone_waits(s)
        s.rngcheck()
    s.cmd(IMP, "look")
    s.cmd(IMP, "stat mob janitor")
    s.cmd(IMP, "goto %d" % START)


def steps(s: Session) -> None:
    """Make the imp and three players at different levels, then run each followers section."""
    s.make_imp(IMP)
    for who in (LEADER, FRIEND, THIRD):
        s.login(who)
    s.seed(SEED)
    for who in (IMP, LEADER, FRIEND, THIRD):
        s.cmd(who, "scroll 0")
    for who, level in ((LEADER, 20), (FRIEND, 20), (THIRD, 5)):
        s.cmd(IMP, "advance %s %d" % (who, level))
        s.cmd(IMP, "transfer %s %d" % (who, START))
    s.cmd(IMP, "goto %d" % START)
    s.rngcheck()
    section_follow(s)
    section_group(s)
    section_split(s)
    section_pets(s)
    everyone_waits(s)
    section_persist(s)
    everyone_waits(s)
    section_charm_skip(s)
