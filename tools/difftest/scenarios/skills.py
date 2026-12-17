"""Every skill command, at levels 10, 30 and 51 (parity wave 4, Task 13).

A thief (Pilfer) and a warrior (Brawler) use the skills of stock's
skill_table (const.c 1705-1965) that their class knows at the level the
imp gives them with `advance`, each at 100% (`set skill`). The other
player (Targo) is the rescue subject and the peek and steal target.
Each skill command is one block, as in the spell sweeps (_spells.py):

    rngstat  [rngseed a  (setup)  rngstat]  rngseed b  command  peace
    settle  rngstat  stat  (cleanup)  restore room

A skill that needs a fight (kick, disarm, berserk and recall in a fight,
and rescue) gets one first: the imp forces the mob to `kill` the player,
so the player has no lag of its own; then the sweep reseeds. Fights end
with `peace` (full combat is Task 14).

The commands (stock file and function):

- backstab, bash, berserk, dirt, disarm, kick, rescue, trip (fight.c);
- hide, sneak, steal, pick, recall, visible (act_move.c, act_obj.c);
- envenom (act_obj.c do_envenom), on food and on a weapon;
- zap, brandish, recite (act_obj.c: the wands, staves and scrolls skills);
- peek (act_info.c do_look at a player), haggle (act_obj.c do_buy, in
  the grocer's shop, Midgaard 3010).
"""

from __future__ import annotations

from typing import TYPE_CHECKING, override

from tools.difftest.scenarios import _spells

if TYPE_CHECKING:
    from collections.abc import Sequence
    from typing import TypedDict, Unpack

    from tools.difftest.scenario import Answers, Session

    class BlockKw(TypedDict, total=False):
        """The keyword arguments of Skills.block after user and line."""

        mob: bool
        mob_setup: Sequence[str]
        setup: Sequence[tuple[str, str]]
        fight: bool
        cleanup: Sequence[tuple[str, str]]


IMP = _spells.IMP
THIEF = "Pilfer"
WARRIOR = "Brawler"
OTHER = _spells.OTHER
MOB_KW = _spells.MOB_KW
SEED = 137000
LEVELS = (10, 30, 51)

THIEF_ANSWERS: Answers = {r"Select a class": "thief", r"Your choice\?": "dagger"}
WARRIOR_ANSWERS: Answers = {r"Select a class": "warrior", r"Your choice\?": "sword"}

GROCER_ROOM = 3010  # midgaard "the grocer" 3002 keeps shop here
BOX = (3033, "box")  # midgaard "a box", a container
FIGURINE = (1373, "figurine")  # hitower "a small figurine": a level-8 staff of cure serious
KEY = 3123  # any key vnum: pick needs value[2] >= 0 (act_move.c do_pick 828-832)

# stock const.c: (skill, thief level, warrior level)
SKILLS = [
    ("backstab", 1, 53),
    ("bash", 53, 1),
    ("berserk", 53, 18),
    ("dirt kicking", 3, 3),
    ("disarm", 12, 11),
    ("envenom", 10, 53),
    ("kick", 14, 8),
    ("rescue", 53, 1),
    ("trip", 1, 15),
    ("hide", 1, 12),
    ("sneak", 4, 10),
    ("steal", 5, 53),
    ("pick lock", 7, 25),
    ("peek", 1, 14),
    ("haggle", 1, 14),
    ("recall", 1, 1),
    ("scrolls", 1, 1),
    ("staves", 1, 1),
    ("wands", 1, 1),
]


def user_for(skill: str, level: int) -> str | None:
    """The player who knows the skill at that level: the thief if its level is reached, else the warrior, else
    None.
    """
    thief, warrior = next((t, w) for name, t, w in SKILLS if name == skill)
    if thief <= level:
        return THIEF
    if warrior <= level:
        return WARRIOR
    return None


class Skills(_spells.Sweep):
    """The sweep of skills: each skill command is a block run by a player, the imp or the other player."""

    @override
    def block(  # ty: ignore[incompatible-method-override] both the parameters (user, line, ...) and the return (None, where _spells.Sweep.block returns a StepRecord) differ; the two are never called through one name (Skills never calls Sweep.cast or Sweep.spell)
        self,
        user: str,
        line: str,
        mob: bool = False,
        mob_setup: Sequence[str] = (),
        setup: Sequence[tuple[str, str]] = (),
        fight: bool = False,
        cleanup: Sequence[tuple[str, str]] = (),
    ) -> None:
        """rngstat  [rngseed a  (mob, setup, fight)  rngstat]  rngseed b
        command  peace  settle  rngstat  stat  (cleanup)  restore room.
        The opening rngstat compares the previous block's tail, and the
        set-up is seeded and checked on its own (as _spells.Sweep.block)."""
        s = self.s
        self.keepalive()
        s.rngcheck()
        if mob or setup or fight:
            s.seed(self.next_seed())
            if mob:
                self.fresh_mob(mob_setup)
            for who, text in setup:
                self.run_as(who, text, user)
            if fight:
                # The mob starts the fight, so the user has no lag of its
                # own (a `kill` would: fight.c do_kill 2646).
                s.cmd(IMP, "force %s kill %s" % (MOB_KW, user))
            s.rngcheck()
        s.seed(self.next_seed())
        s.cmd(user, line)
        s.cmd(IMP, "peace")
        self.settle(user)
        s.rngcheck()
        # The state the skill left (act_wiz.c do_mstat): points, affects.
        s.cmd(IMP, "stat char %s" % user)
        if mob:
            s.cmd(IMP, "stat char %s" % MOB_KW)
        if OTHER in line:
            s.cmd(IMP, "stat char %s" % OTHER)
        for who, text in cleanup:
            self.run_as(who, text, user)
        s.cmd(IMP, "restore room")

    def run_as(self, who: str, text: str, user: str) -> None:
        """Run the text as `who`: "imp", "user" (the skill's user) or "other". Players settle afterwards.
        Raises ValueError for any other value.
        """
        s = self.s
        text = text.format(user=user)
        if who == "imp":
            s.cmd(IMP, text)
        elif who == "user":
            s.cmd(user, text)
            self.settle(user)
        elif who == "other":
            s.cmd(OTHER, text)
            self.settle(OTHER)
        else:
            raise ValueError(who)


def _give(vnum: int, keyword: str, to: str = "{user}") -> list[tuple[str, str]]:
    return [("imp", "load obj %d" % vnum), ("imp", "give %s %s" % (keyword, to))]


WIELDS = [
    "load obj %d" % _spells.SMALL_SWORD[0],
    "give %s %s" % (_spells.SMALL_SWORD[1], MOB_KW),
    "force %s wield %s" % (MOB_KW, _spells.SMALL_SWORD[1]),
]
ASLEEP = ["force %s sleep" % MOB_KW]
CARRIES = [
    "load obj %d" % _spells.CAP[0],
    "give %s %s" % (_spells.CAP[1], MOB_KW),
    "set char %s gold 100" % MOB_KW,
    "set char %s silver 250" % MOB_KW,
]


def skill_blocks(sk: Skills, level: int) -> list[tuple[str, str, BlockKw]]:
    """(skill, block keyword arguments) for every skill command known at ``level``."""
    out = []

    def add(skill: str, line: str, **kw: Unpack[BlockKw]) -> None:
        user = user_for(skill, level)
        if user is not None:
            out.append((user, line, kw))

    add("backstab", "backstab %s" % MOB_KW, mob=True)
    add("backstab", "backstab")
    add("bash", "bash %s" % MOB_KW, mob=True)
    add("bash", "bash")
    add("berserk", "berserk")
    add("berserk", "berserk", mob=True, fight=True)
    add("dirt kicking", "dirt %s" % MOB_KW, mob=True)
    add("dirt kicking", "dirt")
    add("disarm", "disarm", mob=True, mob_setup=WIELDS, fight=True)
    add("disarm", "disarm", mob=True, fight=True)
    add("envenom", "envenom %s" % _spells.BREAD[1], setup=_give(*_spells.BREAD), cleanup=[("user", "drop bread")])
    add("envenom", "envenom dagger")
    add("envenom", "envenom %s" % _spells.CAP[1], setup=_give(*_spells.CAP), cleanup=[("user", "drop cap")])
    add("kick", "kick", mob=True, fight=True)
    add("kick", "kick")
    add(
        "rescue",
        "rescue %s" % OTHER,
        mob=True,
        setup=[("other", "follow {user}"), ("user", "group %s" % OTHER), ("imp", "force %s kill %s" % (MOB_KW, OTHER))],
        cleanup=[("other", "follow self")],
    )
    add("rescue", "rescue %s" % OTHER)
    add("trip", "trip %s" % MOB_KW, mob=True)
    add("trip", "trip")
    add("hide", "hide", cleanup=[("user", "visible")])
    add("sneak", "sneak", cleanup=[("user", "visible")])
    add("steal", "steal gold %s" % MOB_KW, mob=True, mob_setup=CARRIES)
    add("steal", "steal cap %s" % MOB_KW, mob=True, mob_setup=CARRIES)
    add("steal", "steal gold %s" % MOB_KW, mob=True, mob_setup=CARRIES + ASLEEP)
    add("steal", "steal cap %s" % MOB_KW, mob=True, mob_setup=CARRIES + ASLEEP)
    add("steal", "steal gold %s" % OTHER)
    add(
        "pick lock",
        "pick box",
        setup=[
            ("imp", "load obj %d" % BOX[0]),
            ("imp", "set obj box v1 13"),
            ("imp", "set obj box v2 %d" % KEY),
            ("imp", "drop box"),
        ],
        cleanup=[("imp", "purge")],
    )
    add("peek", "look %s" % OTHER)
    add(
        "wands",
        "zap %s" % MOB_KW,
        mob=True,
        setup=_give(*_spells.WAND) + [("user", "hold wand")],
        cleanup=[("user", "remove wand"), ("user", "drop wand")],
    )
    add(
        "staves",
        "brandish",
        mob=True,
        setup=_give(*FIGURINE) + [("user", "hold figurine")],
        cleanup=[("user", "remove figurine"), ("user", "drop figurine")],
    )
    add(
        "scrolls",
        "recite scroll %s" % _spells.CAP[1],
        setup=_give(3040, "scroll") + _give(*_spells.CAP),
        cleanup=[("user", "drop cap")],
    )
    add("recall", "recall", cleanup=[("imp", "transfer {user}")])
    add("recall", "recall", mob=True, fight=True, cleanup=[("imp", "transfer {user}")])
    return out


def haggle(sk: Skills, level: int) -> None:
    """Haggle: the user lists, buys, sells and values at the grocer. Skipped if nobody knows haggle at that level."""
    s = sk.s
    user = user_for("haggle", level)
    if user is None:
        return
    s.cmd(IMP, "set char %s gold 1000" % user)
    s.cmd(IMP, "transfer %s %d" % (user, GROCER_ROOM))
    for line in ("list", "buy bag", "buy 2*box", "sell bag", "value box", "sell box"):
        s.rngcheck()
        s.seed(sk.next_seed())
        s.cmd(user, line)
        sk.settle(user)
        s.rngcheck()
    s.cmd(IMP, "transfer %s" % user)


def steps(s: Session) -> None:
    """The scenario's steps: make the imp and players, then sweep the skills at levels 10, 30 and 51."""
    s.make_imp(IMP)
    s.login(THIEF, answers=THIEF_ANSWERS)
    s.login(WARRIOR, answers=WARRIOR_ANSWERS)
    s.login(OTHER)
    s.seed(SEED)
    s.cmd(IMP, "goto %d" % _spells.ARENA)
    s.cmd(IMP, "scroll 0")
    sk = Skills(s, LEVELS[0], SEED, players=(THIEF, WARRIOR, OTHER))
    # A thief outside a clan always fails to steal (act_obj.c do_steal
    # 2184-2187: `!is_clan(ch)`), so the thief joins clan rom.
    s.cmd(IMP, "guild %s rom" % THIEF)
    for who in (THIEF, WARRIOR, OTHER):
        s.cmd(IMP, "transfer %s" % who)
        s.cmd(who, "scroll 0")
    for level in LEVELS:
        sk.level = level
        sk.seed = SEED + level * 100
        s.rngcheck()
        s.seed(sk.seed)
        for who in (THIEF, WARRIOR, OTHER):
            s.cmd(IMP, "advance %s %d" % (who, level))
            s.cmd(IMP, "set skill %s all 100" % who)
            s.cmd(IMP, "set char %s hp %d" % (who, _spells.MOB_HP))
            s.cmd(IMP, "set char %s mana %d" % (who, _spells.MOB_HP))
            s.cmd(IMP, "set char %s move %d" % (who, _spells.MOB_HP))
        s.cmd(IMP, "restore room")
        s.rngcheck()
        for user, line, kw in skill_blocks(sk, level):
            sk.block(user, line, **kw)
        haggle(sk, level)
    # The passive healing skills (update.c hit_gain 175-182, mana_gain
    # 236-243): every player far below its maximums for two ticks. `set
    # char` changes only the maximum (act_wiz.c do_mset 3515-3526), so the
    # points drop with a restore at a low maximum first.
    s.rngcheck()
    s.seed(SEED + 9000)
    for who in (THIEF, WARRIOR, OTHER):
        for stat in ("hp", "mana", "move"):
            s.cmd(IMP, "set char %s %s 1000" % (who, stat))
        s.cmd(IMP, "restore %s" % who)
        for stat in ("hp", "mana", "move"):
            s.cmd(IMP, "set char %s %s %d" % (who, stat, _spells.MOB_HP))
    for _ in range(12):
        s.step(20)
        s.rngcheck()
    for who in (THIEF, WARRIOR, OTHER):
        s.cmd(who, "score")
