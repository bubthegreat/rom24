"""Play each game for real: boot a server, connect over telnet, and play.

    uv run --no-sync python tools/play_check.py [stock] [kbk] [newpack]
        [--idle-ticks N] [--keep] [--verbose]

Each game gets a server of its own, started as the owner starts one
(``python -m rom24.pyom``, the ``rom24`` script), on a free port, with its
world, player, system, doc and home folders in a new temporary folder. It never
touches the repo's src/data. One or more players connect with a plain telnet
client and play a scripted session: creation, looking around, gear, a shop, a
fight to the death, spells, the guild, rest and sleep, talk, save, quit and a
second login. Then a player stays in the game for a few ticks (``--idle-ticks``,
a minute each) so the ticks, the area resets and the mobs' moves run.

A session fails loudly, with the end of its transcript, on:

- a traceback, or an ERROR or CRITICAL line, in the server's log (the load
  report's "no code uses it yet", ``rom24.loading.missing``, is the port's
  status, not a failure);
- "Huh?" for a command that should exist;
- a prompt that does not come back (a hung game), or an expected reply that
  does not come.

The games:

- ``stock``: PYROM_PACKS=core, stock ROM 2.4.
- ``kbk``: PYROM_PACKS=kbk, the KBK pack (src/packs/kbk), with a second
  player in the game at the same time.
- ``newpack``: a pack made by ``tools/new_pack.py mygame --world --into <tmp>``
  and found with PYROM_EXTRA_PACKS_DIRS.

Transcripts and server logs go to the game's temporary folder; ``--keep``
keeps it (it is printed). The exit status is 0 only when every game passed.
"""

from __future__ import annotations

import argparse
import json
import os
import re
import select
import shutil
import socket
import subprocess
import sys
import tempfile
import time
from collections.abc import Callable
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from tools.difftest.normalize import IacFilter, strip_ansi  # noqa: E402  (after the path)

PROMPT_RE = re.compile(r"<-?\d+hp -?\d+m -?\d+mv> ")
PAGER_RE = re.compile(r"\[Hit Return to [Cc]ontinue\]\s*$")
TICK_SECONDS = 60  # merc PULSE_TICK: 60 seconds of PULSE_PER_SECOND 4
# The load report names, at ERROR, each thing a pack names that no code has
# yet (rom24.loading.missing). That is the port's status, not a fault.
LOG_ALLOWED = ("[rom24.loading.missing:",)
LOG_BAD_RE = re.compile(r"^\S+ \S+ \S+ (ERROR|CRITICAL) |Traceback \(most recent call last\)")


class PlayError(Exception):
    """A session failed: what went wrong, and the end of what the player saw."""


def free_port() -> int:
    """A TCP port on 127.0.0.1 that was free a moment ago: the socket is closed before it returns."""
    with socket.socket() as sock:
        sock.bind(("127.0.0.1", 0))
        return int(sock.getsockname()[1])


class Server:
    """One game server in a folder of its own."""

    def __init__(self, name: str, packs: str, work: Path, extra_packs_dirs: str = "") -> None:
        self.name = name
        self.work = work
        self.port = free_port()
        self.log_path = work / "server.log"
        dirs = {key: work / key for key in ("players", "system", "world", "docs", "home", "cwd")}
        for path in dirs.values():
            path.mkdir(parents=True, exist_ok=True)
        # The first character made in an empty player folder becomes the
        # implementor (nanny.con_read_motd). A player here plays as a mortal.
        (dirs["players"] / ".play_check").write_text("Kept so the first-player promotion never fires.\n")
        env = {k: v for k, v in os.environ.items() if not k.startswith(("PYROM_", "ROM24_"))}
        env.update(
            PYROM_PACKS=packs,
            PYROM_PORT=str(self.port),
            PYROM_PLAYER_DIR=str(dirs["players"]),
            PYROM_SYSTEM_DIR=str(dirs["system"]),
            PYROM_WORLD_DIR=str(dirs["world"]),
            PYROM_DOC_DIR=str(dirs["docs"]),
            HOME=str(dirs["home"]),  # the log files (~/.rom24) and ~/rom24
        )
        if extra_packs_dirs:
            env["PYROM_EXTRA_PACKS_DIRS"] = extra_packs_dirs
        self.started = time.monotonic()
        with open(self.log_path, "wb") as log:
            self.proc = subprocess.Popen(
                [sys.executable, "-m", "rom24.pyom"],
                cwd=dirs["cwd"],
                env=env,
                stdin=subprocess.DEVNULL,
                stdout=log,
                stderr=subprocess.STDOUT,
            )
        self._wait_ready()
        self.boot_seconds = time.monotonic() - self.started

    def _wait_ready(self) -> None:
        deadline = time.monotonic() + 180
        while time.monotonic() < deadline:
            if self.proc.poll() is not None:
                raise PlayError("%s: the server exited during boot:\n%s" % (self.name, self.log_tail()))
            if "ready to rock on port" in self.log():
                return
            time.sleep(0.2)
        raise PlayError("%s: the server did not boot in 180 s:\n%s" % (self.name, self.log_tail()))

    def log(self) -> str:
        """The whole server log as text."""
        return self.log_path.read_text(encoding="utf-8", errors="replace")

    def log_tail(self, lines: int = 40) -> str:
        """The last `lines` lines of the log."""
        return "\n".join(self.log().splitlines()[-lines:])

    def log_problems(self) -> list[str]:
        """Each bad line of the log, with the traceback that follows it."""
        problems: list[str] = []
        lines = self.log().splitlines()
        for i, line in enumerate(lines):
            if LOG_BAD_RE.search(line) and not any(allowed in line for allowed in LOG_ALLOWED):
                problems.append("\n".join(lines[i : i + 30]) if "Traceback" in line else line)
        return problems

    def check_log(self) -> None:
        """Fail with PlayError if the log has a problem line or the server process has died."""
        problems = self.log_problems()
        if problems:
            raise PlayError(
                "%s: the server log has %d problem(s):\n%s" % (self.name, len(problems), "\n".join(problems[:5]))
            )
        if self.proc.poll() is not None:
            raise PlayError("%s: the server died (code %s):\n%s" % (self.name, self.proc.returncode, self.log_tail()))

    def stop(self) -> None:
        """Stop the server: terminate it, and kill it if it has not ended in 30 seconds."""
        if self.proc.poll() is None:
            self.proc.terminate()
            try:
                self.proc.wait(timeout=30)
            except subprocess.TimeoutExpired:
                self.proc.kill()
                self.proc.wait()


class Player:
    """A telnet player: it sends lines and reads until the reply it expects."""

    def __init__(self, server: Server, label: str, verbose: bool = False) -> None:
        self.server = server
        self.label = label
        self.verbose = verbose
        self.sock = socket.create_connection(("127.0.0.1", server.port), timeout=10)
        self.sock.setblocking(False)
        self.filter = IacFilter()
        self.text = ""  # all the player has seen
        self.mark = 0  # where the reply to the last line starts in text
        self.paged = 0  # where text ended when a "Hit Return" was last answered
        self.closed = False
        self.transcript = open(server.work / ("transcript-%s.txt" % label), "w", encoding="utf-8")  # noqa: SIM115

    # -- reading -------------------------------------------------------------

    def pump(self, wait: float) -> bool:
        """Read what has come, waiting up to ``wait`` seconds for it."""
        if self.closed:
            return False
        ready, _, _ = select.select([self.sock], [], [], wait)
        if not ready:
            return False
        try:
            data = self.sock.recv(65536)
        except (BlockingIOError, InterruptedError):
            return False
        except OSError:
            data = b""
        if not data:
            self.closed = True
            return False
        got = strip_ansi(self.filter.feed(data).decode("latin-1")).replace("\r", "")
        self.text += got
        self.transcript.write(got)
        self.transcript.flush()
        if self.verbose:
            sys.stdout.write(got)
        self.server.check_log()
        return True

    @property
    def reply(self) -> str:
        """What came since the last line was sent."""
        return self.text[self.mark :]

    def fail(self, why: str) -> PlayError:
        """Make a PlayError that names the server and player and shows the last 2500 characters this player saw."""
        tail = self.text[-2500:]
        return PlayError(
            "%s/%s: %s\n--- what %s saw last ---\n%s" % (self.server.name, self.label, why, self.label, tail)
        )

    def wait_for(self, pattern: str, timeout: float = 15.0, what: str = "") -> re.Match[str]:
        """Read until ``pattern`` is in the reply. A "Hit Return" prompt that
        ``pattern`` does not ask for is answered."""
        regex = re.compile(pattern, re.S)
        deadline = time.monotonic() + timeout
        while True:
            match = regex.search(self.reply)
            if match:
                return match
            self._page()
            if self.closed:
                raise self.fail("the connection closed while waiting for %s" % (what or repr(pattern)))
            if time.monotonic() > deadline:
                raise self.fail("no %s in %.0f s (a hung prompt?)" % (what or repr(pattern), timeout))
            self.pump(0.1)

    def settle(self, quiet: float = 0.4) -> None:
        """Read until nothing more comes for ``quiet`` seconds."""
        while self.pump(quiet):
            pass

    def _page(self) -> None:
        """Answer a "Hit Return" that has come since the last one answered."""
        if PAGER_RE.search(self.text, max(self.paged, self.mark)):
            self.paged = len(self.text)
            self._send_raw("")

    # -- writing -------------------------------------------------------------

    def _send_raw(self, line: str) -> None:
        self.transcript.write("%s\n" % line if line else "\n")
        self.sock.setblocking(True)
        try:
            self.sock.sendall(line.encode("latin-1") + b"\n")
        except OSError:
            self.closed = True
        finally:
            self.sock.setblocking(False)

    def send(self, line: str) -> None:
        """Send one line to the game and mark where its reply starts."""
        self.transcript.write("\n>>> %s\n" % line)
        self.mark = len(self.text)
        self._send_raw(line)

    def answer(self, line: str, expect: str, timeout: float = 15.0) -> str:
        """A creation step: send ``line``, wait for the next question."""
        self.send(line)
        self.wait_for(expect, timeout, what="%r after %r" % (expect, line))
        return self.reply

    def cmd(self, line: str, expect: str | None = None, timeout: float = 15.0, huh_ok: bool = False) -> str:
        """A game command: send it, wait for ``expect`` (if given) and a
        prompt after it, and fail on "Huh?"."""
        self.send(line)
        start = 0
        if expect is not None:
            start = self.wait_for(expect, timeout, what="%r after %r" % (expect, line)).end()
        deadline = time.monotonic() + timeout
        while not PROMPT_RE.search(self.reply, start):
            self._page()
            if self.closed:
                raise self.fail("the connection closed after %r" % line)
            if time.monotonic() > deadline:
                raise self.fail("no prompt in %.0f s after %r (a hung prompt?)" % (timeout, line))
            self.pump(0.1)
        self.settle(0.3)
        if not huh_ok and re.search(r"^Huh\?", self.reply, re.M):
            raise self.fail("%r: Huh? (the command is missing)" % line)
        return self.reply

    def fight(self, line: str, victim_dies: bool | None = True, timeout: float = 180.0) -> str:
        """Start a fight with ``line`` and read to its end: the victim's
        death, or (``victim_dies`` False) the player's, or (None) either."""
        self.send(line)
        end = {True: r"is DEAD!", False: r"You have been KILLED!!", None: r".*"}[victim_dies]
        match = self.wait_for(r"is DEAD!|You have been KILLED!!", timeout, what="the end of the fight (%s)" % end)
        if not re.fullmatch(end, match.group(0)):
            raise self.fail("the fight ended the wrong way: %s" % match.group(0))
        self.settle(1.0)
        return self.reply

    def close(self) -> None:
        """Close the transcript and the socket."""
        self.transcript.close()
        try:
            self.sock.close()
        except OSError:
            pass


def idle(server: Server, player: Player, ticks: int, until: str | None = None, limit: int = 0) -> None:
    """Keep ``player`` in the game for ``ticks`` ticks; with ``until``, go
    on (to ``limit`` ticks at most) until that is seen. The log must stay
    clean and the prompt must keep coming back."""
    start = len(player.text)
    begun = time.monotonic()
    least = begun + ticks * TICK_SECONDS + 5
    most = begun + max(ticks, limit) * TICK_SECONDS + 5

    def seen() -> bool:
        return until is None or re.search(until, player.text[start:]) is not None

    while time.monotonic() < most and not (time.monotonic() >= least and seen()):
        player.cmd("time", expect=r"o'clock")
        stop = min(most, time.monotonic() + 20)
        while time.monotonic() < stop and not (time.monotonic() >= least and seen()):
            player.pump(0.5)
    server.check_log()
    if not seen():
        raise player.fail("no %r in %d ticks" % (until, max(ticks, limit)))


# -- the games -----------------------------------------------------------------


def log_in(server: Server, name: str, password: str, label: str, verbose: bool) -> Player:
    """A second login of a character that exists: name, password, the
    pages of the message of the day, the first prompt."""
    p = Player(server, label, verbose)
    p.wait_for(r"By what name do you wish to be known\?", what="the name question")
    p.answer(name, r"Password:")
    p.answer(password, PROMPT_RE.pattern)
    p.settle()
    return p


def create_stock(p: Player, name: str, password: str) -> None:
    """Stock creation (comm.c nanny), every step, with customization."""
    p.wait_for(r"By what name do you wish to be known\?", what="the name question")
    p.answer(name, r"Did I get that right, %s \(Y/N\)\?" % name)
    p.answer("y", r"Give me a password for %s:" % name)
    p.answer(password, r"Please retype password:")
    p.answer(password, r"What is your race \(help for more information\)\?")
    p.answer("help", r"What is your race")  # the race help, then the question again
    p.answer("human", r"What is your sex \(M/F\)\?")
    p.answer("m", r"Select a class \[mage cleric thief warrior\]:")
    p.answer("cleric", r"Which alignment \(G/N/E\)\?")
    p.answer("g", r"Customize \(Y/N\)\?")
    p.answer("y", r"Choice \(add,drop,list,help\)\?")
    p.answer("list", r"Choice \(add,drop,list,help\)\?")
    p.answer("add lore", r"lore skill added")
    p.answer("drop lore", r"Skill dropped")
    p.answer("add cleric default", r"cleric default group added")  # 40 points, the least to take
    p.answer("add harmful", r"harmful group added")
    p.answer("done", r"Your choice\?")  # the weapon
    p.answer("mace", r"Hit Return to continue")
    p.send("")
    p.wait_for(PROMPT_RE.pattern, what="the first prompt")
    p.settle()


COMPASS = {"north": "south", "east": "west", "south": "north", "west": "east", "up": "down", "down": "up"}
NO_WANDER = {"no_mob", "private", "imp_only", "nowhere"}


def streets(rooms: list[dict[str, Any]]) -> dict[int, dict[str, int]]:
    """The ways a wandering mob may take between ``rooms`` (an area's
    rooms.json): with no door, to a room a mob may enter, and with an open
    way back."""
    walkable = {room["vnum"]: room for room in rooms if not NO_WANDER & set(room.get("room_flags") or ())}

    def way(vnum: int, direction: str) -> int | None:
        pexit = (walkable[vnum].get("exits") or {}).get(direction)
        to = pexit.get("to") if pexit and not pexit.get("flags") else None
        return to if isinstance(to, int) and to in walkable else None

    found: dict[int, dict[str, int]] = {}
    for vnum in walkable:
        for direction, back in COMPASS.items():
            to = way(vnum, direction)
            if to is not None and way(to, back) == vnum:
                found.setdefault(vnum, {})[direction] = to
    return found


def tour(ways: dict[int, dict[str, int]], start: int) -> list[tuple[str, int]]:
    """Steps (direction, room) that see every room ``ways`` reaches from
    ``start`` and end there: a depth-first walk that goes back the way it
    came."""
    steps: list[tuple[str, int]] = []
    seen = {start}

    def visit(vnum: int) -> None:
        for direction, to in ways.get(vnum, {}).items():
            if to not in seen:
                seen.add(to)
                steps.append((direction, to))
                visit(to)
                steps.append((COMPASS[direction], vnum))

    visit(start)
    return steps


ENFORCER = re.compile(r"Enforcer")


def enforcer_ways(rooms: list[dict[str, Any]]) -> dict[int, dict[str, int]]:
    """Midgaard's streets, and the temple (3001) he resets in, with its altar
    (3054). No mob may walk into the temple, so he can only leave it; and once
    at the altar, whose one way out is the temple, he is there for good."""
    ways = streets(rooms)
    ways[3001] = {"north": 3054, "south": 3005}
    ways[3054] = {"south": 3001}
    ways.setdefault(3005, {})["north"] = 3001
    return ways


def hunt_the_enforcer(a: Player, deadline: float, start: int) -> int:
    """Find KBK's Enforcer and open the fight with an iceball. He wanders,
    so walk his ways from ``start``, where the player is, until he is in
    sight. The iceball hits all in the room, him too, and he fights back.
    Gives back the room they meet in. One of the rooms is dark (3129), and
    the player has no light by now."""
    rooms = json.loads((ROOT / "src/packs/kbk/areas/midgaard/rooms.json").read_text(encoding="utf-8"))
    names = {room["vnum"]: room["name"] for room in rooms}
    steps = tour(enforcer_ways(rooms), start)
    a.cmd("look", expect=re.escape(names[start]) + "|It is pitch black")
    while time.monotonic() < deadline:
        for direction, vnum in [("", start), *steps]:
            if direction:
                a.cmd(direction, expect=re.escape(names[vnum]) + "|It is pitch black")
            if not ENFORCER.search(a.reply):
                continue
            for _ in range(5):
                a.cmd(
                    "cast iceball",
                    expect=r"You conjure a shattering iceball into the room!|You lost your concentration",
                )
                if "iceball into the room" in a.reply:
                    return vnum
            raise a.fail("five casts of iceball, and none came off")
    raise a.fail("no Enforcer seen in Midgaard's streets in time")


def die_at_the_enforcers_hands(a: Player, deadline: float) -> None:
    """Fight the Enforcer until he kills the player. His stun ends the fight
    and leaves the player asleep (KBK extra.c do_stun: stop_fighting,
    POS_SLEEPING), so after it the player wakes and attacks again, and hunts
    him again if he has walked on."""
    at = hunt_the_enforcer(a, deadline, 3001)
    while time.monotonic() < deadline:
        try:
            a.wait_for(r"You have been KILLED!!", 20, what="the player's death")
        except PlayError:
            pass
        else:
            a.settle(1.0)
            return
        if re.search(r"Enforcer is DEAD!", a.reply):
            raise a.fail("the player killed the Enforcer")
        a.cmd("kill enforcer")
        if "In your dreams" in a.reply:  # the stun leaves the player asleep (POS_SLEEPING)
            a.cmd("wake")
            continue
        if "They aren't here" in a.reply:
            at = hunt_the_enforcer(a, deadline, at)
    raise a.fail("no death at the Enforcer's hands in time")


def walk(p: Player, steps: str) -> None:
    """Walk ``steps``: "north:Room name,east:Other room", each room checked."""
    for step in steps.split(","):
        direction, room = step.split(":", 1)
        p.cmd(direction, expect=re.escape(room))


def play_stock(server: Server, idle_ticks: int, verbose: bool) -> None:
    """Play stock ROM as a new mortal named Zorbo: make the character, run a list of commands and check each answer,
    then stay idle for `idle_ticks` ticks."""
    p = Player(server, "Zorbo", verbose)
    try:
        create_stock(p, "Zorbo", "secret1")
        p.cmd("look", expect=r"Entrance to Mud School")
        p.cmd("score", expect=r"You are Zorbo")
        p.cmd("inventory", expect=r"You are carrying:")
        p.cmd("equipment", expect=r"You are using:")
        p.cmd("remove mace", expect=r"You stop using a sub issue mace")
        p.cmd("wield mace", expect=r"You wield a sub issue mace")
        p.cmd("remove vest", expect=r"You stop using a sub issue vest")
        p.cmd("wear vest", expect=r"You wear a sub issue vest on your torso")
        # The school's trainer and guild, then down to the cages.
        walk(p, "north:A Room in Mud School,west:Furey's Training Room")
        p.cmd("train", expect=r"You have \d+ training sessions")
        p.cmd("train hp", expect=r"Your durability increases!")
        p.cmd("train hp", expect=r"Your durability increases!")
        p.cmd("train con", expect=r"Your constitution increases!")
        walk(p, "east:A Room in Mud School,east:Zump's Guild Room")
        p.cmd("practice", expect=r"You have \d+ practice sessions left")
        p.cmd("practice cure light", expect=r"You practice cure light")
        walk(
            p,
            "west:A Room in Mud School,north:A Room in Mud School,west:The Center Room,"
            "north:A Room in Mud School,north:A Room in Mud School,west:A Room in Mud School,"
            "down:The Cage Room,east:A Cage",
        )
        out = p.fight("kill monster")
        if "The monster is DEAD!" not in out:
            raise p.fail("the monster did not die")
        p.cmd("look in corpse", expect=r"corpse of the monster holds:")
        # Stock leaves a mob's silver out of its corpse when it has no gold
        # (fight.c make_corpse 1440), so the cloaks are the loot.
        p.cmd("get all corpse", expect=r"You get a sub issue cloak from the corpse of the monster")
        p.cmd("cast 'cure light'", expect=r"You feel better!|You lost your concentration")
        p.cmd("rest", expect=r"You (sit down and )?rest")
        p.cmd("sleep", expect=r"You go to sleep")
        p.cmd("wake", expect=r"You wake and stand up")
        # Recall to the temple, and shop in Midgaard.
        p.cmd("recall", expect=r"The Temple Of Mota")
        walk(p, "south:The Temple Square,south:Market Square,west:Main Street,south:The Armoury")
        p.cmd("list", expect=r"\[Lv Price Qty\] Item")
        p.cmd("value cloak", expect=r"I'll give you \d+ silver and \d+ gold coins for a sub issue cloak")
        p.cmd("sell cloak", expect=r"You sell a sub issue cloak for \d+ silver")
        walk(p, "north:Main Street,north:The Bakery")
        p.cmd("list", expect=r"a blueberry danish")
        p.cmd("buy danish", expect=r"You buy a blueberry danish for \d+ silver")
        walk(p, "south:Main Street,east:Market Square,east:The Main Street,north:The General Store")
        p.cmd("list", expect=r"a torch")
        p.cmd("value danish", expect=r"I'll give you \d+ silver and \d+ gold coins for a blueberry danish")
        p.cmd("sell danish", expect=r"You sell a blueberry danish for \d+ silver")
        p.cmd("say hello shop", expect=r"You say 'hello shop'")
        p.cmd("tell zorbo hi", expect=r"Zorbo tells you|You tell")
        p.cmd("gossip hi everyone", expect=r"You gossip 'hi everyone'")
        p.cmd("save", expect=r"Saving")
        p.send("quit")
        p.wait_for(r"Alas, all good things must come to an end\.", what="the quit message")
        p.close()

        p = log_in(server, "Zorbo", "secret1", "Zorbo-again", verbose)
        p.cmd("look", expect=r"The General Store")
        p.cmd("score", expect=r"You are Zorbo")
        p.cmd("inventory", expect=r"You are carrying:")
        idle(server, p, idle_ticks)
        p.send("quit")
        p.wait_for(r"Alas, all good things must come to an end\.")
    finally:
        p.close()
    server.check_log()


def create_kbk(p: Player, name: str, password: str, race: str, klass: str, align: str | None, join: bool = True) -> str:
    """KBK's creation (KBK comm.c nanny; the pack's hooks/creation.py): the
    race, sex, class, stats, alignment, ethos, cabal and hometown. Takes the
    first cabal offered if ``join``; gives its short name ("" for none)."""
    p.wait_for(r"By what name do you wish to be known\? ", what="the name question (KBK's login screen)")
    p.answer(name, r"Did I get that right, %s \(Y/N\)\?" % name)
    p.answer("y", r"Give me a password for %s:" % name)
    p.answer(password, r"Please retype password:")
    p.answer(password, r"What is your race \(type 'help' for more information\)\?")
    # The race help goes through the pager; the question comes after its
    # first page (KBK comm.c: do_help pages, the question is written at once).
    p.answer("help", r"Hit Return to continue")
    p.send("")
    p.settle()
    p.answer(race, r"What is your sex \(M/F\)\?")
    p.answer("m", r"Choose your class \(type 'help' for more infomation\):")
    p.answer("help", r"Choose your class \(type 'help' for more information\):")
    p.answer(klass, r"Which alignment \([GNE/]+\)\?|Which ethos \(L/N/C\)\?")
    if align is not None:
        if "Your stats are Str: " not in p.text:
            raise p.fail("creation showed no stats")
        p.answer(align, r"Which ethos \(L/N/C\)\?")
    p.answer("n", r"Which cabal do you wish to join\?")
    offered = [str(m.group(1)) for m in re.finditer(r"^.{32}(\w+)\s+(?:Any|G|N|E|G/N|N/E|G/E)\s", p.reply, re.M)]
    cabal = offered[0] if offered and join else ""
    p.answer(cabal or "none", r"Which hometown will you begin in\?")
    p.answer("midgaard", PROMPT_RE.pattern, timeout=30)
    p.settle()
    if "Entrance to Mud School" not in p.reply:
        raise p.fail("a new character did not start in the mud school")
    return cabal


# The arena under KBK's mud school, from its north wall, each square once,
# and the creatures that walk in it (the beast may kill a new character).
ARENA = "south,west,west,south,south,east,south,west,east,east,east,north,east,north,west,north,east,north,west"
ARENA_PREY = ("snail", "lizard", "rabbit", "fox")  # the last two run when hurt


def kill_in_the_arena(p: Player) -> str:
    """From the mud school's entrance into its arena, and kill the first
    creature met there. Gives what the player saw of the fight."""
    p.cmd("open south")
    p.cmd("south", expect=r"North Wall of Arena")
    for step in ("look", *ARENA.split(",")):
        p.cmd(step)
        prey = next((name for name in ARENA_PREY if re.search(r"\b%s\b" % name, p.reply, re.I)), None)
        if prey is None:
            continue
        p.cmd("kill " + prey)
        if "They aren't here" in p.reply:
            continue
        p.wait_for(r"is DEAD!|has fled!", 300, what="the end of the fight with the %s" % prey)
        p.settle(1.0)
        if "is DEAD!" in p.reply:
            return p.reply
    raise p.fail("no creature in the arena")


def climb_from_the_arena(p: Player) -> None:
    """Up to the safe room over the arena, and up to the temple."""
    p.cmd("up", expect=r"A Safe Room")
    p.cmd("up", expect=r"The Temple Of Mota")


def almost_level(server: Server, name: str, level: int, gold: int) -> None:
    """Between two logins: give a saved player the experience that its next
    kill turns into ``level``, and gold. Each level it then gains is the
    game's doing."""
    (path,) = [found for found in (server.work / "players").rglob("player.json") if found.parent.name == name]
    held = json.loads(path.read_text(encoding="utf-8"))
    held.update(exp=1000 * level - 1, gold=gold)
    path.write_text(json.dumps(held), encoding="utf-8")


def play_kbk(server: Server, idle_ticks: int, verbose: bool) -> None:
    """Play KBK as a new mortal named Zorbo, with the same plan as play_stock: create a character, run KBK commands
    and fights and check each answer, then idle."""
    a = Player(server, "Zorbo", verbose)
    b: Player | None = None
    try:
        cabal = create_kbk(a, "Zorbo", "secret1", "human", "anti-paladin", None)
        a.cmd("look", expect=r"Entrance to Mud School")
        a.cmd("score", expect=r"Zorbo the .*Level    : 1 .*Class    : anti-paladin")
        a.cmd("worth", expect=r"1000 experience \(1000 exp to level\)")
        a.cmd("inventory", expect=r"You are carrying:")
        a.cmd("equipment", expect=r"<wielded>\s+a sub issue sword")
        a.cmd("affects", expect=r"You are not affected by anything|You are affected by")
        a.cmd("skills", expect=r"lunge")
        a.cmd("spells", expect=r"iceball")
        a.cmd("channels", expect=r"global talk")
        if cabal:
            a.cmd("cb hello cabal", expect=r"\[%s\] Zorbo: hello cabal" % cabal.upper())

        # A second player in the same game at the same time.
        b = Player(server, "Quiggle", verbose)
        create_kbk(b, "Quiggle", "secret2", "dwarf", "warrior", "n", join=False)  # a rager may not group with a caster
        a.cmd("who", expect=r"Zorbo.*Quiggle|Quiggle.*Zorbo")
        a.cmd("who group", expect=r"Players found: 2")
        a.cmd("say hello Quiggle", expect=r"You say 'hello Quiggle'")
        b.wait_for(r"Zorbo says 'hello Quiggle'", what="a say heard by the other player")
        b.cmd("tell zorbo hello there", expect=r"You tell Zorbo 'hello there'")
        a.wait_for(r"Quiggle tells you 'hello there'", what="a tell")
        a.cmd("reply thanks", expect=r"You tell Quiggle 'thanks'")
        a.cmd("globaltalk hi all", expect=r"\(GLOBAL\) Zorbo: hi all")
        b.wait_for(r"\(GLOBAL\) Zorbo: hi all", what="a global talk heard")
        b.cmd("follow zorbo", expect=r"You now follow Zorbo")
        a.cmd("group quiggle", expect=r"Quiggle joins your group")
        a.cmd("group", expect=r"Zorbo's group:")
        a.cmd("gtell onward", expect=r"You tell the group 'onward'|onward")
        b.wait_for(r"onward", what="a group tell heard")

        # The school's trainer, with Quiggle in tow, and the first kill.
        a.cmd("north", expect=r"A Room in Mud School")
        b.wait_for(r"You follow Zorbo\.", what="Quiggle following")
        a.cmd("west", expect=r"Furey's Training Room")
        a.cmd("train", expect=r"You have 3 training sessions")
        a.cmd("train hp", expect=r"Your durability increases!")
        a.cmd("practice", expect=r"You have 5 practice sessions left")
        a.cmd("practice sword", expect=r"You practice sword|You are now learned at sword")
        b.cmd("follow self", expect=r"You stop following Zorbo|You no longer follow")
        b.cmd("recall", expect=r"By the Temple Altar")
        b.cmd("save", expect=r"Saving")
        b.send("quit")
        b.wait_for(r"Alas, all good things|Farewell|quit", what="Quiggle's quit")
        b.close()
        b = None
        walk(a, "east:A Room in Mud School,south:Entrance to Mud School")
        kill_in_the_arena(a)
        if not re.search(r"You receive [1-9]\d* experience points", a.reply):
            raise a.fail("the first kill gave no experience")
        climb_from_the_arena(a)
        for _ in range(60):  # a fight keeps one in the game for a while (KBK act_comm.c do_quit: pause)
            a.send("quit")
            a.wait_for(r"Alas, all good things|Your adrenaline is gushing", what="the quit in the temple")
            if "Alas" in a.reply:
                break
            a.settle(5.0)
        a.close()

        # One more kill pays for fifty levels: each gives what a level gives.
        almost_level(server, "Zorbo", 51, 5000)
        a = log_in(server, "Zorbo", "secret1", "Zorbo-51", verbose)
        a.cmd("up", expect=r"Entrance to Mud School")
        kill_in_the_arena(a)
        gains = re.findall(r"You gain (\d+) hit points?, (\d+) mana, (\d+) move, and (\d+) practices?\.", a.reply)
        if len(gains) != 50 or not all(int(hit) > 0 for hit, *_rest in gains):
            raise a.fail("%d of 50 levels gave hit points" % len(gains))
        climb_from_the_arena(a)
        a.cmd("score", expect=r"Level    : 51 ")
        a.cmd("up", expect=r"Entrance to Mud School")  # whose weaponsmith trains those of any level
        a.cmd("practice", expect=r"You have \d+ practice sessions left")
        for skill in ("lunge", "iceball"):
            for _ in range(10):
                a.cmd(
                    "practice " + skill,
                    expect=r"You practice %s|You are now learned at %s|You are already learned" % (skill, skill),
                )
                if re.search(r"You are now learned|You are already learned", a.reply):
                    break
        a.cmd("train", expect=r"You have \d+ training sessions")
        a.cmd("train hp", expect=r"Your durability increases!")

        # Into Midgaard: a shop that sells and does not buy (KBK act_obj.c do_sell).
        walk(
            a,
            "down:The Temple Of Mota,south:The Temple Square,south:Market Square,east:The Main Street,"
            "north:The General Store",
        )
        a.cmd("list", expect=r"a torch")
        a.cmd("buy torch", expect=r"You buy a torch for \d+ gold")
        a.cmd("hold torch", expect=r"You light a torch and hold it")
        a.cmd("sell bag", expect=r"I don't want to buy anything from the likes of you")
        # KBK's weaponsmith of Midgaard sells nothing; the newbies' one is up
        # from the temple.
        walk(
            a,
            "south:The Main Street,west:Market Square,north:The Temple Square,north:The Temple Of Mota,"
            "up:Entrance to Mud School",
        )
        a.cmd("list", expect=r"a practice spear")
        a.cmd("buy spear", expect=r"You buy a practice spear for \d+ gold")
        a.cmd("wield spear", expect=r"You wield a practice spear")  # KBK's lunge wants a sword, spear or polearm
        a.cmd("equipment", expect=r"<wielded>")
        a.cmd("newbie off", expect=r"You are no longer a protected newbie|You are not a newbie")  # grouping ended it
        # A KBK skill on a beggar of Poor Alley.
        walk(
            a,
            "down:The Temple Of Mota,south:The Temple Square,south:Market Square,south:The Common Square,"
            "west:Eastern End of Poor Alley,west:Poor Alley",
        )
        a.fight("lunge beggar")
        if not re.search(r"You get \d+ gold coins? from the corpse of the beggar", a.reply):
            raise a.fail("autogold took no gold from the corpse (too heavy a purse?)")
        a.cmd("look in corpse", expect=r"The corpse of the beggar holds:|You do not see that here")
        if "The corpse of the beggar holds:" in a.reply:
            a.cmd("get all corpse", expect=r"I see nothing in the corpse|You get|I see no corpse here")
        elif "savagely devours a corpse" not in a.text:  # the fidos of Poor Alley eat what they find
            raise a.fail("the beggar's corpse is gone, and no fido ate it")
        a.cmd("affects", expect=r"You are (not )?affected")
        a.cmd("rest", expect=r"You (sit down and )?rest")
        a.cmd("sleep", expect=r"You go to sleep")
        a.cmd("wake", expect=r"You wake and stand up")
        # Only a newbie or a rager may recall; Zorbo's cabal ends its newbie
        # days at the first tick (KBK update.c).
        a.cmd("recall", expect=r"By the Temple Altar|Those who are not a NEWBIE cannot recall")
        if "By the Temple Altar" in a.reply:
            a.cmd("south", expect=r"The Temple Of Mota")
        else:
            walk(
                a,
                "east:Eastern End of Poor Alley,east:The Common Square,north:Market Square,"
                "north:The Temple Square,north:The Temple Of Mota",
            )
        # A KBK spell, then death and KBK's short ghost: the Enforcer wins.
        die_at_the_enforcers_hands(a, time.monotonic() + 420)
        if "You have died and turned into an invincible ghost" not in a.reply:
            raise a.fail("no short ghost after a death")
        a.cmd("look", expect=r"By the Temple Altar")
        a.cmd("score", expect=r"Zorbo the")
        a.cmd("who", expect=r"Zorbo")
        a.cmd("save", expect=r"Saving")
        a.send("quit")
        a.wait_for(r"Alas, all good things|Farewell|quit", what="the quit")
        a.close()

        a = log_in(server, "Zorbo", "secret1", "Zorbo-again", verbose)
        a.cmd("look", expect=r"By the Temple Altar")
        a.cmd("affects", expect=r"You are (not )?affected")
        # The short ghost runs down while the ticks, resets and mobs run
        # (KBK update.c 825-832: a word at 5 ticks left of 8, and one at the
        # end). Wait for the end only with --idle-ticks 8 or more.
        if idle_ticks >= 8:
            idle(server, a, idle_ticks, until=r"Your body regains it's material form\.", limit=10)
        else:
            idle(server, a, idle_ticks, until=r"You start to regain your material form\.", limit=6)
        a.send("quit")
        a.wait_for(r"Alas, all good things|Farewell|quit", what="the quit")
    finally:
        a.close()
        if b is not None:
            b.close()
    server.check_log()


def play_newpack(server: Server, idle_ticks: int, verbose: bool) -> None:
    """The pack tools/new_pack.py makes with --world: its barebones world and
    each of its examples (the hello command, the sprite race, the druid
    class, the glimmer spell, the glade with its prog, the marks hook)."""
    p = Player(server, "Zorbo", verbose)
    try:
        p.wait_for(r"By what name do you wish to be known\?", what="the name question")
        p.answer("Zorbo", r"Did I get that right, Zorbo \(Y/N\)\?")
        p.answer("y", r"Give me a password for Zorbo:")
        p.answer("secret1", r"Please retype password:")
        p.answer("secret1", r"The following races are available:.*sprite.*What is your race")
        p.answer("sprite", r"What is your sex \(M/F\)\?")
        p.answer("m", r"Select a class \[mage cleric thief warrior druid\]:")
        p.answer("druid", r"Which alignment \(G/N/E\)\?")
        p.answer("n", r"Customize \(Y/N\)\?")
        p.answer("n", r"Your choice\?")
        p.answer("dagger", r"Welcome to mygame.*Hit Return to continue")
        p.answer("", PROMPT_RE.pattern)
        p.settle()
        p.cmd("look", expect=r"Entrance to the School")
        p.cmd("hello", expect=r"Hello, everyone! This is the mygame pack\.")
        p.cmd("hello world", expect=r"Hello, world! This is the mygame pack\.")
        p.cmd("score", expect=r"Race: sprite  Sex: male  Class: druid")
        p.cmd("inventory", expect=r"a map of the town")
        p.cmd("equipment", expect=r"<wielded>\s+a sub issue dagger")
        p.cmd("spells", expect=r"glimmer")
        walk(p, "north:The Practice Room")
        p.cmd("practice glimmer", expect=r"You practice glimmer")
        p.cmd("train", expect=r"You have \d+ training sessions")
        p.cmd("train hp", expect=r"Your durability increases!")
        p.cmd("cast glimmer", expect=r"A soft glimmer surrounds you\.|You lost your concentration")
        p.cmd("affects", expect=r"glimmer|You are not affected")
        walk(p, "south:Entrance to the School,down:The Temple,east:A Quiet Glade")
        p.cmd("get acorn", expect=r"You get a silver acorn")
        p.send("north")
        p.wait_for(r"A glade sprite says 'Welcome to the glade, Zorbo\.'", what="the sprite's greet prog")
        p.wait_for(PROMPT_RE.pattern)
        p.settle()
        p.cmd("look", expect=r"\(Sprite\) A glade sprite hovers here")  # the marks hook
        p.cmd("say hi", expect=r"You say 'hi'")
        p.cmd("rest", expect=r"You (sit down and )?rest")
        p.cmd("sleep", expect=r"You go to sleep")
        p.cmd("wake", expect=r"You wake and stand up")
        p.fight("kill sprite", victim_dies=None)  # a level 1 druid against a level 3 sprite: either may fall
        p.cmd("stand", expect=r"You stand up|You are already standing")  # a death leaves one resting
        p.cmd("recall", expect=r"The Temple")
        walk(p, "south:The Temple Square,east:The Bakery")
        p.cmd("list", expect=r"\[Lv Price Qty\] Item")
        p.cmd("save", expect=r"Saving")
        p.send("quit")
        p.wait_for(r"Alas, all good things must come to an end\.", what="the quit message")
        p.close()

        p = log_in(server, "Zorbo", "secret1", "Zorbo-again", verbose)
        p.cmd("look", expect=r"The Bakery")
        p.cmd("score", expect=r"Class: druid")
        idle(server, p, idle_ticks)
        p.send("quit")
        p.wait_for(r"Alas, all good things must come to an end\.")
    finally:
        p.close()
    server.check_log()


GAMES: dict[str, Callable[[Server, int, bool], None]] = {"stock": play_stock, "kbk": play_kbk, "newpack": play_newpack}
PACKS = {"stock": "core", "kbk": "kbk", "newpack": "core,mygame"}


def run_game(name: str, idle_ticks: int, keep: bool, verbose: bool) -> tuple[bool, str]:
    """Boot one game in a temporary folder, play it, and check the log and the exit code.
    Gives (passed, message). The folder is removed on a pass unless `keep`."""
    work = Path(tempfile.mkdtemp(prefix="play_check-%s-" % name))
    extra = ""
    if name == "newpack":
        extra = str(work / "packs")
        made = subprocess.run(
            [sys.executable, str(ROOT / "tools" / "new_pack.py"), "mygame", "--world", "--into", extra],
            cwd=ROOT,
            capture_output=True,
            text=True,
            env={k: v for k, v in os.environ.items() if not k.startswith("PYROM_")} | {"HOME": str(work / "home")},
        )
        if made.returncode:
            return False, "newpack: tools/new_pack.py failed:\n%s%s" % (made.stdout, made.stderr)
    started = time.monotonic()
    server: Server | None = None
    ok = False
    try:
        server = Server(name, PACKS[name], work, extra)
        GAMES[name](server, idle_ticks, verbose)
        server.check_log()
        ok = True
        message = "%s: PASS (boot %.1f s, session %.0f s)" % (name, server.boot_seconds, time.monotonic() - started)
    except PlayError as error:
        message = "%s: FAIL after %.0f s\n%s" % (name, time.monotonic() - started, error)
    finally:
        if server is not None:
            server.stop()
            if server.proc.returncode not in (0, -15):
                ok = False
                message += "\n%s: the server exited with code %s" % (name, server.proc.returncode)
            problems = server.log_problems()
            if ok and problems:
                ok = False
                message = "%s: FAIL at shutdown\n%s" % (name, "\n".join(problems[:5]))
    if keep or not ok:
        message += "\n  (transcripts and log: %s)" % work
    else:
        shutil.rmtree(work, ignore_errors=True)
    return ok, message


def main(argv: list[str] | None = None) -> int:
    """Play the games named (all by default) side by side, print each result, and give 0 only if all passed."""
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("games", nargs="*", help="the games: %s (default: all)" % ", ".join(PACKS))
    parser.add_argument("--idle-ticks", type=int, default=3, help="ticks to stay idle in each game (a minute each)")
    parser.add_argument("--keep", action="store_true", help="keep the temporary folders")
    parser.add_argument("--verbose", action="store_true", help="print what the players see")
    args = parser.parse_args(argv)
    names = args.games or list(PACKS)
    unknown = [name for name in names if name not in PACKS]
    if unknown:
        parser.error("no game named %s" % ", ".join(unknown))
    # Each game has its own server and folder, so they run side by side.
    with ThreadPoolExecutor(max_workers=len(names)) as pool:
        results = list(pool.map(lambda name: run_game(name, args.idle_ticks, args.keep, args.verbose), names))
    for _, message in results:
        print(message)
    return 0 if all(ok for ok, _ in results) else 1


if __name__ == "__main__":
    sys.exit(main())
