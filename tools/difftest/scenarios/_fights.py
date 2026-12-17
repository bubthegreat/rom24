"""Shared parts of the combat sweeps (parity wave 4, Task 14).

Not a scenario itself (no ``steps``). The level sweeps (``fights_1``,
``fights_10``, ``fights_30``, ``fights_50``) and the event sweeps
(``fight_events``, ``fight_specs``) call it.

A fight is one block:

    (setup)  rngseed n  kill foe  (step 11, rngstat) per round  aftermath

- The imp loads the mob in the arena with `load mob` and renames it
  `foe` with `string char` (act_wiz.c do_string 3700-3860), so `purge
  foe` and `transfer foe` find this mob and no other.
- A combat round is PULSE_VIOLENCE, 12 passes (merc.h). Each round is
  11 passes of `step` and the imp's `rngstat` (one pass), so every round
  compares the RNG count (rngcheck every round).
- The fight runs until stock's transcript shows a death ("is DEAD!!",
  "You have been KILLED!!") or a flight ("You flee from combat!", "has
  fled!"), or for at most ``max_rounds`` rounds (60 in the level
  sweeps). The load's own steps count: an aggressive mob can kill the
  player before `kill foe`, and then the block skips to the aftermath. The scenario reads
  stock's text, so both servers always get the same commands; a port
  that differs shows as a diff.
- The aftermath: the imp's `peace`; the fighter comes back with
  `transfer` after a death or a flight; `restore`; after a death the
  fighter stands, loots its own corpse and wears its gear again; after
  a disarm it picks up its weapon; `look in corpse` and `get all
  corpse` on the mob's corpse; `purge`; then `stat char` of the
  fighter (act_wiz.c do_mstat: points, experience, position, affects).

The arena is Limbo (room 2): indoors, no mob lives in its area, and its
one exit leads up to the Temple of Mota (3001), which is ROOM_NO_MOB. So
a mob cannot wander out of the arena or flee from it (fight.c do_flee
2824-2829: `IS_NPC(ch) && IS_SET(... ROOM_NO_MOB)`), and a fleeing
player lands in the temple.
"""

from __future__ import annotations

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from collections.abc import Callable, Sequence

    from tools.difftest.report import StepRecord
    from tools.difftest.scenario import Answer, Session

IMP = "Harnessimp"
FIGHTER = "Brawlo"
PARTNER = "Pardner"
FOE = "foe"
ARENA = 2  # limbo.are "Limbo"
TEMPLE = 3001  # midgaard.are "The Temple Of Mota" (ROOM_NO_MOB, LAW)
ROUND = 12  # merc.h PULSE_VIOLENCE

THIEF_ANSWERS: dict[str, Answer] = {r"Select a class": "thief", r"Your choice\?": "dagger"}

DIED = "You have been KILLED!!"
FLED = "You flee from combat!"
DISARMED = "DISARMS you"
MOB_DIED = "is DEAD!!"
MOB_FLED = "has fled!"


def stock_text(step: StepRecord | None, who: str) -> str:
    """What stock sent ``who`` in a step ("" for none)."""
    return step.outputs.get(who, {}).get("stock", "") if step is not None else ""


class Fight:
    """One fight's outcome, read from stock's transcript."""

    text: dict[str, str]

    def __init__(self) -> None:
        self.text = {}  # player -> stock text over the fight

    def add(self, step: StepRecord | None, players: Sequence[str]) -> None:
        for who in players:
            self.text[who] = self.text.get(who, "") + stock_text(step, who)

    def has(self, who: str, marker: str) -> bool:
        return marker in self.text.get(who, "")

    def over(self, players: Sequence[str]) -> bool:
        for who in players:
            text = self.text.get(who, "")
            if DIED in text or FLED in text or MOB_DIED in text or MOB_FLED in text:
                return True
        return False


class Arena:
    """Runs fights with one seed each."""

    s: Session
    seed: int
    players: list[str]
    weapon: str | None
    wield: list[str]

    def __init__(self, s: Session, seed: int, players: Sequence[str] = (FIGHTER,)) -> None:
        self.s = s
        self.seed = seed
        self.players = list(players)
        self.weapon = None  # the fighter's weapon keyword (picked up after a disarm)
        self.wield = []  # the fighter's lines that wield it again

    def next_seed(self) -> int:
        self.seed += 1
        return self.seed

    def load_foe(
        self, vnum: int, keyword: str, setup: Sequence[str] = (), fight: Fight | None = None
    ) -> list[StepRecord]:
        """Load the mob in the imp's room and name it `foe`. ``setup`` are
        imp lines run after the rename ({foe} is the mob's name). Returns
        the steps; with ``fight``, their text goes into it too: an
        aggressive mob attacks from aggr_update in these passes (update.c
        1003-1071), and can kill the player before the fight block's
        first line (Task 14 fix round 1, I1)."""
        s = self.s
        steps = [s.cmd(IMP, "load mob %d" % vnum)]
        steps.append(s.cmd(IMP, "string char %s name %s %s" % (keyword, FOE, keyword)))
        for line in setup:
            steps.append(s.cmd(IMP, line.format(foe=FOE)))
        if fight is not None:
            for step in steps:
                fight.add(step, self.players)
        return steps

    def rounds(
        self,
        max_rounds: int,
        fight: Fight | None = None,
        players: Sequence[str] | None = None,
        until: Callable[[Fight], bool] | None = None,
    ) -> Fight:
        """Run combat rounds until stock shows a death or a flight (or
        ``until(fight)`` holds), or for ``max_rounds`` rounds. Each round
        ends with an rngcheck."""
        s = self.s
        players = self.players if players is None else list(players)
        fight = fight or Fight()
        done = until or (lambda f: f.over(players))
        for _ in range(max_rounds):
            fight.add(s.step(ROUND - 1), players)
            fight.add(s.rngcheck(), players)
            if done(fight):
                break
        return fight

    def fight(
        self,
        who: str,
        vnum: int,
        keyword: str,
        setup: Sequence[str] = (),
        max_rounds: int = 40,
        start: tuple[str, str] | None = None,
        loot: Sequence[str] = (),
    ) -> Fight:
        """One full fight block: seed, load, start, rounds, aftermath.
        ``start`` is a (player, line) pair that starts the fight (default
        `kill foe` by ``who``); ``loot`` the keywords of what the mob
        carries, dropped again after `get all corpse`."""
        s = self.s
        # Seed first: create_mobile draws (db.c), and an aggressive mob
        # attacks from aggr_update in the passes that follow its load.
        s.seed(self.next_seed())
        fight = Fight()
        self.load_foe(vnum, keyword, setup, fight=fight)
        if not fight.over(self.players):
            if start is None:
                fight.add(s.cmd(who, "kill %s" % FOE), self.players)
            else:
                starter, line = start
                fight.add(s.cmd(starter, line), self.players)
        if not fight.over(self.players):
            self.rounds(max_rounds, fight)
        self.aftermath(fight, who, loot=loot)
        return fight

    def aftermath(self, fight: Fight, who: str, loot: Sequence[str] = ()) -> None:
        s = self.s
        s.cmd(IMP, "peace")
        s.rngcheck()
        for player in self.players:
            died = fight.has(player, DIED)
            fled = fight.has(player, FLED)
            if died or fled:
                s.cmd(IMP, "transfer %s" % player)
            s.cmd(IMP, "restore %s" % player)
            # A kill, a bash or a trip leaves a wait state: wait it out
            # before the player's next line (Global Constraints, "Sweep
            # scenarios wait out lag").
            s.wait_out(player)
            if died:
                s.cmd(player, "stand")
                s.cmd(player, "look in corpse")
                s.cmd(player, "get all corpse")
                # An empty PC corpse can be sacrificed; a full one cannot
                # (act_obj.c do_sacrifice 1769-1777).
                s.cmd(player, "sacrifice corpse")
            if fight.has(player, DISARMED) and self.weapon and player == who:
                s.cmd(player, "get %s" % self.weapon)
            if (died or fight.has(player, DISARMED)) and player == who:
                s.cmd(player, "wear all")
                for line in self.wield:
                    s.cmd(player, line)
        if fight.has(who, MOB_DIED):
            s.cmd(who, "look in corpse")
            s.cmd(who, "get all corpse")
            for item in loot:
                s.cmd(who, "drop %s" % item)
        s.cmd(IMP, "purge")
        s.cmd(IMP, "purge %s" % FOE)
        for player in self.players:
            s.cmd(IMP, "stat char %s" % player)
        s.rngcheck()


# --- the level sweeps ------------------------------------------------------------


def wields(vnum: int, keyword: str) -> list[str]:
    """Imp lines that give the foe a weapon and make it wield it."""
    return ["load obj %d" % vnum, "give %s {foe}" % keyword, "force {foe} wield %s" % keyword]


# Ten mobs across levels and types: (vnum, keyword, imp setup lines, what
# the mob carries). The levels, races and flags are stock's (area files).
ROSTER: list[tuple[int, str, list[str], tuple[str, ...]]] = [
    # school.are "the monster": level 1, school monster race, claw.
    (3702, "monster", [], ()),
    # midgaard.are "an alley cat": level 0, cat, OFF_BERSERK and ASSIST_RACE.
    (3066, "cat", [], ()),
    # midgaard.are "the vagabond": level 5, ACT_THIEF, OFF_BACKSTAB, KICK_DIRT
    # and TRIP, with a dagger.
    (3063, "vagabond", wields(3020, "dagger"), ("dagger",)),
    # midgaard.are "the rottweiler": level 7 dog, OFF_BASH, BERSERK, RESCUE.
    (3093, "rottweiler", [], ()),
    # midgaard.are "the cityguard": level 15, spec_guard, OFF_BASH, BERSERK,
    # DISARM, PARRY and RESCUE, with a mace.
    (3060, "cityguard", wields(3024, "mace"), ("mace",)),
    # midgaard.are "Lister": level 15 snake, OFF_DODGE, FAST and TRIP.
    (3161, "lister", [], ()),
    # midgaard.are "the knight": level 30, OFF_AREA_ATTACK, BASH, BERSERK,
    # DISARM, FAST, KICK and PARRY; resists magic and weapons; a flail.
    (3027, "knight", wields(3029, "flail"), ("flail",)),
    # nirvana.are "Primus": level 40 modron, ACT_AGGRESSIVE, AFF_SANCTUARY,
    # OFF_AREA_ATTACK and FAST, wrath damage.
    (9011, "primus", [], ()),
    # midgaard.are "Hassan": level 45 giant, spec_executioner, eleven OFF
    # flags, immune to summon and charm, resists magic and weapons; a
    # two-handed battle axe.
    (3011, "hassan", wields(3026, "battle"), ("battle",)),
    # tohell.are "Lawyer from Hell": level 52, AFF_HASTE.
    (10449, "lawyer", [], ()),
]

# The fighter's own gear at each level, made with `load obj` (stock has
# no oload: act_wiz.c do_load reaches do_oload). Level 1 keeps only
# do_outfit's school gear (act_wiz.c 239-290: banner, vest, sword, shield).
# Every weapon weighs at most 100: stock wear_obj (act_obj.c 1598-1602)
# refuses one heavier than str_app[str].wield * 10, 160 for this warrior.
ARMOR: dict[int, list[tuple[int, str]]] = {
    1: [],
    # midgaard.are leather cap, pants, boots, gloves, sleeves.
    10: [(3061, "cap"), (3062, "pants"), (3063, "boots"), (3064, "gloves"), (3065, "sleeves")],
    # midgaard.are chain mail coif, skirt, boots, gauntlets, sleeves.
    30: [(3111, "coif"), (3112, "skirt"), (3113, "boots"), (3114, "gauntlets"), (3115, "sleeves")],
    # the same, and a bronze and an iron bracer.
    50: [
        (3111, "coif"),
        (3112, "skirt"),
        (3113, "boots"),
        (3114, "gauntlets"),
        (3115, "sleeves"),
        (3105, "bronze"),
        (3106, "iron"),
    ],
}
# The weapons, each from the fight with its roster index on:
# (first fight, vnum, keyword, two-handed). The weapon flags each one
# brings to one_hit (fight.c 385-669) are in the comments.
WEAPONS: dict[int, list[tuple[int, int | None, str, bool]]] = {
    1: [(0, None, "sword", False)],  # the school sword do_outfit wielded
    10: [(0, 3022, "long", False)],  # midgaard.are a long sword
    30: [
        (0, 9203, "fiery", False),  # canyon.are a fiery dagger: WEAPON_FLAMING
        (4, 9207, "lightning", False),  # canyon.are a sparking lightning sword: WEAPON_POISON
        (7, 3124, "long", False),  # midgaard.are a long sword: WEAPON_SHARP
    ],
    50: [
        (0, 10415, "talon", False),  # tohell.are a bloody black talon: WEAPON_VAMPIRIC
        (3, 8016, "stunner", False),  # mega1.are a police stun stick: WEAPON_SHOCKING
        (6, 10419, "ice", True),  # tohell.are an ice spear: WEAPON_FROST, WEAPON_TWO_HANDS
    ],
}
SKILL: dict[int, int | None] = {1: None, 10: 75, 30: 100, 50: 100}  # `set skill <fighter> all N`; None keeps creation's


def wield_lines(keyword: str, two_handed: bool) -> list[str]:
    """The fighter's lines that wield this weapon (a two-hander needs the
    shield off first: act_obj.c wear_obj)."""
    return (["remove shield"] if two_handed else []) + ["wield %s" % keyword]


def give(s: Session, vnum: int, keyword: str, who: str = FIGHTER) -> None:
    s.cmd(IMP, "load obj %d" % vnum)
    s.cmd(IMP, "give %s %s" % (keyword, who))


def level_sweep(
    s: Session,
    level: int,
    seed: int,
    roster: Sequence[tuple[int, str, list[str], tuple[str, ...]]] = ROSTER,
    max_rounds: int = 60,
) -> None:
    """A level-``level`` warrior fights each mob of ``roster`` in turn."""
    s.make_imp(IMP)
    s.login(FIGHTER)
    s.seed(seed)
    s.cmd(IMP, "goto %d" % ARENA)
    s.cmd(IMP, "transfer %s" % FIGHTER)
    if level > 1:
        s.cmd(IMP, "advance %s %d" % (FIGHTER, level))
    if SKILL[level]:
        s.cmd(IMP, "set skill %s all %d" % (FIGHTER, SKILL[level]))
    s.cmd(IMP, "restore %s" % FIGHTER)
    for vnum, keyword in ARMOR[level]:
        give(s, vnum, keyword)
    if ARMOR[level]:
        s.cmd(FIGHTER, "wear all")
    s.rngcheck()
    arena = Arena(s, seed)
    switches = {first: (vnum, keyword, two) for first, vnum, keyword, two in WEAPONS[level]}
    for index, (vnum, keyword, setup, loot) in enumerate(roster):
        if index in switches:
            wvnum, wkw, two = switches[index]
            if wvnum is not None:
                give(s, wvnum, wkw)
            arena.weapon = wkw
            arena.wield = wield_lines(wkw, two)
            for line in arena.wield:
                s.cmd(FIGHTER, line)
            s.cmd(FIGHTER, "equipment")
            s.cmd(IMP, "stat char %s" % FIGHTER)
        arena.fight(FIGHTER, vnum, keyword, setup, max_rounds=max_rounds, loot=loot)
    s.cmd(FIGHTER, "score")
    s.cmd(FIGHTER, "equipment")
