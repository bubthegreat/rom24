"""Movement and portal paths that wave 4 left out (parity wave 5, Task 10).

Players: the imp (Harnessimp); Walker (a level-51 warrior); Sneaker (a
level-51 thief with sneak at 100%); Onlooka (level 20), who watches from
the far room; Saska (level 1), named for the owner of room 9710. No aggressive mob below level 46 attacks a level-51
mortal, and none below level 15 attacks Onlooka (update.c aggr_update
1051-1055: `ch->level >= vch->level - 5`).

Rooms, mobs and objects (stock areas):

- limbo.are 2 "Limbo" (no mob lives in its area; its only exit, up, leads
  to midgaard.are 3001 "The Temple Of Mota", a ROOM_LAW room);
- midgaard.are 3110 "Cityguard Head Quarters", whose east door (no key)
  leads to 3111 "Park Road";
- midgaard.are 3054 "By the Temple Altar" (ROOM_LAW), north of 3001;
- midgaard.are 3161 "Melancholy's Room" (ROOM_PRIVATE);
- dream.are 8699 "The Void" (ROOM_SOLITARY, no exits; its keeper, 8600,
  is purged first, so it is empty);
- newthalos.are 9710 "Saska's Library", the one stock room with an owner
  ("O Saska~", read by db.c load_rooms 988-997), north of 9597
  "Naazgul's Room";
- limbo.are 25 "a shimmering gate" (a portal: v0 charges, v1 exit flags,
  v2 gate flags, v3 the destination's vnum);
- catacomb.are 2015 "a misty potion" (level 10 'pass door' and 'faerie
  fire');
- shire.are 1108 "a bull" (level 6, ACT_SENTINEL and ACT_AGGRESSIVE).

Sections (act_move.c move_char 65-235 and act_enter.c do_enter 64-214):

- pass door (move_char 88-94): a closed door stops a mortal without
  AFF_PASS_DOOR ("The door is closed."), and one with it walks through,
  both ways; a follower without the affect is stopped at the door its
  leader went through; the imp walks through without it (IS_TRUSTED
  ANGEL). No stock exit has EX_NOPASS (db.c load_rooms
  963-969 sets it for a "locks" value of 3 or 4, and no stock area file
  uses either), so the NOPASS half of the test cannot be reached;
- sneaking followers (move_char 192-200, 207-232): a sneaking leader with
  a follower who does not sneak, then a leader who does not sneak with a
  sneaking follower; the imp watches the room they leave and Onlooka the
  room they reach; and a wizinvis imp, the other half of the same test
  (invis_level >= LEVEL_HERO);
- an aggressive follower kept out of the city (move_char 219-227): Walker
  walks up from Limbo into the Temple with the bull following ("You can't
  bring the bull into the city."); the imp switches into the bull to see
  its own line ("You aren't allowed in the city."); the same through a
  gate into 3054 (do_enter 180-187); and the bull itself at that gate
  (do_enter 122-127, "Something prevents you from leaving...");
- GATE_BUGGY (do_enter 108-109): a gate to 3054 with GATE_BUGGY is
  entered with a new seed each try, until the stock server's text shows
  that Walker did not reach 3054 (number_percent() < 5 sent him to
  get_random_room), and also that Sneaker, who follows him each time and
  rolls for himself, did not. A note names each seed. A run that never
  shows one of them raises ScenarioError;
- a gate to a private room (do_enter 113-120, handler.c room_is_private):
  3161 with one occupant (Walker goes in) and with two (refused); the imp
  goes in anyway (IS_TRUSTED IMPLEMENTOR); a gate to the solitary 8699,
  empty (Walker goes in) and with one occupant (refused); a gate to the
  owned 9710 (room_is_private 2391-2392: private even when empty),
  refused to Walker and to Saska too, since do_enter never asks
  is_room_owner; and on foot from 9597 (move_char 104-108), refused to
  Walker and open to Saska (handler.c is_room_owner 2374-2380);
- a cursed player at a gate (do_enter 95-101): the imp curses Onlooka (who
  follows the imp, so magic.c do_cast 556-559 starts no fight), and
  Onlooka is stopped, alone and as Walker's follower; with GATE_NOCURSE
  she goes through. `restore` lifts the curse (act_wiz.c do_restore
  2829).

Each section reseeds and ends with an rngcheck. Every move is waited out
(WAIT_STATE: move_char 188).
"""

from __future__ import annotations

from typing import TYPE_CHECKING, cast

from tools.difftest.scenario import ScenarioError

if TYPE_CHECKING:
    from tools.difftest.report import StepRecord
    from tools.difftest.scenario import Answers, Session

IMP = "Harnessimp"
WALKER = "Walker"
SNEAKER = "Sneaker"
WATCHER = "Onlooka"
OWNER = "Saska"  # newthalos.are 9710's owner
SEED = 251000
SNEAKER_ANSWERS: Answers = {r"Select a class": "thief", r"Your choice\?": "dagger"}
LAGS = ("north", "south", "east", "west", "up", "down", "cast")

LIMBO = 2  # limbo.are "Limbo": up leads to the Temple (3001, ROOM_LAW)
TEMPLE = 3001  # midgaard.are "The Temple Of Mota" (ROOM_LAW)
ALTAR = 3054  # midgaard.are "By the Temple Altar" (ROOM_LAW), north of the Temple
ALTAR_NAME = "By the Temple Altar"
HQ = 3110  # midgaard.are "Cityguard Head Quarters": the east door (no key) to 3111
PARK_ROAD = 3111
PRIVATE = 3161  # midgaard.are "Melancholy's Room" (ROOM_PRIVATE)
SOLITARY = 8699  # dream.are "The Void" (ROOM_SOLITARY)
OWNED = 9710  # newthalos.are "Saska's Library": owner Saska
OWNED_DOOR = 9597  # newthalos.are "Naazgul's Room": north leads to 9710
GATE = 25  # limbo.are "a shimmering gate"
PASS_DOOR_POTION = 2015  # catacomb.are "a misty potion": 'pass door', 'faerie fire'
BULL = 1108  # shire.are "a bull": level 6, ACT_SENTINEL | ACT_AGGRESSIVE
GATE_NOCURSE = 2  # merc.h (B)
GATE_BUGGY = 8  # merc.h (D)
BUGGY_SEED = SEED + 300  # the GATE_BUGGY tries reseed with BUGGY_SEED + try
BUGGY_TRIES = 150  # 0.95 ** 150 < 0.001 for each roll: a run that never sees it raises ScenarioError
CURSE_SEED = SEED + 600  # the curse tries reseed with CURSE_SEED + try
CURSE_TRIES = 10  # Onlooka saves 5% of the time (section_curse); none landing raises ScenarioError
KEEPALIVE_EVERY = 25  # tries between keepalives (stock resets the idle timer on input, comm.c 736-739)


def run(s: Session, who: str, line: str) -> StepRecord:
    """Run the command as the player, and wait out the lag if it lags. Gives the step."""
    step = s.cmd(who, line)
    if line.split(" ", 1)[0] in LAGS:
        s.wait_out(who)
    return step


def put(s: Session, who: str, room: int) -> None:
    """Have the imp transfer the player to the room."""
    s.cmd(IMP, "transfer %s %d" % (who, room))


def gate(s: Session, v0: int = 0, v1: int = 0, v2: int = 0, v3: int = ALTAR) -> None:
    """Set the gate object's values v0 to v3 (v3 is the room it leads to)."""
    for n, value in enumerate((v0, v1, v2, v3)):
        s.cmd(IMP, "set obj gate v%d %d" % (n, value))


def landed_elsewhere(said: str) -> bool:
    """Stock's text shows a walk through the gate to a room that is not
    the altar (3054), the gate's destination."""
    return "find yourself somewhere else" in said and ALTAR_NAME not in said


def stock_said(step: StepRecord, who: str) -> str:
    """What the stock server sent ``who`` in a step ("" in a recording
    session, which has no outputs)."""
    outputs = cast(
        "dict[str, dict[str, str]]", getattr(step, "outputs", None) or {}
    )  # StepRecord.outputs, or {} when there is none
    return outputs.get(who, {}).get("stock", "")


def section_pass_door(s: Session) -> None:
    """Pass door: a closed door stops a walker, a potion of pass door lets it through, and its follower stays."""
    s.seed(SEED + 1)
    put(s, WALKER, HQ)
    put(s, SNEAKER, HQ)
    put(s, WATCHER, PARK_ROAD)
    s.cmd(IMP, "goto %d" % HQ)
    run(s, WALKER, "open east")
    run(s, WALKER, "close east")
    run(s, WALKER, "east")  # no pass door: "The door is closed."
    s.cmd(IMP, "load obj %d" % PASS_DOOR_POTION)
    s.cmd(IMP, "give misty %s" % WALKER)
    run(s, WALKER, "quaff misty")
    run(s, WALKER, "affects")
    run(s, SNEAKER, "follow %s" % WALKER)
    run(s, WALKER, "east")  # through the closed door; the follower is stopped
    s.wait_out(SNEAKER)
    run(s, WATCHER, "look")
    run(s, WALKER, "west")  # and back
    run(s, SNEAKER, "east")
    run(s, SNEAKER, "follow self")
    run(s, IMP, "east")  # IS_TRUSTED(ch, ANGEL): through without the affect
    run(s, IMP, "west")
    s.rngcheck()


def section_sneak(s: Session) -> None:
    """Sneak: a leader sneaks and a follower does not. Check what the watcher sees of each move."""
    s.seed(SEED + 2)
    for who in (WALKER, SNEAKER):
        put(s, who, TEMPLE)
    put(s, WATCHER, ALTAR)
    s.cmd(IMP, "goto %d" % TEMPLE)
    s.cmd(IMP, "set skill %s sneak 100" % SNEAKER)
    # The leader sneaks; its follower does not. Walker follows first: a
    # sneaking character is hard to see (handler.c can_see 2468-2480), so
    # `follow` could miss him once he sneaks.
    run(s, WALKER, "follow %s" % SNEAKER)
    run(s, SNEAKER, "sneak")
    run(s, SNEAKER, "north")
    s.wait_out(WALKER)
    run(s, SNEAKER, "south")
    s.wait_out(WALKER)
    run(s, WALKER, "follow self")
    # The leader does not sneak; its follower does.
    run(s, SNEAKER, "follow %s" % WALKER)
    run(s, WALKER, "north")
    s.wait_out(SNEAKER)
    run(s, WALKER, "south")
    s.wait_out(SNEAKER)
    run(s, SNEAKER, "visible")
    run(s, WALKER, "north")
    s.wait_out(SNEAKER)
    run(s, SNEAKER, "follow self")
    # The other half of the same test (move_char 192-200): a wizinvis imp
    # (invis_level 60 >= LEVEL_HERO) is not seen to leave or arrive.
    s.cmd(IMP, "wizinvis")
    run(s, IMP, "north")
    run(s, IMP, "south")
    s.cmd(IMP, "wizinvis")
    s.rngcheck()


def section_law(s: Session) -> None:
    """Law rooms: a mob follower cannot enter the city with its leader, and what is seen when the imp switches into
    the mob.
    """
    s.seed(SEED + 3)
    for who in (WALKER, SNEAKER):
        put(s, who, LIMBO)
    put(s, WATCHER, TEMPLE)
    s.cmd(IMP, "goto %d" % LIMBO)
    s.cmd(IMP, "load mob %d" % BULL)
    s.cmd(IMP, "force bull follow %s" % WALKER)
    run(s, WALKER, "up")  # move_char: the bull stays out of the city
    put(s, WALKER, LIMBO)  # Limbo's exit up has no way back down
    s.cmd(IMP, "switch bull")
    run(s, WALKER, "up")  # the bull's own line, seen through the switch
    s.cmd(IMP, "return")
    put(s, WALKER, LIMBO)
    s.rngcheck()

    # do_enter: a gate into 3054 (ROOM_LAW).
    s.seed(SEED + 4)
    s.cmd(IMP, "load obj %d" % GATE)
    gate(s)
    run(s, WALKER, "enter gate")  # the bull stays out of the city
    put(s, WALKER, LIMBO)
    s.cmd(IMP, "switch bull")
    s.cmd(IMP, "enter gate")  # an aggressive NPC at a gate into a law room
    s.cmd(IMP, "return")
    s.cmd(IMP, "purge bull")
    s.rngcheck()


def section_buggy(s: Session) -> None:
    """Walker enters a GATE_BUGGY gate to 3054, with a new seed each try.
    Sneaker follows him each time, and enters with a roll of his own
    (do_enter 190-191 calls do_enter for the follower). The tries go on
    until the stock server's text has shown both rolls take the 5%
    branch: Walker landing elsewhere on one try, and Sneaker on one try.
    A note names each seed. A run that never shows one of them has
    failed: ScenarioError."""
    s.cmd(IMP, "goto %d" % LIMBO)
    gate(s, v2=GATE_BUGGY)
    put(s, SNEAKER, LIMBO)
    run(s, SNEAKER, "follow %s" % WALKER)
    leader = follower = None
    for tries in range(BUGGY_TRIES):
        if tries and tries % KEEPALIVE_EVERY == 0:
            for who in (SNEAKER, WATCHER, OWNER):
                s.wait_out(who)
        put(s, WALKER, LIMBO)
        put(s, SNEAKER, LIMBO)
        seed = BUGGY_SEED + tries
        s.seed(seed)
        step = run(s, WALKER, "enter gate")
        notes = []
        if leader is None and landed_elsewhere(stock_said(step, WALKER)):
            leader = seed
            notes.append(
                "Task 10: GATE_BUGGY's 5%% branch (act_enter.c 108-109): with seed %d (try %d) "
                "stock sent Walker to get_random_room, not to %d." % (seed, tries + 1, ALTAR)
            )
        said = stock_said(step, SNEAKER)
        if follower is None and "You follow %s." % WALKER in said and landed_elsewhere(said):
            follower = seed
            notes.append(
                "Task 10: GATE_BUGGY's 5%% branch on the follower's own roll (act_enter.c 108-109, by 190-191): "
                "with seed %d (try %d) stock sent Sneaker to get_random_room, not to %d." % (seed, tries + 1, ALTAR)
            )
        if notes and hasattr(step, "note"):
            step.note = " ".join(notes)
        if leader is not None and follower is not None:
            break
    else:
        raise ScenarioError(
            "GATE_BUGGY: after %d tries stock never sent %s to get_random_room (act_enter.c 108-109)"
            % (BUGGY_TRIES, " or ".join(who for who, seed in ((WALKER, leader), (SNEAKER, follower)) if seed is None))
        )
    run(s, WALKER, "look")
    s.rngcheck()
    put(s, WALKER, LIMBO)
    put(s, SNEAKER, LIMBO)
    run(s, SNEAKER, "follow self")


def section_private(s: Session) -> None:
    """Private rooms: a gate into a private room with one occupant, with two, and as the imp, and a solitary room."""
    s.seed(SEED + 5)
    s.cmd(IMP, "goto %d" % LIMBO)
    gate(s, v3=PRIVATE)
    put(s, WATCHER, PRIVATE)
    run(s, WALKER, "enter gate")  # one occupant: room_is_private is FALSE
    put(s, WALKER, LIMBO)
    put(s, SNEAKER, PRIVATE)
    run(s, WALKER, "enter gate")  # two occupants: "doesn't seem to go anywhere."
    s.cmd(IMP, "enter gate")  # IS_TRUSTED(ch, IMPLEMENTOR)
    s.cmd(IMP, "goto %d" % LIMBO)
    for who in (WATCHER, SNEAKER):
        put(s, who, LIMBO)
    s.cmd(IMP, "goto %d" % SOLITARY)
    s.cmd(IMP, "purge")  # the keeper (dream.are 8600) that lives there
    s.cmd(IMP, "goto %d" % LIMBO)
    gate(s, v3=SOLITARY)
    run(s, WALKER, "enter gate")  # empty: Walker goes in
    put(s, WALKER, LIMBO)
    put(s, WATCHER, SOLITARY)
    run(s, WALKER, "enter gate")  # one occupant: refused
    put(s, WATCHER, LIMBO)
    gate(s, v3=OWNED)
    run(s, WALKER, "enter gate")  # an owner: private when empty
    put(s, OWNER, LIMBO)
    run(s, OWNER, "enter gate")  # the owner too: do_enter has no is_room_owner
    for who in (WALKER, OWNER):
        put(s, who, OWNED_DOOR)
    run(s, WALKER, "north")  # "That room is private right now."
    run(s, OWNER, "north")  # is_room_owner: in
    for who in (WALKER, OWNER):
        put(s, who, LIMBO)
    s.rngcheck()


def section_curse(s: Session) -> None:
    """The imp (a warrior) casts at 3 * 60 / 4 = 45 (magic.c do_cast
    547-552), so Onlooka (level 20) saves 5% of the time (saves_spell
    216-235) and Walker (level 51) 82%: Onlooka is the one cursed."""
    s.seed(SEED + 6)
    s.cmd(IMP, "goto %d" % LIMBO)
    for who in (WALKER, SNEAKER, WATCHER):
        put(s, who, LIMBO)
    gate(s)
    s.cmd(IMP, "set skill %s curse 100" % IMP)
    s.cmd(IMP, "set char %s mana 1000" % IMP)
    s.cmd(IMP, "restore %s" % IMP)
    run(s, WATCHER, "follow %s" % IMP)
    # Each try reseeds, until stock shows that the curse landed. A run in
    # which it never lands has failed: ScenarioError.
    for tries in range(CURSE_TRIES):
        s.seed(CURSE_SEED + tries)
        step = run(s, IMP, "cast curse %s" % WATCHER)
        if "You feel unclean." in stock_said(step, WATCHER):
            break
    else:
        raise ScenarioError(
            'the curse: after %d tries stock never showed %s "You feel unclean."' % (CURSE_TRIES, WATCHER)
        )
    run(s, WATCHER, "follow self")
    run(s, WATCHER, "affects")
    run(s, WATCHER, "enter gate")  # cursed: "Something prevents you from leaving..."
    run(s, WATCHER, "follow %s" % WALKER)
    run(s, WALKER, "enter gate")  # Onlooka follows, and is stopped
    run(s, WATCHER, "follow self")
    put(s, WALKER, LIMBO)
    gate(s, v2=GATE_NOCURSE)
    run(s, WATCHER, "enter gate")  # GATE_NOCURSE: through
    s.cmd(IMP, "restore %s" % WATCHER)
    run(s, WATCHER, "affects")
    s.rngcheck()


def steps(s: Session) -> None:
    """The scenario's steps: make the imp and players, then run each section."""
    s.make_imp(IMP)
    s.login(WALKER)
    s.login(SNEAKER, answers=SNEAKER_ANSWERS)
    s.login(WATCHER)
    s.login(OWNER)
    s.seed(SEED)
    for who in (IMP, WALKER, SNEAKER, WATCHER, OWNER):
        s.cmd(who, "scroll 0")
    s.cmd(IMP, "advance %s 51" % WALKER)
    s.cmd(IMP, "advance %s 51" % SNEAKER)
    s.cmd(IMP, "advance %s 20" % WATCHER)
    s.rngcheck()
    section_pass_door(s)
    section_sneak(s)
    section_law(s)
    section_buggy(s)
    section_private(s)
    section_curse(s)
