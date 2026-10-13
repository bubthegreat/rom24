"""Special procedures in combat (parity wave 4, Task 14).

A level-30 warrior (Brawlo) with every skill at 100 and 5000 hit points
fights mobs whose spec_fun acts in mobile_update (update.c 393-397, every
PULSE_MOBILE). The casters and the breathers act only in a fight; each
picks a victim that fights it with number_bits(2) (number_bits(3) for a
dragon), then a spell by its level. Each fight is seeded, with an
rngcheck every round (see _fights.py), for at most 25 rounds; the mob
gets 6000 hit points so that it lives long enough to cast. The mob starts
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

from tools.difftest.scenarios import _fights as fx

IMP = fx.IMP
BRAWLO = fx.FIGHTER
SEED = 142000
LEVEL = 30
HP = 5000
MOB_HP = 6000
MAX_ROUNDS = 25
SCHOOL_ARENA = 3728  # school.are "Arena"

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


def back(s, result=None):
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


def fight(s, arena, vnum, keyword, setup=TOUGH, start=True, rounds=MAX_ROUNDS):
    """The mob starts the fight (`force foe kill`): some casters are
    invisible (AFF_INVISIBLE), and the imp sees them with holylight but
    the warrior does not."""
    s.seed(arena.next_seed())
    arena.load_foe(vnum, keyword, setup)
    result = fx.Fight()
    if start:
        result.add(s.cmd(IMP, "force %s kill %s" % (fx.FOE, BRAWLO)), (BRAWLO,))
    arena.rounds(rounds, result)
    return result


def elsewhere_section(s, arena):
    """violence_update's other branch (fight.c 80-83): a fighter whose
    victim is in another room stops fighting. The imp switches into the
    sorcerer in the middle of its fight and casts teleport on it (a
    TAR_CHAR_SELF spell, magic.c spell_teleport; the switched body casts:
    magic.c do_cast stops only an NPC with no link). The sorcerer lands
    in a random room; at the next round both fighters stop."""
    s.seed(arena.next_seed())
    arena.load_foe(CASTERS[0][0], CASTERS[0][1], TOUGH)
    result = fx.Fight()
    result.add(s.cmd(IMP, "force %s kill %s" % (fx.FOE, BRAWLO)), (BRAWLO,))
    arena.rounds(1, result)
    s.cmd(IMP, "switch %s" % fx.FOE)
    s.cmd(IMP, "cast teleport")
    s.wait_out(IMP)
    s.cmd(IMP, "return")
    arena.rounds(2, result)
    s.cmd(IMP, "stat char %s" % BRAWLO)
    s.cmd(IMP, "stat char %s" % fx.FOE)
    back(s, result)


def guard_section(s, arena):
    for crime, (vnum, keyword) in (("killer", GUARD), ("thief", HASSAN)):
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


def nasty_section(s, arena):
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


def steps(s):
    s.make_imp(IMP)
    s.login(BRAWLO)
    s.seed(SEED)
    s.cmd(IMP, "holylight")
    s.cmd(IMP, "goto %d" % fx.ARENA)
    s.cmd(IMP, "transfer %s" % BRAWLO)
    s.cmd(IMP, "advance %s %d" % (BRAWLO, LEVEL))
    s.cmd(IMP, "set skill %s all 100" % BRAWLO)
    s.cmd(IMP, "set char %s hp %d" % (BRAWLO, HP))
    s.cmd(IMP, "restore %s" % BRAWLO)
    s.rngcheck()
    arena = fx.Arena(s, SEED)
    for index, (vnum, keyword) in enumerate(CASTERS):
        result = fight(s, arena, vnum, keyword)
        back(s, result)
        if index % 4 == 3:
            s.cmd(BRAWLO, "affects")
    elsewhere_section(s, arena)
    guard_section(s, arena)
    nasty_section(s, arena)
    s.cmd(BRAWLO, "score")
