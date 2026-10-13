"""Scenarios and the session object they drive.

A scenario is a Python module with ``def steps(s): ...``. ``s`` is a
``Session``. Each call below is one step of the report (``login`` adds a
second step for the prompt, ``make_imp`` adds several):

- ``s.login(name, password=..., answers=())`` connects a player to both
  servers and drives each nanny. Each server answers its own prompts:
  ``answers`` (regex -> line, checked first) and then the defaults below
  are matched against the last line the server sent. A new character
  takes the defaults: human, male, warrior, neutral, no customizing,
  sword. Login ends at the game prompt. Then it sets ``prompt <<%h>>``,
  the sentinel prompt that ``cmd`` waits for.
- ``s.make_imp(name)`` makes an implementor the stock way (Task 6):
  create the character, ``quit``, set its level to 60 in each server's
  pfile, and log it in again. It is the imp for ``seed`` and ``rngcheck``.
- ``s.cmd(who, line)`` sends a line to both servers at once, then runs
  passes until each server has sent the sentinel prompt (or the pager's
  "[Hit Return to continue]", or closed the connection). The cap is 200
  passes. Each server's pass count goes in the report; the text is what
  is compared.
- ``s.step(n)`` runs n passes and records any output.
- ``s.seed(n)`` sends ``rngseed n`` as the imp on both servers.
- ``s.rngcheck()`` runs ``rngstat`` as the imp on both and records both
  counts. Counts that differ are a diff.

Both servers always run the same number of passes, so their virtual
clocks agree. A step that runs out of passes, a server that dies, and a
lockstep ack that never comes are harness failures (exit code 2).

A command can end early: if other output (a tick, a mob) brings a
sentinel prompt before the command has run (a wait state), the step ends
there. Use ``s.step(n)`` to wait out a lag first.
"""

import importlib
import importlib.util
import pathlib
import re

from tools.difftest import normalize
from tools.difftest.client import Client
from tools.difftest.report import SIDES, StepRecord
from tools.difftest.servers import HarnessError

DEFAULT_PASSWORD = "harnesspw"
STEP_CAP = 200
LOGIN_ROUNDS = 40  # nanny prompts in one login; a refused answer must not loop forever
SENTINEL_COMMAND = "prompt <<%h>>"
IMP_LEVEL = 60
READ_GRACE = 0.05  # seconds to wait for late bytes at the end of a step

SENTINEL_RE = re.compile(r"^<<-?\d+>>\s*$")
GAME_PROMPT_RE = re.compile(r"^<-?\d+hp -?\d+m -?\d+mv>\s*$")
PAGER_RE = re.compile(r"^\[Hit Return to continue\]\s*$")
RNG_COUNT_RE = re.compile(r"RNG calls: (\d+)")
CLOSED = "[connection closed]\n"

SCENARIO_PACKAGE = "tools.difftest.scenarios"


class ScenarioError(Exception):
    """A scenario that cannot be loaded or that asks for something
    impossible (a player who is not logged in)."""


def scenario_name(spec):
    return pathlib.Path(spec).stem if spec.endswith(".py") else spec


def load(spec):
    """A shipped scenario by name (tools/difftest/scenarios/<name>.py), or
    a scenario file by path."""
    if spec.endswith(".py") or "/" in spec:
        path = pathlib.Path(spec)
        if not path.is_file():
            raise ScenarioError("no scenario file %s" % path)
        module_spec = importlib.util.spec_from_file_location("difftest_scenario_" + path.stem, path)
        module = importlib.util.module_from_spec(module_spec)
        module_spec.loader.exec_module(module)
    else:
        try:
            module = importlib.import_module("%s.%s" % (SCENARIO_PACKAGE, spec))
        except ModuleNotFoundError as exc:
            if exc.name not in ("%s.%s" % (SCENARIO_PACKAGE, spec), SCENARIO_PACKAGE):
                raise
            raise ScenarioError("no scenario named %r in %s" % (spec, SCENARIO_PACKAGE)) from None
    if not callable(getattr(module, "steps", None)):
        raise ScenarioError("scenario %s has no steps(s) function" % spec)
    return module


# --- reading the servers' prompts ----------------------------------------------


def last_line(text):
    for line in reversed(normalize.normalize(text).split("\n")):
        if line.strip():
            return line
    return ""


def at_sentinel(text):
    return SENTINEL_RE.match(last_line(text)) is not None


def at_game_prompt(text):
    line = last_line(text)
    return GAME_PROMPT_RE.match(line) is not None or SENTINEL_RE.match(line) is not None


def at_pager(text):
    return PAGER_RE.match(last_line(text)) is not None


def login_rules(name, password, answers=()):
    """(regex, answer) pairs: the scenario's answers first, then the
    defaults. Stock comm.c nanny 1560-2110 has the prompt texts."""
    items = list(answers.items()) if isinstance(answers, dict) else list(answers)
    defaults = [
        (r"^By what name", name),
        (r"^Did I get that right", "y"),
        (r"password for \w+: *$", password),
        (r"^Password: *$", password),
        (r"[Rr]etype password: *$", password),
        (r"What is your race", "human"),
        (r"What is your sex", "m"),
        (r"Select a class", "warrior"),
        (r"Which alignment", "n"),
        (r"Customize \(Y/N\)\?", "n"),
        (r"Your choice\?", "sword"),
        # Loose on purpose: the port's color codes eat "[H" from the motd
        # help text ("it Return to continue]"). The login must not stall on
        # a text difference; the transcript diff still shows it.
        (r"Return to continue\]\s*$", ""),
    ]
    return [(re.compile(pattern), answer) for pattern, answer in items + defaults]


def answer_for(text, rules):
    line = last_line(text)
    for regex, answer in rules:
        if regex.search(line):
            return answer
    return None


# --- the session ---------------------------------------------------------------


class Session:
    def __init__(self, servers, run, *, timeout, cap=STEP_CAP):
        self.servers = servers  # {"stock": StockServer, "port": PortServer}
        self.run = run
        self.timeout = timeout
        self.cap = cap
        self.players = {}  # name -> {side: Client}
        self.imp = None
        self.current = None
        self._greeting_for = None
        self._marks = {}
        self._reported_closed = set()

    # plumbing

    def _begin(self, label, kind, who=None):
        step = StepRecord(index=len(self.run.steps) + 1, label=label, kind=kind, who=who)
        self.run.steps.append(step)
        self.current = step
        self._greeting_for = None
        self._marks = {
            (name, side): len(client.text) for name, pair in self.players.items() for side, client in pair.items()
        }
        return step

    def _clients(self):
        return [client for pair in self.players.values() for client in pair.values()]

    def _pass(self, step):
        servers = [self.servers[side] for side in SIDES]
        for server in servers:
            server.send_steps(1)
        for server in servers:
            server.wait_acks(1)
        step.total_passes += 1
        for client in self._clients():
            client.pump(0)

    def _until(self, step, done, what, record=True):
        """Run passes until ``done(side)`` holds for both servers. Returns
        the pass (counted in this call) at which each one got there."""
        reached = {side: (0 if done(side) else None) for side in SIDES}
        ran = 0
        while any(value is None for value in reached.values()):
            if ran >= self.cap:
                if record:
                    step.passes = reached
                late = [side for side in SIDES if reached[side] is None]
                raise HarnessError(" and ".join(late), "%s in %d passes" % (what, self.cap))
            self._pass(step)
            ran += 1
            for side in SIDES:
                if reached[side] is None and done(side):
                    reached[side] = ran
        return reached

    def _finish(self, step, grace=READ_GRACE):
        greeting_for = self._greeting_for
        for client in self._clients():
            client.pump(grace)
        for name, pair in list(self.players.items()):
            out = {}
            for side, client in pair.items():
                start = self._marks.get((name, side), 0)
                text = normalize.normalize(client.text[start:], greeting=(name == greeting_for))
                if client.closed and (name, side, id(client)) not in self._reported_closed:
                    self._reported_closed.add((name, side, id(client)))
                    text += CLOSED
                out[side] = text
            if any(out.values()):
                step.outputs[name] = out
            if all(client.closed for client in pair.values()):
                for client in pair.values():
                    client.close()
                del self.players[name]
                if self.imp == name:
                    self.imp = None

    def salvage(self):
        """Record what the failed step got so far (no waiting)."""
        if self.current is not None and not self.current.outputs:
            try:
                self._finish(self.current, grace=0)
            except Exception:  # noqa: BLE001 - best effort, on a failure path
                pass

    def close(self):
        for client in self._clients():
            client.close()
        self.players.clear()

    def _pair(self, who):
        try:
            return self.players[who]
        except KeyError:
            raise ScenarioError("%s is not logged in" % who) from None

    # the scenario API

    def login(self, name, password=DEFAULT_PASSWORD, answers=()):
        if name in self.players:
            raise ScenarioError("%s is already logged in" % name)
        step = self._begin("login %s" % name, "login", name)
        self._greeting_for = name  # strip the greeting from this connection's first output
        pair = {}
        self.players[name] = pair
        for side in SIDES:
            try:
                pair[side] = Client(side, self.servers[side].port, self.timeout)
            except OSError as exc:
                raise HarnessError(side, "could not connect a player: %s" % exc) from None
        for side in SIDES:
            self._marks[(name, side)] = 0
        rules = login_rules(name, password, answers)
        nanny_mark = {side: 0 for side in SIDES}
        in_game = {side: None for side in SIDES}

        step.passes = in_game  # the pass at which each server reached the game
        rounds = 0
        while any(value is None for value in in_game.values()):
            rounds += 1
            if rounds > LOGIN_ROUNDS:
                late = [side for side in SIDES if in_game[side] is None]
                raise HarnessError(" and ".join(late), "login took more than %d prompts" % LOGIN_ROUNDS)
            pending = {}

            def ready(side):
                if in_game[side] is not None or side in pending:
                    return True
                client = pair[side]
                new = client.text[nanny_mark[side] :]
                if at_game_prompt(new):
                    in_game[side] = step.total_passes
                    return True
                answer = answer_for(new, rules)
                if answer is not None:
                    pending[side] = answer
                    return True
                if client.closed:
                    raise HarnessError(side, "the connection closed during login: %r" % last_line(new))
                return False

            self._until(step, ready, "no login prompt", record=False)
            for side, answer in pending.items():
                pair[side].send_line(answer)
                nanny_mark[side] = len(pair[side].text)
        self._finish(step)
        self.cmd(name, SENTINEL_COMMAND)

    def make_imp(self, name, password=DEFAULT_PASSWORD, answers=()):
        self.login(name, password, answers)
        self.cmd(name, "quit")
        if name in self.players:
            open_on = [side for side, client in self.players[name].items() if not client.closed]
            raise HarnessError(" and ".join(open_on), "quit did not close %s's connection" % name)
        for side in SIDES:
            self.servers[side].pfile_set_level(name, IMP_LEVEL)
        self.login(name, password)
        self.imp = name

    def cmd(self, who, line):
        return self._command(who, line, "cmd")

    def _command(self, who, line, kind):
        pair = self._pair(who)
        step = self._begin("%s: %s" % (who, line), kind, who)
        for client in pair.values():
            client.send_line(line)

        def done(side):
            client = pair[side]
            new = client.text[self._marks[(who, side)] :]
            return client.closed or (bool(new) and (at_sentinel(new) or at_pager(new)))

        step.passes = self._until(step, done, "no prompt")
        self._finish(step)
        return step

    def step(self, n=1):
        step = self._begin("step %d" % n, "step")
        for _ in range(n):
            self._pass(step)
        step.passes = {side: n for side in SIDES}
        self._finish(step)
        return step

    def _imp(self):
        if self.imp is None or self.imp not in self.players:
            raise ScenarioError("no imp is logged in (use s.make_imp first)")
        return self.imp

    def seed(self, n):
        step = self._command(self._imp(), "rngseed %d" % int(n), "seed")
        step.seed = int(n)
        return step

    def rngcheck(self):
        imp = self._imp()
        step = self._command(imp, "rngstat", "rng")
        counts = {}
        for side in SIDES:
            text = step.outputs.get(imp, {}).get(side, "")
            found = RNG_COUNT_RE.search(text)
            if not found:
                raise HarnessError(side, "rngstat printed no count: %r" % last_line(text))
            counts[side] = int(found.group(1))
        step.rng = counts
        return step
