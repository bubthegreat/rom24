"""A whole character across save, quit and reload, and across a reboot
(parity wave 4, Task 17).

Stock save.c save_char_obj (106-157) writes the character (fwrite_char
164-328), its carried objects (fwrite_obj 405-537, contents first: so
fread_obj rebuilds the same nesting) and its pet (fwrite_pet 330-403);
load_char_obj (539-725), fread_char (727-1127), fread_pet (1129-1342) and
fread_obj (1344-1664) read them back, and the nanny puts the pet next to
its master (comm.c 2123-2127). The port keeps JSON pfiles (Global
Constraints: "pfiles and areas are JSON"); what the player and the imp
see must be the same.

Keepsake (a level-30 warrior) gets: a title; three aliases; a
description; wimpy; affects from the imp's spells (armor, bless, giant
strength, haste, sanctuary, fly, infravision, frenzy, shield); worn gear
(cap, jerkin, belt, bracers, rings, necklace, cape); a bag holding a box
that holds a dagger and a bread; and a pet wolf, Shadow, from the
Midgaard pet shop (3031).

The snapshot (score, inventory, equipment, affects, alias, worth,
practice, group, look in the bag, the box inside it, the pet, and the
imp's `stat char` and `stat mob`) is taken three times: before, after
save + quit + login, and after a reboot and a second boot (s.restart).
Each part reseeds and ends with an rngcheck; save and the moves are
waited out.
"""

from __future__ import annotations

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from tools.difftest.scenario import Session

SEED = 173000
IMP = "Harnessimp"
KEEPER = "Keepsake"
LIMBO = 2  # quiet: no mob lives in its area
PET_SHOP = 3031
PET = "shadow"
SPELLS = (  # each one TAR_CHAR_DEFENSIVE in stock const.c, so the imp can cast it on Keepsake
    "armor",
    "bless",
    "giant strength",
    "haste",
    "sanctuary",
    "fly",
    "infravision",
    "frenzy",
    "shield",
)
WEAR_KIT = (
    (3061, "cap"),
    (3060, "jerkin"),
    (3053, "belt"),
    (3052, "bracer"),
    (3052, "bracer"),
    (3043, "ring"),
    (3043, "ring"),
    (1509, "necklace"),
    (3361, "cape"),
)
LAGS = ("save", "north", "south", "east", "west", "up", "down", "recall", "cast")


def run(s: Session, who: str, line: str) -> None:
    """Run the command as the keeper, and wait out the lag if it lags."""
    s.cmd(who, line)
    if line.split(" ", 1)[0] in LAGS:
        s.wait_out(who)


def give(s: Session, vnum: int, keyword: str) -> None:
    """Have the imp load the object and give it to the keeper."""
    s.cmd(IMP, "load obj %d" % vnum)
    s.cmd(IMP, "give %s %s" % (keyword, KEEPER))


def snapshot(s: Session) -> None:
    """Show the keeper's state with the information commands, and the imp's stat of the keeper and the pet."""
    for line in (
        "score",
        "inventory",
        "equipment",
        "affects",
        "alias",
        "worth",
        "practice",
        "group",
        "look",
        "look in bag",
        "get box bag",
        "look in box",
        "put box bag",
        "look %s" % PET,
    ):
        run(s, KEEPER, line)
    s.cmd(IMP, "stat char %s" % KEEPER)
    s.cmd(IMP, "stat mob %s" % PET)


def build(s: Session) -> None:
    """Build the keeper: level, gold, title, aliases, description, wimpy, affects and carried objects."""
    s.seed(SEED + 1)
    s.cmd(IMP, "advance %s 30" % KEEPER)
    s.cmd(IMP, "set char %s gold 60" % KEEPER)
    for line in (
        "title the Keeper of Small Things",
        "alias gg get all",
        "alias lk look",
        "alias sayhi say Hello there!",
        "description + Keepsake keeps small things in a bag.",
        "description + A wolf follows close behind.",
        "wimpy 40",
        "sayhi",
    ):
        run(s, KEEPER, line)
    # The pet (act_obj.c do_buy, the pet-shop branch 2502-2614).
    s.cmd(IMP, "transfer %s %d" % (KEEPER, PET_SHOP))
    run(s, KEEPER, "buy wolf Shadow")
    run(s, KEEPER, "south")
    run(s, KEEPER, "recall")
    s.cmd(IMP, "transfer %s %d" % (KEEPER, LIMBO))
    s.cmd(IMP, "transfer %s %d" % (PET, LIMBO))
    s.rngcheck()

    s.seed(SEED + 2)
    for vnum, keyword in WEAR_KIT:
        give(s, vnum, keyword)
    give(s, 3032, "bag")
    give(s, 3033, "box")
    give(s, 3020, "dagger")
    give(s, 3011, "bread")
    for line in ("wear all", "put dagger box", "put bread box", "put box bag"):
        run(s, KEEPER, line)
    s.rngcheck()

    s.seed(SEED + 3)
    s.cmd(IMP, "set skill %s all 100" % IMP)
    s.cmd(IMP, "set char %s mana 30000" % IMP)  # do_mset sets max_mana; restore fills it
    s.cmd(IMP, "restore %s" % IMP)
    for spell in SPELLS:
        run(s, IMP, "cast '%s' %s" % (spell, KEEPER))
    run(s, IMP, "cast armor %s" % PET)
    s.cmd(IMP, "set char %s gold 7" % PET)
    s.rngcheck()


def steps(s: Session) -> None:
    """The scenario's steps: build the keeper, snapshot it, then save, quit, reload and reboot, and snapshot again."""
    s.make_imp(IMP)
    s.login(KEEPER)
    s.seed(SEED)
    for who in (IMP, KEEPER):
        s.cmd(who, "scroll 0")
    s.cmd(IMP, "goto %d" % LIMBO)
    s.cmd(IMP, "transfer %s %d" % (KEEPER, LIMBO))
    s.rngcheck()
    build(s)

    s.seed(SEED + 4)
    snapshot(s)
    s.rngcheck()

    # save, quit, login
    s.seed(SEED + 5)
    run(s, KEEPER, "save")
    run(s, KEEPER, "quit")
    s.cmd(IMP, "look")
    s.login(KEEPER)
    snapshot(s)
    run(s, KEEPER, "lk")
    run(s, KEEPER, "sayhi")
    s.rngcheck()

    # reboot, second boot, login
    s.final(IMP, "reboot")
    s.restart()
    s.login(IMP, imp=True)
    s.seed(SEED + 6)
    s.login(KEEPER)
    snapshot(s)
    run(s, KEEPER, "sayhi")
    s.rngcheck()
