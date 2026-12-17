"""Shared parts of the spell and skill sweeps (parity wave 4, Task 13).

The spell sweeps (``spells_10``, ``spells_30``, ``spells_51``) cast every
spell of stock's skill_table (const.c 994-1965) that a level-L mage or
cleric knows, at each target type the spell takes:

- TAR_CHAR_OFFENSIVE: the mob, another player (is_safe refuses it), the
  caster itself ("self"), and no target at all;
- TAR_CHAR_DEFENSIVE: the caster (no argument), another player, the mob;
- TAR_CHAR_SELF: the caster, and another player (refused);
- TAR_OBJ_INV: objects of the right and the wrong item type, and none;
- TAR_OBJ_CHAR_DEF and TAR_OBJ_CHAR_OFF: characters and an object;
- TAR_IGNORE: no target, or the argument the spell reads (a name, a
  direction, "better").

The players stand in Limbo (room 2: indoors, lit, no flags that stop a
spell, and no mob lives in its area). The imp sets the level with
`advance`, every skill to 100 with `set skill`, and huge hit points and
mana with `set char` (act_wiz.c do_advance, do_sset, do_mset). Each cast
is one block:

    rngstat  [rngseed a  (mob, setup)  rngstat]  rngseed b  cast  peace
    settle  rngstat  stat  (cleanup)  restore room  (after)

so one wrong cast cannot hide the next one (Diff Protocol step 1), the
caster's wait state is compared (Global Constraints, "Sweep scenarios
wait out lag"), and the RNG count of the cast, the mob's answer in
do_cast (magic.c 560-572) and the passes of its wait are compared. The
rngstat that opens each block compares the draws since the last one (the
previous block's tail), and a block with a set-up seeds and checks the
set-up on its own, so a set-up cast's draws are compared too. `settle`
is a wait_out repeated until the caster's own output is only its
prompt: a tick's message can end a wait_out before the lag does.

A cast whose success path hangs on a roll (a cure's dispel, heat metal's
saves, calm in a fight) names the text of that path (``until``). When
the stock server's output of the cast lacks it, the whole block runs
again with the next seeds, up to TRIES times. Stock's output drives the
choice, and both servers get the same lines, so the transcript shows the
success path on both (Diff Protocol step 7).
After the rngstat, the imp's `stat char` (the caster, and the other
player or the mob when the cast went at it) and `stat obj` (the object
cast at) compare the state the cast left: points, affects with their
modifiers and durations, and object values.
`peace` ends any fight the cast started (full combat is Task 14).
`restore room` gives back hit points and mana, and strips plague,
poison, blindness, sleep and curse (act_wiz.c do_restore 2764-2789).

A cast at the mob first gets a fresh one: `purge` (the room's NPCs and
objects, act_wiz.c do_purge 2555-2577), `load mob 3065` (Midgaard's
beggar: a human sentinel with no spec_fun and no immunities), then its
hit points and its level. Its level is the caster's, so saves_spell
(magic.c 216-235) gives both outcomes over the sweep. The gate, summon,
portal and nexus target is a kitten in The Void. A short section casts
at mud school's monster too, whose race is immune to charm and summon
and vulnerable to magic.
"""

from __future__ import annotations

import re
import typing
from typing import TYPE_CHECKING

from tools.difftest.normalize import BARE_LF

if TYPE_CHECKING:
    from collections.abc import Sequence
    from typing import TypedDict, Unpack

    from tools.difftest.report import StepRecord
    from tools.difftest.scenario import Answer, Session

    class CastOptions(TypedDict, total=False):
        """The keyword options of Cast that _mob and _obj pass on."""

        mob_setup: Sequence[str]
        setup: Sequence[tuple[str, str]]
        cleanup: Sequence[tuple[str, str]]
        remote: bool
        note: str
        after: Sequence[tuple[str, str]]
        until: str | Sequence[str]


IMP = "Harnessimp"
MAGE = "Magus"
CLERIC = "Clerica"
OTHER = "Targo"  # the other player: a warrior

MAGE_ANSWERS: dict[str, Answer] = {r"Select a class": "mage", r"Your choice\?": "dagger"}
CLERIC_ANSWERS: dict[str, Answer] = {r"Select a class": "cleric", r"Your choice\?": "mace"}

ARENA = 2  # limbo.are "Limbo": flags D (indoors), sector city, exit up
REMOTE = 1  # limbo.are "The Void": flags CD; the gate/summon/portal/nexus target stands here
OUTDOORS = 3105  # midgaard.are "Park Entrance": outdoors, ROOM_NO_MOB, no reset (call lightning)

MOB = 3065  # midgaard.are "the beggar": human, ACT_SENTINEL, level 1, no spec_fun
MOB_KW = "beggar"
REMOTE_MOB = 3090  # midgaard.are "the kitten": cat, ACT_SENTINEL, level 1, no spec_fun
REMOTE_KW = "kitten"
# school.are "the monster": its race "school monster" is IMM_CHARM,
# IMM_SUMMON and VULN_MAGIC (const.c race_table 328-332), for the
# immunity casts (immune_section).
SCHOOL_MOB = 3702
SCHOOL_KW = "monster"
MOB_HP = 30000
KEEPALIVE_EVERY = 5  # cast blocks between the mortals' keepalive lines
TRIES = 12  # blocks with an ``until`` text run at most this many times
SETTLE_TRIES = 4  # wait_outs in one settle
# Lightning breath dazes its victim for UMAX(12, level/4 + dam/20) passes
# (effects.c shock_effect 554-559); at 30000 hit points a self cast's dam
# reaches about 7600, so the daze can last 392 passes. A dazed caster's
# skill is halved (handler.c get_skill 443-449), so the next cast waits it
# out.
DAZE_PASSES = 400

# Objects (vnum, keyword). Each keyword is unique among what the casters carry.
LONG_SWORD = (3022, "long")  # midgaard "a long sword", weapon
SMALL_SWORD = (3021, "small")  # midgaard "a small sword", weapon (metal)
CAP = (3061, "cap")  # midgaard "a leather cap", armor
BREAD = (3011, "bread")  # midgaard "a bread", food
BRANDY = (3602, "brandy")  # grave "a brandy bottle", drink container, empty (whisky)
SKIN = (3138, "skin")  # midgaard "a buffalo water skin", full of water
TEA = (3100, "tea")  # midgaard "a cup of tea", another liquid
WAND = (3044, "wand")  # midgaard "a wand of magic missiles"
STAFF = (1326, "staff")  # hitower "a red and white staff", heal
AMULET = (7704, "amulet")  # astral "a small demon's amulet": EVIL and NODROP
SCIMITAR = (3005, "scimitar")  # midgaard "Hassan's scimitar"
EMERALD = (5032, "emerald")  # eastern "a fiery green emerald", warp stone

OFF, DEF, SELF, OBJ, OCD, OCO, IGN = "off", "def", "self", "obj", "ocd", "oco", "ign"

# Stock const.c skill_table, the spells: (name, mage level, cleric level,
# target). The thief and warrior columns are left out: a mage or a
# cleric knows every spell a mortal can cast, at a level no higher.
SPELLS = [
    ("acid blast", 28, 53, OFF),
    ("armor", 7, 2, DEF),
    ("bless", 53, 7, OCD),
    ("blindness", 12, 8, OFF),
    ("burning hands", 7, 53, OFF),
    ("call lightning", 26, 18, IGN),
    ("calm", 48, 16, IGN),
    ("cancellation", 18, 26, DEF),
    ("cause critical", 53, 13, OFF),
    ("cause light", 53, 1, OFF),
    ("cause serious", 53, 7, OFF),
    ("chain lightning", 33, 53, OFF),
    ("change sex", 53, 53, DEF),
    ("charm person", 20, 53, OFF),
    ("chill touch", 4, 53, OFF),
    ("colour spray", 16, 53, OFF),
    ("continual light", 6, 4, IGN),
    ("control weather", 15, 19, IGN),
    ("create food", 10, 5, IGN),
    ("create rose", 16, 11, IGN),
    ("create spring", 14, 17, IGN),
    ("create water", 8, 3, OBJ),
    ("cure blindness", 53, 6, DEF),
    ("cure critical", 53, 13, DEF),
    ("cure disease", 53, 13, DEF),
    ("cure light", 53, 1, DEF),
    ("cure poison", 53, 14, DEF),
    ("cure serious", 53, 7, DEF),
    ("curse", 18, 18, OCO),
    ("demonfire", 53, 34, OFF),
    ("detect evil", 11, 4, SELF),
    ("detect good", 11, 4, SELF),
    ("detect hidden", 15, 11, SELF),
    ("detect invis", 3, 8, SELF),
    ("detect magic", 2, 6, SELF),
    ("detect poison", 15, 7, OBJ),
    ("dispel evil", 53, 15, OFF),
    ("dispel good", 53, 15, OFF),
    ("dispel magic", 16, 24, OFF),
    ("earthquake", 53, 10, IGN),
    ("enchant armor", 16, 53, OBJ),
    ("enchant weapon", 17, 53, OBJ),
    ("energy drain", 19, 22, OFF),
    ("faerie fire", 6, 3, OFF),
    ("faerie fog", 14, 21, IGN),
    ("farsight", 14, 16, IGN),
    ("fireball", 22, 53, OFF),
    ("fireproof", 13, 12, OBJ),
    ("flamestrike", 53, 20, OFF),
    ("fly", 10, 18, DEF),
    ("floating disc", 4, 10, IGN),
    ("frenzy", 53, 24, DEF),
    ("gate", 27, 17, IGN),
    ("giant strength", 11, 53, DEF),
    ("harm", 53, 23, OFF),
    ("haste", 21, 53, DEF),
    ("heal", 53, 21, DEF),
    ("heat metal", 53, 16, OFF),
    ("holy word", 53, 36, IGN),
    ("identify", 15, 16, OBJ),
    ("infravision", 9, 13, DEF),
    ("invisibility", 5, 53, OCD),
    ("know alignment", 12, 9, DEF),
    ("lightning bolt", 13, 23, OFF),
    ("locate object", 9, 15, IGN),
    ("magic missile", 1, 53, OFF),
    ("mass healing", 53, 38, IGN),
    ("mass invis", 22, 25, IGN),
    ("nexus", 40, 35, IGN),
    ("pass door", 24, 32, SELF),
    ("plague", 23, 17, OFF),
    ("poison", 17, 12, OCO),
    ("portal", 35, 30, IGN),
    ("protection evil", 12, 9, SELF),
    ("protection good", 12, 9, SELF),
    ("ray of truth", 53, 35, OFF),
    ("recharge", 9, 53, OBJ),
    ("refresh", 8, 5, DEF),
    ("remove curse", 53, 18, OCD),
    ("sanctuary", 36, 20, DEF),
    ("shield", 20, 35, DEF),
    ("shocking grasp", 10, 53, OFF),
    ("sleep", 10, 53, OFF),
    ("slow", 23, 30, OFF),
    ("stone skin", 25, 40, SELF),
    ("summon", 24, 12, IGN),
    ("teleport", 13, 22, SELF),
    ("ventriloquate", 1, 53, IGN),
    ("weaken", 11, 14, OFF),
    ("word of recall", 32, 28, SELF),
    ("acid breath", 31, 32, OFF),
    ("fire breath", 40, 45, OFF),
    ("frost breath", 34, 36, OFF),
    ("gas breath", 39, 43, IGN),
    ("lightning breath", 37, 40, OFF),
    ("general purpose", 53, 53, OFF),
    ("high explosive", 53, 53, OFF),
]
LEVELS = {name: (mage, cleric) for name, mage, cleric, _ in SPELLS}
TARGET = {name: target for name, _, _, target in SPELLS}
IMP_ONLY = [name for name, mage, cleric, _ in SPELLS if mage > 51 and cleric > 51]


def caster_for(spell: str, level: int) -> str | None:
    """The mortal who knows the spell at this level (the mage first), or None."""
    mage, cleric = LEVELS[spell]
    if mage <= level:
        return MAGE
    if cleric <= level:
        return CLERIC
    return None


def quoted(spell: str) -> str:
    return "'%s'" % spell if " " in spell else spell


# --- one cast ------------------------------------------------------------------


class Cast:
    """One cast line with what it needs before and after.

    ``arg`` is the text after the spell name ("" for none). ``mob``
    asks for a fresh mob first; ``mob_setup`` are imp lines run on the
    fresh mob. ``setup``, ``cleanup`` and ``after`` (run after the
    restore) are (who, line) pairs; who is
    "imp", "imp-cast" (the imp casts and settles its lag), "caster",
    "other", "caster-cast" (the caster casts and settles its lag), "buff"
    (the mortal who knows the spell casts it and settles; the imp only
    when no mortal knows it) or "step" (that many passes). ``remote`` puts
    a fresh kitten in The Void first. ``until`` names the success text
    (see TRIES).
    """

    arg: str
    mob: bool
    mob_setup: list[str]
    setup: list[tuple[str, str]]
    cleanup: list[tuple[str, str]]
    remote: bool
    note: str
    obj: str | None
    after: list[tuple[str, str]]
    until: tuple[str, ...]

    def __init__(
        self,
        arg: str = "",
        mob: bool = False,
        mob_setup: Sequence[str] = (),
        setup: Sequence[tuple[str, str]] = (),
        cleanup: Sequence[tuple[str, str]] = (),
        remote: bool = False,
        note: str = "",
        after: Sequence[tuple[str, str]] = (),
        until: str | Sequence[str] = (),
    ) -> None:
        self.arg = arg
        self.mob = mob
        self.mob_setup = list(mob_setup)
        self.setup = list(setup)
        self.cleanup = list(cleanup)
        self.remote = remote
        self.note = note
        self.obj = None  # the keyword of the object cast at (set by _obj)
        self.after = list(after)  # (who, line) pairs run after the restore
        self.until = (until,) if isinstance(until, str) else tuple(until)  # success texts (see TRIES)


def _mob(arg: str = MOB_KW, **kw: Unpack[CastOptions]) -> Cast:
    return Cast(arg, mob=True, **kw)


def default_casts(spell: str, target: str) -> list[Cast]:
    if target == OFF:
        return [_mob(), Cast(OTHER), Cast("self"), Cast("")]
    if target == DEF:
        return [Cast(""), Cast(OTHER), _mob()]
    if target == SELF:
        return [Cast(""), Cast(OTHER)]
    if target == OCD:
        return [Cast(""), Cast(OTHER), _mob(), _obj(LONG_SWORD)]
    if target == OCO:
        return [_mob(), Cast(OTHER), Cast("self"), _obj(LONG_SWORD)]
    if target == OBJ:
        return [Cast("")]
    return [Cast("")]


def _obj(obj: tuple[int, str], **kw: Unpack[CastOptions]) -> Cast:
    """Give the caster a fresh object, cast at it, then drop it (the next
    purge clears the floor)."""
    vnum, kw_ = obj
    setup = [("imp", "load obj %d" % vnum), ("imp", "give %s {caster}" % kw_)] + list(kw.pop("setup", ()))
    cleanup = [("caster", "drop %s" % kw_)] + list(kw.pop("cleanup", ()))
    # kw.pop above took setup and cleanup out of kw, so they are not given twice.
    cast = Cast(kw_, setup=setup, cleanup=cleanup, **kw)  # ty: ignore[parameter-already-assigned] popped from kw above
    cast.obj = kw_
    return cast


def _buffs(target: str) -> list[tuple[str, str]]:
    """Affects on a target, for cancellation and dispel magic."""
    return [
        ("buff", "cast %s %s" % (quoted(spell), target)) for spell in ("sanctuary", "haste", "bless", "giant strength")
    ]


def _afflict(spell: str) -> list[tuple[str, str]]:
    """The caster casts an affliction on itself first (a cure's subject)."""
    return [("caster-cast", "cast %s self" % quoted(spell))]


VISIBLE = [("caster", "visible")]
HOME = [("imp", "transfer {caster}")]
WAKE = [("caster", "wake")]
EVIL_MOB = ["set char %s align -1000" % MOB_KW]
# A mob with few hit points: dispel evil and good take UMAX(victim->hit,
# dice(level, 4)) when victim->hit <= 4 * ch->level, the macro that rolls
# the dice twice (magic.c 1970-1973 and 2001-2004; Task 9 cf5c94f); harm's
# UMAX(20, victim->hit - dice(1, 4)) then keeps the 20 (magic.c 2965).
LOW_HP = ["set char %s hp 100" % MOB_KW]
GOOD_MOB = ["set char %s align 1000" % MOB_KW]
WIELDS_METAL = [
    "load obj %d" % SMALL_SWORD[0],
    "give %s %s" % (SMALL_SWORD[1], MOB_KW),
    "force %s wield %s" % (MOB_KW, SMALL_SWORD[1]),
]
# magic.c spell_dispel_magic 2014-2186: the room lines for three of the
# four buffs _buffs puts on the mob (bless has none).
DISPEL_HITS = (
    "no longer looks so mighty.",
    "is no longer moving so quickly.",
    "The white aura around",
)
# magic.c spell_heat_metal 3035-3162: each message whose branch sets
# fail = FALSE.
HEAT_METAL_HITS = (
    "yelps and throws",
    "before it burns you",
    "Your skin is seared",
    "is burned by",
    "sears your flesh",
    "throws a burning hot",
)
STONE = [
    ("imp", "load obj %d" % EMERALD[0]),
    ("imp", "give %s {caster}" % EMERALD[1]),
    ("caster", "hold %s" % EMERALD[1]),
]


def casts(spell: str, level: int) -> list[Cast]:
    """Every cast of ``spell`` for a level-``level`` caster."""
    target = TARGET[spell]
    special = {
        # The fight first: calm puts AFF_CALM on everyone in the room, and
        # any AFF_CALM there makes the next calm return at once (magic.c
        # spell_calm 984-989). So the second, fightless calm shows that
        # return.
        "calm": [
            _mob(
                "",
                setup=[("imp", "force %s kill %s" % (MOB_KW, OTHER))],
                note="a fight to calm",
                until="A wave of calm passes over you.",
            ),
            Cast(""),
        ],
        # Protection evil is still on the caster from the block before
        # ("You are already protected.", magic.c 3903-3910): the imp's
        # cancellation takes it off first.
        "protection good": [
            Cast("", setup=[("imp-cast", "cast cancellation {caster}")], until="You feel aligned with darkness."),
            Cast(OTHER),
        ],
        "cancellation": [Cast(""), Cast(OTHER, setup=_buffs(OTHER)), _mob()],
        # The mob saves half the time (magic.c spell_dispel_magic
        # 2019-2024), so the block runs until a buff comes off it: the
        # room lines of dispel magic's own check_dispel calls.
        "dispel magic": [
            _mob(setup=_buffs(MOB_KW), until=DISPEL_HITS),
            Cast(OTHER),
            Cast("self", setup=_buffs("{caster}")),
            Cast(""),
        ],
        "cure blindness": [Cast("", setup=_afflict("blindness"), until="Your vision returns!"), Cast(OTHER), _mob()],
        "cure poison": [
            Cast("", setup=_afflict("poison"), until="A warm feeling runs through your body."),
            Cast(OTHER),
            _mob(),
        ],
        "cure disease": [Cast("", setup=_afflict("plague"), until="Your sores vanish."), Cast(OTHER), _mob()],
        "remove curse": [
            Cast("", setup=_afflict("curse")),
            Cast(OTHER),
            _mob(),
            _obj(AMULET),
        ],
        "curse": [_mob(), Cast(OTHER), Cast("self"), _obj(LONG_SWORD)],
        "poison": [_mob(), Cast(OTHER), Cast("self"), _obj(BREAD), _obj(LONG_SWORD)],
        "invisibility": [
            Cast("", cleanup=VISIBLE),
            Cast(OTHER, cleanup=[("other", "visible")]),
            _mob(),
            _obj(LONG_SWORD),
        ],
        "mass invis": [Cast("", cleanup=VISIBLE)],
        "create water": [_obj(BRANDY), _obj(SKIN), _obj(TEA), Cast("")],
        "detect poison": [_obj(BREAD), _obj(SKIN), _obj(LONG_SWORD), Cast("")],
        "enchant armor": [_obj(CAP), _obj(LONG_SWORD), Cast("")],
        "enchant weapon": [_obj(LONG_SWORD), _obj(CAP), Cast("")],
        "fireproof": [_obj(CAP), Cast("")],
        "identify": [_obj(SCIMITAR), Cast("")],
        "recharge": [_obj(WAND), _obj(STAFF), _obj(CAP), Cast("")],
        "continual light": [Cast(""), _obj(CAP)],
        "control weather": [Cast("better"), Cast("worse"), Cast("")],
        "earthquake": [_mob("")],
        "holy word": [_mob("")],
        "gas breath": [_mob("")],
        "gate": [Cast(REMOTE_KW, remote=True, cleanup=HOME), Cast("")],
        "summon": [Cast(REMOTE_KW, remote=True), Cast("")],
        "portal": [Cast(REMOTE_KW, remote=True), Cast(REMOTE_KW, remote=True, setup=STONE)],
        "nexus": [Cast(REMOTE_KW, remote=True), Cast(REMOTE_KW, remote=True, setup=STONE)],
        "locate object": [Cast("sword"), Cast("")],
        "ventriloquate": [Cast("%s Hello there." % OTHER), Cast("")],
        "farsight": [Cast(""), Cast("up")],
        "word of recall": [Cast("", cleanup=HOME), Cast(OTHER)],
        "teleport": [Cast("", cleanup=HOME), Cast(OTHER)],
        # The sleep affect stops `wake` ("You can't wake up!", act_move.c
        # do_stand 1019-1024); restore strips it first (act_wiz.c 2773).
        "sleep": [_mob(), Cast(OTHER), Cast("self", after=WAKE), Cast("")],
        "heat metal": [_mob(mob_setup=WIELDS_METAL, until=HEAT_METAL_HITS), Cast(OTHER), Cast("self"), Cast("")],
        "lightning breath": [_mob(), Cast(OTHER), Cast("self", after=[("step", str(DAZE_PASSES))]), Cast("")],
        "dispel evil": [
            _mob(mob_setup=EVIL_MOB),
            _mob(mob_setup=EVIL_MOB + LOW_HP),
            _mob(),
            Cast(OTHER),
            Cast("self"),
            Cast(""),
        ],
        "dispel good": [
            _mob(mob_setup=GOOD_MOB),
            _mob(mob_setup=GOOD_MOB + LOW_HP),
            _mob(),
            Cast(OTHER),
            Cast("self"),
            Cast(""),
        ],
        "harm": [_mob(), _mob(mob_setup=LOW_HP), Cast(OTHER), Cast("self"), Cast("")],
        "ray of truth": [
            _mob(mob_setup=EVIL_MOB),
            _mob(),
            # An evil caster takes the ray itself (magic.c spell_ray_of_truth
            # 3933-3937: "The energy explodes inside you!").
            _mob(
                setup=[("imp", "set char {caster} align -1000")],
                cleanup=[("imp", "set char {caster} align 0")],
                note="an evil caster",
            ),
            Cast(OTHER),
            Cast("self"),
            Cast(""),
        ],
        "demonfire": [
            _mob(
                setup=[("imp", "set char {caster} align -1000")],
                cleanup=[("imp", "set char {caster} align 0")],
                note="an evil caster",
            ),
            _mob(),
            Cast(OTHER),
            Cast("self"),
            Cast(""),
        ],
    }
    return special.get(spell) or default_casts(spell, target)


# --- the session helpers ---------------------------------------------------------

PROMPT_LINE = re.compile(r"^<<-?\d+>>\s*$")


def stock_text(step: StepRecord | None) -> str:
    """Everything the stock server sent in a step, to every player. A
    recording session (the scenario tests) has no steps: ""."""
    # StepRecord.outputs is this dict; a recording session has no step, so no outputs.
    outputs = typing.cast("dict[str, dict[str, str]]", getattr(step, "outputs", None) or {})
    return "".join(sides.get("stock", "") for sides in outputs.values())


def only_prompt(step: StepRecord | None, who: str) -> bool:
    """``who`` got nothing but its prompt from the stock server in this
    step (or there is no step to read: a recording session)."""
    outputs = getattr(step, "outputs", None)
    if outputs is None:
        return True
    text = outputs.get(who, {}).get("stock", "")
    lines = [line.replace(BARE_LF, "").strip() for line in text.splitlines()]
    return all(not line or PROMPT_LINE.match(line) for line in lines)


class Sweep:
    """Runs the cast blocks with one seed each."""

    s: Session
    level: int
    seed: int
    players: list[str]
    casts: int

    def __init__(self, s: Session, level: int, seed: int, players: Sequence[str] = (MAGE, CLERIC, OTHER)) -> None:
        self.s = s
        self.level = level
        self.seed = seed
        self.players = list(players)
        self.casts = 0

    def next_seed(self) -> int:
        self.seed += 1
        return self.seed

    def fresh_mob(
        self,
        extra: Sequence[str] = (),
        vnum: int = MOB,
        keyword: str = MOB_KW,
        level: int | None = None,
        purge: bool = True,
    ) -> None:
        s = self.s
        if purge:
            s.cmd(IMP, "purge")
        s.cmd(IMP, "load mob %d" % vnum)
        s.cmd(IMP, "set char %s hp %d" % (keyword, MOB_HP))
        s.cmd(IMP, "set char %s level %d" % (keyword, self.level if level is None else level))
        for line in extra:
            s.cmd(IMP, line)
        s.cmd(IMP, "restore %s" % keyword)

    def remote_mob(self) -> None:
        s = self.s
        s.cmd(IMP, "goto %d" % REMOTE)
        s.cmd(IMP, "purge")
        s.cmd(IMP, "load mob %d" % REMOTE_MOB)
        s.cmd(IMP, "goto %d" % ARENA)

    def run(self, who: str, line: str, caster: str) -> None:
        s = self.s
        line = line.format(caster=caster)
        if who == "imp":
            s.cmd(IMP, line)
        elif who == "imp-cast":
            s.cmd(IMP, line)
            self.settle(IMP)
        elif who == "buff":
            # _buffs made the line, so it always matches; a None would raise AttributeError, as before.
            spell = typing.cast("re.Match[str]", re.match(r"cast '?([^']+?)'? \S+$", line)).group(1)
            by = caster_for(spell, self.level) or IMP
            s.cmd(by, line)
            self.settle(by)
        elif who == "caster":
            s.cmd(caster, line)
        elif who == "caster-cast":
            s.cmd(caster, line)
            self.settle(caster)
        elif who == "other":
            s.cmd(OTHER, line)
            self.settle(OTHER)
        elif who == "step":
            s.step(int(line))
        else:
            raise ValueError(who)

    def settle(self, who: str) -> None:
        """wait_out until ``who``'s own output is only its prompt. A tick's
        message (an affect wearing off, a fight round) ends a wait_out at
        the first prompt, while the lag may still run; the empty line then
        waits, and the next wait_out ends when the lag does (Global
        Constraints, "Sweep scenarios wait out lag")."""
        for _ in range(SETTLE_TRIES):
            step = self.s.wait_out(who)
            if only_prompt(step, who):
                return

    def keepalive(self) -> None:
        """Every mortal sends a line now and then: stock resets the idle
        timer on any input (comm.c 736-739), and twelve idle hours move a
        player to Limbo, thirty quit it (update.c 684-699)."""
        self.casts += 1
        if self.casts % KEEPALIVE_EVERY == 0:
            for who in self.players:
                self.s.wait_out(who)

    def cast(self, caster: str, spell: str, cast: Cast, vnum: int = MOB, keyword: str = MOB_KW) -> StepRecord:
        """One cast block; with ``until``, again with new seeds until the
        stock server shows the success text (at most TRIES times)."""
        for _ in range(TRIES if cast.until else 1):
            step = self.block(caster, spell, cast, vnum, keyword)
            if not cast.until or step is None or any(text in stock_text(step) for text in cast.until):
                return step
        # Review round 2, minor 4: a give-up is visible in the report.
        if hasattr(step, "note"):  # ty: ignore[possibly-unresolved-reference] the loop above runs at least once
            step.note = "Task 13: GAVE UP after %d tries; stock never showed %s." % (  # ty: ignore[possibly-unresolved-reference] the loop above runs at least once
                TRIES,
                " or ".join(repr(text) for text in cast.until),
            )
        return step  # ty: ignore[possibly-unresolved-reference] the loop above runs at least once

    def block(self, caster: str, spell: str, cast: Cast, vnum: int = MOB, keyword: str = MOB_KW) -> StepRecord:
        s = self.s
        self.keepalive()
        s.rngcheck()  # the draws since the last check: the previous block's tail
        if cast.mob or cast.remote or cast.setup:
            s.seed(self.next_seed())
            if cast.mob:
                self.fresh_mob(cast.mob_setup, vnum, keyword)
            if cast.remote:
                self.remote_mob()
            for who, line in cast.setup:
                self.run(who, line, caster)
            s.rngcheck()
        s.seed(self.next_seed())
        line = "cast %s" % quoted(spell)
        if cast.arg:
            line += " " + cast.arg.format(caster=caster)
        step = s.cmd(caster, line)
        if caster == IMP:
            self.settle(IMP)  # the imp's own lag first: its peace would wait behind it
            s.cmd(IMP, "peace")
        else:
            s.cmd(IMP, "peace")
            self.settle(caster)
        s.rngcheck()
        self.stat(caster, cast, keyword)
        for who, line in cast.cleanup:
            self.run(who, line, caster)
        s.cmd(IMP, "restore room")
        for who, line in cast.after:
            self.run(who, line, caster)
        return step

    def stat(self, caster: str, cast: Cast, keyword: str = MOB_KW) -> None:
        """The state the cast left, which no message shows: each touched
        character's points, affects (type, modifier, duration, level and
        bits), and the object's values and affects (act_wiz.c do_mstat
        and do_ostat)."""
        s = self.s
        s.cmd(IMP, "stat char %s" % caster)
        target = cast.arg.split(" ")[0] if cast.arg else ""
        if target == OTHER:
            s.cmd(IMP, "stat char %s" % OTHER)
        if cast.mob:
            s.cmd(IMP, "stat char %s" % keyword)
        if cast.obj:
            s.cmd(IMP, "stat obj %s" % cast.obj)

    def spell(self, caster: str, spell: str) -> None:
        for cast in casts(spell, self.level):
            self.cast(caster, spell, cast)


def setup_players(s: Session, level: int, seed: int, casters: Sequence[str] = (MAGE, CLERIC)) -> None:
    """The imp, the casters and the other player, all in Limbo at
    ``level`` with every skill at 100 and paging off."""
    s.make_imp(IMP)
    answers = {MAGE: MAGE_ANSWERS, CLERIC: CLERIC_ANSWERS}
    for who in casters:
        s.login(who, answers=answers.get(who, ()))
    s.login(OTHER)
    s.seed(seed)
    s.cmd(IMP, "goto %d" % ARENA)
    s.cmd(IMP, "scroll 0")
    s.cmd(IMP, "set skill %s all 100" % IMP)
    s.cmd(IMP, "set char %s mana %d" % (IMP, 30000))
    for who in (*casters, OTHER):
        s.cmd(IMP, "transfer %s" % who)
        s.cmd(who, "scroll 0")
        s.cmd(IMP, "advance %s %d" % (who, level))
        s.cmd(IMP, "set skill %s all 100" % who)
        s.cmd(IMP, "set char %s hp %d" % (who, MOB_HP))
        s.cmd(IMP, "set char %s mana %d" % (who, MOB_HP))
        s.cmd(IMP, "set char %s move %d" % (who, MOB_HP))
    s.cmd(IMP, "restore room")
    s.rngcheck()


TICK = 240  # PULSE_TICK = 60 * PULSE_PER_SECOND (merc.h 147); stock's tick is fixed (update.c 1114-1118)
TICK_STEP = 20  # passes between rngchecks while the plague and poison ticks run
TICKS = 8  # ticks the section runs at least
TICK_CAP = 40  # ticks it runs at most, waiting for every TICK_TEXTS line
TICK_KEEPALIVE = 4  # ticks between the mortals' keepalive lines
SICK_LEVEL = 1  # the level-1 spread victims' level: they fail the save (5%)
HALF_SAVERS = 6  # kittens whose save against the spread is 50%
# update.c char_update: the plague carrier (750-751), the spread's
# infection branch (781-782), and the poison tick (803-804), seen by
# the room and by the poisoned player.
TICK_TEXTS = (
    "writhes in agony as plague sores erupt",
    "You feel hot and feverish.",
    "shivers and looks very ill.",
    "shivers and suffers.",
    "You shiver and suffer.",
)


def spread_save_level(level: int) -> int:
    """The level the spread's save is made at, for a plague a level-
    ``level`` caster cast: af.level = level * 3/4 (magic.c spell_plague),
    the spread's plague.level = af.level - 1, the save at plague.level - 2
    (update.c 770, 778)."""
    return level * 3 // 4 - 1 - 2


def tick_section(sweep: Sweep) -> None:
    """The plague and poison ticks (update.c char_update 740-806).

    The plague branch is an `if` and the poison tick its `else if`, so a
    plagued character never takes the poison tick: the plague goes on the
    beggar (level 1) and the poison on the cleric. Both casts land (each
    is tried until stock shows it landed). The spread's infection needs a
    failed save at the plague's level less 3 and number_bits(4) == 0
    (update.c 778-780):

    - the mage and the other player, lowered to level 1 (`advance`), fail
      the save (its 5% floor), so they catch it and show "You feel hot
      and feverish.";
    - HALF_SAVERS kittens stand at that save level (the cleric's plague
      is level * 3/4, the carrier's spread one less, the save two less
      again: 19 at level 30, 35 at level 51), so each saves half the time
      (magic.c saves_spell 216-235). A change of the save level moves
      that roll: a save skips the number_bits(4) draw, so the rngcheck
      sees it (review round 2, I2).

    The ticks run at least TICKS ticks, and on until every TICK_TEXTS line
    has come (at most TICK_CAP ticks), with an rngcheck every TICK_STEP
    passes. The cleric casts: plague and poison are cleric spells at 17
    and 12. It runs last, since it lowers two players."""
    s = sweep.s
    if sweep.level < LEVELS["plague"][1]:
        return
    caster = CLERIC
    sick = (MAGE, OTHER)
    sweep.keepalive()
    s.rngcheck()
    s.seed(sweep.next_seed())
    for who in sick:
        s.cmd(IMP, "advance %s %d" % (who, SICK_LEVEL))
        for stat in ("hp", "mana", "move"):
            s.cmd(IMP, "set char %s %s %d" % (who, stat, MOB_HP))
    sweep.fresh_mob(level=SICK_LEVEL)
    half = spread_save_level(sweep.level)
    for _ in range(HALF_SAVERS):
        # each new kitten is the first "kitten" in the room (char_to_room
        # puts it at the head of the list, handler.c char_to_room)
        sweep.fresh_mob(vnum=REMOTE_MOB, keyword=REMOTE_KW, level=half, purge=False)
    s.cmd(IMP, "restore room")
    for line, landed in (
        ("cast plague %s" % MOB_KW, "screams in agony as plague sores erupt"),
        ("cast poison self", "You feel very sick."),
    ):
        for _ in range(TRIES):
            s.rngcheck()
            s.seed(sweep.next_seed())
            step = s.cmd(caster, line)
            s.cmd(IMP, "peace")
            sweep.settle(caster)
            s.rngcheck()
            s.cmd(IMP, "stat char %s" % caster)
            if step is None or landed in stock_text(step):
                break
        else:
            if hasattr(step, "note"):
                step.note = "Task 13: GAVE UP after %d tries; stock never showed %r." % (TRIES, landed)
    s.rngcheck()
    s.seed(sweep.next_seed())
    seen = set()
    ticks = 0
    while ticks < TICK_CAP:
        for _ in range(TICK // TICK_STEP):
            step = s.step(TICK_STEP)
            seen.update(text for text in TICK_TEXTS if text in stock_text(step))
            s.rngcheck()
        ticks += 1
        if ticks % TICK_KEEPALIVE == 0:
            for who in sweep.players:
                s.wait_out(who)
        if ticks >= TICKS and (step is None or len(seen) == len(TICK_TEXTS)):
            break
    if step is not None and len(seen) < len(TICK_TEXTS) and hasattr(step, "note"):
        step.note = "Task 13: the ticks stopped at TICK_CAP without %s." % sorted(set(TICK_TEXTS) - seen)
    for who in (caster, *sick):
        s.cmd(IMP, "stat char %s" % who)
    s.cmd(IMP, "stat char %s" % MOB_KW)
    for n in range(1, HALF_SAVERS + 1):
        s.cmd(IMP, "stat char %d.%s" % (n, REMOTE_KW))
    s.cmd(IMP, "restore room")


def outdoor_section(sweep: Sweep) -> None:
    """Call lightning out of doors (magic.c spell_call_lightning: indoors
    it only says "You must be out of doors."), with a mob there."""
    s = sweep.s
    caster = caster_for("call lightning", sweep.level)
    if caster is None:
        return
    s.cmd(IMP, "goto %d" % OUTDOORS)
    s.cmd(IMP, "transfer %s" % caster)
    sweep.fresh_mob()
    for line in ("cast 'control weather' worse", "cast 'call lightning'"):
        if line.startswith("cast 'control") and caster_for("control weather", sweep.level) != caster:
            continue
        sweep.keepalive()
        s.rngcheck()
        s.seed(sweep.next_seed())
        s.cmd(caster, line)
        s.cmd(IMP, "peace")
        sweep.settle(caster)
        s.rngcheck()
        s.cmd(IMP, "stat char %s" % caster)
        s.cmd(IMP, "stat char %s" % MOB_KW)
    s.cmd(IMP, "purge")
    s.cmd(IMP, "goto %d" % ARENA)
    s.cmd(IMP, "transfer %s" % caster)
    s.cmd(IMP, "restore room")


def concentration_section(sweep: Sweep) -> None:
    """A spell known at 40%: some casts fail ("You lost your
    concentration.", half the mana) and check_improve draws (magic.c
    do_cast 538-545, skills.c check_improve 908)."""
    s = sweep.s
    s.cmd(IMP, "set skill %s 'magic missile' 40" % MAGE)
    for _ in range(4):
        sweep.cast(MAGE, "magic missile", _mob())
    s.cmd(IMP, "set skill %s 'magic missile' 100" % MAGE)


def fight_section(sweep: Sweep) -> None:
    """Casts in a fight the mob started (so the caster has no lag of its
    own): an offensive spell and curse with no target go at the opponent
    (magic.c do_cast 363-370 and 456-466), and a spell whose minimum
    position is standing is refused ("You can't concentrate enough.",
    do_cast 332-336)."""
    for spell, arg in (("magic missile", ""), ("cause light", ""), ("curse", ""), ("armor", ""), ("armor", "self")):
        caster = caster_for(spell, sweep.level)
        if caster is None:
            continue
        sweep.cast(caster, spell, Cast(arg, mob=True, setup=[("imp", "force %s kill {caster}" % MOB_KW)]))


IMMUNE_SPELLS = ("charm person", "magic missile", "cause light", "sleep")


def immune_section(sweep: Sweep) -> None:
    """Casts at mud school's monster: charm person meets IMM_CHARM
    (magic.c spell_charm_person 1313), the damage spells meet VULN_MAGIC
    (handler.c check_immune 255), and gate and summon meet IMM_SUMMON."""
    s = sweep.s
    for spell in IMMUNE_SPELLS:
        caster = caster_for(spell, sweep.level)
        if caster is not None:
            sweep.cast(caster, spell, Cast(SCHOOL_KW, mob=True), vnum=SCHOOL_MOB, keyword=SCHOOL_KW)
    for spell in ("gate", "summon"):
        caster = caster_for(spell, sweep.level)
        if caster is None:
            continue
        s.cmd(IMP, "goto %d" % REMOTE)
        s.cmd(IMP, "purge")
        s.cmd(IMP, "load mob %d" % SCHOOL_MOB)
        s.cmd(IMP, "goto %d" % ARENA)
        s.cmd(IMP, "purge")  # get_char_world looks in the caster's room first
        sweep.cast(caster, spell, Cast(SCHOOL_KW, cleanup=HOME if spell == "gate" else ()))
    s.cmd(IMP, "purge")


def imp_section(sweep: Sweep) -> None:
    """The spells no mortal class knows (every class level 53): change
    sex, general purpose, high explosive. The mage is advanced to 53 (an
    immortal) to cast them, so the imp stays free for `peace` (an imp's
    own cast at the mob would leave it a lag while the fight runs)."""
    s = sweep.s
    s.cmd(IMP, "advance %s 53" % MAGE)
    s.cmd(IMP, "set skill %s all 100" % MAGE)
    s.cmd(IMP, "restore room")
    for spell in IMP_ONLY:
        sweep.spell(MAGE, spell)


def spell_sweep(s: Session, level: int, seed: int) -> Sweep:
    """Every spell a level-``level`` mage or cleric knows, in stock order,
    then the immune mob, casts in a fight, call lightning out of doors and
    failed casts. The scenario runs tick_section last (it lowers two
    players), after imp_section at level 51."""
    setup_players(s, level, seed)
    sweep = Sweep(s, level, seed)
    for name, _, _, _ in SPELLS:
        caster = caster_for(name, level)
        if caster is None:
            continue
        sweep.spell(caster, name)
    immune_section(sweep)
    fight_section(sweep)
    outdoor_section(sweep)
    concentration_section(sweep)
    return sweep
