"""The two servers of a differential run, driven one lockstep pass at a time.

``StockServer`` starts the patched stock C build with tools/stock_c/run.py.
``PortServer`` starts the Python port with its harness switches. Both
speak the lockstep protocol of tools/stock_c/README.md: one control byte
runs one game-loop pass, and the server echoes the byte when the pass is
done.

Every wait has a timeout. A server that dies or stops acking raises
``HarnessError`` naming it. ``stop()`` always leaves no process behind.

The port runs with every directory it writes pointed into its workdir:
PYROM_PLAYER_DIR, PYROM_SYSTEM_DIR and PYROM_WORLD_DIR (settings.py), HOME
(settings.BASE_DIR ~/rom24 and the ~/.rom24 log files), and its cwd
(bug.txt, typo.txt, shutdown.txt and mem.dmp are cwd-relative). The real
src/data/players is never used. The port's player dir holds one marker
file, so its first-player promotion (a port extra) never fires.

Unless ``trace=False`` (the runner's ``--no-trace``), each server writes
its RNG draw trace to ``rngtrace.txt`` in its workdir: stock through
ROM_RNGTRACE (tools/stock_c/patches/0003-rngtrace.patch), the port
through PYROM_RNG_TRACE (rom24.rng_trace). A server started again (after
``s.final``) writes ``rngtrace.2.txt``, then ``rngtrace.3.txt``, so a
boot never overwrites the last one.
"""

from __future__ import annotations

import json
import os
import pathlib
import socket
import subprocess
import sys
import time
from typing import TYPE_CHECKING, Self, cast, override

from tools.stock_c import run as stock_run

if TYPE_CHECKING:
    from collections.abc import Iterable, Sequence

BOOT_TIMEOUT = 120.0  # boot_db before the lockstep listener accepts
STEP_TIMEOUT = 30.0  # one lockstep ack
EXIT_TIMEOUT = 30.0  # a clean exit after the controller closes
PORT_TRIES = 5
READY = "Lockstep: waiting for the controller."
PORT_TAKEN = "Address already in use"
LOG_TAIL = 3000
TRACE_NAME = "rngtrace"
ADDR2LINE_TIMEOUT = 30.0


class HarnessError(Exception):
    """The harness cannot go on: a server crashed, hung or never prompted."""

    server: str
    message: str

    def __init__(self, server: str, message: str) -> None:
        super().__init__("%s: %s" % (server, message))
        self.server = server
        self.message = message


def free_port() -> int:
    """A TCP port on 127.0.0.1 that was free a moment ago: the socket is closed before it returns."""
    with socket.socket() as sock:
        sock.bind(("127.0.0.1", 0))
        return cast("int", sock.getsockname()[1])  # an AF_INET name is (host, port)


class Server:
    """One game server run by the harness, stock C or the port. A subclass says how to start it and how to set a level."""

    name = ""
    log_name = ""
    workdir: pathlib.Path
    seed: int
    epoch: int
    timeout: float
    boot_timeout: float
    trace: bool
    boots: int
    proc: subprocess.Popen[bytes] | None
    ctl: socket.socket | None
    port: int | None
    lock_port: int | None
    passes: int
    exit_code: int | None

    def __init__(
        self,
        workdir: str | os.PathLike[str],
        seed: int,
        epoch: int,
        timeout: float = STEP_TIMEOUT,
        boot_timeout: float = BOOT_TIMEOUT,
        trace: bool = True,
    ) -> None:
        self.workdir = pathlib.Path(workdir)
        self.workdir.mkdir(parents=True, exist_ok=True)
        self.seed = seed
        self.epoch = epoch
        self.timeout = timeout
        self.boot_timeout = boot_timeout
        self.trace = trace
        self.boots = 0  # starts so far; each boot writes its own trace file
        self.proc = None
        self.ctl = None
        self.port = None
        self.lock_port = None
        self.passes = 0
        self.exit_code = None

    @property
    def trace_path(self) -> pathlib.Path | None:
        """The RNG draw trace of the current (or next) boot, or None when
        the trace is off: rngtrace.txt, then rngtrace.2.txt after a
        restart."""
        if not self.trace:
            return None
        boot = max(self.boots, 1)
        return self.workdir / ("%s.txt" % TRACE_NAME if boot == 1 else "%s.%d.txt" % (TRACE_NAME, boot))

    # subclasses

    def _launch(self) -> subprocess.Popen[bytes]:
        raise NotImplementedError

    def pfile_set_level(self, name: str, level: int) -> None:
        """Set the level in a player's saved file, so the player is an immortal. Each server kind has its own file format."""
        raise NotImplementedError

    # logs

    @property
    def log_path(self) -> pathlib.Path:
        """Where the server writes its log."""
        return self.workdir / self.log_name

    def log_text(self) -> str:
        """The whole log, or "" when there is no log file yet."""
        try:
            return self.log_path.read_text(errors="replace")
        except OSError:
            return ""

    def log_tail(self) -> str:
        """The last LOG_TAIL characters of the log, or "(no log)"."""
        return self.log_text()[-LOG_TAIL:] or "(no log)"

    # start

    def start(self) -> Self:
        """Start the process and connect the lockstep controller. A port
        taken between free_port() and the bind is retried on new ports."""
        self.boots += 1
        try:
            for _ in range(PORT_TRIES):
                self.port, self.lock_port = free_port(), free_port()
                log_start = len(self.log_text())
                self.proc = self._launch()
                if self._wait_ready(log_start):
                    break
                self.proc.wait(timeout=self.timeout)
            else:
                raise HarnessError(self.name, "no free ports after %d tries" % PORT_TRIES)
            self.ctl = self._connect(self.lock_port)
        except BaseException:
            self.stop(graceful=False)
            raise
        return self

    def _wait_ready(self, log_start: int) -> bool:
        deadline = time.monotonic() + self.boot_timeout
        while True:
            new = self.log_text()[log_start:]
            if READY in new:
                return True
            # The casts: start() launched proc just before it called this.
            if cast("subprocess.Popen[bytes]", self.proc).poll() is not None:
                if PORT_TAKEN in new:
                    return False
                raise HarnessError(
                    self.name,
                    "server exited with code %s during boot" % cast("subprocess.Popen[bytes]", self.proc).returncode,
                )
            if time.monotonic() > deadline:
                raise HarnessError(self.name, "never logged %r in %g s" % (READY, self.boot_timeout))
            time.sleep(0.05)

    def _connect(self, port: int) -> socket.socket:
        deadline = time.monotonic() + self.boot_timeout
        while True:
            # The casts: start() launched proc just before it called this.
            if cast("subprocess.Popen[bytes]", self.proc).poll() is not None:
                raise HarnessError(
                    self.name,
                    "server exited with code %s before the controller connected"
                    % cast("subprocess.Popen[bytes]", self.proc).returncode,
                )
            try:
                sock = socket.create_connection(("127.0.0.1", port), timeout=self.timeout)
            except OSError:
                if time.monotonic() > deadline:
                    raise HarnessError(self.name, "could not connect the lockstep controller") from None
                time.sleep(0.05)
                continue
            sock.setsockopt(socket.IPPROTO_TCP, socket.TCP_NODELAY, 1)
            return sock

    # lockstep

    def _failed(self, what: str) -> HarnessError:
        """A HarnessError for a lockstep fault: a dead server says so."""
        # The casts: a lockstep call runs only after start() set proc, and
        # stop() never clears it.
        try:
            cast("subprocess.Popen[bytes]", self.proc).wait(timeout=2.0)
        except subprocess.TimeoutExpired:
            return HarnessError(self.name, "%s; the server is hung" % what)
        return HarnessError(
            self.name,
            "server exited with code %s (%s)" % (cast("subprocess.Popen[bytes]", self.proc).returncode, what),
        )

    def send_steps(self, n: int) -> None:
        """Send n control bytes: the server runs n passes."""
        data = bytes((self.passes + i) % 256 for i in range(n))
        # The casts: start() connected ctl, and no pass is sent after stop().
        cast("socket.socket", self.ctl).settimeout(self.timeout)
        try:
            cast("socket.socket", self.ctl).sendall(data)
        except socket.timeout:
            raise self._failed("the lockstep socket took no control byte in %g s" % self.timeout) from None
        except OSError as exc:
            raise self._failed("lockstep send failed: %s" % exc) from None

    def wait_acks(self, n: int) -> None:
        """Read n acks. Each one must come within the step timeout."""
        expect = bytes((self.passes + i) % 256 for i in range(n))
        got = b""
        # The casts: start() connected ctl and set proc; no pass is sent
        # after stop(), and stop() never clears proc.
        cast("socket.socket", self.ctl).settimeout(self.timeout)
        while len(got) < n:
            try:
                chunk = cast("socket.socket", self.ctl).recv(n - len(got))
            except socket.timeout:
                if cast("subprocess.Popen[bytes]", self.proc).poll() is not None:
                    raise self._failed("no lockstep ack") from None
                raise HarnessError(
                    self.name,
                    "no lockstep ack within %g s (pass %d); the server is hung"
                    % (self.timeout, self.passes + len(got) + 1),
                ) from None
            except OSError as exc:
                raise self._failed("lockstep read failed: %s" % exc) from None
            if not chunk:
                raise self._failed("the lockstep socket closed")
            got += chunk
        if got != expect:
            raise HarnessError(self.name, "lockstep ack %r does not echo %r" % (got, expect))
        self.passes += n

    # exit

    def exit_status(self) -> int | None:
        """The process's exit status, or None while it runs."""
        return None if self.proc is None else self.proc.poll()

    def wait_exit(self, timeout: float) -> int | None:
        """Wait up to ``timeout`` seconds for the process to exit on its
        own. Its exit status, or None if it is still running."""
        if self.proc is None:
            return None
        try:
            return self.proc.wait(timeout=timeout)
        except subprocess.TimeoutExpired:
            return None

    # stop

    def stop(self, graceful: bool = True) -> int | None:
        """Close the controller and end the process. Graceful: wait for the
        clean exit (status 0) that closing the controller asks for, then
        kill. Not graceful: kill at once. Either way, wait for it."""
        if self.ctl is not None:
            try:
                self.ctl.close()
            except OSError:
                pass
            self.ctl = None
        if self.proc is None:
            return None
        if self.proc.poll() is None and graceful:
            try:
                self.proc.wait(timeout=EXIT_TIMEOUT)
            except subprocess.TimeoutExpired:
                pass
        if self.proc.poll() is None:
            self.proc.kill()
            graceful = False
        try:
            self.proc.wait(timeout=EXIT_TIMEOUT)
        except subprocess.TimeoutExpired:  # pragma: no cover - SIGKILL does not wait on us
            pass
        # The cast: returncode is the exit code, or None if the last wait timed
        # out (typeshed reads `int | Any`).
        self.exit_code = cast("int | None", self.proc.returncode)
        return self.exit_code


class StockServer(Server):
    """The patched stock C build (tools/stock_c), in ``workdir``."""

    name = "stock"
    log_name = "rom.log"
    callers_error: str | None = None  # why the last resolve_callers found nothing, or None

    @property
    def game_dir(self) -> pathlib.Path:
        """The server's working directory, where do_dump writes its files
        (run.start runs ../src/rom in workdir/area)."""
        return self.workdir / "area"

    @override
    def _launch(self) -> subprocess.Popen[bytes]:
        return stock_run.start(
            cast("int", self.port),  # start() set it just before it calls _launch
            self.workdir,
            self.seed,
            self.epoch,
            self.lock_port,
            rng_trace=self.trace_path,
        )

    @property
    def binary(self) -> pathlib.Path:
        """The copy of the stock binary that this server runs (run.start)."""
        return self.workdir / "src" / "rom"

    def resolve_callers(self, addresses: Iterable[str]) -> dict[str, str]:
        """{address: "function file:line"} for the trace's return
        addresses, from one ``addr2line -f -e <binary>`` call. The build
        is -no-pie (tools/stock_c/build.py), so an address in the trace
        is an address in the file. An address addr2line cannot place is
        left out. When addr2line itself fails, the map is empty and
        ``callers_error`` says why (the hunk prints it)."""
        addresses = list(dict.fromkeys(addresses))
        self.callers_error = None
        if not addresses:
            return {}
        try:
            done = subprocess.run(
                ["addr2line", "-f", "-e", str(self.binary), *addresses],
                capture_output=True,
                text=True,
                timeout=ADDR2LINE_TIMEOUT,
            )
        except (OSError, subprocess.SubprocessError) as error:
            self.callers_error = "addr2line failed: %s" % (error or type(error).__name__)
            return {}
        lines = done.stdout.splitlines()
        if done.returncode != 0:
            detail = (done.stderr or "").strip().splitlines()
            self.callers_error = "addr2line exited %d%s" % (done.returncode, ": " + detail[0] if detail else "")
            return {}
        if len(lines) != 2 * len(addresses):
            self.callers_error = "addr2line gave %d lines for %d addresses (wanted %d)" % (
                len(lines),
                len(addresses),
                2 * len(addresses),
            )
            return {}
        found: dict[str, str] = {}
        for i, address in enumerate(addresses):
            function, place = lines[2 * i], lines[2 * i + 1]
            if function == "??":
                continue
            place = place.split(" (")[0]  # drop "(discriminator N)"
            found[address] = "%s %s" % (function, pathlib.PurePath(place).name)
        return found

    def pfile_path(self, name: str) -> pathlib.Path:
        """Where stock keeps a player's file: the player folder, then the name with a capital."""
        return self.workdir / "player" / name.capitalize()

    @override
    def pfile_set_level(self, name: str, level: int) -> None:
        """Stock pfiles are text: change the ``Levl`` line (README "Making
        an imp"). With no ``Tru`` line, trust follows the level."""
        path = self.pfile_path(name)
        lines = path.read_text(encoding="latin-1").split("\n")
        hits = [i for i, line in enumerate(lines) if line.split(" ", 1)[0] == "Levl"]
        if not hits:
            raise HarnessError(self.name, "pfile %s has no Levl line" % path)
        lines[hits[0]] = "Levl %d" % level
        path.write_text("\n".join(lines), encoding="latin-1")


class PortServer(Server):
    """The Python port, run as ``python -m rom24.pyom`` with the harness on."""

    name = "port"
    log_name = "port.log"

    MARKER = ".difftest"

    @property
    def game_dir(self) -> pathlib.Path:
        """The port's working directory (cwd), where do_dump writes."""
        return self.workdir / "cwd"

    def _dirs(self) -> dict[str, pathlib.Path]:
        dirs = {key: self.workdir / key for key in ("players", "system", "world", "home", "cwd")}
        for path in dirs.values():
            path.mkdir(exist_ok=True)
        # The port promotes the first character made in an empty player dir
        # to implementor (nanny.py con_read_motd: os.listdir(PLAYER_DIR) is
        # empty). Stock has no such promotion, and a live player dir is
        # never empty, so the harness keeps one file there.
        (dirs["players"] / self.MARKER).write_text(
            "Kept by tools/difftest so the port's first-player promotion never fires.\n"
        )
        return dirs

    @override
    def _launch(self) -> subprocess.Popen[bytes]:
        dirs = self._dirs()
        env = {k: v for k, v in os.environ.items() if not k.startswith(("PYROM_", "ROM_"))}
        env.update(
            PYROM_HARNESS="1",
            PYROM_RNG_SEED=str(int(self.seed)),
            PYROM_EPOCH=str(int(self.epoch)),
            PYROM_LOCKSTEP_PORT=str(self.lock_port),
            PYROM_PORT=str(self.port),
            PYROM_PLAYER_DIR=str(dirs["players"]),
            PYROM_SYSTEM_DIR=str(dirs["system"]),
            PYROM_WORLD_DIR=str(dirs["world"]),
            HOME=str(dirs["home"]),
            TZ="UTC",
            PYTHONHASHSEED="0",
        )
        if self.trace_path is not None:
            env["PYROM_RNG_TRACE"] = str(self.trace_path.resolve())
        with open(self.log_path, "ab") as log:
            return subprocess.Popen(
                [sys.executable, "-m", "rom24.pyom"],
                cwd=dirs["cwd"],
                env=env,
                stdin=subprocess.DEVNULL,
                stdout=log,
                stderr=subprocess.STDOUT,
            )

    def pfile_dir(self, name: str) -> pathlib.Path:
        """handler_pc.pfile_dir: PLAYER_DIR/<initial>/<Name>."""
        return self.workdir / "players" / name[0].lower() / name.capitalize()

    @override
    def pfile_set_level(self, name: str, level: int) -> None:
        """The port's pfile is JSON: set ``"level"`` in player.json, and the
        ``is_immortal`` that a save would write in login.json with it
        (handler_pc.Pc.login_file). Every other key is kept as it was."""
        folder = self.pfile_dir(name)
        player = folder / "player.json"
        data = json.loads(player.read_text())
        if not isinstance(data, dict) or "level" not in data:
            raise HarnessError(self.name, "pfile %s has no level" % player)
        data["level"] = level
        player.write_text(json.dumps(data, indent=4, sort_keys=True))
        stub_path = folder / "login.json"
        stub = json.loads(stub_path.read_text())
        stub["is_immortal"] = level >= 52  # merc LEVEL_IMMORTAL
        stub_path.write_text(json.dumps(stub, indent=4, sort_keys=True))


def step_all(servers: Sequence[Server], n: int = 1) -> None:
    """Run n passes on every server: send all the bytes, then read all the
    acks, so the servers run their passes side by side."""
    for server in servers:
        server.send_steps(n)
    for server in servers:
        server.wait_acks(n)
