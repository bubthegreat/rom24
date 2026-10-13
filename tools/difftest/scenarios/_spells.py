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

    (setup)  rngseed n  cast  peace  wait_out  rngstat  stat  (cleanup)  restore room  (after)

so one wrong cast cannot hide the next one (Diff Protocol step 1), the
caster's wait state is compared (Global Constraints, "Sweep scenarios
wait out lag"), and the RNG count of the cast, the mob's answer in
do_cast (magic.c 560-572) and the passes of its wait are compared.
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
(magic.c 216-240) gives both outcomes over the sweep. The gate, summon,
portal and nexus target is a kitten in The Void. A short section casts
at mud school's monster too, whose race is immune to charm and summon
and vulnerable to magic.
"""

import re

IMP = "Harnessimp"
MAGE = "Magus"
CLERIC = "Clerica"
OTHER = "Targo"  # the other player: a warrior

MAGE_ANSWERS = {r"Select a class": "mage", r"Your choice\?": "dagger"}
CLERIC_ANSWERS = {r"Select a class": "cleric", r"Your choice\?": "mace"}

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


def caster_for(spell, level):
    """The mortal who knows the spell at this level (the mage first), or None."""
    mage, cleric = LEVELS[spell]
    if mage <= level:
        return MAGE
    if cleric <= level:
        return CLERIC
    return None


def quoted(spell):
    return "'%s'" % spell if " " in spell else spell


# --- one cast ------------------------------------------------------------------


class Cast:
    """One cast line with what it needs before and after.

    ``arg`` is the text after the spell name ("" for none). ``mob``
    asks for a fresh mob first; ``mob_setup`` are imp lines run on the
    fresh mob. ``setup``, ``cleanup`` and ``after`` (run after the
    restore) are (who, line) pairs; who is
    "imp", "caster", "other", "caster-cast" (the caster casts and waits
    out its lag) or "buff" (the mortal who knows the spell casts it and
    waits out its lag; the imp only when no mortal knows it). A mortal
    casts the setup spells, so the imp never has a lag: a tick's output
    can end a wait_out early, and an imp left with a lag would answer the
    next rngstat late. ``remote`` puts a fresh kitten in The Void first.
    """

    def __init__(self, arg="", mob=False, mob_setup=(), setup=(), cleanup=(), remote=False, note="", after=()):
        self.arg = arg
        self.mob = mob
        self.mob_setup = list(mob_setup)
        self.setup = list(setup)
        self.cleanup = list(cleanup)
        self.remote = remote
        self.note = note
        self.obj = None  # the keyword of the object cast at (set by _obj)
        self.after = list(after)  # (who, line) pairs run after the restore


def _mob(arg=MOB_KW, **kw):
    return Cast(arg, mob=True, **kw)


def default_casts(spell, target):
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


def _obj(obj, **kw):
    """Give the caster a fresh object, cast at it, then drop it (the next
    purge clears the floor)."""
    vnum, kw_ = obj
    setup = [("imp", "load obj %d" % vnum), ("imp", "give %s {caster}" % kw_)] + list(kw.pop("setup", ()))
    cleanup = [("caster", "drop %s" % kw_)] + list(kw.pop("cleanup", ()))
    cast = Cast(kw_, setup=setup, cleanup=cleanup, **kw)
    cast.obj = kw_
    return cast


def _buffs(target):
    """Affects on a target, for cancellation and dispel magic."""
    return [("buff", "cast %s %s" % (quoted(spell), target)) for spell in ("sanctuary", "haste", "bless", "giant strength")]


def _afflict(spell):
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
STONE = [("imp", "load obj %d" % EMERALD[0]), ("imp", "give %s {caster}" % EMERALD[1]), ("caster", "hold %s" % EMERALD[1])]


def casts(spell, level):
    """Every cast of ``spell`` for a level-``level`` caster."""
    target = TARGET[spell]
    special = {
        "calm": [Cast(""), _mob("", setup=[("imp", "force %s kill %s" % (MOB_KW, OTHER))], note="a fight to calm")],
        "cancellation": [Cast(""), Cast(OTHER, setup=_buffs(OTHER)), _mob()],
        "dispel magic": [
            _mob(setup=_buffs(MOB_KW)),
            Cast(OTHER),
            Cast("self", setup=_buffs("{caster}")),
            Cast(""),
        ],
        "cure blindness": [Cast("", setup=_afflict("blindness")), Cast(OTHER), _mob()],
        "cure poison": [Cast("", setup=_afflict("poison")), Cast(OTHER), _mob()],
        "cure disease": [Cast("", setup=_afflict("plague")), Cast(OTHER), _mob()],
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
        "heat metal": [_mob(mob_setup=WIELDS_METAL), Cast(OTHER), Cast("self"), Cast("")],
        "dispel evil": [_mob(mob_setup=EVIL_MOB), _mob(mob_setup=EVIL_MOB + LOW_HP), _mob(), Cast(OTHER), Cast("self"), Cast("")],
        "dispel good": [_mob(mob_setup=GOOD_MOB), _mob(mob_setup=GOOD_MOB + LOW_HP), _mob(), Cast(OTHER), Cast("self"), Cast("")],
        "harm": [_mob(), _mob(mob_setup=LOW_HP), Cast(OTHER), Cast("self"), Cast("")],
        "ray of truth": [_mob(mob_setup=EVIL_MOB), _mob(), Cast(OTHER), Cast("self"), Cast("")],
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


class Sweep:
    """Runs the cast blocks with one seed each."""

    def __init__(self, s, level, seed, players=(MAGE, CLERIC, OTHER)):
        self.s = s
        self.level = level
        self.seed = seed
        self.players = list(players)
        self.casts = 0

    def next_seed(self):
        self.seed += 1
        return self.seed

    def fresh_mob(self, extra=(), vnum=MOB, keyword=MOB_KW):
        s = self.s
        s.cmd(IMP, "purge")
        s.cmd(IMP, "load mob %d" % vnum)
        s.cmd(IMP, "set char %s hp %d" % (keyword, MOB_HP))
        s.cmd(IMP, "set char %s level %d" % (keyword, self.level))
        for line in extra:
            s.cmd(IMP, line)
        s.cmd(IMP, "restore %s" % keyword)

    def remote_mob(self):
        s = self.s
        s.cmd(IMP, "goto %d" % REMOTE)
        s.cmd(IMP, "purge")
        s.cmd(IMP, "load mob %d" % REMOTE_MOB)
        s.cmd(IMP, "goto %d" % ARENA)

    def run(self, who, line, caster):
        s = self.s
        line = line.format(caster=caster)
        if who == "imp":
            s.cmd(IMP, line)
        elif who == "buff":
            spell = re.match(r"cast '?([^']+?)'? \S+$", line).group(1)
            by = caster_for(spell, self.level) or IMP
            s.cmd(by, line)
            s.wait_out(by)
        elif who == "caster":
            s.cmd(caster, line)
        elif who == "caster-cast":
            s.cmd(caster, line)
            s.wait_out(caster)
        elif who == "other":
            s.cmd(OTHER, line)
            s.wait_out(OTHER)
        else:
            raise ValueError(who)

    def keepalive(self):
        """Every mortal sends a line now and then: stock resets the idle
        timer on any input (comm.c 736-739), and twelve idle hours move a
        player to Limbo, thirty quit it (update.c 684-699)."""
        self.casts += 1
        if self.casts % KEEPALIVE_EVERY == 0:
            for who in self.players:
                self.s.wait_out(who)

    def cast(self, caster, spell, cast, vnum=MOB, keyword=MOB_KW):
        s = self.s
        self.keepalive()
        if cast.mob:
            self.fresh_mob(cast.mob_setup, vnum, keyword)
        if cast.remote:
            self.remote_mob()
        for who, line in cast.setup:
            self.run(who, line, caster)
        s.seed(self.next_seed())
        line = "cast %s" % quoted(spell)
        if cast.arg:
            line += " " + cast.arg.format(caster=caster)
        s.cmd(caster, line)
        if caster == IMP:
            s.wait_out(IMP)  # the imp's own lag first: its peace would wait behind it
            s.cmd(IMP, "peace")
        else:
            s.cmd(IMP, "peace")
            s.wait_out(caster)
        s.rngcheck()
        self.stat(caster, cast, keyword)
        for who, line in cast.cleanup:
            self.run(who, line, caster)
        s.cmd(IMP, "restore room")
        for who, line in cast.after:
            self.run(who, line, caster)

    def stat(self, caster, cast, keyword=MOB_KW):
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

    def spell(self, caster, spell):
        for cast in casts(spell, self.level):
            self.cast(caster, spell, cast)


def setup_players(s, level, seed, casters=(MAGE, CLERIC)):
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


TICK_STEP = 20  # passes between rngchecks while the plague and poison ticks run
TICK_PASSES = 720  # six ticks: stock PULSE_TICK is a fixed 120 passes (update.c 1114-1118)


def tick_section(sweep):
    """Plague and poison on the mob and on the caster, then the ticks:
    the damage, "$n writhes in agony", "$n shivers and suffers", and the
    plague's spread to the others in the room (update.c char_update
    740-810)."""
    s = sweep.s
    plaguer, poisoner = caster_for("plague", sweep.level), caster_for("poison", sweep.level)
    if plaguer is None and poisoner is None:
        return
    sweep.keepalive()
    sweep.fresh_mob()
    s.seed(sweep.next_seed())
    for spell, caster in (("plague", plaguer), ("poison", poisoner)):
        if caster is None:
            continue
        s.cmd(caster, "cast %s %s" % (spell, MOB_KW))
        s.cmd(IMP, "peace")
        s.wait_out(caster)
        s.cmd(caster, "cast %s self" % spell)
        s.wait_out(caster)
    s.rngcheck()
    for _ in range(TICK_PASSES // TICK_STEP):
        s.step(TICK_STEP)
        s.rngcheck()
    for who in sweep.players:
        s.wait_out(who)
    s.cmd(IMP, "restore room")


def outdoor_section(sweep):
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
        s.seed(sweep.next_seed())
        s.cmd(caster, line)
        s.cmd(IMP, "peace")
        s.wait_out(caster)
        s.rngcheck()
    s.cmd(IMP, "purge")
    s.cmd(IMP, "goto %d" % ARENA)
    s.cmd(IMP, "transfer %s" % caster)
    s.cmd(IMP, "restore room")


def concentration_section(sweep):
    """A spell known at 40%: some casts fail ("You lost your
    concentration.", half the mana) and check_improve draws (magic.c
    do_cast 538-545, skills.c check_improve 908)."""
    s = sweep.s
    s.cmd(IMP, "set skill %s 'magic missile' 40" % MAGE)
    for _ in range(4):
        sweep.cast(MAGE, "magic missile", _mob())
    s.cmd(IMP, "set skill %s 'magic missile' 100" % MAGE)


def fight_section(sweep):
    """Casts in a fight the mob started (so the caster has no lag of its
    own): an offensive spell and curse with no target go at the opponent
    (magic.c do_cast 363-370 and 456-466), and a spell whose minimum
    position is standing is refused ("You can't concentrate enough.",
    do_cast 332-336)."""
    s = sweep.s
    for spell, arg in (("magic missile", ""), ("cause light", ""), ("curse", ""), ("armor", ""), ("armor", "self")):
        caster = caster_for(spell, sweep.level)
        if caster is None:
            continue
        sweep.cast(
            caster, spell, Cast(arg, mob=True, setup=[("imp", "force %s kill {caster}" % MOB_KW)])
        )


IMMUNE_SPELLS = ("charm person", "magic missile", "cause light", "sleep")


def immune_section(sweep):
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


def imp_section(sweep):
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


def spell_sweep(s, level, seed):
    """Every spell a level-``level`` mage or cleric knows, in stock order,
    then the plague and poison ticks, call lightning out of doors and
    failed casts."""
    setup_players(s, level, seed)
    sweep = Sweep(s, level, seed)
    for name, _, _, _ in SPELLS:
        caster = caster_for(name, level)
        if caster is None:
            continue
        sweep.spell(caster, name)
    immune_section(sweep)
    fight_section(sweep)
    tick_section(sweep)
    outdoor_section(sweep)
    concentration_section(sweep)
    return sweep
