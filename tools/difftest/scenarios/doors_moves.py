"""Doors, movement and recall (parity wave 4, Task 15).

Players: the imp (Harnessimp); Walker (a level-51 warrior: aggressive
mobs below level 46 leave it alone, update.c aggr_update 1146-1150);
Doorman (a level-30 thief with pick lock at 100%); Onlooka, who stands on
the far side of a door and sees the other side's messages.

Sections (act_move.c unless named):

- doors (329-869): open, close, lock and unlock with no argument, a
  missing door, a door with no key (key -1), a locked door with and
  without its key, both sides of each door; pick (740-869) on a door that
  is not closed, one that cannot be picked, a locked one, an unlocked
  one, a pickproof one (and by an immortal), and with a guard more than
  five levels above the picker; walking into a closed door; a private
  room (handler.c room_is_private);
- movement costs (move_char 65-235): one move for every pair of sector
  types the stock world links (from the area files: no door, no dark,
  private or level-locked room), each from full points, with `report`
  (act_comm.c do_report) for the move points left; the rooms of sector -1
  (stock reads movement_loss[-1], outside the array); water without and
  with a boat, the air without and with flying, too exhausted, resting,
  sleeping, a guild room of another class (move_char 115-125), no exit;
- recall (1402-1469): from the city, from a no-recall room, `/`, and a
  mob (do_recall refuses NPCs);
- portals (act_enter.c do_enter 64-214): no argument, nothing, not a
  portal, charges running out with a follower, a door on the gate (open,
  close, lock, unlock, pick), the normal-exit, go-with and random gate
  flags, a gate to its own room, a no-recall room and GATE_NOCURSE.

Each section reseeds and ends with an rngcheck. Every move and pick is
waited out (WAIT_STATE: move_char 188, do_pick 755).
"""

from __future__ import annotations

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from tools.difftest.scenario import Answer, Session

IMP = "Harnessimp"
WALKER = "Walker"
DOORMAN = "Doorman"
WATCHER = "Onlooka"
SEED = 153000
DOORMAN_ANSWERS: dict[str, Answer] = {r"Select a class": "thief", r"Your choice\?": "dagger"}
LAGS = ("north", "south", "east", "west", "up", "down", "pick", "recall", "/")

HQ = 3110  # Cityguard Head Quarters: east door (no key) to 3111, west door (key 3120, locked) to 3142
PARK_ROAD = 3111
OFFICE = 3142  # Captain's Office: south door (key 3137, locked) to the jail 3143
MAPS = 3160  # Melancholy's Maps: north door, pickproof, key 3161, to 3161 (private)
START = 3001  # the Temple of Mota (ROOM_LAW)
LIMBO = 2  # limbo.are "Limbo": no mob
VOID = 1  # limbo.are "The Void": no exits, no mob
ALTAR = 3054  # by the temple altar, one room north
NO_RECALL = 3416  # chapel.are "Entrance to the Lower Chambers": ROOM_NO_RECALL

# One exit for each pair of sector types (from, to) the stock world links,
# from rooms with no private, solitary or level flag: (room, dir). A dark
# room (ROOM_DARK) is used only where no lit room links the pair; darkness
# does not change the cost (move_char 168-170), and Walker carries a light.
SECTOR_MOVES = [
    (1212, "north"),  # 0 -> 0, immort.are
    (1213, "down"),  # 0 -> 1
    (616, "south"),  # 0 -> 2, ofcol2.are
    (1652, "east"),  # 0 -> 3, wyvern.are
    (6540, "west"),  # 0 -> 4, dwarven.are
    (9110, "east"),  # 0 -> 5, dylan.are
    (3150, "north"),  # 0 -> 7, midgaard.are
    (8747, "south"),  # 0 -> 10, pyramid.are
    (1215, "down"),  # 1 -> 0
    (1215, "up"),  # 1 -> 1
    (611, "east"),  # 1 -> 2
    (1103, "south"),  # 1 -> 3, shire.are
    (1122, "west"),  # 1 -> 4
    (3120, "up"),  # 1 -> 5
    (3113, "east"),  # 1 -> 6
    (3049, "south"),  # 1 -> 7
    (3005, "up"),  # 1 -> 9
    (3529, "east"),  # 1 -> 10, midennir.are
    (612, "north"),  # 2 -> 0
    (612, "east"),  # 2 -> 1
    (612, "south"),  # 2 -> 2
    (312, "south"),  # 2 -> 3, plains.are
    (1128, "east"),  # 2 -> 4
    (6500, "west"),  # 2 -> 5
    (1517, "south"),  # 2 -> 7, gnome.are
    (5056, "south"),  # 2 -> 10, eastern.are
    (1651, "west"),  # 3 -> 0
    (1102, "north"),  # 3 -> 1
    (1100, "south"),  # 3 -> 2
    (1100, "north"),  # 3 -> 3
    (9217, "north"),  # 3 -> 4, canyon.are
    (9207, "up"),  # 3 -> 5
    (9228, "north"),  # 3 -> 6
    (6503, "east"),  # 4 -> 0
    (1126, "east"),  # 4 -> 1
    (1126, "west"),  # 4 -> 2
    (9248, "south"),  # 4 -> 3
    (315, "north"),  # 4 -> 4
    (324, "north"),  # 4 -> 5
    (9251, "up"),  # 4 -> 6
    (9111, "west"),  # 5 -> 0
    (7701, "down"),  # 5 -> 1, astral.are
    (6562, "east"),  # 5 -> 2
    (9206, "down"),  # 5 -> 3
    (6502, "north"),  # 5 -> 4
    (7701, "up"),  # 5 -> 5
    (901, "up"),  # 5 -> 9, olympus.are
    (5062, "west"),  # 5 -> 10
    (3114, "east"),  # 6 -> 1
    (9229, "south"),  # 6 -> 3
    (9252, "down"),  # 6 -> 4
    (9229, "north"),  # 6 -> 6
    (3203, "south"),  # 7 -> 0
    (3203, "north"),  # 7 -> 1
    (1520, "north"),  # 7 -> 2
    (3200, "east"),  # 7 -> 7
    (3057, "down"),  # 9 -> 1
    (902, "down"),  # 9 -> 5
    (3057, "up"),  # 9 -> 9
    (8753, "north"),  # 10 -> 0
    (3530, "west"),  # 10 -> 1
    (5025, "north"),  # 10 -> 2
    (5029, "east"),  # 10 -> 5
    (5024, "north"),  # 10 -> 10
    # The pairs only dark rooms link.
    (6123, "south"),  # 3 -> 7, haon.are (dark)
    (9774, "north"),  # 7 -> 3, newthalos.are (dark)
    (5014, "east"),  # 5 -> 6, eastern.are (dark)
    (5015, "south"),  # 6 -> 5, eastern.are (dark)
    (5006, "west"),  # 5 -> 7, eastern.are (dark)
    (5002, "north"),  # 7 -> 5, eastern.are (dark)
]
# Every move above that joins a water_noswim room (sector 7): without a
# boat each one stops at "You need a boat to go there." (move_char 147-166),
# so they run again with a canoe, and the cost shows.
NOSWIM_MOVES = [
    (3150, "north"),  # 0 -> 7
    (3049, "south"),  # 1 -> 7
    (1517, "south"),  # 2 -> 7
    (6123, "south"),  # 3 -> 7
    (5006, "west"),  # 5 -> 7
    (3203, "south"),  # 7 -> 0
    (3203, "north"),  # 7 -> 1
    (1520, "north"),  # 7 -> 2
    (9774, "north"),  # 7 -> 3
    (5002, "north"),  # 7 -> 5
    (3200, "east"),  # 7 -> 7
]
# The stock world has two rooms of sector -1 (immort.are 1221, sewer.are
# 7426). Stock move_char indexes movement_loss[UMIN(SECT_MAX - 1, -1)]
# (act_move.c 168-169): UMIN does not stop a negative index, so it reads
# the array's element -1, outside the array. Moves into and out of them.
SECTOR_MINUS_ONE = [
    (1220, "up"),  # 1 -> -1
    (1221, "down"),  # -1 -> 1
    (7427, "north"),  # 2 -> -1
    (7426, "south"),  # -1 -> 2
]
WATER = (3049, "south")  # city -> water_noswim (3203, the river)
AIR = (3005, "up")  # city -> air (3057)


def run(s: Session, who: str, line: str) -> None:
    """Run the command as the player, and wait out the lag if it is one of the commands that lag."""
    s.cmd(who, line)
    if line.split(" ", 1)[0] in LAGS:
        s.wait_out(who)


def put(s: Session, who: str, room: int) -> None:
    """Have the imp transfer the player to the room."""
    s.cmd(IMP, "transfer %s %d" % (who, room))


def section_doors(s: Session) -> None:
    """Doors: open, close, lock, unlock and pick in each state of a door, from both sides, and walking into a
    closed door.
    """
    s.seed(SEED + 1)
    put(s, WALKER, HQ)
    put(s, DOORMAN, HQ)
    put(s, WATCHER, PARK_ROAD)
    s.cmd(IMP, "goto %d" % HQ)
    for line in (
        "open",
        "close",
        "lock",
        "unlock",
        "open nothing",
        "close nothing",
        "lock nothing",
        "unlock nothing",
        "open east",
        "close east",
        "close east",
        "lock east",
        "unlock east",
        "east",
        "open door",
        "open door",
        "open west",
        "lock west",
        "unlock west",
        "west",
        "close w",
        "open e",
    ):
        run(s, WALKER, line)
    run(s, DOORMAN, "pick")
    run(s, DOORMAN, "pick nothing")
    run(s, DOORMAN, "pick east")
    run(s, WALKER, "close east")
    run(s, DOORMAN, "pick east")
    run(s, DOORMAN, "pick west")
    run(s, DOORMAN, "pick west")
    run(s, WALKER, "open west")
    run(s, WALKER, "west")
    s.rngcheck()

    # The office: lock and unlock with the key (3120), both sides; the
    # jail door (3137) from the office.
    s.seed(SEED + 2)
    s.cmd(IMP, "goto %d" % OFFICE)
    s.cmd(IMP, "load obj 3120")
    s.cmd(IMP, "give key %s" % WALKER)
    put(s, WATCHER, HQ)
    for line in (
        "close east",
        "lock east",
        "lock east",
        "east",
        "unlock east",
        "unlock east",
        "lock east",
        "open east",
        "unlock east",
        "open east",
        "open south",
        "unlock south",
    ):
        run(s, WALKER, line)
    s.cmd(IMP, "load obj 3137")
    s.cmd(IMP, "give steel %s" % WALKER)
    for line in (
        "unlock south",
        "open south",
        "south",
        "close north",
        "lock north",
        "unlock north",
        "open north",
        "north",
    ):
        run(s, WALKER, line)
    s.rngcheck()

    # A guard more than five levels above the picker (do_pick 758-766);
    # then asleep.
    s.seed(SEED + 3)
    s.cmd(IMP, "goto %d" % HQ)
    run(s, WALKER, "east")
    run(s, WALKER, "close west")
    run(s, WALKER, "lock west")
    s.cmd(IMP, "load mob 3065")
    s.cmd(IMP, "set char beggar level 36")
    run(s, DOORMAN, "pick west")
    s.cmd(IMP, "force beggar sleep")
    run(s, DOORMAN, "pick west")
    s.cmd(IMP, "purge beggar")
    s.rngcheck()

    # A pickproof door (Melancholy's, 3160 north), by the thief and by the
    # imp (IS_IMMORTAL passes it); a private room behind it (3161, J).
    s.seed(SEED + 4)
    put(s, WALKER, MAPS)
    put(s, DOORMAN, MAPS)
    s.cmd(IMP, "goto %d" % MAPS)
    run(s, DOORMAN, "pick north")
    run(s, WALKER, "unlock north")
    s.cmd(IMP, "set skill %s 'pick lock' 100" % IMP)
    run(s, IMP, "pick north")
    run(s, WALKER, "open north")
    put(s, WATCHER, 3161)
    s.cmd(IMP, "goto 3161")
    run(s, WALKER, "north")
    s.cmd(IMP, "goto %d" % MAPS)
    run(s, WALKER, "north")
    run(s, WALKER, "south")
    s.rngcheck()


def move_check(s: Session, room: int, direction: str, sector_minus_one: bool = False) -> None:
    """Put the walker in a room, restore it, and move one step. A sector -1 move gets its own `report` label."""
    put(s, WALKER, room)
    s.cmd(IMP, "restore %s" % WALKER)
    run(s, WALKER, direction)
    # A sector -1 move's report gets its own step label, which the
    # STOCK-BUILD Allow names (tools/difftest/allowlist.py).
    s.cmd(WALKER, "report", label="%s: report (sector -1)" % WALKER if sector_minus_one else None)


def section_moves(s: Session) -> None:
    """Movement costs: one move for each pair of sector types that stock links, and then the sector -1 rooms."""
    s.seed(SEED + 5)
    s.cmd(IMP, "set char %s move 200" % WALKER)
    for n, (room, direction) in enumerate(SECTOR_MOVES):
        if n % 8 == 0:
            s.seed(SEED + 100 + n)
            for who in (DOORMAN, WATCHER):
                s.wait_out(who)  # keepalive (comm.c 736-739)
        move_check(s, room, direction)
    s.rngcheck()

    s.seed(SEED + 12)
    for room, direction in SECTOR_MINUS_ONE:
        move_check(s, room, direction, sector_minus_one=True)
    s.rngcheck()

    # The water_noswim moves again, with a canoe.
    s.seed(SEED + 13)
    s.cmd(IMP, "goto %d" % LIMBO)
    put(s, WALKER, LIMBO)
    s.cmd(IMP, "load obj 3051")  # "a canoe"
    s.cmd(IMP, "give canoe %s" % WALKER)
    for room, direction in NOSWIM_MOVES:
        move_check(s, room, direction)
    put(s, WALKER, LIMBO)
    s.cmd(WALKER, "drop canoe")
    s.cmd(IMP, "purge")
    s.rngcheck()

    # Water without and with a boat; out of the water without one.
    s.seed(SEED + 6)
    move_check(s, *WATER)
    s.cmd(IMP, "goto %d" % WATER[0])
    s.cmd(IMP, "load obj 3051")  # "a canoe"
    s.cmd(IMP, "give canoe %s" % WALKER)
    move_check(s, *WATER)
    s.cmd(IMP, "goto 3203")
    s.cmd(WALKER, "drop canoe")
    run(s, WALKER, "north")
    s.cmd(IMP, "purge")
    # Exhausted: a maximum of 1 move point (do_mset sets the maximum).
    s.cmd(IMP, "set char %s move 1" % WALKER)
    move_check(s, 3005, "north")  # city to inside: (2 + 1) / 2 = 1, just enough
    move_check(s, 3005, "south")  # city to city (3014): 2
    s.cmd(IMP, "set char %s move 200" % WALKER)
    # Resting, sleeping; no exit; a guild of another class (move_char
    # 115-125: the mage guild, 3018, for a warrior).
    put(s, WALKER, 3017)
    s.cmd(IMP, "restore %s" % WALKER)
    for line in ("rest", "south", "sleep", "south", "wake", "stand", "east", "south", "north", "report"):
        run(s, WALKER, line)
    s.rngcheck()

    # The air without flying, then a potion of flying (the cost halves).
    s.seed(SEED + 7)
    move_check(s, *AIR)
    s.cmd(IMP, "goto %d" % AIR[0])
    s.cmd(IMP, "load obj 3091")  # "a potion of flying"
    s.cmd(IMP, "give potion %s" % WALKER)
    run(s, WALKER, "quaff potion")
    move_check(s, *AIR)
    move_check(s, 3057, "up")
    move_check(s, *WATER)
    move_check(s, 3120, "up")
    s.rngcheck()


def section_recall(s: Session) -> None:
    """Recall: from the city, from a no-recall room, with `/`, and by a mob."""
    s.seed(SEED + 8)
    s.cmd(IMP, "set char %s move 200" % WALKER)
    put(s, WALKER, 3120)
    s.cmd(IMP, "restore %s" % WALKER)
    run(s, WALKER, "recall")
    s.cmd(WALKER, "report")
    put(s, WALKER, 3120)
    run(s, WALKER, "/")
    s.cmd(WALKER, "report")
    run(s, WALKER, "recall")
    put(s, WALKER, NO_RECALL)
    run(s, WALKER, "recall")
    s.cmd(IMP, "goto %d" % NO_RECALL)
    s.cmd(IMP, "load mob 3065")
    s.cmd(IMP, "force beggar recall")
    s.cmd(IMP, "purge beggar")
    put(s, WALKER, 3001)
    s.rngcheck()


def portal(s: Session, v0: int, v1: int, v2: int, v3: int, v4: int = 0) -> None:
    """A shimmering gate (limbo.are 25) in the imp's room, with its values
    set: charges, exit flags, gate flags, destination, key."""
    s.cmd(IMP, "load obj 25")
    for n, value in enumerate((v0, v1, v2, v3, v4)):
        s.cmd(IMP, "set obj gate v%d %d" % (n, value))


def section_portals(s: Session) -> None:
    """act_enter.c do_enter (64-214) and the portal branches of do_open,
    do_close, do_lock, do_unlock and do_pick (act_move.c)."""
    s.seed(SEED + 9)
    s.cmd(IMP, "set char %s move 200" % WALKER)
    for who in (WALKER, DOORMAN):
        put(s, who, START)
    s.cmd(IMP, "goto %d" % START)
    run(s, DOORMAN, "follow %s" % WALKER)
    s.cmd(IMP, "load obj 3032")
    s.cmd(IMP, "drop bag")
    for line in ("enter", "enter nothing", "enter bag"):
        run(s, WALKER, line)
    # Three charges: Walker and its follower go through (two); then the
    # last one, and the gate fades (no following through a dead portal).
    portal(s, 3, 0, 0, ALTAR)
    run(s, WALKER, "enter gate")
    s.wait_out(DOORMAN)
    run(s, WALKER, "south")
    s.wait_out(DOORMAN)
    run(s, WALKER, "enter gate")
    s.wait_out(DOORMAN)
    run(s, WALKER, "look")
    run(s, DOORMAN, "look")
    s.rngcheck()

    # A door on the gate: closed, open, close, lock, pick, unlock. In
    # Limbo: no mob there stands too close to the lock (do_pick 758-766).
    # Each test below gets its own room: a gate is ITEM_NOPURGE (limbo.are
    # 25, extra flag O), so `purge` leaves it.
    s.seed(SEED + 10)
    run(s, DOORMAN, "follow self")
    for who in (WALKER, DOORMAN):
        put(s, who, LIMBO)
    s.cmd(IMP, "goto %d" % LIMBO)
    portal(s, 0, 3, 0, ALTAR, 3120)  # EX_ISDOOR | EX_CLOSED, key 3120
    for line in ("enter gate", "open gate", "open gate", "close gate", "lock gate", "unlock gate", "lock gate"):
        run(s, WALKER, line)
    for line in ("pick gate", "pick gate"):
        run(s, DOORMAN, line)
    run(s, WALKER, "open gate")
    s.cmd(IMP, "set obj gate v1 1")  # a door, open, but key -1: cannot be locked
    s.cmd(IMP, "set obj gate v4 -1")
    run(s, WALKER, "close gate")
    run(s, WALKER, "lock gate")
    run(s, DOORMAN, "pick gate")
    s.cmd(IMP, "set obj gate v1 33")  # EX_ISDOOR | EX_PICKPROOF, open
    s.cmd(IMP, "set obj gate v4 3120")
    run(s, WALKER, "close gate")
    run(s, WALKER, "lock gate")
    run(s, DOORMAN, "pick gate")
    run(s, WALKER, "unlock gate")
    s.cmd(IMP, "set obj gate v1 0")  # no door at all
    run(s, WALKER, "close gate")
    run(s, DOORMAN, "pick gate")
    s.rngcheck()

    # Gate flags: GATE_NORMAL_EXIT (A), GATE_GOWITH (C), GATE_RANDOM (E);
    # a gate to the room it stands in; a no-recall room.
    s.seed(SEED + 11)
    for who in (WALKER, DOORMAN):
        put(s, who, VOID)
    s.cmd(IMP, "goto %d" % VOID)
    run(s, DOORMAN, "follow %s" % WALKER)
    portal(s, 0, 0, 1, ALTAR)  # normal exit
    run(s, WALKER, "enter gate")
    s.wait_out(DOORMAN)
    for who in (WALKER, DOORMAN):
        put(s, who, START)
    s.cmd(IMP, "goto %d" % START)
    portal(s, 0, 0, 4, ALTAR)  # the gate goes with Walker; Doorman cannot follow
    run(s, WALKER, "enter gate")
    s.wait_out(DOORMAN)
    run(s, DOORMAN, "look")
    run(s, DOORMAN, "follow self")
    put(s, WALKER, 3005)
    s.cmd(IMP, "goto 3005")
    portal(s, 0, 0, 16, ALTAR)  # GATE_RANDOM: get_random_room (act_enter.c 42-61)
    run(s, WALKER, "enter gate")
    s.rngcheck()
    put(s, WALKER, 3014)
    s.cmd(IMP, "goto 3014")
    portal(s, 0, 0, 0, 3014)  # to the room it is in
    run(s, WALKER, "enter gate")
    put(s, WALKER, NO_RECALL)
    s.cmd(IMP, "goto %d" % NO_RECALL)
    portal(s, 0, 0, 0, START)
    run(s, WALKER, "enter gate")
    s.cmd(IMP, "set obj gate v2 2")  # GATE_NOCURSE
    run(s, WALKER, "enter gate")
    s.cmd(IMP, "goto %d" % START)
    s.rngcheck()


def steps(s: Session) -> None:
    """The scenario's steps: make the imp and players, then run each section of doors, movement, recall and
    portals.
    """
    s.make_imp(IMP)
    s.login(WALKER)
    s.login(DOORMAN, answers=DOORMAN_ANSWERS)
    s.login(WATCHER)
    s.seed(SEED)
    for who in (IMP, WALKER, DOORMAN, WATCHER):
        s.cmd(who, "scroll 0")
    s.cmd(IMP, "advance %s 51" % WALKER)
    s.cmd(IMP, "advance %s 30" % DOORMAN)
    s.cmd(IMP, "set skill %s 'pick lock' 100" % DOORMAN)
    s.rngcheck()
    section_doors(s)
    for who in (WALKER, DOORMAN, WATCHER):
        s.wait_out(who)
    section_moves(s)
    for who in (WALKER, DOORMAN, WATCHER):
        s.wait_out(who)
    section_recall(s)
    for who in (WALKER, DOORMAN, WATCHER):
        s.wait_out(who)
    section_portals(s)
