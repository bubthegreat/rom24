"""Scenarios and the session object they drive.

A scenario is a Python module with ``def steps(s): ...``. ``s`` is a
``Session``. Each call below is one step of the report (``login`` adds a
second step for the prompt, ``make_imp`` adds several):

- ``s.login(name, password=..., answers=())`` connects a player to both
  servers and drives each nanny. Each server answers its own prompts:
  ``answers`` (regex -> line, checked first) and then the defaults below
  are matched against the last line the server sent. A new character
  takes the defaults: human, male, warrior, neutral, no customizing,
  sword. An answer can be a list of lines, for a prompt that comes back
  (a refused answer, the customize menu): the nth time its regex matches
  on a server, the nth line goes to that server, and a used-up list no
  longer matches. Login ends at the game prompt. Then it sets
  ``prompt <<%h>>``, the sentinel prompt that ``cmd`` waits for.
  ``closes=True`` is a login the server should refuse (wizlock, a wrong
  password): it ends when the server closes the connection, and sets no
  prompt. ``player=`` names the connection in the session (default: the
  character's name), so one character can connect twice. ``source=``
  connects from another loopback address, for example "127.0.0.2":
  Linux routes all of 127.0.0.0/8 to the loopback. Stock's
  gethostbyaddr (comm.c new_descriptor 918-920) finds no name for such
  an address in /etc/hosts, so stock's host is the dotted address, the
  same as the port's (Global Constraints: "Hosts are IP addresses"). A
  ban then matches the same host on both servers. ``imp=True`` makes
  this login the session's imp (an implementor made earlier, for
  example logging in again after ``s.restart``). ``until=<regex>`` ends
  the login at the first nanny prompt whose last line the regex matches
  (wave 5 Task 11): the connection stays open at that prompt, nothing is
  sent to it, and no sentinel prompt is set. ``s.send`` answers it later,
  ``s.drop`` hangs it up, and ``sockets`` can list it meanwhile. It
  cannot be combined with ``closes`` or ``imp``. ``rcvbuf=<bytes>`` sets
  a small SO_RCVBUF on the connection before it connects (wave 6 Task
  1d), for a stuck reader (``s.stall``).
- ``s.stall(who)`` makes the session stop reading the player's two
  connections (wave 6 Task 1d). It runs no pass. The servers' output then
  fills the client's small receive buffer and then each server's send
  buffer, so each server's pending output grows. Until ``s.unstall``,
  nothing that server sends to that player is read, compared or timed,
  and a close is not seen by a read. (Sending a line to the player can
  still mark a connection closed, if the send fails with an OSError.)
- ``s.unstall(who)`` reads each of the player's connections until the
  server closes it, or until no byte comes for ``STALL_QUIET`` seconds
  (at most ``STALL_READ_CAP`` seconds for each connection, so about
  twice that in all). It runs no pass. The text
  read is not compared: the step's output is "[connection closed]" on a
  server that closed the connection and nothing on one that did not, so
  the outcome is what is compared. The note gives the bytes read from
  each server. Then the session reads the player again as usual.
- ``s.logs(*patterns)`` compares lines of the two servers' own logs (wave
  6 Task 1d): stock's rom.log (its stderr: bug() and log_string) and the
  port's port.log (its log handlers' output). For each regex, every match
  in a log line written since the last ``s.logs`` is one output line, or
  "[no line]". It runs no pass. Stock's bug() and the port's
  logger.error write different prefixes, so a pattern names the message
  only.
- ``s.drop(who)`` hangs up: the player's sockets close on both servers,
  and two passes run, so each server reads the end of file.
- ``s.make_imp(name)`` makes an implementor the stock way (Task 6):
  create the character, ``quit``, set its level to 60 in each server's
  pfile, and log it in again. It is the imp for ``seed`` and ``rngcheck``.
- ``s.cmd(who, line)`` sends a line to both servers at once, then runs
  passes until each server has sent the sentinel prompt (or the pager's
  "[Hit Return to continue]", or closed the connection). The cap is 200
  passes. Each server's pass count goes in the report; the text is what
  is compared. ``label=`` names the step in place of "<who>: <line>".
- ``s.wait_out(who)`` sends an empty line and waits for its prompt, as a
  "wait" step. Stock turns the empty line into " " (comm.c 1153-1154) and
  runs it only once the wait state is over (comm.c 753-757), so the
  step's pass count is the wait length on each server, and a different
  wait gives a timing hunk. Call it after any command that sets a wait
  state, before that player's next command (Global Constraints: "Sweep
  scenarios wait out lag").
- ``s.step(n)`` runs n passes and records any output.
- ``s.send(who, line, passes=1)`` sends a line to both servers and runs
  exactly n passes, for a line after which no sentinel prompt comes
  (``prompt`` with no argument turns the prompt off; ``prompt all`` sets
  another one). Output and closes are compared pass by pass, as in
  ``step``.
- ``s.seed(n)`` sends ``rngseed n`` as the imp on both servers. If the
  two servers run it at different passes, the generators are not seeded
  in step, and that is a harness failure.
- ``s.rngcheck()`` runs ``rngstat`` as the imp on both and records both
  counts. Counts that differ are a diff. It also compares the two RNG
  draw traces (tools/stock_c/README.md, "RNG trace") from the last check
  up to now: every draw since the boot at the first check, then every
  draw since the check before. Each line's op, arguments, result and
  number_mm count must agree (``compare_traces``); the callers are never
  compared. The first draw that differs gives an ``RNG TRACE`` hunk, with
  up to five draws on each side of it, the step and pass that made it on
  each server, and stock's callers resolved with addr2line. No Allow
  covers it. A run with ``--no-trace`` compares the counts only. The
  draws after the last rngcheck (the trace tail) are compared too: in
  the final drain, before ``s.restart`` (which starts each server's
  trace again in a new file), and, for a scenario that ends with
  ``s.final``, in a "final trace check" step that runs no pass. A trace
  file that cannot be read is a harness failure: both servers create
  theirs before the boot's first draw.
- ``s.final(who, line)`` is the last step of a scenario, for a command
  that ends the server (``shutdown``, ``reboot``: stock act_wiz.c
  2005-2062 set merc_down and close every socket, and game_loop_unix
  833 then stops after the pass is acked). It runs passes until each
  server has closed every player connection, and sends no more passes
  to a server that has. The step's passes are the pass of each
  server's last close ("ended at pass" when they differ). Before each
  pass it checks that the process still runs: one that exited first is
  a harness failure. After its last close, each server must exit on
  its own within ``FINAL_EXIT_TIMEOUT``: one that keeps running is a
  harness failure too. The step's note gives each exit status, and the
  runner still checks it (0) as it stops the servers. No step can
  follow it but ``s.restart``, and without one the final drain is
  skipped.
- ``s.restart(epoch=None, seed=None)`` boots both servers again after
  ``s.final``, on the data their last run left: a second boot, as an
  owner starts the game after a ``reboot``. Each server keeps its
  working directory: stock's area dir (the note files and ban.txt;
  merc.h NOTE_FILE ... BAN_FILE are bare names) and player dir, and the
  port's player and system dirs. Both boot with ``seed`` (default: the
  run's seed, even after a restart that took another), and ``epoch``
  (the same on both) is the new virtual clock; the default is the old
  epoch plus the seconds the passes so far took (4 passes a second), so
  the clock never runs back. The seed and the epoch set the boot's time
  and weather (stock db.c boot_db 259-288: the first draws after the
  seed). An exit status other than 0 from the ended run is a harness
  failure. No player is connected afterwards: log in again, the imp with
  ``s.login(name, imp=True)``. The step runs no pass.
- ``s.files(*names)`` compares files the servers wrote in their working
  directories (stock's area dir, the port's cwd), such as ``dump``'s
  mem.dmp, mob.dmp and obj.dmp (stock db.c do_dump 2806-2926 opens them
  by bare name). It runs no pass. Each file is compared as one output,
  named by the file; a missing file reads as "[no file <name>]". A name
  can be a (stock name, port name) pair, for a file the port names
  otherwise: ``s.files(("bugs.txt", "bug.txt"))`` (wave-5 ruling "bug
  and typo file names stay"); its output is named "bugs.txt (port
  bug.txt)".

Every step records, for each player and each server, every pass that
brought output (text or telnet), and the pass at which the server closed
the connection (a close sends no bytes, so it is its own event). Output
or a close that came at different passes gives a timing hunk, in every
kind of step. The step's own player is left out only when its step
already has a timing hunk of its own (a different end pass, or different
nanny rounds) that no Allow covers, so one difference is not reported
twice.

After ``steps(s)`` returns, the runner calls ``s.drain()``: the "final
drain" step runs passes until ``DRAIN_QUIET`` passes in a row bring no
output (longer than stock's longest wait state, 48 passes), capped at
``DRAIN_CAP``. A command still waiting on a lag at the end of the
scenario runs there, and its output is compared.

Both servers always run the same number of passes, so their virtual
clocks agree. A step that runs out of passes, a server that dies, and a
lockstep ack that never comes are harness failures (exit code 2).

A command can end early: if other output (a tick, a mob, another
player) brings a sentinel prompt before the command has run (a wait
state), the step ends there and the reply lands in a later step. A step
whose prompt came after pass 1 is flagged "lagged" in the report; a step
ended at pass 1 by other output is not (the runner cannot see a server's
pending input). Use ``s.wait_out(who)`` to wait out a lag first.

Each step also keeps each server's telnet sequences for each player,
with their place: the text on the line before the sequence, and "(end)"
when nothing followed it in the step. The report notes any difference.
"""

from __future__ import annotations

import importlib
import importlib.util
import os
import pathlib
import re
import time
from typing import TYPE_CHECKING, TypedDict, cast

from tools.difftest import normalize
from tools.difftest.client import Client
from tools.difftest.report import SIDES, StepRecord
from tools.difftest.servers import HarnessError

if TYPE_CHECKING:
    from collections.abc import Callable, Iterable, Mapping
    from types import ModuleType

    from tools.difftest.report import RunRecord, TraceCheck, TraceDiff
    from tools.difftest.servers import PortServer, StockServer

    # A login answer: one line, or the lines for a prompt that comes back.
    type Answer = str | list[str] | tuple[str, ...]
    # s.login's answers: {regex: answer}, or (regex, answer) pairs.
    type Answers = dict[str, Answer] | list[tuple[str, Answer]] | tuple[tuple[str, Answer], ...]
    type Rules = list[tuple[re.Pattern[str], Answer]]

    class ClientOptions(TypedDict, total=False):
        """The keyword options s.login passes on to Client."""

        source: str
        rcvbuf: int


DEFAULT_PASSWORD = "harnesspw"
STEP_CAP = 200
DRAIN_QUIET = 60  # passes with no output that end the final drain (stock's longest wait is 48)
DRAIN_CAP = 480  # the final drain never runs longer (two game ticks)
LOGIN_ROUNDS = 40  # nanny prompts in one login; a refused answer must not loop forever
SENTINEL_COMMAND = "prompt <<%h>>"
IMP_LEVEL = 60
READ_GRACE = 0.05  # seconds to wait for late bytes at the end of a step
DROP_PASSES = 2  # a hang-up is read in the next pass's poll (stock: its select)
FINAL_EXIT_TIMEOUT = 30.0  # seconds a server has to exit after s.final closed its last connection
PULSE_PER_SECOND = 4  # merc.h; the virtual clock's passes per second (tools/stock_c/README.md)
STALL_QUIET = 2.0  # s.unstall: seconds with no byte that end the read of a connection the server keeps open
STALL_READ_CAP = 60.0  # s.unstall: seconds a server may keep sending before the read is a harness failure

LINE_END_RE = re.compile(r"\n\r|\r\n|\n|\r")
SENTINEL_RE = re.compile(r"^<<-?\d+>>\s*$")
GAME_PROMPT_RE = re.compile(r"^<-?\d+hp -?\d+m -?\d+mv>\s*$")
PAGER_RE = re.compile(r"^\[Hit Return to continue\]\s*$")
RNG_COUNT_RE = re.compile(r"RNG calls: (\d+)")
TRACE_FIELDS = 5  # op a b result n: the caller (the 6th field) is never compared
TRACE_CONTEXT = 5  # draws shown on each side of the first difference
CLOSED = "[connection closed]\n"

SCENARIO_PACKAGE = "tools.difftest.scenarios"


class ScenarioError(Exception):
    """A scenario that cannot be loaded or that asks for something
    impossible (a player who is not logged in)."""


def scenario_name(spec: str) -> str:
    """The scenario's name from a module name or a .py path (the file name without .py)."""
    return pathlib.Path(spec).stem if spec.endswith(".py") else spec


def load(spec: str) -> ModuleType:
    """A shipped scenario by name (tools/difftest/scenarios/<name>.py), or
    a scenario file by path."""
    if spec.endswith(".py") or "/" in spec:
        path = pathlib.Path(spec)
        if not path.is_file():
            raise ScenarioError("no scenario file %s" % path)
        module_spec = importlib.util.spec_from_file_location("difftest_scenario_" + path.stem, path)
        if module_spec is None or module_spec.loader is None:
            # A suffix no import loader reads (".txt"): there is no spec.
            raise ScenarioError("scenario file %s is not a Python module" % path)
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


def last_line(text: str) -> str:
    """The last non-blank line, for prompt detection. Any line end counts
    here (the report's ⏎LF mark is for comparing, not for this)."""
    for line in reversed(LINE_END_RE.split(normalize.strip_ansi(text))):
        if line.strip():
            return cast("str", line)  # LINE_END_RE has no group, so split() gives only str
    return ""


def at_sentinel(text: str) -> bool:
    """True if the last line of the text is the sentinel line."""
    return SENTINEL_RE.match(last_line(text)) is not None


def at_game_prompt(text: str) -> bool:
    """True if the last line is the game prompt (hit, mana and move) or the sentinel."""
    line = last_line(text)
    return GAME_PROMPT_RE.match(line) is not None or SENTINEL_RE.match(line) is not None


def at_pager(text: str) -> bool:
    """True if the last line is the pager prompt [Hit Return to continue]."""
    return PAGER_RE.match(last_line(text)) is not None


def login_rules(name: str, password: str, answers: Answers = ()) -> Rules:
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


def answer_for(text: str, rules: Rules, used: dict[int, int] | None = None) -> str | None:
    """The answer to the last line, or None. A rule whose answer is a
    list sends its lines in order: ``used`` (one dict per server) counts
    each rule's matches, and a used-up list no longer matches."""
    line = last_line(text)
    for index, (regex, answer) in enumerate(rules):
        if not regex.search(line):
            continue
        if isinstance(answer, (list, tuple)):
            used = {} if used is None else used
            sent = used.get(index, 0)
            if sent >= len(answer):
                continue
            used[index] = sent + 1
            return answer[sent]
        return answer
    return None


def _sequences(client: Client) -> list[tuple[int, str]]:
    return cast("list[tuple[int, str]]", getattr(client, "sequences", []))  # Client.sequences


# --- the RNG trace ---------------------------------------------------------------


def compare_traces(stock_lines: list[str], port_lines: list[str]) -> TraceDiff | None:
    """None when the two traces have the same length and agree on the
    first five fields (op a b result n) of every line. Otherwise
    ``{"index": i, "first": f, "stock": [...], "port": [...]}``: ``i`` is
    the first line that differs (or the first line one side lacks), and
    each side holds its lines from up to TRACE_CONTEXT before ``i`` to up
    to TRACE_CONTEXT after it. ``f`` is the index of the first line
    shown, so the report numbers the window without its own copy of
    TRACE_CONTEXT."""
    shared = min(len(stock_lines), len(port_lines))
    index = None
    for i in range(shared):
        if stock_lines[i].split()[:TRACE_FIELDS] != port_lines[i].split()[:TRACE_FIELDS]:
            index = i
            break
    if index is None:
        if len(stock_lines) == len(port_lines):
            return None
        index = shared
    lo, hi = max(0, index - TRACE_CONTEXT), index + TRACE_CONTEXT + 1
    return {"index": index, "first": lo, "stock": stock_lines[lo:hi], "port": port_lines[lo:hi]}


def trace_draws(line: str) -> int:
    """A trace line's n (its number_mm count); 0 for a malformed line."""
    fields = line.split()
    try:
        return int(fields[4])
    except (IndexError, ValueError):
        return 0


def _missing_trace(side: str, path: pathlib.Path, exc: OSError) -> HarnessError:
    """Both servers create their trace file before the boot's first draw
    (tools/stock_c/README.md, "RNG trace"), so a trace file that cannot
    be read means the harness plumbing broke: no check can be trusted."""
    return HarnessError(side, "cannot read its RNG trace file %s: %s" % (path, exc))


def _file_size(path: pathlib.Path, side: str) -> int:
    try:
        return os.path.getsize(path)
    except OSError as exc:
        raise _missing_trace(side, path, exc) from None


def _read_trace(path: pathlib.Path, offset: int, side: str) -> tuple[list[str], list[int], int]:
    """The complete lines of the trace file from ``offset``, each with its
    byte offset, and the offset after the last complete line. A line still
    being written waits for the next check. A file that cannot be read is
    a HarnessError."""
    try:
        with open(path, "rb") as trace:
            trace.seek(offset)
            data = trace.read()
    except OSError as exc:
        raise _missing_trace(side, path, exc) from None
    data = data[: data.rfind(b"\n") + 1]
    # The casts type the empty literals: ty does not carry a declared type into a tuple assignment.
    lines, starts = cast("list[str]", []), cast("list[int]", [])
    at = offset
    for raw in data.split(b"\n")[:-1]:
        lines.append(raw.decode("latin-1"))
        starts.append(at)
        at += len(raw) + 1
    return lines, starts, offset + len(data)


def _size(client: Client) -> int:
    """Text and telnet sequences received so far: it grows with any output."""
    return len(client.text) + len(_sequences(client))


def _place(text: str, at: int, name: str) -> str:
    """A telnet sequence with its place: the text before it on its line,
    and "(end)" when nothing came after it in the step."""
    line_start = max(text.rfind("\n", 0, at), text.rfind("\r", 0, at)) + 1
    place = "%s after %r" % (name, normalize.strip_ansi(text[line_start:at]))
    return place + " (end)" if at == len(text) else place


# --- the session ---------------------------------------------------------------


class Session:
    """A run of a scenario against both servers: the players' connections, the current step and the marks of what
    was already read. Scenario code calls its methods.
    """
    servers: dict[str, StockServer | PortServer]
    run: RunRecord
    timeout: float
    cap: int
    players: dict[str, dict[str, Client]]
    imp: str | None
    current: StepRecord | None
    _greeting_for: str | None
    _marks: dict[tuple[str, str], int]
    _iac_marks: dict[tuple[str, str], int]
    _reported_closed: set[tuple[str, str, int]]
    _connections: int
    ended: int | None
    _trace_read: dict[str, int]
    _trace_marks: dict[str, list[tuple[int, str]]]
    _log_read: dict[str, int]

    def __init__(
        self, servers: dict[str, StockServer | PortServer], run: RunRecord, *, timeout: float, cap: int = STEP_CAP
    ) -> None:
        self.servers = servers  # {"stock": StockServer, "port": PortServer}
        self.run = run
        self.timeout = timeout
        self.cap = cap
        self.players = {}  # name -> {side: Client}
        self.imp = None
        self.current = None
        self._greeting_for = None
        self._marks = {}  # (name, side) -> text length at the step's start
        self._iac_marks = {}  # (name, side) -> number of telnet sequences at the step's start
        self._reported_closed = set()
        self._connections = 0  # each login's connection gets its own number
        self.ended = None  # the index of the s.final step that ended both servers
        # The RNG trace: each server's read offset (the end of the last
        # check), and the trace size at the start of each pass since then,
        # with the pass's name, so a draw can be traced back to its pass.
        self._trace_read = {side: 0 for side in SIDES}
        self._trace_marks = {side: [] for side in SIDES}
        self._log_read = {side: 0 for side in SIDES}  # s.logs: each server's log, read up to here

    # plumbing

    def _begin(self, label: str, kind: str, who: str | None = None, after_end: bool = False) -> StepRecord:
        if self.ended is not None and not after_end:
            raise ScenarioError("the servers ended at step %d (s.final); no step can follow it" % self.ended)
        step = StepRecord(index=len(self.run.steps) + 1, label=label, kind=kind, who=who)
        self.run.steps.append(step)
        self.current = step
        self._greeting_for = None
        self._marks = {}
        self._iac_marks = {}
        for name, pair in self.players.items():
            for side, client in pair.items():
                self._marks[(name, side)] = len(client.text)
                self._iac_marks[(name, side)] = len(_sequences(client))
        return step

    def _clients(self) -> list[Client]:
        return [client for pair in self.players.values() for client in pair.values()]

    def _trace_paths(self) -> Mapping[str, pathlib.Path] | None:
        """Each server's trace file, or None unless both have one."""
        paths = {side: getattr(self.servers[side], "trace_path", None) for side in SIDES}
        # The cast: every trace_path is a Path or None, and all() ruled out None.
        return cast("Mapping[str, pathlib.Path]", paths) if all(paths.values()) else None

    def _mark_pass(self, step: StepRecord, sides: Iterable[str] = SIDES) -> None:
        """Note where each trace stands as a pass starts: every line from
        here up to the next mark is a draw of this pass."""
        paths = self._trace_paths()
        if paths is None:
            return
        name = "step %d (`%s`) pass %d" % (step.index, step.label.replace("`", "'"), step.total_passes + 1)
        for side in sides:
            self._trace_marks[side].append((_file_size(paths[side], side), name))

    def _trace_where(self, side: str, offset: int) -> str:
        """The step and pass that wrote the trace line at ``offset``."""
        name = "boot"
        for start, pass_name in self._trace_marks[side]:
            if start > offset:
                break
            name = pass_name
        return name

    def _check_traces(self) -> TraceCheck | None:
        """Compare the traces from the last check up to now: at each
        rngcheck, and for the tail (the draws after the last rngcheck) in
        the final drain and before a restart starts new trace files."""
        paths = self._trace_paths()
        if paths is None:
            return None
        # The casts type the empty literals: ty does not carry a declared type into a tuple assignment.
        lines, starts = cast("dict[str, list[str]]", {}), cast("dict[str, list[int]]", {})
        for side in SIDES:
            lines[side], starts[side], self._trace_read[side] = _read_trace(
                paths[side], self._trace_read[side], side
            )
        found = compare_traces(lines["stock"], lines["port"])
        where: dict[str, str] | None
        callers_error: str | None
        # The cast types the empty dict, as above.
        where, callers, callers_error = None, cast("dict[str, str]", {}), None
        if found is not None:
            index = found["index"]
            where = {
                side: (
                    self._trace_where(side, starts[side][index])
                    if index < len(lines[side])
                    else "no draw: the trace ends after %d draws" % len(lines[side])
                )
                for side in SIDES
            }
            resolve = getattr(self.servers["stock"], "resolve_callers", None)
            addresses = [line.split()[5] for line in found["stock"] if len(line.split()) > 5]
            if resolve is not None and addresses:
                callers = resolve(addresses)
                # The cast: StockServer.callers_error is a str or None.
                callers_error = cast("str | None", getattr(self.servers["stock"], "callers_error", None))
        self._trace_marks = {side: [] for side in SIDES}
        return {
            "lines": {side: len(lines[side]) for side in SIDES},
            "draws": {side: sum(trace_draws(line) for line in lines[side]) for side in SIDES},
            "diff": found,
            "where": where,
            "callers": callers,
            "callers_error": callers_error,
        }

    def _pass(self, step: StepRecord) -> None:
        servers = [self.servers[side] for side in SIDES]
        self._mark_pass(step)
        for server in servers:
            server.send_steps(1)
        for server in servers:
            server.wait_acks(1)
        step.total_passes += 1
        for name, pair in self.players.items():
            for side, client in pair.items():
                before, was_closed = _size(client), client.closed
                client.pump(0)
                if _size(client) != before:
                    self._arrived(step, name, side)
                if client.closed and not was_closed:
                    step.closes.setdefault(name, {})[side] = step.total_passes

    def _arrived(self, step: StepRecord, name: str, side: str) -> None:
        """Output for ``name`` came from ``side`` in the step's latest pass."""
        passes = step.arrivals.setdefault(name, {}).setdefault(side, [])
        if not passes or passes[-1] != step.total_passes:
            passes.append(step.total_passes)

    def _until(
        self, step: StepRecord, done: Callable[[str], bool], what: str, record: bool = True
    ) -> dict[str, int | None]:
        """Run passes until ``done(side)`` holds for both servers. Returns
        the pass (counted in this call) at which each one got there."""
        reached: dict[str, int | None] = {side: (0 if done(side) else None) for side in SIDES}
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

    def _finish(self, step: StepRecord, grace: float = READ_GRACE) -> None:
        greeting_for = self._greeting_for
        for name, pair in self.players.items():
            for side, client in pair.items():
                before, was_closed = _size(client), client.closed
                client.pump(grace)
                if _size(client) != before and step.total_passes:
                    self._arrived(step, name, side)  # late bytes of the last pass
                if client.closed and not was_closed and step.total_passes:
                    step.closes.setdefault(name, {})[side] = step.total_passes  # a late close of the last pass
        for name, pair in list(self.players.items()):
            out: dict[str, str] = {}
            iac: dict[str, list[str]] = {}
            for side, client in pair.items():
                start = self._marks.get((name, side), 0)
                new_seqs = _sequences(client)[self._iac_marks.get((name, side), 0) :]
                iac[side] = [_place(client.text, at, name_) for at, name_ in new_seqs]
                text = normalize.normalize(client.text[start:], greeting=(name == greeting_for))
                # Keyed by the login's connection number: a freed client's
                # id() can come back for the next connection.
                key = (name, side, getattr(client, "connection", None) or id(client))
                if client.closed and key not in self._reported_closed:
                    self._reported_closed.add(key)
                    text += CLOSED
                out[side] = text
            if any(out.values()):
                step.outputs[name] = out
            if any(iac.values()):
                step.iac[name] = iac
            if all(client.closed for client in pair.values()):
                for client in pair.values():
                    client.close()
                del self.players[name]
                if self.imp == name:
                    self.imp = None

    def salvage(self) -> None:
        """Record what the failed step got so far (no waiting)."""
        if self.current is not None and not self.current.outputs:
            try:
                self._finish(self.current, grace=0)
            except Exception:  # noqa: BLE001 - best effort, on a failure path
                pass

    def close(self) -> None:
        """Close every player's connections and forget the players."""
        for client in self._clients():
            client.close()
        self.players.clear()

    def _pair(self, who: str) -> dict[str, Client]:
        try:
            return self.players[who]
        except KeyError:
            raise ScenarioError("%s is not logged in" % who) from None

    # the scenario API

    def login(
        self,
        name: str,
        password: str = DEFAULT_PASSWORD,
        answers: Answers = (),
        closes: bool = False,
        player: str | None = None,
        source: str | None = None,
        imp: bool = False,
        until: str | None = None,
        rcvbuf: int | None = None,
    ) -> None:
        """Log a player in on both servers and wait until each reaches the game. `closes` expects the server to close
        the connection. `until` stops at the nanny prompt it matches. `imp` makes this player the immortal. `source`
        and `rcvbuf` go to the Client.
        """
        player = player or name
        if player in self.players:
            raise ScenarioError("%s is already logged in" % player)
        if until is not None and (closes or imp):
            raise ScenarioError("a login with until= stops at a nanny prompt: it cannot be closes= or imp=")
        stop = re.compile(until) if until is not None else None
        label = "login %s" % name if player == name else "login %s as %s" % (name, player)
        if source:
            label += " from %s" % source
        if stop is not None:
            label += ", up to /%s/" % until
        if rcvbuf is not None:
            label += ", SO_RCVBUF %d" % rcvbuf
        step = self._begin(label, "login", player)
        self._greeting_for = player  # strip the greeting from this connection's first output
        pair: dict[str, Client] = {}
        self.players[player] = pair
        options: ClientOptions = {}
        if source:
            options["source"] = source
        if rcvbuf is not None:
            options["rcvbuf"] = rcvbuf
        for side in SIDES:
            try:
                # The cast: start() set the port before the session began, and stop() never clears it.
                pair[side] = Client(side, cast("int", self.servers[side].port), self.timeout, **options)
            except OSError as exc:
                raise HarnessError(side, "could not connect a player: %s" % exc) from None
        self._connections += 1
        for side in SIDES:
            pair[side].connection = self._connections
            self._marks[(player, side)] = 0
            self._iac_marks[(player, side)] = 0
        rules = login_rules(name, password, answers)
        used: dict[str, dict[int, int]] = {side: {} for side in SIDES}  # list answers sent so far, per server
        nanny_mark = {side: 0 for side in SIDES}
        in_game: dict[str, int | None] = {side: None for side in SIDES}

        step.passes = in_game  # the pass at which each server reached the game
        step.rounds = {side: [] for side in SIDES}  # passes to each nanny prompt, round by round
        rounds = 0
        while any(value is None for value in in_game.values()):
            rounds += 1
            if rounds > LOGIN_ROUNDS:
                late = [side for side in SIDES if in_game[side] is None]
                raise HarnessError(" and ".join(late), "login took more than %d prompts" % LOGIN_ROUNDS)
            pending: dict[str, str] = {}

            def ready(side: str) -> bool:
                if in_game[side] is not None or side in pending:
                    return True
                client = pair[side]
                new = client.text[nanny_mark[side] :]
                if closes and client.closed:
                    in_game[side] = step.total_passes  # the refusal this login expects
                    return True
                if stop is not None and stop.search(last_line(new)):
                    in_game[side] = step.total_passes  # the nanny prompt this login stops at
                    return True
                if at_game_prompt(new):
                    in_game[side] = step.total_passes
                    return True
                answer = answer_for(new, rules, used[side])
                if answer is not None:
                    pending[side] = answer
                    return True
                if client.closed:
                    raise HarnessError(side, "the connection closed during login: %r" % last_line(new))
                return False

            reached = self._until(step, ready, "no login prompt", record=False)
            for side in SIDES:
                step.rounds[side].append(reached[side])
            for side, answer in pending.items():
                pair[side].send_line(answer)
                nanny_mark[side] = len(pair[side].text)
        self._finish(step)
        if not closes and stop is None:
            if imp:
                self.imp = player
            self.cmd(player, SENTINEL_COMMAND)

    def make_imp(self, name: str, password: str = DEFAULT_PASSWORD, answers: Answers = ()) -> None:
        """Create the immortal: log in `name`, quit, set the pfile level on both servers, log in again and keep it as
        the session's immortal.
        """
        self.login(name, password, answers)
        self.cmd(name, "quit")
        if name in self.players:
            open_on = [side for side, client in self.players[name].items() if not client.closed]
            raise HarnessError(" and ".join(open_on), "quit did not close %s's connection" % name)
        for side in SIDES:
            self.servers[side].pfile_set_level(name, IMP_LEVEL)
        self.login(name, password)
        self.imp = name

    def cmd(self, who: str, line: str, label: str | None = None) -> StepRecord:
        """``label`` names the step (default "<who>: <line>"), so an Allow
        can name one use of a command that a scenario sends often."""
        return self._command(who, line, "cmd", label=label)

    def wait_out(self, who: str) -> StepRecord:
        """Send an empty line and wait for its prompt: the step's passes
        are the wait length (stock comm.c 1153-1154 and 753-757)."""
        return self._command(who, "", "wait", label="%s: wait_out" % who)

    def _command(self, who: str, line: str, kind: str, label: str | None = None) -> StepRecord:
        pair = self._pair(who)
        step = self._begin(label or "%s: %s" % (who, line), kind, who)
        for client in pair.values():
            client.send_line(line)

        def done(side: str) -> bool:
            client = pair[side]
            new = client.text[self._marks[(who, side)] :]
            if client.closed:
                end = "closed"
            elif new and at_sentinel(new):
                end = "prompt"
            elif new and at_pager(new):
                end = "pager"
            else:
                return False
            step.ends.setdefault(side, end)
            return True

        step.passes = self._until(step, done, "no prompt")
        self._finish(step)
        return step

    def step(self, n: int = 1) -> StepRecord:
        """Run `n` game passes on both servers."""
        step = self._begin("step %d" % n, "step")
        for _ in range(n):
            self._pass(step)
        step.passes = {side: n for side in SIDES}
        self._finish(step)
        return step

    def send(self, who: str, line: str, passes: int = 1) -> StepRecord:
        """Send a line to both servers and run exactly ``passes`` passes:
        for a line after which no sentinel prompt comes."""
        pair = self._pair(who)
        step = self._begin("%s: %s" % (who, line), "send", who)
        for client in pair.values():
            client.send_line(line)
        for _ in range(passes):
            self._pass(step)
        step.passes = {side: passes for side in SIDES}
        self._finish(step)
        return step

    def drop(self, who: str, passes: int | None = None) -> StepRecord:
        """The player hangs up: its sockets close on both servers, and
        DROP_PASSES passes run, so each server reads the end of file and
        closes the connection (stock comm.c 739-746)."""
        pair = self._pair(who)
        step = self._begin("%s: drop" % who, "drop", who)
        for client in pair.values():
            client.close()
        del self.players[who]
        if self.imp == who:
            self.imp = None
        passes = DROP_PASSES if passes is None else passes
        for _ in range(passes):
            self._pass(step)
        step.passes = {side: passes for side in SIDES}
        self._finish(step)
        return step

    def stall(self, who: str) -> StepRecord:
        """Stop reading the player's connections: a stuck reader (see the
        module docstring). No pass runs."""
        pair = self._pair(who)
        step = self._begin("%s: stall (the session stops reading)" % who, "stall", who)
        step.passes = {side: 0 for side in SIDES}
        self._finish(step)
        for client in pair.values():
            client.reading = False
        return step

    def unstall(self, who: str, quiet: float = STALL_QUIET, cap: float = STALL_READ_CAP) -> StepRecord:
        """Read a stalled player's connections to their end (see the module
        docstring). No pass runs. The outcome is compared, not the text."""
        pair = self._pair(who)
        step = self._begin("%s: unstall (read to the close)" % who, "unstall", who)
        got: dict[str, int] = {}
        for side, client in pair.items():
            start = len(client.raw)
            client.reading = True
            deadline = time.monotonic() + cap
            while not client.closed:
                if time.monotonic() > deadline:
                    raise HarnessError(side, "the stalled connection was still sending after %g s" % cap)
                if not client.pump(quiet):
                    break  # quiet for `quiet` seconds: the server keeps the connection open
            got[side] = len(client.raw) - start
            # The text read is not compared (the outcome is): the step's
            # output starts after it.
            self._marks[(who, side)] = len(client.text)
            self._iac_marks[(who, side)] = len(_sequences(client))
        step.passes = {side: 0 for side in SIDES}
        step.note = "Read after the stall: %s." % ", ".join(
            "%s %d bytes, %s" % (side, got[side], "then the server closed it" if pair[side].closed else "still open")
            for side in SIDES
        )
        self._finish(step, grace=0)
        return step

    def logs(self, *patterns: str) -> StepRecord:
        """Compare the lines of each server's log that match ``patterns``
        (see the module docstring). No pass runs."""
        regexes = [re.compile(pattern) for pattern in patterns]
        step = self._begin("logs: %s" % " ".join("/%s/" % pattern for pattern in patterns), "logs")
        new: dict[str, str] = {}
        for side in SIDES:
            text = self.servers[side].log_text()
            new[side] = text[self._log_read[side] :]
            self._log_read[side] = len(text)
        for pattern, regex in zip(patterns, regexes):
            out: dict[str, str] = {}
            for side in SIDES:
                found = [m.group(0) for line in new[side].splitlines() for m in [regex.search(line)] if m]
                out[side] = "".join("%s\n" % line for line in found) or "[no line]\n"
            step.outputs["log /%s/" % pattern] = out
        step.passes = {side: 0 for side in SIDES}
        return step

    def _imp(self) -> str:
        if self.imp is None or self.imp not in self.players:
            raise ScenarioError("no imp is logged in (use s.make_imp first)")
        return self.imp

    def seed(self, n: int) -> StepRecord:
        """Seed both servers' random number generators with rngseed. Fails if they ran it at different passes."""
        step = self._command(self._imp(), "rngseed %d" % int(n), "seed")
        step.seed = int(n)
        if step.passes["stock"] != step.passes["port"]:
            raise HarnessError(
                "stock and port",
                "rngseed ran at pass %s on stock and pass %s on the port, so the generators are not seeded in step"
                % (step.passes["stock"], step.passes["port"]),
            )
        return step

    def drain(self) -> StepRecord | None:
        """The final drain: run passes until DRAIN_QUIET passes in a row
        bring no output, or DRAIN_CAP passes, and compare what came. Then
        compare the trace tail: every draw since the last rngcheck. No
        pass runs after s.final, since the servers have ended; the trace
        tail is still compared, in a step of its own."""
        if self.ended is not None:
            return self._trace_tail()
        step = self._begin("final drain", "drain")
        quiet = 0
        while quiet < DRAIN_QUIET and step.total_passes < DRAIN_CAP:
            before = self._received()
            self._pass(step)
            quiet = 0 if self._received() != before else quiet + 1
        if quiet < DRAIN_QUIET:
            step.note = "The drain stopped at its cap of %d passes with output still arriving." % DRAIN_CAP
        else:
            step.note = "The drain ended after %d passes with no output." % DRAIN_QUIET
        step.passes = {side: step.total_passes for side in SIDES}
        step.trace = self._check_traces()
        self._finish(step)
        return step

    def _trace_tail(self) -> StepRecord | None:
        """After s.final (no restart): compare the draws since the last
        rngcheck, with no pass. None when the trace is off."""
        if self._trace_paths() is None:
            return None
        step = self._begin("final trace check", "drain", after_end=True)
        step.passes = {side: 0 for side in SIDES}
        step.note = (
            "The servers ended at step %d (s.final), so no pass runs. The draws since the last rngcheck are "
            "compared." % self.ended
        )
        step.trace = self._check_traces()
        return step

    def _received(self) -> int:
        return sum(_size(client) for client in self._clients())

    def rngcheck(self) -> StepRecord:
        """Read the RNG call count of each server (the rngstat command), and compare the draw traces. Fails if a
        server prints no count.
        """
        imp = self._imp()
        step = self._command(imp, "rngstat", "rng")
        counts: dict[str, int] = {}
        for side in SIDES:
            text = step.outputs.get(imp, {}).get(side, "")
            found = RNG_COUNT_RE.search(text)
            if not found:
                raise HarnessError(side, "rngstat printed no count: %r" % last_line(text))
            counts[side] = int(found.group(1))
        step.rng = counts
        step.trace = self._check_traces()
        return step

    def final(self, who: str, line: str) -> StepRecord:
        """A command that ends both servers, as the scenario's last step
        (see the module docstring). Each pass goes only to the servers
        that still have an open player connection; a server that closed
        them all has acked its last pass and is exiting."""
        pair = self._pair(who)
        step = self._begin("%s: %s" % (who, line), "final", who)
        for client in pair.values():
            client.send_line(line)
        ended: dict[str, int | None] = {side: None for side in SIDES}
        ran = 0
        while any(value is None for value in ended.values()):
            live = [side for side in SIDES if ended[side] is None]
            if ran >= self.cap:
                step.passes = ended
                raise HarnessError(" and ".join(live), "player connections still open after %d passes" % self.cap)
            for side in live:
                code = self.servers[side].exit_status()
                if code is not None:
                    step.passes = ended
                    raise HarnessError(
                        side, "the server exited (status %s) before it closed every player connection" % code
                    )
            self._mark_pass(step, live)
            for side in live:
                self.servers[side].send_steps(1)
            for side in live:
                self.servers[side].wait_acks(1)
            ran += 1
            step.total_passes += 1
            for name, players in self.players.items():
                for side in live:
                    client = players[side]
                    before, was_closed = _size(client), client.closed
                    client.pump(READ_GRACE)  # the close comes before the ack; give its FIN time to land
                    if _size(client) != before:
                        self._arrived(step, name, side)
                    if client.closed and not was_closed:
                        step.closes.setdefault(name, {})[side] = ran
            for side in live:
                if all(players[side].closed for players in self.players.values()):
                    ended[side] = ran
        step.passes = ended
        step.ends = {side: "closed" for side in SIDES}
        codes: dict[str, int | None] = {}
        for side in SIDES:
            codes[side] = self.servers[side].wait_exit(FINAL_EXIT_TIMEOUT)
            if codes[side] is None:
                self._finish(step, grace=0)
                raise HarnessError(
                    side, "closed every player connection but did not exit within %g s" % FINAL_EXIT_TIMEOUT
                )
        step.note = "Each server exited by itself: %s." % ", ".join("%s %s" % (side, codes[side]) for side in SIDES)
        self._finish(step, grace=0)
        self.ended = step.index
        return step

    def restart(self, epoch: int | None = None, seed: int | None = None) -> StepRecord:
        """Boot both servers again after s.final, on the data their last
        run left (see the module docstring). Both get the same ``seed``
        and the same ``epoch``."""
        if self.ended is None:
            raise ScenarioError("s.restart follows s.final: the servers are still running")
        if epoch is None:
            ran = max(self.servers[side].passes for side in SIDES)
            epoch = max(self.servers[side].epoch for side in SIDES) + -(-ran // PULSE_PER_SECOND)
        epoch = int(epoch)
        self.ended = None
        step = self._begin("restart", "restart")
        # The old boot's tail: every draw since the last rngcheck, before
        # each server starts a new trace file.
        step.trace = self._check_traces()
        for side in SIDES:
            code = self.servers[side].stop(graceful=True)
            if code not in (0, None):
                raise HarnessError(side, "server exited with code %s after s.final" % code)
        for side in SIDES:
            server = self.servers[side]
            server.epoch = epoch
            # The default is the run's seed, not the last restart's.
            server.seed = int(self.run.seed if seed is None else seed)
            server.passes = 0  # the new boot's clock counts from its own first pass
            server.start()
        # Each server writes the new boot's trace to a new file.
        self._trace_read = {side: 0 for side in SIDES}
        self._trace_marks = {side: [] for side in SIDES}
        step.passes = {side: 0 for side in SIDES}
        step.note = "Both servers booted again on the data the last run left, with epoch %d and seed %d." % (
            epoch,
            self.servers[SIDES[0]].seed,
        )
        self._finish(step, grace=0)
        return step

    def files(self, *names: str | tuple[str, str]) -> StepRecord:
        """Compare files the servers wrote in their working directories
        (see the module docstring). A name is a file name, or a (stock
        name, port name) pair. No pass runs."""
        pairs = [name if isinstance(name, tuple) else (name, name) for name in names]
        keys = [stock if stock == port else "%s (port %s)" % (stock, port) for stock, port in pairs]
        step = self._begin("files: %s" % " ".join(keys), "files")
        for key, (stock_name, port_name) in zip(keys, pairs):
            out: dict[str, str] = {}
            for side, name in (("stock", stock_name), ("port", port_name)):
                path = self.servers[side].game_dir / name
                try:
                    out[side] = path.read_text(encoding="latin-1")
                except OSError:
                    out[side] = "[no file %s]\n" % name
            step.outputs[key] = out
        step.passes = {side: 0 for side in SIDES}
        return step
