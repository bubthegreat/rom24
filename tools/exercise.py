"""Exercise a whole game over telnet: every command, every spell, and every
room, mob and object, as immortals of the highest level.

    uv run --no-sync python tools/exercise.py [stock] [kbk]
        [--workers N] [--only commands,spells,rooms,mobs,objects,final]
        [--limit N] [--keep] [--verbose]

Each game boots in a temporary folder, as tools/play_check.py boots one (its
Server and Player classes do the work). The first character made in an empty
player folder becomes the implementor (nanny.con_read_motd): the tool lets
that rule make its first immortal, then that immortal advances the others to
the top level with 'advance'. Nothing in the engine knows about this tool.

A small child process boots the same packs to list what to exercise: the
command table (interp.ordered_commands), every skill with a spell function
(const.skill_table), and every room, mob and object template. Then the
immortals share the work, each in a sandbox room of its own:

- every command, with no argument and with typical arguments: a mob in the
  room, an object, "self", a direction, a number, a mortal in the room, and
  an object with a mob. A few commands get other arguments (a toggle runs
  twice, so it ends as it began). The commands that end the session or the
  server run last, in the final phase; the ones that cannot run are listed
  with the reason;
- every spell, cast (or communed, or called, as the game's skill kinds say)
  with no target, at self, at a mob, and at an object where it takes one;
- every room: goto, then look;
- every mob: mload, look, purge; every object: oload, look, drop, purge.

A problem does not stop the run: each is recorded with the command, the end
of what the immortal saw and the log lines, and the run goes on (a dropped
connection logs in again). Problems are a traceback or an ERROR or CRITICAL
line in the server log (play_check's allowed load-report lines aside), a
dropped connection, a prompt that does not come back, and a write into the
repo. "Huh?" for a command in the table is listed too. The exit status is 0
only when no game had a problem.
"""

from __future__ import annotations

import argparse
import json
import os
import queue
import re
import shutil
import subprocess
import sys
import tempfile
import threading
import time
from collections import deque
from collections.abc import Callable
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, override

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from tools.play_check import (  # noqa: E402  (after the path)
    LOG_ALLOWED,
    LOG_BAD_RE,
    PACKS,
    Player,
    PlayError,
    Server,
    create_kbk,
    create_stock,
)

# The prompt, and the one an AFK player gets (comm.c bust_a_prompt).
PROMPT_ANY_RE = re.compile(r"<-?\d+hp -?\d+m -?\d+mv> |<AFK> ")
GAMES = ("stock", "kbk")
PARTS = ("commands", "spells", "rooms", "mobs", "objects", "final")
PASSWORD = "secret1"

# What the child prints: the game's tables, as the server would load them.
CATALOG_CODE = r"""
import json, logging, sys
logging.disable(logging.CRITICAL)
from rom24.packs import load_pack_code
from rom24 import const, db, instance, interp, merc
from rom24.flags import ActFlag, RoomFlag
load_pack_code()
db.boot_db()
commands = [name for name, _ in interp.ordered_commands()]
spells = [
    (name, s.target)
    for name, s in const.skill_table.items()
    if s.spell_fun is not None and s.spell_fun is not const.SPELL_FUN_NULL
]
def word(name):
    return (name or "").split()[0] if (name or "").split() else ""
mobs = [(v, word(m.name), m.level, bool(m.spec_fun), bool(m.act & ActFlag.AGGRESSIVE), m.pShop is not None)
        for v, m in sorted(instance.npc_templates.items())]
objs = [(v, word(o.name), o.item_type, o.level, int(o.wear_flags), int(o.extra_flags))
        for v, o in sorted(instance.item_templates.items())]
empty = []
for room in instance.rooms.values():
    if room.inventory or int(room.room_flags) or not any(room.exit):
        continue
    empty.append(room.vnum)
json.dump({
    "max_level": merc.MAX_LEVEL,
    "commands": commands,
    "spells": spells,
    "rooms": sorted(instance.room_templates),
    "mobs": mobs,
    "objs": objs,
    "empty_rooms": sorted(empty),
}, open(sys.argv[1], "w"))
"""

# Commands that cannot run in a shared session, each with the reason.
SKIPS = {
    "tabledump": "writes the tables into the repo's src/data (settings.DATA_DIR has no override)",
    "testcrash": "KBK's crash test: it raises on purpose, so the log gets a traceback by design",
}
# Commands that end the session or the server: the final phase runs them.
FINAL = ("quit", "delete", "reboot", "shutdown")
# Commands that change the whole game for everyone (a lock on new players,
# a reload of a pack's code): the final phase runs them, alone.
SERIAL = ("wizlock", "newlock", "reload", "tableload")

# Each command's arguments, by default: none, a mob, an object, self, a
# direction, a number, a mortal in the room, and an object with a mob.
DEFAULT_ARGS = ("", "{mob}", "{obj}", "self", "north", "5", "{vict}", "{obj} {mob}")
# Arguments for commands that the defaults would harm (toggles run an even
# number of times; nothing is aimed at the immortal itself that would take
# away its level, its session or its prompt).
ARGS: dict[str, tuple[str, ...]] = {
    "advance": ("", "{mob}", "{vict} 5", "{vict} 1", "self"),
    "trust": ("", "{mob}", "{vict} 5", "{vict} 0", "self"),
    "deny": ("", "{mob}", "5", "{vict}"),
    "undeny": ("", "{mob}", "5", "{vict}"),
    "disconnect": ("", "{mob}", "5", "{vict}"),
    "freeze": ("", "{mob}", "5", "{vict}", "{vict}"),
    "log": ("", "{mob}", "5", "self", "self", "{vict}", "{vict}"),
    "afk": ("", "{obj}"),
    "prompt": ("all", "<%hhp %mm %vmv>"),
    "scroll": ("", "5", "40", "0"),
    "snoop": ("", "{mob}", "{vict}", "self"),
    "switch": ("", "{mob}", "{vict}", "self", "5"),
    "password": ("", "5", "{obj} {mob}"),
    "purge": ("", "{mob}", "{obj}", "self", "5"),  # a mortal purged is a mortal disconnected
    "pload": ("", "{mob}", "5"),
    "punload": ("", "{mob}", "5"),
    "delet": ("",),
    "string": ("", "{mob}", "{obj}", "self", "{mob} short a test mob", "{obj} long a test object lies here"),
    "rename": ("", "{mob}", "self", "{obj} {mob}"),
    "renam": ("",),
    "lagout": ("", "5"),
    "save": ("", "self"),  # each save holds the next command 12 s (act_comm.c do_save)
}
# KBK's own syntax, where it differs (KBK act_info.c do_prompt: "default"
# is KBK's long prompt, and "all" is a prompt of that word).
ARGS_KBK: dict[str, tuple[str, ...]] = {"prompt": ("", "<%hhp %mm %vmv>")}
# After a command, what puts the immortal back as it was.
AFTER: dict[str, tuple[str, ...]] = {
    "switch": ("return",),
    "snoop": ("snoop self",),
    "ghost": ("restore self",),
    "prefix": ("prefix",),  # a prefix goes before every command after it
    "alias": ("unalias {obj}",),
}
# The object a command uses, by its item type.
OBJ_FOR: dict[str, str] = {
    "eat": "food",
    "drink": "drink_con",
    "fill": "drink_con",
    "pour": "drink_con",
    "quaff": "potion",
    "recite": "scroll",
    "zap": "wand",
    "brandish": "staff",
    "put": "container",
    "get": "container",
    "take": "container",
    "open": "container",
    "close": "container",
    "lock": "container",
    "unlock": "container",
    "pick": "container",
    "hold": "light",
    "wear": "armor",
    "enchant armor": "armor",
    "recharge": "wand",
    "create water": "drink_con",
    "detect poison": "food",
}
OBJ_TARGETS = (4, 5, 6)  # TAR_OBJ_INV, TAR_OBJ_CHAR_DEF, TAR_OBJ_CHAR_OFF
OBJ_SPELLS_TOO = ("locate object", "identify", "brew", "drain", "animate object")


# -- the records ----------------------------------------------------------------


@dataclass
class Problem:
    """One thing that went wrong: its kind (log, drop, prompt or repo), the worker, the command, the detail, and the
    end of what the player saw.
    """

    kind: str  # log, drop, prompt, repo
    worker: str
    command: str
    detail: str
    seen: str = ""


@dataclass
class Tally:
    """Counts of what was exercised (commands, runs, spells, casts, rooms, mobs, objects), the commands skipped
    with the reason, the ones that answered Huh?, and the spells nobody could cast.
    """

    commands: int = 0
    command_runs: int = 0
    spells: int = 0
    casts: int = 0
    rooms: int = 0
    mobs: int = 0
    objects: int = 0
    skipped: dict[str, str] = field(default_factory=dict)
    huh: dict[str, str] = field(default_factory=dict)
    unknown: list[str] = field(default_factory=list)  # spells the immortal could not cast at all


class DroppedError(Exception):
    """The connection closed while a command ran."""

    pass


class NoPromptError(Exception):
    """No prompt came back in time after a command."""

    pass


class ExServer(Server):
    """A Server whose log is checked by what is new in it, not read whole on
    every packet (a run reads tens of thousands of replies)."""

    def __init__(self, name: str, packs: str, work: Path) -> None:
        self._pos = 0
        self._partial = ""
        self._log_lock = threading.Lock()
        self.ending = False  # a reboot or shutdown is on its way
        super().__init__(name, packs, work)

    @override
    def check_log(self) -> None:
        if self.proc.poll() is not None and not self.ending:
            raise PlayError("%s: the server died (code %s):\n%s" % (self.name, self.proc.returncode, self.log_tail()))

    def new_problems(self) -> list[str]:
        """The bad lines written since the last call, each with the
        traceback that follows it (as far as it is written)."""
        with self._log_lock, open(self.log_path, "rb") as fp:
            fp.seek(self._pos)
            data = fp.read()
            self._pos += len(data)
        text = self._partial + data.decode("utf-8", errors="replace")
        lines = text.split("\n")
        self._partial = lines.pop()
        problems = []
        for i, line in enumerate(lines):
            if LOG_BAD_RE.search(line) and not any(allowed in line for allowed in LOG_ALLOWED):
                problems.append("\n".join(lines[i : i + 30]) if "Traceback" in line else "\n".join(lines[i : i + 30]))
        return problems


class ExPlayer(Player):
    """A Player that runs a command and goes on at its prompt, with no
    wait for the quiet after it, and keeps only the end of what it saw."""

    def run(self, line: str, timeout: float = 40.0) -> str:
        """Send a line and read until a prompt shows, paging through output on the way. Gives the reply.
        Raises DroppedError if the connection closes and NoPromptError after `timeout` seconds.
        """
        self.send(line)
        deadline = time.monotonic() + timeout
        while not PROMPT_ANY_RE.search(self.reply):
            self._page()
            if self.closed:
                raise DroppedError("the connection closed after %r" % line)
            if time.monotonic() > deadline:
                raise NoPromptError("no prompt in %.0f s after %r" % (timeout, line))
            self.pump(0.05)
        reply = self.reply
        self.trim()
        return reply

    def drain(self) -> None:
        """Read whatever is waiting, then trim."""
        while self.pump(0):
            pass
        self.trim()

    def trim(self) -> None:
        """Keep only the last 60,000 characters of what was seen once it is over 300,000."""
        if len(self.text) > 300_000:
            cut = len(self.text) - 60_000
            self.text = self.text[cut:]
            self.mark = max(0, self.mark - cut)
            self.paged = max(0, self.paged - cut)


# -- a game ---------------------------------------------------------------------


def letters(n: int) -> str:
    """0 -> "a", 25 -> "z", 26 -> "ba": a name may hold only letters."""
    out = ""
    while True:
        out = chr(ord("a") + n % 26) + out
        n //= 26
        if not n:
            return out


class Game:
    """A run of one game (stock or kbk): its server, the catalog of what to exercise, the problems found and the
    counts.
    """

    def __init__(self, name: str, work: Path, workers: int, parts: set[str], limit: int, verbose: bool) -> None:
        self.name = name
        self.work = work
        self.nworkers = workers
        self.parts = parts
        self.limit = limit
        self.verbose = verbose
        self.problems: list[Problem] = []
        self.tally = Tally()
        self.lock = threading.Lock()
        self.recent: deque[str] = deque(maxlen=40)  # the last commands of every immortal
        self.server: ExServer | None = None
        self.names: list[str] = []
        self.victims = 0
        self.cat: dict[str, Any] = {}
        self.seconds = 0.0

    # -- setup ------------------------------------------------------------------

    def env(self, base: Path) -> dict[str, str]:
        """The environment for a child process: PYROM_* and ROM24_* of the caller are removed. Packs, player, system,
        world and doc folders and HOME point into `base`.
        """
        env = {k: v for k, v in os.environ.items() if not k.startswith(("PYROM_", "ROM24_"))}
        for key in ("players", "system", "world", "docs", "home"):
            (base / key).mkdir(parents=True, exist_ok=True)
        env.update(
            PYROM_PACKS=PACKS[self.name],
            PYROM_PLAYER_DIR=str(base / "players"),
            PYROM_SYSTEM_DIR=str(base / "system"),
            PYROM_WORLD_DIR=str(base / "world"),
            PYROM_DOC_DIR=str(base / "docs"),
            HOME=str(base / "home"),
        )
        return env

    def catalog(self) -> subprocess.Popen[bytes]:
        """Start a child process that boots the game's packs and writes the catalog of commands, spells, rooms, mobs
        and objects to catalog.json. Gives the process.
        """
        base = self.work / "catalog"
        base.mkdir(parents=True, exist_ok=True)
        self.cat_path = base / "catalog.json"
        return subprocess.Popen(
            [sys.executable, "-c", CATALOG_CODE, str(self.cat_path)],
            cwd=base,
            env=self.env(base),
            stdout=subprocess.DEVNULL,
            stderr=open(base / "catalog.err", "wb"),  # noqa: SIM115
        )

    def create(self, label: str, name: str, mortal_only: bool = False) -> ExPlayer:
        """Make a new character on the server (a dwarf warrior in kbk) and log it in."""
        assert self.server is not None
        p = ExPlayer(self.server, label, self.verbose)
        if self.name == "kbk":
            create_kbk(p, name, PASSWORD, "dwarf", "warrior", "n", join=False)
        else:
            create_stock(p, name, PASSWORD)
        p.settle(0.2)
        return p

    def login(self, label: str, name: str) -> ExPlayer:
        """Log an existing character in. It answers yes if asked to take over an old connection."""
        assert self.server is not None
        p = ExPlayer(self.server, label, self.verbose)
        p.wait_for(r"By what name do you wish to be known\?", what="the name question")
        p.answer(name, r"Password:")
        p.send(PASSWORD)
        # The old connection may not be closed yet at the server's end.
        if (
            p.wait_for(r"Do you wish to connect anyway|%s" % PROMPT_ANY_RE.pattern, what="the first prompt")
            .group(0)
            .startswith("Do")
        ):
            p.answer("y", PROMPT_ANY_RE.pattern)
        p.settle(0.3)
        return p

    def immortals(self) -> list[ExPlayer]:
        """The implementor, by the first-player rule, then the rest,
        advanced by it to the top level."""
        assert self.server is not None
        marker = self.server.work / "players" / ".play_check"
        marker.unlink()
        self.names = ["Exer" + letters(i) for i in range(self.nworkers)]
        boss = self.create(self.names[0], self.names[0])
        if "IMPLEMENTOR" not in boss.text:
            raise PlayError("%s: the first character was not made the implementor" % self.name)
        players = [boss]
        top = self.cat["max_level"]
        for name in self.names[1:]:
            p = self.create(name, name)
            boss.run("advance %s %d" % (name, top))
            players.append(p)
        for p in players:
            p.settle(0.2)
            for line in ("wizinvis", "holylight", "sset self all 100", "restore self", "save"):
                p.run(line)
            if not re.search(r"Level\s*:?\s*%d|level %d" % (top, top), p.run("score"), re.I):
                raise PlayError("%s: %s is not level %d:\n%s" % (self.name, p.label, top, p.reply[-1500:]))
        return players

    # -- the record of a problem ----------------------------------------------

    def note(self, kind: str, p: ExPlayer, command: str, detail: str) -> None:
        """Record a problem, and print its first line."""
        with self.lock:
            self.problems.append(Problem(kind, p.label, command, detail, p.text[-1500:]))
        print(
            "  %s: %s %s: %r: %s" % (self.name, kind, p.label, command, detail.splitlines()[0] if detail else ""),
            flush=True,
        )

    def check(self, p: ExPlayer, command: str) -> None:
        """Record each new bad line of the server log as a problem of the command that was just run."""
        assert self.server is not None
        for problem in self.server.new_problems():
            with self.lock:
                recent = list(self.recent)[-12:]
            self.note("log", p, command, problem + "\n  (the last commands of all immortals: %s)" % recent)


# -- the work -------------------------------------------------------------------


class Worker:
    """One immortal, in a sandbox room of its own, with a mortal to aim at."""

    def __init__(self, game: Game, player: ExPlayer, sandbox: int, index: int) -> None:
        self.game = game
        self.p = player
        self.name = player.label
        self.sandbox = sandbox
        self.index = index
        self.victim: ExPlayer | None = None
        self.vname = ""
        self.relogs = 0
        self.syncs = 0

    def do(self, line: str, timeout: float = 40.0) -> str:
        """Run a line; a problem is recorded and the session put right."""
        game = self.game
        with game.lock:
            game.recent.append("%s: %s" % (self.name, line))
        reply = ""
        try:
            reply = self.p.run(line, timeout)
        except DroppedError as exc:
            game.note("drop", self.p, line, str(exc))
            self.relog()
        except NoPromptError:
            # Its prompt may have come early (an unasked prompt ran the
            # replies one late). The game is hung only if it does not
            # answer an echo either: sync() records that.
            self.sync()
        game.check(self.p, line)
        if self.victim is not None:
            self.victim.drain()
        return reply

    def relog(self) -> None:
        """Log in again (three tries); a PlayError when it cannot."""
        try:
            self.p.close()
        except OSError:
            pass
        for attempt in range(3):
            try:
                self.p = self.game.login("%s-again%d" % (self.name, self.relogs), self.name)
                self.relogs += 1
                self.p.settle(0.2)
                return
            except PlayError:
                if attempt == 2:
                    raise
                time.sleep(2)

    def need_victim(self) -> str:
        """The name of this worker's mortal victim. It makes a new one if there is none or its connection closed."""
        if self.victim is not None and not self.victim.closed:
            return self.vname
        with self.game.lock:
            n = self.game.victims
            self.game.victims += 1
        # A name may not start a mob's keyword (check_parse_name): an odd one.
        self.vname = "Qzv" + letters(n) + "q"
        try:
            self.victim = self.game.create("victim-" + self.vname, self.vname)
        except PlayError as exc:
            self.game.note("drop", self.p, "(making the mortal %s)" % self.vname, str(exc))
            self.victim = None
        return self.vname

    def sync(self) -> None:
        """Line up replies with commands again. A prompt that comes by
        itself (a fight's round, someone's arrival) makes the next reply
        start early, and every reply after it is one late. A personal echo
        of a new word, and the prompt after it, end that."""
        self.syncs += 1
        word = "Zqsync%s%d" % (letters(self.index), self.syncs)
        try:
            self.p.send("pecho self %s" % word)
            # Long enough for the lag of the commands still queued (a save
            # holds the next one for 12 s).
            end = self.p.wait_for(r"personal> %s\n" % word, 180, what="the echo %s" % word).end()
            deadline = time.monotonic() + 60
            while not PROMPT_ANY_RE.search(self.p.text, end):
                if self.p.closed or time.monotonic() > deadline:
                    raise PlayError("no prompt after the echo %s" % word)
                self.p.pump(0.05)
            self.p.settle(0.05)
        except PlayError as exc:
            self.game.note("prompt", self.p, "pecho self %s" % word, str(exc))
            self.relog()
        self.game.check(self.p, "pecho self %s" % word)

    def reset(self, mob: int, obj: int | None) -> None:
        """Put the worker in its sandbox room with nothing in it but a loaded mob and, if given, an object."""
        self.sync()
        for line in ("stand", "goto %d" % self.sandbox, "drop all", "purge", "mload %d" % mob):
            self.do(line)
        if obj is not None:
            self.do("oload %d" % obj)


class Exercise:
    """The jobs to run: picks a mob and objects from the catalog, and gives each worker its own sandbox room. Raises
    PlayError if there are fewer empty rooms than workers.
    """

    def __init__(self, game: Game, players: list[ExPlayer]) -> None:
        self.game = game
        cat = game.cat
        empty = cat["empty_rooms"]
        if len(empty) < len(players):
            raise PlayError("%s: only %d empty rooms for %d sandboxes" % (game.name, len(empty), len(players)))
        step = max(1, len(empty) // len(players))
        self.workers = [Worker(game, p, empty[i * step], i) for i, p in enumerate(players)]
        mobs = [m for m in cat["mobs"] if m[1].isalpha() and not m[3] and not m[4] and not m[5] and m[2] <= 10]
        self.mob = mobs[len(mobs) // 2]
        by_type: dict[str, list[Any]] = {}
        for o in cat["objs"]:
            if o[1].isalpha() and o[4] & 1 and not o[5] and o[3] <= 20:  # takeable, no extra flags
                by_type.setdefault(o[2], []).append(o)
        self.objs = {kind: rows[0] for kind, rows in by_type.items()}
        self.weapon = self.objs.get("weapon") or next(iter(self.objs.values()))
        kinds = {}
        kbk_skills = ROOT / "src" / "packs" / "kbk" / "kbk_skills.json"
        if game.name == "kbk" and kbk_skills.exists():
            kinds = {name: row["ctype"] for name, row in json.loads(kbk_skills.read_text()).items()}
        self.verb = {
            name: {"commune": "commune", "power": "call"}.get(kinds.get(name, ""), "cast") for name, _ in cat["spells"]
        }

    def obj_for(self, what: str) -> list[Any]:
        """The objects to use for a command or spell: those of the kind it needs, else the weapons."""
        kind = OBJ_FOR.get(what)
        return self.objs.get(kind, self.weapon) if kind else self.weapon

    # -- the jobs ---------------------------------------------------------------

    def command_job(self, name: str) -> Callable[[Worker], None]:
        """A job that runs the command with each of its typical arguments, in a fresh sandbox."""

        def job(w: Worker) -> None:
            obj = self.obj_for(name)
            w.reset(self.mob[0], obj[0])
            vict = w.need_victim()
            if vict:
                w.do("transfer %s" % vict)
            for arg in (ARGS_KBK.get(name) if self.game.name == "kbk" else None) or ARGS.get(name, DEFAULT_ARGS):
                line = ("%s %s" % (name, arg.format(mob=self.mob[1], obj=obj[1], vict=vict or "nobody"))).rstrip()
                reply = w.do(line)
                with self.game.lock:
                    self.game.tally.command_runs += 1
                if re.search(r"^Huh\?", reply, re.M) and name not in self.game.tally.huh:
                    with self.game.lock:
                        self.game.tally.huh[name] = line
            for line in AFTER.get(name, ()):
                w.do(line.format(obj=obj[1]))

        return job

    def spell_job(self, name: str, target: int) -> Callable[[Worker], None]:
        """A job that casts the spell at a mob, at self, with no target, and at an object if it takes one."""

        def job(w: Worker) -> None:
            obj = self.obj_for(name)
            w.reset(self.mob[0], obj[0])
            verb = self.verb[name]
            # At a mob first, a new one each time: a spell on the room kills it.
            lines = ["%s '%s' %s" % (verb, name, self.mob[1]), "%s '%s' self" % (verb, name), "%s '%s'" % (verb, name)]
            if target in OBJ_TARGETS or name in OBJ_SPELLS_TOO:
                lines.append("%s '%s' %s" % (verb, name, obj[1]))
            for i, line in enumerate(lines):
                w.do("restore self")
                if i:
                    w.do("mload %d" % self.mob[0])
                w.sync()  # a fight's rounds bring prompts of their own
                reply = w.do(line)
                if i == 1 and re.search(r"You don't know any|You can't call that", reply):
                    with self.game.lock:
                        self.game.tally.unknown.append(line)
                with self.game.lock:
                    self.game.tally.casts += 1

        return job

    def rooms_job(self, vnums: list[int]) -> Callable[[Worker], None]:
        """A job that goes to each room and looks, then goes back to the sandbox."""

        def job(w: Worker) -> None:
            for i, vnum in enumerate(vnums):
                if i % 20 == 0:
                    w.sync()
                w.do("goto %d" % vnum)
                w.do("look")
            w.do("goto %d" % w.sandbox)

        return job

    def mobs_job(self, rows: list[Any]) -> Callable[[Worker], None]:
        """A job that loads each mob in the sandbox, looks at it, and purges it."""

        def job(w: Worker) -> None:
            for i, (vnum, word, *_) in enumerate(rows):
                if i % 10 == 0:
                    w.sync()
                w.do("goto %d" % w.sandbox)
                w.do("mload %d" % vnum)
                if word:
                    w.do("look %s" % word)
                w.do("purge")

        return job

    def objs_job(self, rows: list[Any]) -> Callable[[Worker], None]:
        """A job that loads each object in the sandbox, looks at it, drops it and purges it."""

        def job(w: Worker) -> None:
            for i, (vnum, word, *_) in enumerate(rows):
                if i % 10 == 0:
                    w.sync()
                w.do("goto %d" % w.sandbox)
                w.do("oload %d" % vnum)
                if word:
                    w.do("look %s" % word)
                w.do("drop all")
                w.do("purge")
            w.do("restore self")

        return job

    def jobs(self) -> list[Callable[[Worker], None]]:
        """All jobs for the parts chosen: commands (not skipped or final), spells, and rooms, mobs and objects in
        chunks.
        """
        game, cat, tally = self.game, self.game.cat, self.game.tally
        lim = game.limit or None
        jobs: list[Callable[[Worker], None]] = []
        if "commands" in game.parts:
            for name in cat["commands"][:lim]:
                if name in SKIPS:
                    tally.skipped[name] = SKIPS[name]
                elif name in FINAL or name in SERIAL:
                    continue
                else:
                    tally.commands += 1
                    jobs.append(self.command_job(name))
        if "spells" in game.parts:
            for name, target in cat["spells"][:lim]:
                tally.spells += 1
                jobs.append(self.spell_job(name, target))
        chunk = 60
        if "rooms" in game.parts:
            rooms = cat["rooms"][:lim]
            tally.rooms = len(rooms)
            jobs += [self.rooms_job(rooms[i : i + chunk]) for i in range(0, len(rooms), chunk)]
        if "mobs" in game.parts:
            mobs = cat["mobs"][:lim]
            tally.mobs = len(mobs)
            jobs += [self.mobs_job(mobs[i : i + chunk // 2]) for i in range(0, len(mobs), chunk // 2)]
        if "objects" in game.parts:
            objs = cat["objs"][:lim]
            tally.objects = len(objs)
            jobs += [self.objs_job(objs[i : i + chunk // 2]) for i in range(0, len(objs), chunk // 2)]
        return jobs

    def run(self) -> None:
        """Run all jobs on one thread per worker, until none are left. A worker that drops is logged in again, and
        stops if that fails too.
        """
        work: queue.Queue[Callable[[Worker], None]] = queue.Queue()
        for job in self.jobs():
            work.put(job)
        total = work.qsize()
        started = time.monotonic()

        def loop(w: Worker) -> None:
            while True:
                try:
                    job = work.get_nowait()
                except queue.Empty:
                    return
                try:
                    job(w)
                except (PlayError, DroppedError, NoPromptError) as exc:
                    self.game.note("drop", w.p, "(a job)", str(exc))
                    try:
                        w.relog()
                    except PlayError as again:
                        self.game.note("drop", w.p, "(logging in again)", "%s stops: %s" % (w.name, again))
                        return
                left = work.qsize()
                if left % 25 == 0:
                    print(
                        "  %s: %d of %d jobs left (%.0f s)" % (self.game.name, left, total, time.monotonic() - started),
                        flush=True,
                    )

        threads = [threading.Thread(target=loop, args=(w,), daemon=True) for w in self.workers]
        for t in threads:
            t.start()
        for t in threads:
            t.join()

    # -- the final phase --------------------------------------------------------

    def final(self) -> None:
        """The commands that change the whole game or end a session or the
        server, one at a time."""
        game, tally = self.game, self.game.tally
        w = self.workers[0]
        w.reset(self.mob[0], self.weapon[0])
        cat_commands = set(game.cat["commands"])
        for name, lines in (
            ("wizlock", ("wizlock", "wizlock")),
            ("newlock", ("newlock", "newlock")),
            ("reload", ("reload", "reload 5", "reload %s" % self.mob[1], "reload core")),
            ("tableload", ("tableload",)),
        ):
            if name not in cat_commands:
                continue
            tally.commands += 1
            for line in lines:
                w.do(line, timeout=120)
                tally.command_runs += 1
            w.do("look")
        # quit: a mortal leaves, and comes back. (An immortal here may not:
        # it carries what oload gave it, and KBK keeps one with a cabal's
        # item in the game.)
        quitter = game.create("quitter", "Quitterq")
        quitter.run("recall")  # KBK lets a mortal quit only where the law holds (act_comm.c do_quit)
        quitter.send("quit")
        try:
            quitter.wait_for(r"Alas, all good things|Farewell", what="the quit message")
        except PlayError as exc:
            game.note("drop", quitter, "quit", str(exc))
        quitter.settle(0.5)
        quitter.close()
        tally.commands += 1
        tally.command_runs += 1
        game.check(w.p, "quit")
        back = game.login("quitter-again", "Quitterq")
        back.run("look")
        back.send("quit")
        back.wait_for(r"Alas, all good things|Farewell", what="the quit message")
        back.settle(0.5)
        back.close()
        # delete: a mortal deletes itself (two 'delete's), and its name is free.
        doomed = game.create("doomed", "Doomedone")
        doomed.run("delete")
        doomed.send("delete")
        try:
            doomed.wait_for(r"Deletion confirmed|deleted|Alas", what="the deletion")
        except PlayError as exc:
            game.note("drop", doomed, "delete", str(exc))
        doomed.settle(0.5)
        doomed.close()
        tally.commands += 1
        tally.command_runs += 2
        game.check(w.p, "delete")
        assert game.server is not None
        again = ExPlayer(game.server, "doomed-again", game.verbose)
        again.wait_for(r"By what name do you wish to be known\?")
        again.send("Doomedone")
        try:
            again.wait_for(r"Did I get that right", what="a new name (the deleted one is free)")
        except PlayError as exc:
            game.note("delete", again, "Doomedone", str(exc))
        again.settle(0.5)  # a socket closed with unread input resets the server's end
        again.close()


# -- the whole run of a game -----------------------------------------------------


def git_status() -> str:
    """The output of `git status --porcelain` in the repo, to see if the run changed it."""
    return subprocess.run(["git", "status", "--porcelain"], cwd=ROOT, capture_output=True, text=True).stdout


def end_server(game: Game, p: ExPlayer, line: str) -> None:
    """``line`` (reboot or shutdown) ends the server: it must exit cleanly."""
    server = game.server
    assert server is not None
    server.ending = True
    p.send(line)
    try:
        server.proc.wait(timeout=60)
    except subprocess.TimeoutExpired:
        game.note("prompt", p, line, "the server did not exit in 60 s")
        server.stop()
    if server.proc.returncode != 0:
        game.note("log", p, line, "the server exited with code %s" % server.proc.returncode)
    game.check(p, line)
    p.close()
    game.tally.commands += 1
    game.tally.command_runs += 1


def run_game(name: str, args: argparse.Namespace) -> Game:
    """Boot and exercise one game: the jobs, then the final phase, reboot and shutdown. Gives the Game. A repo change
    is a problem.
    """
    work = Path(tempfile.mkdtemp(prefix="exercise-%s-" % name))
    game = Game(name, work, args.workers, set(args.only.split(",")), args.limit, args.verbose)
    before = git_status()
    started = time.monotonic()
    child = game.catalog()
    try:
        game.server = ExServer(name, PACKS[name], work)
        if child.wait(timeout=600):
            raise PlayError(
                "%s: the catalog failed:\n%s" % (name, (work / "catalog" / "catalog.err").read_text()[-3000:])
            )
        game.cat = json.loads(game.cat_path.read_text())
        print(
            "%s: booted in %.1f s; %d commands, %d spells, %d rooms, %d mobs, %d objects"
            % (
                name,
                game.server.boot_seconds,
                len(game.cat["commands"]),
                len(game.cat["spells"]),
                len(game.cat["rooms"]),
                len(game.cat["mobs"]),
                len(game.cat["objs"]),
            ),
            flush=True,
        )
        players = game.immortals()
        exercise = Exercise(game, players)
        exercise.run()
        if "final" in game.parts:
            exercise.final()
            # reboot ends this server; a second boot of the same folder ends with shutdown.
            # The server closes every other connection itself: a client that
            # closes one with unread input resets it, and the log says so.
            boss = exercise.workers[0].p
            end_server(game, boss, "reboot")
            for w in exercise.workers:
                for p in (w.p, w.victim):
                    if p is not None and p.sock.fileno() != -1:
                        p.settle(0.2)
                        p.close()
            (work / "server.log").rename(work / "server-1.log")
            game.server = ExServer(name, PACKS[name], work)
            boss = game.login("boss-again", game.names[0])
            boss.run("look")
            end_server(game, boss, "shutdown")
        else:
            for name_ in FINAL:
                game.tally.skipped[name_] = "the final phase did not run (--only)"
    except PlayError as exc:
        game.problems.append(Problem("drop", "-", "(setup)", str(exc)))
    finally:
        if game.server is not None:
            game.server.stop()
    if git_status() != before:
        game.problems.append(Problem("repo", "-", "-", "the repo changed:\n%s" % git_status()))
    game.seconds = time.monotonic() - started
    if args.keep or game.problems:
        print("%s: transcripts and logs kept in %s" % (name, work))
    else:
        shutil.rmtree(work, ignore_errors=True)
    return game


def report(game: Game) -> str:
    """The text report of a game: pass or fail, the counts, the skipped and the problems."""
    t = game.tally
    out = [
        "== %s: %s in %.0f s"
        % (game.name, "PASS" if not game.problems else "FAIL (%d problems)" % len(game.problems), game.seconds),
        "   commands: %d (%d runs), spells: %d (%d casts), rooms: %d, mobs: %d, objects: %d"
        % (t.commands, t.command_runs, t.spells, t.casts, t.rooms, t.mobs, t.objects),
    ]
    for name, why in sorted(t.skipped.items()):
        out.append("   skipped %s: %s" % (name, why))
    for line in t.unknown:
        out.append("   not cast: %r" % line)
    for name, line in sorted(t.huh.items()):
        out.append("   Huh? from %r" % line)
    seen: set[str] = set()
    for problem in game.problems:
        key = problem.kind + re.sub(r"^\S+ \S+ ", "", problem.detail.splitlines()[0] if problem.detail else "")
        tail = problem.detail.strip().splitlines()
        sig = key + (tail[-2] if len(tail) > 1 else "")
        if sig in seen:
            continue
        seen.add(sig)
        out.append(
            "-- %s by %s after %r\n%s\n--- what it saw last ---\n%s"
            % (problem.kind, problem.worker, problem.command, problem.detail, problem.seen[-800:])
        )
    return "\n".join(out)


def main(argv: list[str] | None = None) -> int:
    """Command line: exercise the games named (all by default) and print a report of each. Gives 0 if no game had a
    problem, else 1.
    """
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("games", nargs="*", help="the games: %s (default: both)" % ", ".join(GAMES))
    parser.add_argument("--workers", type=int, default=8, help="immortals that share the work")
    parser.add_argument("--only", default=",".join(PARTS), help="the parts to run: %s" % ",".join(PARTS))
    parser.add_argument("--limit", type=int, default=0, help="at most this many of each kind (a quick run)")
    parser.add_argument("--keep", action="store_true", help="keep the temporary folders")
    parser.add_argument("--verbose", action="store_true", help="print what the immortals see")
    args = parser.parse_args(argv)
    names = args.games or list(GAMES)
    unknown = [n for n in names if n not in GAMES]
    if unknown:
        parser.error("no game named %s" % ", ".join(unknown))
    games = [run_game(n, args) for n in names]
    for game in games:
        print(report(game))
    return 0 if all(not game.problems for game in games) else 1


if __name__ == "__main__":
    sys.exit(main())
