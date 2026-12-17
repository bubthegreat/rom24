"""Measure KBK's classes against its mobs and against each other.

    uv run --no-sync python src/packs/kbk/tools/balance.py
        [--levels 1,5,10] [--classes warrior,druid] [--fights N] [--duels N]
        [--seed N] [--json FILE]

It boots KBK in a temporary folder, one process for each level, and uses the
proving grounds (areas/proving). Each class a new character may take is made
through KBK's own creation and levels up by experience from level 1, so its
hit points, mana, practices and trains are what a player of that level has:

- it types ``practice all`` at each level, and puts its trains in hit points
  (a class that lives by mana: every second one in mana);
- it wears plain gear: in each place the middle armor of the world's for its
  level, and the middle weapon of the kind it knows best (no limited, cursed
  or class-bound thing). From level 1 to 4 it has the mud school's;
- every class is human. A druid may not be, and is a wood-elf.

Nobody wrote down how to play each class. The tool tries every attack, heal
and protection that the class has at that level on a sparring partner, and
measures what each is worth. In a fight a character puts up the protections
that work, opens with its best opener, heals under 40% when it can, and else
uses the attack that did the most damage for its lag. Every command goes
through the game's own loop, with its lag, its rounds and its ticks. What one
learns by use is taken back after each fight, so each starts alike.

Not measured: what only hinders a foe (blindness, a curse, a stun), poison's
slow harm after the test, pets, flight, and a player's wits. A class that
lives by those is better than its numbers here.

The least that each class must do, at each level (LEAST_* and DUEL_* below):

- SURVIVE: beat the sparring partner one ring lower (at level 1: the one of
  level 1) in most fights;
- LEVEL UP: get a level from a sensible number of kills;
- COMPETE (from level 10, where players may fight players): win a fair share
  of its duels against the other classes.

The exit status is 1 when a class does less.
"""

from __future__ import annotations

import argparse
import json
import math
import os
import random
import subprocess
import sys
import tempfile
from collections.abc import Callable, Iterable
from concurrent.futures import ThreadPoolExecutor
from dataclasses import asdict, dataclass, field
from pathlib import Path
from typing import TYPE_CHECKING, Any, cast

if TYPE_CHECKING:
    from rom24.handler_item import Items
    from rom24.handler_npc import Npc
    from rom24.handler_pc import Pc
    from rom24.handler_room import Room
    from rom24.living import Living
    from rom24.miniboa.telnet import TelnetClient

LEVELS = (1, 5, 10, 15, 20, 25, 30, 35, 40, 45, 50)
HUB, DUELS = 29000, 29060  # areas/proving; the ring of level L is HUB + L

LEAST_WINS = 0.8  # of the fights one ring lower
MOST_KILLS = 60  # for one level, from the ring it beats
DUEL_LEVEL = 10  # KBK merc.h MIN_LEVEL_TO_PK
DUEL_LOW, DUEL_HIGH = 0.25, 0.75  # of its duels
MOST_DRAWS = 0.25  # of its duels

HEAL_UNDER = 0.4  # of one's hit points
LONGEST_FIGHT = 4800  # pulses: 20 minutes
PREPARE = 40  # pulses to wait for one command's lag
NOON = 650336715 + 60 * (24 * 35 * 17 * 100 + 12)  # at 12 o'clock on a first of the year (db.init_time)
TRIES = 24  # of each attack, to know what it is worth
WEAPON_ROUNDS = 60
# A protection that does the fighter itself harm in a fight, or ends it.
NOT_IN_A_RING = ("recall", "sleep", "camp", "hide", "sneak", "vanish", "disguise", "tame", "forage", "rescue", "strip")


@dataclass
class Ability:
    """What one command is worth: damage (or healing) a pulse, and its mana."""

    line: str
    worth: float
    mana: float = 0.0


@dataclass
class Result:
    """One class at one level."""

    guild: str
    level: int
    hit: int
    mana: int
    melee: float  # damage a round by weapon alone
    attack: str  # its best attack
    attack_worth: float  # damage a round by it, beside the weapon's
    heal: str
    protections: list[str]
    lower: float = 0.0  # share of fights won one ring lower
    same: float = 0.0  # and in its own level's ring
    left: float = 0.0  # share of hit points left after a fight won one ring lower
    rounds: float = 0.0  # of those fights
    kills: float = math.inf  # for one level, from the ring it beats
    duels: dict[str, float] = field(default_factory=dict)  # share won against each class; a draw is half
    draws: float = 0.0  # share of its duels in which nobody fell

    @property
    def duel_share(self) -> float | None:
        """The share of its duels won; None when it fought none."""
        return sum(self.duels.values()) / len(self.duels) if self.duels else None


def too_little(result: Result) -> list[str]:
    """What the class does not reach at this level (the module docstring's list)."""
    told = []
    if result.lower < LEAST_WINS:
        told.append("SURVIVE: wins %d%% one ring lower" % round(100 * result.lower))
    if result.kills > MOST_KILLS:
        told.append("LEVEL UP: " + ("no ring it beats" if math.isinf(result.kills) else "%d kills" % result.kills))
    share = result.duel_share
    if result.draws > MOST_DRAWS:
        told.append("COMPETE: nobody falls in %d%% of its duels" % round(100 * result.draws))
    if share is not None and not DUEL_LOW <= share <= DUEL_HIGH:
        told.append("COMPETE: wins %d%% of its duels" % round(100 * share))
    return told


# --- inside the game: one process for each level --------------------------------------------


class _Wire:
    """The socket of a fighter: what the game writes is kept until it is read."""

    def __init__(self) -> None:
        self.sent = b""

    def fileno(self) -> int:
        return 1

    def send(self, data: bytes) -> int:
        self.sent += data
        return len(data)

    def close(self) -> None:
        pass


class Grounds:
    """The game, with nothing in it but the proving grounds, and its clock."""

    def __init__(self, seed: int) -> None:
        from rom24 import db, hooks, instance, merc, stock_rng
        from rom24.packs import load_pack_code

        load_pack_code()
        # No area puts its mobs and objects in the world, but this one.
        setattr(db, "area_update", lambda: None)
        # One seed, one set of fights: the boot's own rolls (the weather) too.
        setattr(db, "init_mm", lambda: stock_rng.srandom(seed))
        random.seed(seed)
        merc.current_time = NOON
        db.boot_db()
        db.reset_area(next(area for area in instance.areas.values() if area.min_vnum == HUB))
        merc.descriptor_list.clear()
        stock_rng.srandom(seed)
        self.fallen: list[Living] = []

        def stopped(victim: Living, killer: Living) -> bool:
            self.fallen.append(victim)
            victim.hit = 1  # or the next look at its wounds finds it dead
            return True

        # Nobody dies in the rings: the one who falls is noted, and gets up.
        setattr(hooks, "death_stopped", stopped)

    def room(self, vnum: int) -> Room:
        """The one room of that vnum."""
        from rom24 import instance

        return instance.rooms[instance.instances_by_room[vnum][0]]

    def partner(self, level: int) -> Npc:
        """The sparring partner of that level's ring."""
        from rom24 import instance

        ring = self.room(HUB + level)
        return cast("Npc", next(one for number in ring.people if (one := instance.characters[number]).is_npc()))

    def pulse(self) -> None:
        """One pass of the game's loop. No area resets, no mobs' moves, no music,
        and nobody is idle (the game would log a fighter out)."""
        from rom24 import comm, instance, merc, update

        update.pulse_area = update.pulse_npc = update.pulse_music = 10**6
        for player in instance.players.values():
            player.timer = 0
        comm.game_pulse(set(merc.descriptor_list))


class Fighter:
    """A player character on a connection of its own."""

    def __init__(self, grounds: Grounds, name: str, guild: str, race: str) -> None:
        from rom24 import comm, nanny
        from rom24.miniboa.telnet import TelnetClient

        self.grounds, self.name, self.guild = grounds, name, guild
        self.wire = _Wire()
        self.d: TelnetClient = TelnetClient(cast("Any", self.wire), ("127.0.0.1", 4000))
        comm.init_descriptor(self.d)
        told = ""
        for line in (name, "y", "secret1", "secret1", race, "m", guild):
            told = self.type(line)
        for _ in range(12):
            if self.d.is_connected(nanny.con_playing):
                break
            told = self.type(self._answer(told))
        if not self.d.is_connected(nanny.con_playing):
            raise RuntimeError("%s: creation stopped at %r" % (guild, told[-200:]))
        self.ch = cast("Pc", self.d.character)
        self.ch.lines = 0  # no pages to turn
        held = self.ch.packs["kbk"]
        held.newbie, held.ghost_timer = False, 0
        self.ch.wimpy = 0
        self.ch.act &= ~merc_flag("AUTOSAC")
        self.attacks: list[Ability] = []
        self.heals: list[Ability] = []
        self.openers: list[Ability] = []
        self.protections: list[str] = []
        self.melee = 0.0
        self.learned: dict[str, int] = {}  # what it knows before its first fight
        self.move(HUB)

    @staticmethod
    def _answer(told: str) -> str:
        """The answer to KBK's question that ``told`` ends with."""
        for asked, answer in (("hometown", ""), ("Which cabal", "none"), ("Which ethos", "n")):
            if asked in told[-120:]:
                return answer or told.split("hometown can be: ")[-1].split(",")[0].split(".")[0].lower()
        if "Which alignment (" in told[-40:]:
            offered = told.split("Which alignment (")[-1].split(")")[0].lower().split("/")
            return "n" if "n" in offered else offered[0]
        return ""

    def type(self, line: str) -> str:
        """Type a line, run it at once, and give what the game said."""
        from rom24 import comm, merc

        self.wire.sent = b""
        if self.d.character is not None and hasattr(self.d.character, "wait"):
            cast("Living", self.d.character).wait = 0
        self.d.command_list.append(line)
        self.d.cmd_ready = True
        comm.process_input()
        for each in merc.descriptor_list:  # who hears and is not read is dropped (comm._overflow)
            each.socket_send()
        return self.wire.sent.decode("cp1252").replace("\r", "")

    def queue(self, line: str) -> None:
        """Type a line; it runs when the lag allows."""
        self.d.command_list.append(line)
        self.d.cmd_ready = True

    def move(self, vnum: int) -> None:
        """Put the fighter in a room, with no word to anyone."""
        if self.ch.in_room is not None:
            self.ch.in_room.get(self.ch)
        self.grounds.room(vnum).put(self.ch)

    def fresh(self) -> None:
        """Whole, rested, awake and free of what others did to it."""
        from rom24 import fight, hooks, merc

        ch = self.ch
        fight.stop_fighting(ch, True)
        for paf in list(ch.affected):
            if paf.type not in self.kept():
                ch.affect_strip(cast("str", paf.type))
        ch.position = merc.POS_STANDING
        ch.wait = ch.daze = 0
        ch.hit, ch.mana, ch.move = ch.max_hit, ch.max_mana, ch.max_move
        ch.learned.update(self.learned)
        ch.exp = hooks.exp_for_level(ch, ch.level)  # or its kills here raise it a level
        self.wire.sent = b""
        self.d.command_list.clear()
        self.d.cmd_ready = False

    def kept(self) -> set[str]:
        """The names of the protections, as affects are called."""
        return {name for line in self.protections for name in (line.split("'")[1] if "'" in line else line,)}

    # --- growing up ---

    def grow(self, level: int) -> None:
        """To that level, by experience, a level at a time; the practices and
        trains of each are spent as they come."""
        from rom24 import hooks, update

        self.move(HUB)
        self.spend()
        while self.ch.level < level:
            update.gain_exp(self.ch, hooks.exp_for_level(self.ch, self.ch.level + 1) - self.ch.exp)
            self.spend()

    def spend(self) -> None:
        """Practices on the weapon it was given, then on every skill there is;
        trains on hit points and mana."""
        from rom24 import instance

        guild = cast("Any", self.ch.guild)
        weapon = str(instance.item_templates[guild.weapon].value[0])
        while self.ch.practice > 0 and 1 <= self.ch.learned.get(weapon, 0) < guild.skill_adept:
            before = self.ch.practice
            self.type("practice %s" % weapon)
            if self.ch.practice >= before:
                break
        self.type("practice all")
        while self.ch.train > 0:
            mana = guild.fMana and self.ch.train % 2 == 0
            before = self.ch.train
            self.type("train mana" if mana else "train hp")
            if self.ch.train >= before:
                break

    def dress(self) -> None:
        """Plain gear for its level, as the module docstring says."""
        from rom24 import instance, merc, object_creator
        from rom24.flags import WearFlag

        ch = self.ch
        if ch.level < 5:
            return
        for number in list(ch.inventory):
            instance.items[number].extract()
        for place, count in (
            (WearFlag.BODY, 1),
            (WearFlag.HEAD, 1),
            (WearFlag.LEGS, 1),
            (WearFlag.FEET, 1),
            (WearFlag.HANDS, 1),
            (WearFlag.ARMS, 1),
            (WearFlag.ABOUT, 1),
            (WearFlag.WAIST, 1),
            (WearFlag.NECK, 2),
            (WearFlag.WRIST, 2),
            (WearFlag.FINGER, 2),
            (WearFlag.SHIELD, 1),
        ):
            found = middle(
                [item for item in plain_items(ch) if item.item_type == merc.ITEM_ARMOR and item.wear_flags & place],
                lambda item: sum(int(number) for number in item.value[:4]),
            )
            if found is not None:
                for _ in range(count):
                    ch.put(object_creator.create_item(found, 0))
                self.type("wear all")
        kinds = sorted(
            {str(item.value[0]) for item in plain_items(ch) if item.item_type == merc.ITEM_WEAPON},
            key=lambda kind: -ch.learned.get(kind, 0),
        )
        guild = cast("Any", ch.guild)
        own = str(instance.item_templates[guild.weapon].value[0])
        if ch.learned.get(own, 0) >= max((ch.learned.get(kind, 0) for kind in kinds), default=0):
            kinds.insert(0, own)
        for kind in kinds:
            weapon = middle(
                [i for i in plain_items(ch) if i.item_type == merc.ITEM_WEAPON and i.value[0] == kind],
                lambda item: cast("int", item.value[1]) * (cast("int", item.value[2]) + 1) / 2,
            )
            if weapon is None:
                continue
            ch.put(object_creator.create_item(weapon, 0))
            self.type("wield %s" % weapon.name.split()[0])
            if ch.get_eq("main_hand") is not None:
                break

    # --- what it can do ---

    def skills(self) -> Iterable[tuple[str, Any]]:
        """Each skill and spell it has at its level."""
        from rom24 import const

        guild = cast("Any", self.ch.guild)
        for name, skill in const.skill_table.items():
            if self.ch.level >= guild.level_of(skill) and guild.rating_of(skill) and self.ch.learned.get(name, 0) > 1:
                yield name, skill

    def lines(self) -> tuple[list[str], list[str]]:
        """What it may type against a foe, and for itself."""
        from rom24 import api, const, interp, merc

        kinds = api.pack_module("kbk/lib/magic.py").skill_kinds()
        commands = {name for name, _ in interp.ordered_commands()}
        harm, own = [], []
        for name, skill in self.skills():
            if skill.spell_fun in (None, const.SPELL_FUN_NULL):
                word = next((w for w in (name.replace(" ", ""), name.split()[-1]) if w in commands), None)
                if word and word not in NOT_IN_A_RING:
                    harm.append(word)
                    own.append(word)
                continue
            verb = {"commune": "commune", "power": "call"}.get(kinds.get(name, "spell"), "cast")
            if kinds.get(name) == "both" and cast("Any", self.ch.guild).ctype == "communer":
                verb = "commune"
            line = "%s '%s'" % (verb, name)
            if skill.target in (merc.TAR_CHAR_OFFENSIVE, merc.TAR_OBJ_CHAR_OFF):
                harm.append(line)
            elif skill.target in (merc.TAR_CHAR_DEFENSIVE, merc.TAR_CHAR_SELF, merc.TAR_OBJ_CHAR_DEF):
                own.append(line)
        return list(dict.fromkeys(harm)), list(dict.fromkeys(own))

    def learn(self) -> None:
        """Try every line on a partner that does not fall, and note what each is worth."""
        harm, own = self.lines()
        partner = self.grounds.partner(self.ch.level)
        self.move(HUB + partner.level)
        whole = partner.max_hit
        self.learned = dict(self.ch.learned)
        for line in own:
            self._try_on_itself(line)
        self.melee = self._weapon(partner)
        for line in harm:
            worth, mana = self._attack(partner, line)
            if worth > 0:
                self.attacks.append(Ability(line, worth, mana))
            first = self._opener(partner, line)
            if first > 0:
                self.openers.append(Ability(line, first, mana))
        for found in (self.attacks, self.heals, self.openers):
            found.sort(key=lambda one: -one.worth)
        partner.max_hit = partner.hit = whole
        self.fresh()
        self.move(HUB)

    def _wait_out(self, most: int = PREPARE) -> int:
        """Pulses until the last command ran and its lag is over."""
        for spent in range(most):
            if not self.d.command_list and self.ch.wait <= 0:
                return spent
            self.grounds.pulse()
        return most

    def _ready(self, partner: Npc) -> None:
        self.fresh()
        self.ch.hit = self.ch.mana = self.ch.move = 10**6
        partner.max_hit = partner.hit = 10**7
        for paf in list(partner.affected):
            partner.affect_strip(cast("str", paf.type))
        if self.ch.in_room is not partner.in_room:
            self.move(HUB + partner.level)

    def _weapon(self, partner: Npc) -> float:
        """Damage a pulse by the weapon alone."""
        from rom24 import merc

        self._ready(partner)
        self.type("kill partner")
        before, pulses = partner.hit, WEAPON_ROUNDS * merc.PULSE_VIOLENCE
        for _ in range(pulses):
            self.ch.hit = 10**6
            self.grounds.pulse()
        dealt = before - partner.hit
        self.fresh()
        return dealt / pulses

    def _attack(self, partner: Npc, line: str) -> tuple[float, float]:
        """What ``line`` does in a fight, by itself: damage for each pulse of
        its lag, and its mana. Typed with no round between, so the weapon's
        blows, which go on beside it, do not count."""
        dealt, lag, mana = 0, 0, 0
        for _ in range(TRIES):
            self._ready(partner)
            self.type("kill partner")
            self.ch.mana, before = 10**6, partner.hit
            self.type(line)
            dealt += before - partner.hit
            lag += max(self.ch.wait, 1)
            mana = max(mana, 10**6 - self.ch.mana)
        self.fresh()
        return dealt / lag, float(mana)

    def _opener(self, partner: Npc, line: str) -> float:
        """The damage of ``line`` as the first blow; 0 when it starts no fight."""
        total = 0
        for _ in range(TRIES):
            self._ready(partner)
            before = partner.hit
            self.type("%s partner" % line)
            total += before - partner.hit if self.ch.fighting is not None else 0
        self.fresh()
        return total / TRIES

    def _try_on_itself(self, line: str) -> None:
        """A heal, a protection (an affect that stays, and does not weaken the
        fighter), or nothing."""
        from rom24 import merc

        ch, room = self.ch, self.ch.in_room
        self.fresh()
        had = {paf.type for paf in ch.affected}
        healed, used, spent = 0, 0, 0
        for _ in range(4):
            ch.hit, ch.mana = max(1, ch.max_hit // 4), 10**6
            before = ch.hit
            self.queue(line)
            self.grounds.pulse()
            used += 1 + self._wait_out()
            healed += ch.hit - before
            spent = max(spent, 10**6 - ch.mana)
            if ch.in_room is not room or ch.position != merc.POS_STANDING or ch.name != self.name:
                for paf in list(ch.affected):
                    if paf.type not in had:
                        ch.affect_strip(cast("str", paf.type))
                self.move(cast("Room", room).vnum)
                self.fresh()
                return
            new = {paf.type for paf in ch.affected} - had
            if new:
                name = line.split("'")[1] if "'" in line else line
                if name in new and spent <= ch.max_mana:
                    self.protections.append(line)
                break
        if healed / used > 1 and spent <= ch.max_mana and not line.split("'")[0].strip() == "":
            self.heals.append(Ability(line, healed / used, float(spent)))
        self.fresh()

    def protect(self) -> None:
        """Put up the protections that are down, and rest until whole."""
        for line in self.protections:
            name = line.split("'")[1] if "'" in line else line
            for _ in range(6):
                if any(paf.type == name for paf in self.ch.affected):
                    break
                self.ch.mana = self.ch.max_mana
                self.type(line)
        self.fresh()

    # --- a fight ---

    def act(self, foe: Living) -> None:
        """Type the next line, if the lag is over and there is one worth it."""
        from rom24 import merc

        ch = self.ch
        if ch.wait > 0 or self.d.command_list or ch.position < merc.POS_RESTING:
            return
        if ch.fighting is None:
            start = next((one for one in self.openers if one.mana <= ch.mana), None)
            name = "partner" if foe.is_npc() else foe.name
            self.queue("%s %s" % (start.line if start else "kill" if foe.is_npc() else "murder", name))
            return
        if ch.hit < ch.max_hit * HEAL_UNDER:
            heal = next((one for one in self.heals if one.mana <= ch.mana), None)
            if heal is not None:
                self.queue(heal.line)
                return
        attack = next((one for one in self.attacks if one.mana <= ch.mana), None)
        if attack is not None:
            self.queue(attack.line)


def merc_flag(name: str) -> Any:  # noqa: ANN401 a member of the engine's PlrFlag
    """A player flag by its name."""
    from rom24.flags import PlrFlag

    return PlrFlag[name]


def middle(items: list[Items], worth: Callable[[Items], float]) -> Items | None:
    """The one in the middle by worth; None of none."""
    return sorted(items, key=lambda item: (worth(item), item.vnum))[len(items) // 2] if items else None


def plain_items(ch: Pc) -> list[Items]:
    """The things of the world made for one of ``ch``'s level (within ten levels
    under it) that anyone may wear, and that are neither limited nor cursed."""
    from rom24 import instance
    from rom24.flags import ExtraFlag

    bad = ExtraFlag.ANTI_GOOD | ExtraFlag.ANTI_EVIL | ExtraFlag.ANTI_NEUTRAL | ExtraFlag.NO_REMOVE | ExtraFlag.NO_DROP
    return [
        item
        for item in instance.item_templates.values()
        if max(1, ch.level - 10) <= item.level <= ch.level
        and not item.extra_flags & bad
        and not (held := item.packs["kbk"]).limit
        and not held.restrict
        and not held.cabal
        and not held.ghostly
        and not held.owner_class
        and not held.progs
    ]


def bout(grounds: Grounds, one: Fighter, foe: Fighter | Npc) -> tuple[bool | None, int]:
    """One fight to the fall. Whether ``one`` won (None: nobody fell in
    LONGEST_FIGHT), and how many pulses it took."""
    from rom24 import merc

    other = foe.ch if isinstance(foe, Fighter) else foe
    for fighter in (one, foe):
        if isinstance(fighter, Fighter):
            fighter.protect()
    if not isinstance(foe, Fighter):
        for paf in list(other.affected):
            other.affect_strip(cast("str", paf.type))
        other.hit, other.mana, other.move = other.max_hit, other.max_mana, other.max_move
        other.wait = other.daze = 0
        other.position = merc.POS_STANDING
    grounds.fallen.clear()
    for pulses in range(LONGEST_FIGHT):
        one.act(other)
        if isinstance(foe, Fighter) and pulses:
            foe.act(one.ch)
        grounds.pulse()
        for fighter in (one, foe):
            if isinstance(fighter, Fighter) and fighter.ch.desc is None:
                raise RuntimeError("%s lost its connection in a fight" % fighter.guild)
        # A mob of another ring may still burn from a fight before, and fall now.
        fallen = [who for who in grounds.fallen if who is one.ch or who is other]
        if fallen:
            return fallen[0] is other, pulses + 1
    return None, LONGEST_FIGHT


def lower_ring(level: int) -> int:
    """The level of the ring before that of ``level``; the first has none before it."""
    return LEVELS[max(0, LEVELS.index(level) - 1)]


def measure(level: int, guilds: list[str] | None, fights: int, duels: int, seed: int) -> list[Result]:
    """Everything about one level. It boots the game, so a process calls it once."""
    from rom24 import const, hooks

    grounds = Grounds(seed)
    fighters: list[tuple[Fighter, Result]] = []
    for number, guild in enumerate(const.guild_table):
        races = [race for race in const.races_to_pick() if may_be(race, guild)]
        if not races or guilds and guild not in guilds:
            continue
        race = next((name for name in ("human", "wood-elf") if name in races), races[0])
        one = Fighter(grounds, "Proving" + chr(ord("a") + number), guild, race)
        one.grow(level)
        one.dress()
        one.learn()
        best = one.attacks[0] if one.attacks else Ability("(weapon)", 0.0)
        result = Result(
            guild,
            level,
            one.ch.max_hit,
            one.ch.max_mana,
            round(one.melee * 12, 1),
            best.line,
            round(best.worth * 12, 1),
            one.heals[0].line if one.heals else "",
            one.protections,
        )
        fighters.append((one, result))
    for one, result in fighters:
        for ring in dict.fromkeys((lower_ring(level), level)):
            partner = grounds.partner(ring)
            one.move(HUB + ring)
            won, left, pulses = 0, 0.0, 0
            for _ in range(fights):
                victory, took = bout(grounds, one, partner)
                if victory:
                    won += 1
                    left += max(one.ch.hit, 0) / one.ch.max_hit
                    pulses += took
            share = won / fights
            if ring == level:
                result.same = share
            if ring == lower_ring(level):
                result.lower = share
                result.left = left / won if won else 0.0
                result.rounds = pulses / won / 12 if won else 0.0
            if share >= LEAST_WINS:
                gain = sum(hooks.exp_for_kill(one.ch, partner, level, 1) for _ in range(20)) / 20
                cost = hooks.exp_for_level(one.ch, level + 1) - hooks.exp_for_level(one.ch, level)
                result.kills = min(result.kills, cost / gain if gain > 0 else math.inf)
        one.move(HUB)
    if level >= DUEL_LEVEL and duels:
        for at, (one, mine) in enumerate(fighters):
            for two, theirs in fighters[at + 1 :]:
                one.move(DUELS)
                two.move(DUELS)
                won, drawn = 0.0, 0
                for turn in range(duels):  # each begins as often as the other
                    first, second = (one, two) if turn % 2 == 0 else (two, one)
                    victory, _took = bout(grounds, first, second)
                    won += 0.5 if victory is None else float(victory == (first is one))
                    drawn += victory is None
                mine.duels[two.guild], theirs.duels[one.guild] = won / duels, 1 - won / duels
                for each in (mine, theirs):
                    each.draws += drawn / duels / (len(fighters) - 1)
                one.move(HUB)
                two.move(HUB)
    return [result for _one, result in fighters]


def may_be(race: str, guild: str) -> bool:
    """Whether KBK lets a new character of that race take that class."""
    from rom24 import const, hooks

    return hooks.may_choose_class(const.pc_race_table[race], const.guild_table[guild])


# --- the report ------------------------------------------------------------------------------


def run_level(level: int, args: argparse.Namespace) -> list[Result]:
    """Measure one level in a process and a temporary folder of its own."""
    with tempfile.TemporaryDirectory(prefix="kbk-balance-") as work:
        env = {key: value for key, value in os.environ.items() if not key.startswith(("PYROM_", "ROM24_"))}
        env.update(PYROM_PACKS="kbk", HOME=work, PYTHONHASHSEED="0")
        for key, folder in (("PLAYER", "players"), ("SYSTEM", "system"), ("WORLD", "world"), ("DOC", "docs")):
            (Path(work) / folder).mkdir()
            env["PYROM_%s_DIR" % key] = str(Path(work) / folder)
        # The first character made in an empty player folder becomes the implementor.
        (Path(work) / "players" / ".balance").write_text("Kept so the first-player promotion never fires.\n")
        out = Path(work) / "out.json"
        words = [sys.executable, __file__, "--levels", str(level), "--worker", str(out)]
        words += ["--classes", args.classes, "--fights", str(args.fights), "--duels", str(args.duels)]
        words += ["--seed", str(args.seed)]
        done = subprocess.run(words, env=env, capture_output=True, text=True)
        if done.returncode or not out.exists():
            raise RuntimeError("level %d:\n%s" % (level, done.stderr[-3000:]))
        return [Result(**row) for row in json.loads(out.read_text())]


def report(results: list[Result]) -> str:
    """The tables, and what is under the least."""
    out = []
    for level in sorted({one.level for one in results}):
        out.append("\nLevel %d" % level)
        heads = "class hp mana weapon skill lower same left rounds kills duels draws"
        out.append("  %-13s %5s %5s %7s %7s %6s %6s %5s %6s %6s %6s %6s  best attack and heal" % tuple(heads.split()))
        for one in [one for one in results if one.level == level]:
            share = one.duel_share
            out.append(
                "  %-13s %5d %5d %7.1f %7.1f %5d%% %5d%% %4d%% %6.1f %6s %6s %6s  %s"
                % (
                    one.guild,
                    one.hit,
                    one.mana,
                    one.melee,
                    one.attack_worth,
                    round(100 * one.lower),
                    round(100 * one.same),
                    round(100 * one.left),
                    one.rounds,
                    "-" if math.isinf(one.kills) else "%d" % math.ceil(one.kills),
                    "-" if share is None else "%d%%" % round(100 * share),
                    "-" if share is None else "%d%%" % round(100 * one.draws),
                    one.attack + (" + " + one.heal if one.heal else ""),
                )
            )
    short = [(one, told) for one in results for told in too_little(one)]
    out.append("\n%s" % ("Under the least:" if short else "Every class reaches the least at every level."))
    out += ["  level %-3d %-13s %s" % (one.level, one.guild, told) for one, told in short]
    return "\n".join(out)


def main(argv: list[str] | None = None) -> int:
    """Command line. Gives 1 when a class does less than the least, else 0."""
    parser = argparse.ArgumentParser(description="Measure KBK's classes against its mobs and each other.")
    parser.add_argument("--levels", default=",".join(map(str, LEVELS)), help="some of the rings' levels")
    parser.add_argument("--classes", default="", help="only these classes (all that may be chosen)")
    parser.add_argument("--fights", type=int, default=20, help="fights in each ring")
    parser.add_argument("--duels", type=int, default=6, help="duels of each two classes; 0: none")
    parser.add_argument("--seed", type=int, default=1, help="the same seed gives the same fights")
    parser.add_argument("--json", type=Path, help="also write every number here")
    parser.add_argument("--worker", type=Path, help=argparse.SUPPRESS)
    args = parser.parse_args(argv)
    levels = [int(word) for word in args.levels.split(",")]
    if not set(levels) <= set(LEVELS):
        parser.error("the rings are of levels %s" % ", ".join(map(str, LEVELS)))
    if args.worker:
        guilds = args.classes.split(",") if args.classes else None
        found = measure(levels[0], guilds, args.fights, args.duels, args.seed)
        args.worker.write_text(json.dumps([asdict(one) for one in found]))
        return 0
    with ThreadPoolExecutor(max(1, (os.cpu_count() or 2) // 2)) as pool:
        results = [one for rows in pool.map(lambda level: run_level(level, args), levels) for one in rows]
    if args.json:
        args.json.write_text(json.dumps([asdict(one) for one in results], indent=1) + "\n")
    print(report(results))
    return 1 if any(too_little(one) for one in results) else 0


if __name__ == "__main__":
    sys.exit(main())
