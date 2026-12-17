"""Soak each game: many random players, for a long time, with fast ticks.

    uv run --no-sync python tools/soak.py [stock] [kbk] [newpack]
        [--minutes M] [--bots N] [--seed S] [--speed X] [--keep] [--verbose]

Each game boots as tools/play_check.py boots it (its Server and Player), in a
temporary folder of its own. ``--bots`` mortal players (6 by default) connect
at once. Each makes a new character with a race, class, alignment and the
rest picked at random from what creation offers. Then each picks random
actions until ``--minutes`` have passed: it walks, looks, fights, flees,
casts its spells and uses its skills, handles its gear, shops, eats and
drinks, rests and sleeps, recalls, groups and follows another bot, talks and
saves. Now and then it quits and logs back in. A bot that dies plays on.

Time runs faster: a small pack, "soak", written into the temporary folder and
found with PYROM_EXTRA_PACKS_DIRS, answers the engine's pulse_length hook with
a tick and an area update ``--speed`` times as often as the game's own (a
fight round and a mob's move keep their pace). It also logs each tick, so
the ticks can be counted. Nothing in the engine knows of it.

A run fails, and stops, on:

- a traceback, or an ERROR or CRITICAL line, in the server's log (the load
  report's lines that play_check allows are allowed here too);
- a server that exits;
- a dropped connection;
- a bot whose prompt does not come back.

Each bot has its own random generator, seeded from ``--seed`` (printed at the
start; a new one is drawn when none is given). The bots' choices replay with
the same seed; the server's own dice, and the order in which the bots' lines
reach it, do not.
"""

from __future__ import annotations

import argparse
import json
import os
import random
import re
import shutil
import subprocess
import sys
import tempfile
import threading
import time
from dataclasses import dataclass, field
from pathlib import Path
from typing import override

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from tools.play_check import LOG_ALLOWED, LOG_BAD_RE, PROMPT_RE, Player, PlayError, Server  # noqa: E402

# The game packs, and each game's own tick in seconds (stock merc.h
# PULSE_TICK; KBK merc.h 213, its hooks/sys_update.py).
PACKS = {"stock": "core", "kbk": "kbk", "newpack": "core,mygame"}
GAME_PACK = {"stock": "core", "kbk": "kbk", "newpack": "mygame"}
TICK_SECONDS = {"stock": 60, "kbk": 30, "newpack": 60}
AREA_SECONDS = 120  # stock merc.h PULSE_AREA; KBK's is the same
PULSE_PER_SECOND = 4

NAMES = (
    "Abrix", "Belvon", "Corthy", "Dravik", "Elmund", "Fezzik", "Gorlan", "Hestra", "Ivolo", "Jarnek",
    "Kelvra", "Lomir", "Mezzar", "Norvik", "Olrund", "Pellam", "Quorin", "Ruskin", "Selvar", "Tromik",
)  # fmt: skip
# The answers to "quit": the goodbye (stock act_comm.c do_quit, KBK's), or
# a refusal of stock's or KBK's.
QUIT_RE = (
    r"Alas, all good things must come to an end\.|No way! You are fighting\.|You're not DEAD yet\.|You can't quit"
    r"|Now why would you want to leave your master\?|You don't feel safe enough to quit here\.|You cannot quit"
)
STOPWORDS = {
    "the", "and", "are", "here", "you", "your", "is", "its", "his", "her", "with", "from", "this", "that",
    "standing", "sitting", "resting", "sleeping", "fighting", "lying", "floor", "ground", "some", "has",
    "been", "left", "for", "who", "which", "upon", "into", "onto", "glowing", "humming", "invis", "hidden",
}  # fmt: skip


def soak_pack(into: Path, game: str, speed: int) -> None:
    """The soak pack: a tick and an area update ``speed`` times as often, and
    a log line at each tick. It loads after the game's own pack, and takes
    that pack's answer's place when it has one (KBK's 30 seconds)."""
    pack = into / "soak"
    (pack / "hooks").mkdir(parents=True)
    manifest = {
        "name": "soak",
        "version": "0.1.0",
        "_comment": "Written by tools/soak.py: faster ticks for a soak run.",
        "depends": [GAME_PACK[game]],
        "code_dirs": ["hooks"],
    }
    (pack / "pack.json").write_text(json.dumps(manifest, indent=4) + "\n")
    tick = max(1, TICK_SECONDS[game] * PULSE_PER_SECOND // speed)
    area = max(1, AREA_SECONDS * PULSE_PER_SECOND // speed)
    (pack / "hooks" / "speed.py").write_text(
        f'''"""Faster ticks for a soak run (tools/soak.py)."""

from __future__ import annotations

import logging
from typing import TYPE_CHECKING, Literal

from rom24 import api

if TYPE_CHECKING:
    from rom24.living import Living

logger = logging.getLogger(__name__)
_count = [0]


@api.hook(api.hooks.pulse_length, override={game == "kbk"})
def pulse_length(kind: Literal["area", "mobile", "violence", "tick"]) -> int | None:
    return {{"tick": {tick}, "area": {area}}}.get(kind)


@api.hook(api.hooks.pulse)
def pulse(kind: Literal["area", "mobile", "violence", "tick"]) -> None:
    if kind == "tick":
        _count[0] += 1
        logger.info("soak tick %d", _count[0])


@api.hook(api.hooks.character_died)
def character_died(victim: Living, killer: Living) -> None:
    logger.info("soak death: %s pc=%s", victim.name, not victim.is_npc())
'''
    )


class SoakServer(Server):
    """A Server whose log is read on from where it was last read, not whole
    at each line a player gets: a soak's log grows long."""

    def __init__(self, name: str, packs: str, work: Path, extra_packs_dirs: str = "") -> None:
        self._lock = threading.Lock()
        self._offset = 0
        self._partial = ""
        self._problems: list[str] = []
        self._pending = 0  # lines of a traceback still to keep
        self.ticks = 0
        self.deaths = {"pc": 0, "mob": 0}
        super().__init__(name, packs, work, extra_packs_dirs)

    def _read_new(self) -> None:
        with self._lock:
            with open(self.log_path, "rb") as fp:
                fp.seek(self._offset)
                data = fp.read()
            self._offset += len(data)
            text = self._partial + data.decode("utf-8", errors="replace")
            lines = text.split("\n")
            self._partial = lines.pop()
            for line in lines:
                if self._pending:
                    self._problems[-1] += "\n" + line
                    self._pending -= 1
                    continue
                if " soak tick " in line:
                    self.ticks += 1
                elif " soak death: " in line:
                    self.deaths["pc" if line.endswith("pc=True") else "mob"] += 1
                if LOG_BAD_RE.search(line) and not any(allowed in line for allowed in LOG_ALLOWED):
                    self._problems.append(line)
                    if "Traceback" in line:
                        self._pending = 30

    @override
    def log_problems(self) -> list[str]:
        self._read_new()
        return list(self._problems)

    @override
    def check_log(self) -> None:
        if self.proc.poll() is not None:
            raise PlayError("%s: the server died (code %s):\n%s" % (self.name, self.proc.returncode, self.log_tail()))
        problems = self.log_problems()
        if problems:
            raise PlayError(
                "%s: the server log has %d problem(s):\n%s" % (self.name, len(problems), "\n".join(problems[:5]))
            )


@dataclass
class Counts:
    """What one bot did: its actions, deaths and relogs, and how often each command word was answered "Huh?"."""

    actions: int = 0
    deaths: int = 0
    relogs: int = 0
    huhs: dict[str, int] = field(default_factory=dict)


class Bot:
    """One random player."""

    def __init__(
        self, server: SoakServer, name: str, rng: random.Random, others: list[str], stop: threading.Event, verbose: bool
    ) -> None:
        self.server = server
        self.name = name
        self.password = "pw" + name.lower()
        self.rng = rng
        self.others = [other for other in others if other != name]
        self.stop = stop
        self.verbose = verbose
        self.counts = Counts()
        self.logins = 0
        self.p = self._connect()
        self.exits: list[str] = []
        self.things: list[str] = []  # words of the mobs and objects in the room
        self.room_lines: list[str] = []  # the lines of those, one a thing
        self.verb = "cast"  # KBK's communers "commune" (KBK magic.c)
        self.carried: list[str] = []
        self.worn: list[str] = []
        self.spells: list[str] = []
        self.skills: list[str] = []
        self.wares: list[str] = []
        self.commands: set[str] = set()

    def _connect(self) -> Player:
        self.logins += 1
        return Player(self.server, "%s-%d" % (self.name, self.logins), self.verbose)

    # -- creation and login ------------------------------------------------------

    def create(self) -> None:
        """Answer each question of creation (stock's or KBK's) at random
        among the answers it offers, to the first prompt."""
        p, rng = self.p, self.rng
        questions = [
            ("name", r"By what name do you wish to be known\? ?$"),
            ("confirm", r"Did I get that right, \w+ \(Y/N\)\? ?$"),
            ("password", r"(Give me a password for \w+:|Please retype password:) ?$"),
            ("race", r"What is your race[^\n]*\? ?\)? ?$"),
            ("sex", r"What is your sex \(M/F\)\? ?$"),
            ("class", r"(Select a class \[([^\]]*)\]:|Choose your class \([^)]*\):) ?$"),
            ("align", r"Which alignment \(([GNE/]+)\)\? ?$"),
            ("ethos", r"Which ethos \(L/N/C\)\? ?$"),
            ("customize", r"Customize \(Y/N\)\? ?$"),
            ("weapon", r"Your choice\? ?$"),
            ("cabal", r"Which cabal do you wish to join\? ?$"),
            ("hometown", r"(Which hometown will you begin in|Choose your hometown)\? ?$"),
            ("prompt", PROMPT_RE.pattern + r"$"),
        ]
        pattern = "|".join("(?P<%s>%s)" % (key, regex) for key, regex in questions)
        for _ in range(40):
            match = p.wait_for(pattern, timeout=30, what="the next question of creation")
            key = match.lastgroup
            seen = p.reply
            if key == "prompt":
                p.settle()
                return
            if key == "name":
                answer = self.name
            elif key == "confirm":
                answer = "y"
            elif key == "password":
                answer = self.password
            elif key == "race":
                races = re.search(
                    r"(?:races are available:|Choose your race:|Choose one of the following:)(.*?)What is your race",
                    seen,
                    re.S,
                )
                answer = rng.choice(races.group(1).split()) if races else "human"
            elif key == "sex":
                answer = rng.choice("mf")
            elif key == "class":
                offered = re.search(r"Select a class \[([^\]]*)\]", seen)
                if offered is None:
                    offered = re.search(r"Your race may (?:only )?be one of these classes:\n([^\n]*)", seen)
                answer = rng.choice(offered.group(1).split()) if offered else "warrior"
            elif key == "align":
                letters = re.search(r"\(([GNE/]+)\)", match.group(0))
                answer = rng.choice(letters.group(1).split("/")).lower() if letters else "n"
            elif key == "ethos":
                answer = rng.choice("lnc")
            elif key == "customize":
                answer = "n"
            elif key == "weapon":
                weapons = re.search(r"following choices:\n(.*?)\nYour choice", seen, re.S) or re.search(
                    r"Choices are:\n(.*?)\nYour choice", seen, re.S
                )
                answer = rng.choice(weapons.group(1).split()) if weapons else "dagger"
            elif key == "cabal":
                offered = [
                    m.group(1) for m in re.finditer(r"^.{32}(\w+)\s+(?:Any|None|G|N|E|G/N|N/E|G/E)\s", seen, re.M)
                ]
                answer = rng.choice([*offered, "none", "none"])
            else:  # hometown
                towns = re.search(r"Your hometown can be: ([^\n]*)\.", seen)
                answer = rng.choice(re.split(r",\s*|\s+or\s+", towns.group(1).strip())) if towns else "midgaard"
            p.send(answer)
        raise p.fail("creation did not end in 40 answers")

    def relog(self) -> None:
        """Quit (if the game lets one) and log back in."""
        p = self.p
        p.send("quit")
        match = p.wait_for(QUIT_RE, timeout=45, what="the answer to quit")
        if not match.group(0).startswith("Alas"):
            p.settle()
            return
        p.close()
        self.counts.relogs += 1
        self.p = p = self._connect()
        p.wait_for(r"By what name do you wish to be known\?", what="the name question")
        p.answer(self.name, r"Password:")
        p.answer(self.password, PROMPT_RE.pattern, timeout=30)
        p.settle()

    # -- what a bot knows of the game -------------------------------------------

    @staticmethod
    def _words(lines: list[str]) -> list[str]:
        words: list[str] = []
        for line in lines:
            for word in map(str, re.findall(r"[A-Za-z]{3,}", line)):
                if word.lower() not in STOPWORDS:
                    words.append(word.lower())
        return words

    def _learn_room(self, text: str) -> None:
        exits = re.search(r"\[Exits?:([^\]]*)\]", text)
        if exits is None:
            return
        self.exits = [word for word in exits.group(1).split() if word.isalpha() and word.lower() != "none"]
        after = text[exits.end() :]
        lines = [line for line in after.split("\n") if line.strip() and not PROMPT_RE.search(line)]
        self.things = self._words(lines)
        self.room_lines = lines

    def _learn_list(self, text: str, start: str) -> list[str]:
        found = re.search(start, text)
        if found is None:
            return []
        lines = [line for line in text[found.end() :].split("\n") if line.strip() and not PROMPT_RE.search(line)]
        return self._words(lines)

    # -- doing things -------------------------------------------------------------

    def cmd(self, line: str) -> str:
        """Send one command, count a "Huh?" reply and any deaths seen, and learn the room if it shows exits. Gives the reply."""
        out = self.p.cmd(line, timeout=45, huh_ok=True)
        if re.search(r"^Huh\?", out, re.M):
            word = line.split()[0]
            self.counts.huhs[word] = self.counts.huhs.get(word, 0) + 1
        self.counts.deaths += len(re.findall(r"You have been KILLED!!", out))
        if "[Exits" in out:
            self._learn_room(out)
        return out

    def pick(self, words: list[str], fallback: str = "") -> str:
        """A random word of `words`, or `fallback` when there are none."""
        return self.rng.choice(words) if words else fallback

    def target(self) -> str:
        """A random word of a thing in the room, or "self"."""
        return self.pick(self.things, "self")

    def foes(self) -> list[str]:
        """The words of one thing in the room (most often not another bot),
        in a random order: one of them is likely its name."""
        lines = self.room_lines
        if self.rng.random() < 0.9:
            lines = [line for line in lines if not any(other in line for other in self.others)]
        words = list(dict.fromkeys(self._words([self.rng.choice(lines)]))) if lines else []
        self.rng.shuffle(words)
        return words or ["monster"]

    def foe(self) -> str:
        """One word to name a thing in the room to fight."""
        return self.foes()[0]

    def act(self) -> None:
        """Do one random action, picked by weight from a list: walk, look, fight, flee, cast, use skills, gear, shop,
        eat, rest, talk and more."""
        rng = self.rng
        actions: list[tuple[int, str]] = [
            (25, "walk"), (6, "look"), (12, "kill"), (3, "flee"), (6, "cast"), (4, "skill"), (3, "get"),
            (3, "wear"), (2, "remove"), (2, "drop"), (1, "put"), (1, "sacrifice"), (2, "buy"), (2, "sell"),
            (2, "list"), (2, "eat"), (2, "drink"), (2, "rest"), (1, "sleep"), (2, "wake"), (1, "recall"),
            (2, "group"), (2, "say"), (2, "tell"), (2, "score"), (3, "inventory"), (2, "equipment"),
            (1, "skills"), (1, "spells"), (1, "save"), (1, "stand"), (1, "relog"), (4, "other"),
        ]  # fmt: skip
        what = rng.choices([name for _, name in actions], [weight for weight, _ in actions])[0]
        self.counts.actions += 1
        if what == "walk":
            self.cmd(self.pick(self.exits, rng.choice(["north", "south", "east", "west", "up", "down"])))
        elif what == "look":
            self.cmd(rng.choice(["look", "look", "exits", "look " + self.target()]))
        elif what == "kill":
            for word in self.foes()[:4]:  # till one is a name of it
                if "They aren't here." not in self.cmd("kill " + word):
                    break
        elif what == "flee":
            self.cmd("flee")
        elif what == "cast":
            if not self.spells:
                self._learn_spells()
            spell = self.pick(self.spells, "armor")
            on = rng.choice(["", " self", " " + self.foe(), " " + self.foe(), " " + self.pick(self.carried, "self")])
            self.cmd("%s '%s'%s" % (self.verb, spell, on))
        elif what == "skill":
            if not self.skills:
                self._learn_skills()
            skill = self.pick(self.skills, "kick").split()[0].strip("'")
            self.cmd("%s %s" % (skill, rng.choice(["", self.foe(), self.foe()])))
        elif what == "get":
            self.cmd(
                rng.choice(
                    ["get all", "get " + self.target(), "get all corpse", "get all.coins", "get all " + self.target()]
                )
            )
        elif what == "wear":
            self.cmd(
                rng.choice(
                    [
                        "wear all",
                        "wear " + self.pick(self.carried, "all"),
                        "wield " + self.pick(self.carried, "sword"),
                        "hold " + self.pick(self.carried, "torch"),
                    ]
                )
            )
        elif what == "remove":
            self.cmd("remove " + self.pick(self.worn, "all"))
        elif what == "drop":
            self.cmd("drop " + self.pick(self.carried, "coins"))
        elif what == "put":
            self.cmd("put %s %s" % (self.pick(self.carried, "all"), self.pick(self.carried, "bag")))
        elif what == "sacrifice":
            self.cmd("sacrifice " + rng.choice(["corpse", self.target()]))
        elif what == "buy":
            self.cmd("buy " + self.pick(self.wares, self.target()))
        elif what == "sell":
            self.cmd(rng.choice(["sell ", "value "]) + self.pick(self.carried, "all"))
        elif what == "list":
            self.wares = self._learn_list(self.cmd("list"), r"\] Item\n|\[[^\]]*Price[^\]]*\][^\n]*\n|Item\s*\n")
        elif what == "eat":
            self.cmd("eat " + self.pick(self.carried, "bread"))
        elif what == "drink":
            self.cmd("drink " + rng.choice(["", self.pick(self.carried, "fountain"), "fountain", "water"]))
        elif what in ("rest", "sleep", "wake", "recall", "score", "save", "stand", "flee"):
            self.cmd(what)
        elif what == "group":
            other = rng.choice(self.others) if self.others else self.name
            self.cmd(
                rng.choice(["follow ", "group ", "follow ", "group "]) + other
                if rng.random() < 0.9
                else rng.choice(["follow self", "group", "nofollow"])
            )
        elif what == "say":
            self.cmd("say %s" % rng.choice(["hello", "anyone here?", "where is the shop", "help me"]))
        elif what == "tell":
            self.cmd(
                "tell %s %s" % (rng.choice(self.others or [self.name]), rng.choice(["hi", "follow me", "wait up"]))
            )
        elif what == "inventory":
            self.carried = self._learn_list(self.cmd("inventory"), r"You are carrying:\n")
        elif what == "equipment":
            out = self.cmd("equipment")
            self.worn = self._words([re.sub(r"^<[^>]*>", "", line) for line in out.split("\n") if line.startswith("<")])
        elif what == "skills":
            self._learn_skills()
        elif what == "spells":
            self._learn_spells()
        elif what == "relog":
            self.relog()
        elif what == "other":  # more of what a player does, beyond the list asked for
            other = rng.choice(self.others or [self.name])
            item = self.pick(self.carried, "coins")
            self.cmd(
                rng.choice(
                    [
                        "open " + self.pick(self.exits, "door"), "close " + self.pick(self.exits, "door"),
                        "give %s %s" % (item, other), "give %d silver %s" % (rng.randint(1, 20), other),
                        "practice", "practice " + self.pick(self.skills or self.spells, "dodge"), "train", "train hp",
                        "consider " + self.foe(), "who", "where", "affects", "worth", "time", "weather",
                        "quaff " + item, "recite %s %s" % (item, self.foe()), "zap %s %s" % (item, self.foe()),
                        "brandish", "split %d" % rng.randint(1, 10), "gtell hello group", "examine " + self.target(),
                        "look in " + item, "fill " + item, "pour %s out" % item, "compare " + item, "outfit",
                    ]
                )
            )  # fmt: skip

    def _learn_skills(self) -> None:
        found = re.findall(r"([a-z][a-z' -]*?)\s+(?:\d+%|n/a)", self.cmd("skills"))
        self.skills = [name.strip() for name in found if name.split()[0] in self.commands]

    def _learn_spells(self) -> None:
        out = self.cmd("spells")
        if "knows no spells" in out:
            self.verb = "commune"
            out = self.cmd("supplications")
        self.spells = [name.strip() for name in re.findall(r"([a-z][a-z' -]*?)\s+(?:\d+ mana|n/a)", out)]

    def play(self, until: float) -> None:
        """Make the character, then act at random with short pauses until time `until` or the stop event. Then close."""
        self.create()
        if "Exits will no longer be displayed" in self.cmd("autoexit"):
            self.cmd("autoexit")
        self.commands = set(re.findall(r"[a-z]+", self.cmd("commands")))
        self.cmd("look")
        self.carried = self._learn_list(self.cmd("inventory"), r"You are carrying:\n")
        while time.monotonic() < until and not self.stop.is_set():
            self.act()
            time.sleep(self.rng.uniform(0.05, 0.5))
        self.p.close()


@dataclass
class Result:
    """What a soak of one game gave: whether it passed, and the summary or error text."""

    ok: bool
    message: str


def run_game(game: str, minutes: float, bots: int, seed: int, speed: int, keep: bool, verbose: bool) -> Result:
    """Soak one game: boot it, set the bots to play for `minutes`, watch the log, and stop at the first fault.
    Gives a Result with a summary line."""
    work = Path(tempfile.mkdtemp(prefix="soak-%s-" % game))
    extra = work / "packs"
    extra.mkdir()
    if game == "newpack":
        made = subprocess.run(
            [sys.executable, str(ROOT / "tools" / "new_pack.py"), "mygame", "--world", "--into", str(extra)],
            cwd=ROOT,
            capture_output=True,
            text=True,
            env={k: v for k, v in os.environ.items() if not k.startswith("PYROM_")} | {"HOME": str(work / "home")},
        )
        if made.returncode:
            return Result(False, "newpack: tools/new_pack.py failed:\n%s%s" % (made.stdout, made.stderr))
    soak_pack(extra, game, speed)
    started = time.monotonic()
    server: SoakServer | None = None
    stop = threading.Event()
    errors: list[str] = []
    crew: list[Bot] = []
    try:
        server = SoakServer(game, PACKS[game] + ",soak", work, str(extra))
        names = random.Random(seed).sample(NAMES, bots)
        until = time.monotonic() + minutes * 60
        crew = [
            Bot(server, name, random.Random("%d-%s-%d" % (seed, game, i)), names, stop, verbose)
            for i, name in enumerate(names)
        ]

        def run(bot: Bot) -> None:
            try:
                bot.play(until)
            except PlayError as error:
                errors.append(str(error))
                stop.set()
            except Exception as error:  # a fault of the soak itself: say so, and stop
                errors.append("%s/%s: the soak raised %r" % (game, bot.name, error))
                stop.set()

        threads = [threading.Thread(target=run, args=(bot,), daemon=True) for bot in crew]
        for thread in threads:
            thread.start()
            time.sleep(0.5)
        while any(thread.is_alive() for thread in threads):
            try:
                server.check_log()
            except PlayError as error:
                errors.append(str(error))
                stop.set()
                break
            time.sleep(2)
        for thread in threads:
            thread.join(timeout=120)
        server.check_log()
    except PlayError as error:
        errors.append(str(error))
    finally:
        stop.set()
        if server is not None:
            server.stop()
            if server.proc.returncode not in (0, -15):
                errors.append("%s: the server exited with code %s" % (game, server.proc.returncode))
            problems = server.log_problems()
            if problems and not errors:
                errors.append("%s: at shutdown, the log has:\n%s" % (game, "\n".join(problems[:5])))
    actions = sum(bot.counts.actions for bot in crew)
    huhs: dict[str, int] = {}
    for bot in crew:
        for word, n in bot.counts.huhs.items():
            huhs[word] = huhs.get(word, 0) + n
    summary = (
        "%s: seed %d, %d bots, %.1f min, %d actions, %d mobs killed, %d players killed (%d deaths seen by bots), %d relogs, %d ticks"
        % (
            game,
            seed,
            len(crew),
            (time.monotonic() - started) / 60,
            actions,
            server.deaths["mob"] if server is not None else 0,
            server.deaths["pc"] if server is not None else 0,
            sum(bot.counts.deaths for bot in crew),
            sum(bot.counts.relogs for bot in crew),
            server.ticks if server is not None else 0,
        )
    )
    if huhs:
        summary += "\n  Huh? for: %s" % ", ".join("%s %d" % item for item in sorted(huhs.items()))
    ok = not errors
    message = "%s: %s\n  %s" % ("PASS" if ok else "FAIL", summary, "\n".join(errors[:3]))
    if keep or not ok:
        message += "\n  (transcripts and log: %s)" % work
    else:
        shutil.rmtree(work, ignore_errors=True)
    return Result(ok, message.rstrip())


def main(argv: list[str] | None = None) -> int:
    """Soak the games named (all by default) side by side. Prints the seed, so a run can be replayed with --seed.
    Gives 0 only if every game passed."""
    parser = argparse.ArgumentParser(description=(__doc__ or "").split("\n\n")[0])
    parser.add_argument("games", nargs="*", help="the games: %s (default: all)" % ", ".join(PACKS))
    parser.add_argument("--minutes", type=float, default=20.0, help="how long each game runs (default 20)")
    parser.add_argument("--bots", type=int, default=6, help="players at once in each game (default 6)")
    parser.add_argument("--seed", type=int, default=None, help="the seed of the bots' choices (default: a new one)")
    parser.add_argument("--speed", type=int, default=10, help="how many times as often the ticks come (default 10)")
    parser.add_argument("--keep", action="store_true", help="keep the temporary folders")
    parser.add_argument("--verbose", action="store_true", help="print what the players see")
    args = parser.parse_args(argv)
    names = args.games or list(PACKS)
    unknown = [name for name in names if name not in PACKS]
    if unknown:
        parser.error("no game named %s" % ", ".join(unknown))
    if not 1 <= args.bots <= len(NAMES):
        parser.error("--bots must be from 1 to %d" % len(NAMES))
    seed = args.seed if args.seed is not None else random.SystemRandom().randrange(1, 10**6)
    print("soak seed %d (replay with --seed %d)" % (seed, seed), flush=True)
    results: list[Result] = []
    threads = [
        threading.Thread(
            target=lambda name=name: results.append(
                run_game(name, args.minutes, args.bots, seed, args.speed, args.keep, args.verbose)
            )
        )
        for name in names
    ]
    for thread in threads:
        thread.start()
    for thread in threads:
        thread.join()
    for result in results:
        print(result.message)
    return 0 if results and all(result.ok for result in results) else 1


if __name__ == "__main__":
    sys.exit(main())
