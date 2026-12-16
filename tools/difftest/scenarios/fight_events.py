"""Combat events (parity wave 4, Task 14).

Two mortals: Brawlo, a warrior, and Pardner, a thief. Each section is
seeded on its own and ends with `peace`, an rngcheck and `stat char`.
Combat rounds are 12 passes, each with an rngcheck (see _fights.py).
Stock line numbers are from .superpowers/ref/rom24b6/src.

- The aggr_update victim pick (update.c aggr_update 1003-1071). The
  imp loads mud school's aggressive monster (3704, level 1) in the
  Temple of Mota (3001). The two level-1 mortals stand in Limbo, grouped,
  with autoassist; Brawlo walks up and Pardner follows in the same pass,
  so aggr_update finds two victims and draws number_range(0, count) for
  each (three times, three seeds). Then the wimpy aggressive monster
  (3705, ACT_WIMPY): it passes over an awake mortal and attacks only
  the sleeping one.
- Group xp (fight.c group_gain 1692-1775, xp_compute 1784-1964): both
  at level 10 with every skill at 75, then Pardner at 20. Brawlo kills;
  Pardner joins through check_assist (fight.c 98-181, PLR_AUTOASSIST).
  The auto commands at a kill (fight.c damage 906-946): autogold with
  autosplit, autoloot with autosac (the corpse empties, then goes), and
  autogold with autosac (the corpse goes with what it holds). Then the
  blob's area attack hits both (fight.c mob_hit 260-270: the loop walks
  char_list from the room's first person), and Nabil, immune to weapons,
  answers every hit with "is unaffected by" (fight.c dam_message
  2040-2047).
- Mobs that assist (fight.c check_assist 98-181): a second alley cat
  (ASSIST_RACE) and a second cityguard (ASSIST_VNUM) join the fight on
  number_bits(1) and pick a target among the group; the mayor
  (ASSIST_PLAYERS) takes the mortals' side against a beggar.
- Wimpy and flee (fight.c damage 967-984, do_flee 2802-2859): Brawlo
  with `wimpy` flees the cityguard on his own; Pardner (level 40) types
  `flee` (a thief may sneak away: "You snuck away safely."), and from Limbo a
  flight can fail ("PANIC! You couldn't escape!": its one exit is up).
  The wimpy monster (3703, at 100 of 1000 hit points, fought
  bare-handed) cannot
  flee Limbo (the temple is ROOM_NO_MOB); in mud school's arena (3728)
  it can (up to three fights, until one flees).
- A link-dead mortal in a fight recalls (fight.c damage 953-960:
  number_range(0, wait) == 0, then do_recall, act_move.c 1402-1467):
  the knight hits Pardner after his link drops.
- Stunned, incapacitated and mortally wounded (fight.c damage 817-846,
  update_pos 1350-1376; update.c char_update 659 and 810-817): Brawlo
  with 12 hit points and no weapon fights a beggar with 500 until stock
  shows the position, then `peace` and two to six hours: a stunned
  mortal heals and stands; an incapacitated or mortally wounded one
  bleeds a point an hour, and may die of it.
- A mortal's death (fight.c damage 864-946, make_corpse 1427-1535,
  raw_kill 1660-1688): Brawlo at level 5 dies to Hassan; the altar
  (3054), the experience lost, the PC corpse with his gear; Pardner
  may not loot it (act_obj.c can_loot 58-86); the corpse decays with
  its timer set to 1 and spills what it holds on the floor (update.c
  obj_update 910-911 and 953-978). An empty NPC corpse and a death
  cry's body part decay on their own timers (fight.c 1439 and 1614).
- NPCs out of their zone wander home (update.c char_update 633-641):
  eight mobs that a reset placed are moved to The Void (room 1); each
  hour each one draws number_percent() < 5.
"""

from __future__ import annotations

from typing import TYPE_CHECKING

from tools.difftest.scenarios import _fights as fx

if TYPE_CHECKING:
    from collections.abc import Sequence

    from tools.difftest.scenario import Session

IMP = fx.IMP
BRAWLO = fx.FIGHTER
PARDNER = fx.PARTNER
BOTH = (BRAWLO, PARDNER)
SEED = 141000

AGGRESSIVE = 3704  # school.are "the aggressive monster": level 1, ACT_AGGRESSIVE, sentinel
WIMPY_AGGRESSIVE = 3705  # school.are "the wimpy aggressive monster": ACT_AGGRESSIVE and ACT_WIMPY
WIMPY = 3703  # school.are "the wimpy monster": ACT_WIMPY
VAGABOND = 3063  # midgaard.are "the vagabond": level 5
DRUNK = 3064  # midgaard.are "the drunk": level 2
GUARD = 3060  # midgaard.are "the cityguard": level 15, spec_guard
KNIGHT = 3027  # midgaard.are "the knight": level 30
BLOB = 3701  # school.are "the blob": level 5, OFF_AREA_ATTACK and TRIP, resists weapons
# newthalos.are "Nabil": level 23, immune to weapons (IMM_WEAPON), no shop
# (a shopkeeper is safe: fight.c is_safe 1012-1016).
NABIL = 9512
MACE = (3024, "mace")
HASSAN = 3011  # midgaard.are "Hassan": level 45
BEGGAR = 3065  # midgaard.are "the beggar": level 1, 1d5 beating
CAT = 3066  # midgaard.are "an alley cat": OFF_ASSIST_RACE
# The wimpy monster at 100 of 1000 hit points: below a fifth of its
# maximum from the first blow, so every blow it lives through rolls
# number_bits(2) for a flight (fight.c damage 967-976). `set char hp`
# sets only the maximum (act_wiz.c do_mset 3515-3526), so the restore comes between.
WIMPY_SETUP = ["set char {foe} hp 100", "restore {foe}", "set char {foe} hp 1000"]
MAYOR = 3143  # midgaard.are "the mayor": level 23, OFF_ASSIST_PLAYERS, spec_mayor
SCHOOL_ARENA = 3728  # school.are "Arena": exits to four arena rooms, no flags but indoors
VOID = 1  # limbo.are "The Void"
DAGGER = (3020, "dagger")
# Midgaard mobs that a reset places (so their zone is Midgaard): one
# keyword each, for `transfer <keyword> 1`.
HOMEBODIES = ("drunk", "beggar", "cat", "crier", "sparrow", "duck", "swan", "secretary")


def rounds_until(arena: fx.Arena, max_rounds: int, fight: fx.Fight, *markers: str) -> fx.Fight:
    """Combat rounds until stock shows one of ``markers`` to either mortal."""
    return arena.rounds(max_rounds, fight, until=lambda f: any(f.has(w, m) for w in BOTH for m in markers))


def idle(s: Session, ticks: int, players: Sequence[str] = BOTH) -> None:
    """Let ``ticks`` game hours pass (240 passes each), an rngcheck every
    24 passes. Each mortal sends an empty line once an hour: stock resets
    the idle timer only on input (comm.c 736-738), and twelve idle hours
    send a mortal to the void (update.c char_update 684-698)."""
    for i in range(ticks * 10):
        s.step(23)
        s.rngcheck()
        if i % 10 == 9:
            for who in players:
                if who in s.players:
                    s.wait_out(who)


def recover(s: Session, who: str, fight: fx.Fight, weapon: str = "sword") -> None:
    """After a death or a disarm: the mortal back in the arena with his
    gear from the corpse worn again, and his weapon picked up and
    wielded. Call it after settle (which brings him back)."""
    died = fight.has(who, fx.DIED)
    disarmed = fight.has(who, fx.DISARMED)
    if died:
        s.cmd(who, "get all corpse")
        s.cmd(who, "sacrifice corpse")
        s.cmd(who, "wear all")
    if disarmed:
        s.cmd(who, "get %s" % weapon)
    if died or disarmed:
        s.cmd(who, "wield %s" % weapon)


def settle(s: Session, room: int = fx.ARENA) -> None:
    """End every fight, bring both mortals to ``room``, restore them, and
    compare their state."""
    s.cmd(IMP, "peace")
    s.rngcheck()
    for who in BOTH:
        s.cmd(IMP, "transfer %s %d" % (who, room))
        s.cmd(IMP, "restore %s" % who)
        s.wait_out(who)
        s.cmd(who, "stand")
        s.cmd(IMP, "stat char %s" % who)


def aggr_section(s: Session, arena: fx.Arena) -> None:
    """An aggressive mob picks a victim among two grouped players, with autoassist; then the wimpy aggressive mob
    that attacks only a sleeper."""
    s.cmd(PARDNER, "follow %s" % BRAWLO)
    s.cmd(BRAWLO, "group %s" % PARDNER)
    for who in BOTH:
        s.cmd(who, "autoassist")
    for _ in range(3):
        s.seed(arena.next_seed())
        s.cmd(IMP, "goto %d" % fx.TEMPLE)
        s.cmd(IMP, "load mob %d" % AGGRESSIVE)
        fight = fx.Fight()
        fight.add(s.cmd(BRAWLO, "up"), BOTH)
        rounds_until(arena, 15, fight, fx.MOB_DIED, fx.DIED)
        s.cmd(IMP, "purge")
        settle(s)
    # The wimpy aggressor attacks only a sleeping mortal.
    s.seed(arena.next_seed())
    s.cmd(IMP, "goto %d" % fx.TEMPLE)
    s.cmd(IMP, "load mob %d" % WIMPY_AGGRESSIVE)
    s.cmd(IMP, "transfer %s %d" % (PARDNER, fx.TEMPLE))
    s.cmd(PARDNER, "sleep")
    fight = fx.Fight()
    fight.add(s.cmd(BRAWLO, "up"), BOTH)
    rounds_until(arena, 15, fight, fx.MOB_DIED, fx.DIED)
    s.cmd(IMP, "purge")
    settle(s)
    s.cmd(IMP, "goto %d" % fx.ARENA)


def group_section(s: Session, arena: fx.Arena) -> None:
    """Group xp and auto commands: Brawlo kills a vagabond at level 10 (autogold, autosplit), then with
    Pardner at level 20 (autoloot, autosac)."""
    for who in BOTH:
        s.cmd(IMP, "advance %s 10" % who)
        s.cmd(IMP, "set skill %s all 75" % who)
        s.cmd(IMP, "restore %s" % who)
    s.cmd(BRAWLO, "autogold")
    s.cmd(BRAWLO, "autosplit")
    s.cmd(BRAWLO, "autolist")
    rich = ["set char {foe} gold 37", "set char {foe} silver 55"]
    armed = fx.wields(*DAGGER)
    # 1: autogold and autosplit; both level 10.
    arena.fight(BRAWLO, VAGABOND, "vagabond", rich + armed, max_rounds=20, loot=("dagger",))
    # 2: Pardner at level 20; autoloot and autosacrifice (gold off).
    s.cmd(IMP, "advance %s 20" % PARDNER)
    s.cmd(IMP, "restore %s" % PARDNER)
    s.cmd(BRAWLO, "autogold")
    s.cmd(BRAWLO, "autoloot")
    s.cmd(BRAWLO, "autosac")
    s.cmd(BRAWLO, "autolist")
    arena.fight(BRAWLO, VAGABOND, "vagabond", rich + armed, max_rounds=20, loot=("dagger",))
    # 3: autogold and autosacrifice, no autoloot: the corpse goes with the dagger.
    s.cmd(BRAWLO, "autoloot")
    s.cmd(BRAWLO, "autogold")
    s.cmd(BRAWLO, "autolist")
    arena.fight(BRAWLO, DRUNK, "drunk", rich + armed, max_rounds=20)
    s.cmd(BRAWLO, "autogold")
    s.cmd(BRAWLO, "autosac")
    s.cmd(BRAWLO, "drop dagger")
    s.cmd(IMP, "purge")
    # 4: the blob's area attack hits both (fight.c mob_hit 260-270).
    arena.fight(BRAWLO, BLOB, "blob", max_rounds=20)
    # 5: Nabil is immune to weapons: "is unaffected by" (fight.c
    # dam_message 2040-2047). A few rounds.
    s.seed(arena.next_seed())
    fight = fx.Fight()
    arena.load_foe(NABIL, "nabil", fight=fight)
    fight.add(s.cmd(BRAWLO, "kill %s" % fx.FOE), BOTH)
    arena.rounds(4, fight)
    s.cmd(IMP, "purge %s" % fx.FOE)
    settle(s)
    recover(s, BRAWLO, fight)
    recover(s, PARDNER, fight, weapon="dagger")
    s.cmd(BRAWLO, "inventory")
    s.cmd(PARDNER, "inventory")


def assist_section(s: Session, arena: fx.Arena) -> None:
    """Mobs that join a fight (fight.c check_assist 98-181): a second
    alley cat (ASSIST_RACE), a second cityguard (ASSIST_VNUM), each with
    number_bits(1) and a target drawn among the group; and the mayor
    (ASSIST_PLAYERS), who takes a mortal's side."""
    for vnum, keyword in ((CAT, "cat"), (GUARD, "cityguard")):
        s.seed(arena.next_seed())
        s.cmd(IMP, "load mob %d" % vnum)
        fight = fx.Fight()
        arena.load_foe(vnum, keyword, fight=fight)
        fight.add(s.cmd(BRAWLO, "kill %s" % fx.FOE), BOTH)
        rounds_until(arena, 15, fight, fx.DIED)
        s.cmd(IMP, "purge")
        settle(s)
        recover(s, BRAWLO, fight)
        recover(s, PARDNER, fight, weapon="dagger")
        s.cmd(IMP, "purge")
    s.seed(arena.next_seed())
    s.cmd(IMP, "load mob %d" % MAYOR)
    fight = fx.Fight()
    arena.load_foe(BEGGAR, "beggar", ["set char {foe} hp 200", "restore {foe}"], fight=fight)
    fight.add(s.cmd(BRAWLO, "kill %s" % fx.FOE), BOTH)
    rounds_until(arena, 6, fight, fx.DIED, fx.MOB_DIED)
    s.cmd(IMP, "purge")
    settle(s)
    recover(s, BRAWLO, fight)
    s.cmd(IMP, "purge")


def flee_section(s: Session, arena: fx.Arena) -> None:
    """Brawlo flees a cityguard on his own, by wimpy, and the fight runs until it ends."""
    # Brawlo flees the cityguard on his own (wimpy is a fifth of his hit points).
    s.cmd(BRAWLO, "wimpy")
    s.seed(arena.next_seed())
    fight = fx.Fight()
    arena.load_foe(GUARD, "cityguard", fx.wields(*MACE), fight=fight)
    fight.add(s.cmd(BRAWLO, "kill %s" % fx.FOE), BOTH)
    rounds_until(arena, 30, fight, fx.FLED, fx.DIED, fx.MOB_DIED)
    s.cmd(IMP, "purge %s" % fx.FOE)
    settle(s)
    recover(s, BRAWLO, fight)
    s.cmd(BRAWLO, "wimpy 0")
    # Pardner, at level 40, types flee, round after round, until he gets
    # away; a thief sneaks away with number_percent() < 3 * (level / 2)
    # (fight.c do_flee 2843-2849), 60% here.
    s.cmd(IMP, "advance %s 40" % PARDNER)
    s.cmd(IMP, "restore %s" % PARDNER)
    for _ in range(4):
        s.seed(arena.next_seed())
        arena.load_foe(GUARD, "cityguard", fx.wields(*MACE))
        s.cmd(IMP, "force %s kill %s" % (fx.FOE, PARDNER))
        fight = fx.Fight()
        for _ in range(8):
            fight.add(s.cmd(PARDNER, "flee"), BOTH)
            if fight.has(PARDNER, fx.FLED) or fight.has(PARDNER, fx.DIED):
                break
            arena.rounds(1, fight)
        s.cmd(IMP, "purge %s" % fx.FOE)
        settle(s)
        recover(s, PARDNER, fight, weapon="dagger")
        s.cmd(IMP, "purge")
    # The wimpy monster cannot flee Limbo: its exit leads to a NO_MOB room.
    # Brawlo fights it with his bare hands, so it lives through more
    # blows, each a number_bits(2) chance to flee.
    s.cmd(BRAWLO, "remove sword")
    s.seed(arena.next_seed())
    fight = fx.Fight()
    arena.load_foe(WIMPY, "monster", WIMPY_SETUP, fight=fight)
    fight.add(s.cmd(BRAWLO, "kill %s" % fx.FOE), BOTH)
    rounds_until(arena, 40, fight, fx.MOB_DIED, fx.MOB_FLED)
    s.cmd(IMP, "purge")
    s.cmd(IMP, "purge %s" % fx.FOE)
    settle(s)
    # In mud school's arena it can: up to three fights, until one flees.
    s.cmd(IMP, "goto %d" % SCHOOL_ARENA)
    for _ in range(3):
        s.cmd(IMP, "transfer %s" % BRAWLO)
        s.seed(arena.next_seed())
        fight = fx.Fight()
        arena.load_foe(WIMPY, "monster", WIMPY_SETUP, fight=fight)
        fight.add(s.cmd(BRAWLO, "kill %s" % fx.FOE), BOTH)
        rounds_until(arena, 40, fight, fx.MOB_DIED, fx.MOB_FLED)
        s.cmd(IMP, "peace")
        s.cmd(IMP, "purge")
        s.cmd(IMP, "purge %s" % fx.FOE)
        if fight.has(BRAWLO, "The wimpy monster has fled!"):
            break
    s.cmd(IMP, "goto %d" % fx.ARENA)
    settle(s)
    s.cmd(BRAWLO, "wield sword")


def linkdead_section(s: Session, arena: fx.Arena) -> None:
    """Pardner loses his link while a knight attacks him, then logs in again."""
    # The knight, so that its blows land on the level-40 thief: the
    # recall roll comes only with damage (fight.c damage 803-804, 953-960).
    s.seed(arena.next_seed())
    arena.load_foe(KNIGHT, "knight")
    s.cmd(IMP, "force %s kill %s" % (fx.FOE, PARDNER))
    s.drop(PARDNER)
    fight = fx.Fight()
    for _ in range(6):
        fight.add(s.step(fx.ROUND - 1), (BRAWLO,))
        fight.add(s.rngcheck(), (BRAWLO,))
    # Pardner's own text is lost with his link; the imp sees a death.
    if "Pardner is DEAD!!" in fight.text.get(BRAWLO, ""):
        fight.text[PARDNER] = fx.DIED
    s.cmd(IMP, "peace")
    s.cmd(IMP, "purge %s" % fx.FOE)
    s.cmd(IMP, "stat char %s" % PARDNER)
    s.login(PARDNER, answers=fx.THIEF_ANSWERS)
    s.cmd(PARDNER, "look")
    settle(s)
    recover(s, PARDNER, fight, weapon="dagger")
    s.cmd(IMP, "purge")


def positions_section(s: Session, arena: fx.Arena) -> None:
    """Low hit points against the beggar: stop at stunned, then at
    incapacitated or mortally wounded, and let the ticks run."""
    s.cmd(PARDNER, "follow self")
    s.cmd(IMP, "advance %s 1" % BRAWLO)
    for stop, ticks in (("stunned", 2), ("incapacitated", 6), ("mortally wounded", 6)):
        s.cmd(IMP, "set char %s hp 12" % BRAWLO)
        s.cmd(IMP, "restore %s" % BRAWLO)
        s.cmd(BRAWLO, "remove sword")
        s.seed(arena.next_seed())
        arena.load_foe(BEGGAR, "beggar", ["set char {foe} hp 500", "restore {foe}"])
        s.cmd(IMP, "force %s kill %s" % (fx.FOE, BRAWLO))
        fight = fx.Fight()
        rounds_until(arena, 30, fight, stop, fx.DIED)
        # Before peace: a fighter that is not awake stops fighting (fight.c
        # damage 858-859, violence_update 80-83), while the beggar still
        # fights him: "Fighting: (none)" against "Fighting: Brawlo".
        s.cmd(IMP, "stat char %s" % BRAWLO)
        s.cmd(IMP, "stat char %s" % fx.FOE)
        s.cmd(IMP, "peace")
        s.cmd(IMP, "purge %s" % fx.FOE)
        idle(s, ticks)
        s.cmd(IMP, "stat char %s" % BRAWLO)
        s.cmd(IMP, "set char %s hp 100" % BRAWLO)
        s.cmd(IMP, "transfer %s" % BRAWLO)
        s.cmd(IMP, "restore %s" % BRAWLO)
        s.wait_out(BRAWLO)
        s.cmd(BRAWLO, "stand")
        s.cmd(BRAWLO, "get all corpse")
        s.cmd(BRAWLO, "sacrifice corpse")
        s.cmd(BRAWLO, "wear all")
        s.cmd(BRAWLO, "wield sword")
        s.cmd(IMP, "purge")


def death_section(s: Session, arena: fx.Arena) -> None:
    """Brawlo fights Hassan until one dies, and the result is compared."""
    s.cmd(IMP, "advance %s 5" % BRAWLO)
    s.cmd(IMP, "restore %s" % BRAWLO)
    s.cmd(IMP, "stat char %s" % BRAWLO)
    s.seed(arena.next_seed())
    fight = fx.Fight()
    arena.load_foe(HASSAN, "hassan", fight=fight)
    fight.add(s.cmd(BRAWLO, "kill %s" % fx.FOE), BOTH)
    rounds_until(arena, 10, fight, fx.DIED)
    s.cmd(IMP, "peace")
    s.cmd(IMP, "purge %s" % fx.FOE)
    s.wait_out(BRAWLO)
    s.cmd(BRAWLO, "look")
    s.cmd(IMP, "stat char %s" % BRAWLO)
    s.cmd(IMP, "look")
    s.cmd(PARDNER, "look in corpse")
    s.cmd(PARDNER, "get all corpse")
    s.cmd(IMP, "set obj corpse timer 1")
    idle(s, 2)
    s.cmd(IMP, "look")
    s.cmd(IMP, "transfer %s" % BRAWLO)
    s.cmd(IMP, "restore %s" % BRAWLO)
    s.wait_out(BRAWLO)
    s.cmd(BRAWLO, "stand")
    s.cmd(BRAWLO, "get all")
    s.cmd(BRAWLO, "wear all")
    s.cmd(BRAWLO, "wield sword")
    # An NPC corpse and the death cry's body part decay on their own
    # timers (number_range(3, 6) and (4, 7) hours: fight.c make_corpse
    # 1439, death_cry 1614). The corpse holds nothing: stock obj_update
    # (update.c 855-858) keeps obj->next from before an object decays,
    # and extract_obj frees the object's contents with it (handler.c
    # 1882-1886), and free_obj points a freed object's next at the free
    # list (recycle.c 290-291). So when an object's first content is next
    # in object_list, stock walks the free list for the rest of that hour
    # and skips every older object's timer. The port walks on, under the
    # Global Constraints ruling "obj_update use-after-free not copied"
    # (2026-10-13, Task 14): the hunks it causes are STOCK-BUILD. This
    # sweep keeps the case out.
    s.cmd(IMP, "advance %s 20" % BRAWLO)
    s.cmd(IMP, "restore %s" % BRAWLO)
    s.seed(arena.next_seed())
    fight = fx.Fight()
    arena.load_foe(VAGABOND, "vagabond", fight=fight)
    fight.add(s.cmd(BRAWLO, "kill %s" % fx.FOE), BOTH)
    rounds_until(arena, 20, fight, fx.MOB_DIED, fx.DIED)
    s.cmd(IMP, "peace")
    s.cmd(IMP, "look")
    idle(s, 8)
    s.cmd(IMP, "look")
    s.cmd(IMP, "purge")


def wander_section(s: Session, arena: fx.Arena) -> None:
    """Home-bound mobs are moved to the void, and the room is watched through eight idle ticks."""
    s.seed(arena.next_seed())
    s.cmd(IMP, "goto %d" % VOID)
    for keyword in HOMEBODIES:
        s.cmd(IMP, "transfer %s %d" % (keyword, VOID))
    s.cmd(IMP, "look")
    idle(s, 8)
    s.cmd(IMP, "look")
    s.cmd(IMP, "purge")
    s.cmd(IMP, "goto %d" % fx.ARENA)


def steps(s: Session) -> None:
    """Make the imp and two players, then run each combat-event section."""
    s.make_imp(IMP)
    s.login(BRAWLO)
    s.login(PARDNER, answers=fx.THIEF_ANSWERS)
    s.seed(SEED)
    s.cmd(IMP, "goto %d" % fx.ARENA)
    for who in BOTH:
        s.cmd(IMP, "transfer %s" % who)
    arena = fx.Arena(s, SEED, players=BOTH)
    aggr_section(s, arena)
    group_section(s, arena)
    assist_section(s, arena)
    flee_section(s, arena)
    linkdead_section(s, arena)
    positions_section(s, arena)
    death_section(s, arena)
    wander_section(s, arena)
    for who in BOTH:
        s.cmd(who, "score")
