"""Special procedures in combat (parity wave 4, Task 14).

A level-10 warrior (Brawlo) with every skill at 100 and 5000 hit points
fights mobs whose spec_fun acts in mobile_update (update.c 393-397, every
PULSE_MOBILE). The casters and the breathers act only in a fight; each
picks a victim that fights it with number_bits(2) (number_bits(3) for a
dragon), then a spell by its level. Each fight is seeded, with an
rngcheck every round (see _fights.py), and runs until stock shows the
warrior a cast (CAST_MARKS), for at most 60 rounds; the mob gets 6000
hit points so that it lives long enough to cast. A save makes most
affect spells silent (magic.c saves_spell 216-235: 50 + (victim level -
caster level) * 5), so the warrior is level 10, below most casters. The mob starts
each fight (`force foe kill`): the sorcerer and the powerful mage are
invisible, and the imp sees them with holylight but the warrior does
not. A teleport can carry the warrior off; the imp brings him back after
each fight. Stock line numbers are from .superpowers/ref/rom24b6/src.

- spec_cast_mage (special.c 620-668): the sorcerer (30), a powerful mage
  (22), the senior mindflayer (8).
- spec_cast_cleric (special.c 540-589): the cyclops (22), the priest
  (15), the guardian naga (12).
- spec_cast_undead (special.c 672-718): the guardian vampire (28), the
  evil necromancer (15), the sea hag (14).
- spec_cast_judge (special.c 591-616): a rookie judge.
- the dragon breaths (special.c dragon 380-403, spec_breath_* 410-471):
  the red dragon (fire), Moria's blue, green, white and black bats
  (lightning, gas, frost, acid), the scaled basilisk and a baby rainbow
  dragon (breath_any).
- spec_poison (special.c 981-995): the slithering snake.
- spec_nasty (special.c 323-375): the thief (30) backstabs a mortal of
  level 31 to 39 that it finds, then steals gold or flees. It fights in
  mud school's arena, where it can flee: three armed thieves, and one
  with no weapon, which murders instead (fight.c do_murder 2662-2723:
  the victim yells).
- violence_update with the victim in another room (fight.c 80-83): the
  imp switches into the sorcerer mid-fight and teleports it away.
- spec_guard (special.c 790-846) and spec_executioner (special.c
  721-754): a KILLER, then a THIEF, flagged with `flag char` and
  cleared with `pardon` (act_wiz.c 600-651); then a guard that sees a
  fight and attacks the most evil fighter below 300, once the warrior
  and once the mob.
"""

from __future__ import annotations

from typing import TYPE_CHECKING

from tools.difftest.scenarios import _fights as fx

if TYPE_CHECKING:
    from collections.abc import Sequence

    from tools.difftest.scenario import Answer, Session

IMP = fx.IMP
BRAWLO = fx.FIGHTER
MAGE = "Magpie"  # a clanless mortal mage, for the charmed casts
SEED = 142000
LEVEL = 30  # the charmed mage's level
CASTER_LEVEL = 10  # the warrior's level for the spec_fun fights: low enough that saves fail
HP = 5000
MOB_HP = 6000
MAX_ROUNDS = 25
CAST_ROUNDS = 60  # a caster fight runs until stock shows a cast, at most this long
SCHOOL_ARENA = 3728  # school.are "Arena"
MAGE_ANSWERS: dict[str, Answer] = {r"Select a class": "mage", r"Your choice\?": "dagger"}

# What a cast by a spec_fun prints to its victim: the damage nouns of the
# spells in special.c's lists (the cause spells' noun is "spell"), the
# affect messages (magic.c 870, 1306, 1747, 2650, 3780, 3862, 4370, 4422),
# the breaths (special.c dragon 380-403 through the breath spells) and
# spec_poison's bite. A save makes most affect spells silent, so a fight
# with a low-level caster can run long before one shows.
CAST_MARKS = (
    "'s spell ",
    "chilling touch",
    "colour spray",
    "fireball",
    "acid blast",
    "energy drain",
    "harm spell",
    "flamestrike",
    "earthquake",
    "high explosive",
    "You are blinded!",
    "You feel your strength slip away.",
    "You have been teleported!",
    "You feel different.",
    "You feel unclean.",
    "You feel very sick.",
    "plague sores erupt",
    "You feel your life slipping away!",
    "breathes",
    "blast of",
    "spits",
    "bites you",
)

TOUGH = ["set char {foe} hp %d" % MOB_HP, "restore {foe}"]

# (vnum, keyword) for each spec_fun mob; the stock file and level are in
# the module docstring.
CASTERS = [
    (3024, "sorcerer"),  # midgaard.are spec_cast_mage
    (2203, "mage"),  # draconia.are spec_cast_mage
    (7201, "senior"),  # sewer.are spec_cast_mage
    (9202, "cyclops"),  # canyon.are spec_cast_cleric
    (3405, "priest"),  # chapel.are spec_cast_cleric
    (7042, "naga"),  # sewer.are spec_cast_cleric
    (3404, "vampire"),  # chapel.are spec_cast_undead
    (2014, "necromancer"),  # catacomb.are spec_cast_undead
    (7041, "hag"),  # sewer.are spec_cast_undead
    (8006, "judge"),  # mega1.are spec_cast_judge
    (7040, "dragon"),  # sewer.are spec_breath_fire
    (4150, "blue"),  # moria.are spec_breath_lightning
    (4152, "green"),  # moria.are spec_breath_gas
    (4153, "white"),  # moria.are spec_breath_frost
    (4154, "black"),  # moria.are spec_breath_acid
    (7043, "basilisk"),  # sewer.are spec_breath_any
    (9235, "rainbow"),  # canyon.are spec_breath_any
    (7006, "snake"),  # sewer.are spec_poison
]
NASTY = (3163, "thief")  # midgaard.are "the thief", level 30, spec_nasty
GUARD = (3060, "cityguard")  # midgaard.are spec_guard
HASSAN = (3011, "hassan")  # midgaard.are spec_executioner
BEGGAR = (3065, "beggar")  # midgaard.are "the beggar", alignment 400
VAGABOND = (3063, "vagabond")  # midgaard.are "the vagabond": OFF_KICK_DIRT


def back(s: Session, result: fx.Fight | None = None) -> None:
    """The warrior back in the arena, restored, with his gear (from his
    corpse after a death, from the floor after a disarm)."""
    s.cmd(IMP, "peace")
    s.rngcheck()
    s.cmd(IMP, "transfer %s" % BRAWLO)
    s.cmd(IMP, "restore %s" % BRAWLO)
    s.wait_out(BRAWLO)
    s.cmd(BRAWLO, "stand")
    if result is not None and result.has(BRAWLO, fx.DIED):
        s.cmd(BRAWLO, "get all corpse")
        s.cmd(BRAWLO, "wear all")
    if result is not None and result.has(BRAWLO, fx.DISARMED):
        s.cmd(BRAWLO, "get sword")
    if result is not None and (result.has(BRAWLO, fx.DIED) or result.has(BRAWLO, fx.DISARMED)):
        s.cmd(BRAWLO, "wield sword")
    s.cmd(IMP, "purge")
    s.cmd(IMP, "purge %s" % fx.FOE)
    s.cmd(IMP, "stat char %s" % BRAWLO)
    s.rngcheck()


def fight(
    s: Session,
    arena: fx.Arena,
    vnum: int,
    keyword: str,
    setup: Sequence[str] = TOUGH,
    start: bool = True,
    rounds: int = MAX_ROUNDS,
    marks: Sequence[str] = (),
) -> fx.Fight:
    """The mob starts the fight (`force foe kill`): some casters are
    invisible (AFF_INVISIBLE), and the imp sees them with holylight but
    the warrior does not. With ``marks``, the fight ends as soon as stock
    shows the warrior one of them (or a death or flight)."""
    s.seed(arena.next_seed())
    result = fx.Fight()
    arena.load_foe(vnum, keyword, setup, fight=result)
    if start:
        result.add(s.cmd(IMP, "force %s kill %s" % (fx.FOE, BRAWLO)), (BRAWLO,))

    def done(f: fx.Fight) -> bool:
        return f.over((BRAWLO,)) or any(f.has(BRAWLO, mark) for mark in marks)

    arena.rounds(rounds, result, until=done if marks else None)
    return result


def charm(s: Session, arena: fx.Arena, target: str) -> bool:
    """The imp charms ``target`` (magic.c spell_charm_person): seeded, up
    to four tries, each waited out. The target sleeps first: a failed try
    makes an awake victim attack (magic.c do_cast's retaliation), and
    multi_hit does nothing for one below POS_RESTING (fight.c 199-201),
    so no round's prompt can end a step early."""
    for _ in range(4):
        s.seed(arena.next_seed())
        text = fx.stock_text(s.cmd(IMP, "cast 'charm person' %s" % target), IMP)
        text += fx.stock_text(s.wait_out(IMP), IMP)
        if "looks at you with adoring eyes." in text:
            return True
    return False


def charm_section(s: Session, arena: fx.Arena) -> None:
    """Casts by charmed characters (Task 14 fix round 1, I3).

    - The imp charms the clanless mortal mage: fight.c is_safe lets an
      immortal above LEVEL_IMMORTAL act on anyone (998-999). It orders
      the mage to cast at a mob (act_comm.c do_order 1609-1692: the
      order runs through interpret, then the imp's lag), and at the imp
      itself: a mortal caster meets is_safe first (magic.c do_cast
      388-397: "Join a clan if you want to kill players.", "Not on that
      target."). `nofollow` twice frees the mage (act_info.c 932-948,
      act_comm.c die_follower 1583-1605) and lets followers come again.
    - The imp charms a beggar, switches into it and casts at its own
      master's body: an NPC skips is_safe, so do_cast refuses the
      follower (magic.c 399-404: "You can't do that on your own
      follower.").
    """
    s.cmd(IMP, "set skill %s all 100" % IMP)
    s.cmd(IMP, "set char %s mana 5000" % IMP)
    s.cmd(IMP, "restore %s" % IMP)
    s.cmd(IMP, "transfer %s" % MAGE)
    s.cmd(IMP, "advance %s %d" % (MAGE, LEVEL))
    s.cmd(IMP, "set skill %s all 100" % MAGE)
    for stat in ("hp", "mana"):
        s.cmd(IMP, "set char %s %s %d" % (MAGE, stat, HP))
    s.cmd(IMP, "restore %s" % MAGE)
    s.cmd(MAGE, "sleep")
    charm(s, arena, MAGE)
    s.cmd(MAGE, "wake")
    s.cmd(IMP, "stat char %s" % MAGE)
    # The order to cast at a mob.
    s.seed(arena.next_seed())
    result = fx.Fight()
    arena.load_foe(BEGGAR[0], BEGGAR[1], TOUGH, fight=result)
    s.cmd(IMP, "order %s cast 'magic missile' %s" % (MAGE, fx.FOE))
    s.wait_out(IMP)
    s.wait_out(MAGE)
    arena.rounds(2, result, players=(MAGE,))
    s.cmd(IMP, "peace")
    s.cmd(IMP, "purge %s" % fx.FOE)
    s.cmd(IMP, "stat char %s" % MAGE)
    s.rngcheck()
    # The order to cast at the imp: is_safe stops a mortal caster first.
    s.seed(arena.next_seed())
    s.cmd(IMP, "order %s cast 'magic missile' %s" % (MAGE, IMP))
    s.wait_out(IMP)
    s.wait_out(MAGE)
    s.rngcheck()
    s.cmd(IMP, "nofollow")
    s.cmd(IMP, "nofollow")
    s.cmd(IMP, "stat char %s" % MAGE)
    # The follower refusal: a charmed beggar with a link casts at its master.
    s.seed(arena.next_seed())
    arena.load_foe(BEGGAR[0], BEGGAR[1], TOUGH + ["force {foe} sleep"])
    charm(s, arena, fx.FOE)
    s.cmd(IMP, "switch %s" % fx.FOE)
    s.wait_out(IMP)
    s.cmd(IMP, "wake")
    s.cmd(IMP, "cast 'magic missile' %s" % IMP)
    s.wait_out(IMP)
    s.cmd(IMP, "return")
    s.wait_out(IMP)
    s.cmd(IMP, "nofollow")
    s.cmd(IMP, "nofollow")
    s.cmd(IMP, "purge %s" % fx.FOE)
    s.rngcheck()
    # The mage would idle for the rest of the sweep: it leaves.
    s.cmd(MAGE, "quit")


def elsewhere_section(s: Session, arena: fx.Arena) -> None:
    """violence_update's other branch (fight.c 80-83): a fighter whose
    victim is in another room stops fighting. The imp switches into the
    sorcerer in the middle of its fight and casts teleport on it (a
    TAR_CHAR_SELF spell, magic.c spell_teleport; the switched body casts:
    magic.c do_cast stops only an NPC with no link). The sorcerer lands
    in a random room; at the next round both fighters stop."""
    s.seed(arena.next_seed())
    result = fx.Fight()
    arena.load_foe(CASTERS[0][0], CASTERS[0][1], TOUGH, fight=result)
    result.add(s.cmd(IMP, "force %s kill %s" % (fx.FOE, BRAWLO)), (BRAWLO,))
    arena.rounds(1, result)
    s.cmd(IMP, "switch %s" % fx.FOE)
    s.wait_out(IMP)
    s.cmd(IMP, "cast teleport")
    s.wait_out(IMP)
    s.cmd(IMP, "return")
    s.wait_out(IMP)
    arena.rounds(2, result)
    s.cmd(IMP, "stat char %s" % BRAWLO)
    s.cmd(IMP, "stat char %s" % fx.FOE)
    back(s, result)
    # mob_hit's kick-dirt case (fight.c 350-353) prints nothing in stock:
    # get_skill gives an NPC no gsn_dirt skill (handler.c 375-438), so
    # do_dirt returns at once with "You get your feet dirty." (fight.c
    # 2347-2353), which the mob alone sees. The imp switches into the
    # vagabond (OFF_KICK_DIRT) in a fight to show it.
    s.seed(arena.next_seed())
    result = fx.Fight()
    arena.load_foe(VAGABOND[0], VAGABOND[1], TOUGH, fight=result)
    result.add(s.cmd(IMP, "force %s kill %s" % (fx.FOE, BRAWLO)), (BRAWLO,))
    # A mob that tripped or bashed has a wait state. Switched, it counts
    # down a pass at a time through the descriptor (comm.c 753-757), so
    # the imp waits it out before and after each line.
    s.cmd(IMP, "switch %s" % fx.FOE)
    s.wait_out(IMP)
    s.cmd(IMP, "dirt")
    s.wait_out(IMP)
    s.cmd(IMP, "return")
    s.wait_out(IMP)
    back(s, result)


def guard_section(s: Session, arena: fx.Arena) -> None:
    """Brawlo carries a killer or thief flag against a cityguard and Hassan, and the imp pardons it; then a guard
    that sees a fight picks the most evil fighter."""
    for crime, (vnum, keyword) in (("killer", GUARD), ("thief", GUARD), ("killer", HASSAN), ("thief", HASSAN)):
        # do_flag toggles a flag named with no sign (flags.c 43-245).
        s.cmd(IMP, "flag char %s plr %s" % (BRAWLO, crime))
        s.cmd(IMP, "stat char %s" % BRAWLO)
        result = fight(
            s, arena, vnum, keyword, setup=fx.wields(3024, "mace") if keyword == "cityguard" else (), start=False
        )
        # The flag table marks killer and thief not settable (tables.c
        # plr_flags 130-131), so do_flag sets them but cannot clear them;
        # do_pardon does (act_wiz.c 600-651).
        s.cmd(IMP, "pardon %s %s" % (BRAWLO, crime))
        back(s, result)
    # A guard that sees a fight attacks the most evil fighter below 300.
    for align, beggar_align in ((-800, 0), (800, -900)):
        s.cmd(IMP, "set char %s align %d" % (BRAWLO, align))
        s.seed(arena.next_seed())
        arena.load_foe(BEGGAR[0], BEGGAR[1], TOUGH + ["set char {foe} align %d" % beggar_align])
        s.cmd(BRAWLO, "kill %s" % fx.FOE)
        s.cmd(IMP, "load mob %d" % GUARD[0])
        result = arena.rounds(6)
        s.cmd(IMP, "purge")
        back(s, result)
    s.cmd(IMP, "set char %s align 0" % BRAWLO)


def nasty_section(s: Session, arena: fx.Arena) -> None:
    """The thief is armed in mud school's arena while the warrior waits in
    Limbo, so its first act is the backstab."""
    s.cmd(IMP, "advance %s 35" % BRAWLO)
    s.cmd(IMP, "set char %s hp %d" % (BRAWLO, HP))
    s.cmd(IMP, "set char %s gold 1000" % BRAWLO)
    s.cmd(IMP, "restore %s" % BRAWLO)
    s.cmd(IMP, "goto %d" % SCHOOL_ARENA)
    # Three armed thieves (backstab, then the purse or a flight), and one
    # with no weapon: do_backstab refuses (fight.c 2772), so it murders
    # and the victim yells (fight.c do_murder 2716).
    for armed in (True, True, True, False):
        s.seed(arena.next_seed())
        arena.load_foe(NASTY[0], NASTY[1], fx.wields(3020, "dagger") if armed else ())
        s.cmd(IMP, "transfer %s" % BRAWLO)
        result = arena.rounds(20)
        s.cmd(IMP, "peace")
        if result.has(BRAWLO, fx.DISARMED):
            # The thief (ACT_THIEF) disarms too (fight.c mob_hit 336-341).
            s.wait_out(BRAWLO)
            s.cmd(BRAWLO, "get sword")
            s.cmd(BRAWLO, "wield sword")
        s.cmd(IMP, "transfer %s %d" % (BRAWLO, fx.ARENA))
        s.cmd(IMP, "purge %s" % fx.FOE)
        s.cmd(IMP, "purge")
        s.cmd(IMP, "restore %s" % BRAWLO)
        s.cmd(IMP, "stat char %s" % BRAWLO)
        s.rngcheck()
    s.cmd(IMP, "goto %d" % fx.ARENA)
    s.cmd(IMP, "transfer %s" % BRAWLO)


def steps(s: Session) -> None:
    """Make the imp, a warrior and a mage, then run each fight against a mob whose spec_fun casts or breathes."""
    s.make_imp(IMP)
    s.login(BRAWLO)
    s.login(MAGE, answers=MAGE_ANSWERS)
    s.seed(SEED)
    s.cmd(IMP, "holylight")
    s.cmd(IMP, "goto %d" % fx.ARENA)
    s.cmd(IMP, "transfer %s" % BRAWLO)
    s.cmd(IMP, "advance %s %d" % (BRAWLO, CASTER_LEVEL))
    s.cmd(IMP, "set skill %s all 100" % BRAWLO)
    s.cmd(IMP, "set char %s hp %d" % (BRAWLO, HP))
    s.cmd(IMP, "restore %s" % BRAWLO)
    s.rngcheck()
    arena = fx.Arena(s, SEED)
    charm_section(s, arena)
    for index, (vnum, keyword) in enumerate(CASTERS):
        result = fight(s, arena, vnum, keyword, rounds=CAST_ROUNDS, marks=CAST_MARKS)
        back(s, result)
        if index % 4 == 3:
            s.cmd(BRAWLO, "affects")
    elsewhere_section(s, arena)
    guard_section(s, arena)
    nasty_section(s, arena)
    s.cmd(BRAWLO, "score")
