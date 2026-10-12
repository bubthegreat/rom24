"""The stock ROM 2.4b6 C build kit (tools/stock_c), wave 4 Task 6.

The kit builds stock C with two patches: 0001 lets gcc 13 compile it, and
0002 adds the differential-harness hooks (lockstep passes, a virtual
clock, a fixed RNG seed and the rngseed/rngstat commands). Each test here
boots the real C server from the shared build in .superpowers/stock_c.

Every test carries the ``stock_c`` marker and skips when that build is
missing, so the normal suite and CI stay green with no C build. Make the
build with ``uv run python tools/stock_c/build.py``.

Each server runs in its own tmp_path workdir and is killed at teardown.
Nothing here touches the repo's players dir.
"""

import importlib.util
import pathlib
import re
import socket
import subprocess
import sys
import time

import pytest

REPO = pathlib.Path(__file__).resolve().parents[2]
KIT = REPO / "tools" / "stock_c"


def _load(name):
    spec = importlib.util.spec_from_file_location("stock_c_" + name, KIT / (name + ".py"))
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


build = _load("build")
run = _load("run")

pytestmark = [
    pytest.mark.stock_c,
    pytest.mark.skipif(
        not build.BINARY.is_file(),
        reason="stock C build missing: run `uv run python tools/stock_c/build.py`",
    ),
]

SEED = 7
EPOCH = 1700000000
PASSWORD = "harnesspw"
GREETING = "By what name do you wish to be known?"
WELCOME = "Welcome to ROM 2.4.  Please do not feed the mobiles."
QUIT = "Alas, all good things must come to an end."
PROMPT = "mv> "  # the end of stock's default prompt "<%hhp %mm %vmv> "
BOOT_TIMEOUT = 60.0  # the first ack waits for boot_db
READ_TIMEOUT = 10.0


def _free_port():
    with socket.socket() as s:
        s.bind(("", 0))
        return s.getsockname()[1]


def _log_tail(workdir):
    path = pathlib.Path(workdir) / "rom.log"
    if not path.is_file():
        return "(no rom.log)"
    return path.read_text(errors="replace")[-3000:]


class StockServer:
    """One stock C server, driven one lockstep pass at a time."""

    def __init__(self, workdir, seed=SEED, epoch=EPOCH, lockstep=True, harness=True):
        self.workdir = pathlib.Path(workdir)
        self.port = _free_port()
        self.lock_port = _free_port() if lockstep else None
        self.proc = run.start(self.port, self.workdir, seed, epoch, self.lock_port, harness=harness)
        self.ctl = self._connect(self.lock_port) if lockstep else None
        self.passes = 0
        self.players = []

    def _connect(self, port):
        deadline = time.monotonic() + BOOT_TIMEOUT
        while True:
            self.check_alive()
            try:
                sock = socket.create_connection(("127.0.0.1", port), timeout=READ_TIMEOUT)
            except OSError:
                if time.monotonic() > deadline:
                    raise
                time.sleep(0.05)
                continue
            sock.setsockopt(socket.IPPROTO_TCP, socket.TCP_NODELAY, 1)
            return sock

    def check_alive(self):
        if self.proc.poll() is not None:
            pytest.fail("stock C server exited with %s\n%s" % (self.proc.returncode, _log_tail(self.workdir)))

    def step(self, n=1):
        """Run n game-loop passes: n control bytes out, n acks back."""
        sent = bytes((self.passes + i) % 256 for i in range(n))
        self.ctl.sendall(sent)
        got = b""
        self.ctl.settimeout(BOOT_TIMEOUT if self.passes == 0 else READ_TIMEOUT)
        while len(got) < n:
            try:
                chunk = self.ctl.recv(n - len(got))
            except socket.timeout:
                self.check_alive()
                pytest.fail("no lockstep ack after %d of %d bytes" % (len(got), n))
            if not chunk:
                self.check_alive()
                pytest.fail("lockstep socket closed")
            got += chunk
        assert got == sent, "each ack echoes its control byte"
        self.passes += n

    def player(self):
        return Player(self)

    def stop(self):
        for player in self.players:
            player.close()
        if self.ctl is not None:
            self.ctl.close()
        if self.proc.poll() is None:
            self.proc.kill()
        self.proc.wait(timeout=READ_TIMEOUT)


class Player:
    """A raw telnet connection to the game port."""

    def __init__(self, server):
        self.server = server
        self.sock = socket.create_connection(("127.0.0.1", server.port), timeout=READ_TIMEOUT)
        server.players.append(self)
        self.out = ""
        self.mark = 0
        self.closed = False

    def send(self, line):
        self.sock.sendall(line.encode("latin-1") + b"\n")

    def _read(self, timeout):
        self.sock.settimeout(timeout)
        try:
            data = self.sock.recv(65536)
        except socket.timeout:
            return False
        if not data:
            self.closed = True
            return False
        self.out += data.decode("latin-1")
        return True

    def expect(self, text, timeout=READ_TIMEOUT):
        """Wait (without running a pass) until ``text`` shows in new output."""
        deadline = time.monotonic() + timeout
        while text not in self.out[self.mark :]:
            left = deadline - time.monotonic()
            if left <= 0 or self.closed:
                self.server.check_alive()
                pytest.fail("never saw %r; new output was:\n%s" % (text, self.out[self.mark :]))
            self._read(left)
        end = self.out.index(text, self.mark) + len(text)
        chunk = self.out[self.mark : end]
        self.mark = end
        return chunk

    def do(self, line, text):
        """Send one line, run exactly one pass and expect ``text``."""
        self.send(line)
        self.server.step()
        return self.expect(text)

    def step_until(self, *texts, max_passes=60):
        """Run passes one at a time until one of ``texts`` shows."""
        for _ in range(max_passes):
            self.server.step()
            while self._read(0.05):
                pass
            new = self.out[self.mark :]
            hits = [(new.index(t), t) for t in texts if t in new]
            if hits:
                pos, text = min(hits)
                chunk = new[: pos + len(text)]
                self.mark += len(chunk)
                return text, chunk
        self.server.check_alive()
        pytest.fail("never saw any of %r in %d passes:\n%s" % (texts, max_passes, self.out[self.mark :]))

    def close(self):
        self.sock.close()


@pytest.fixture
def servers():
    started = []

    def _start(workdir, **kwargs):
        server = StockServer(workdir, **kwargs)
        started.append(server)
        return server

    yield _start
    for server in started:
        server.stop()


def _greet(server):
    """Connect and read the greeting. It takes two passes in stock: the
    first accepts the socket (init_descriptor runs after the poll), and the
    socket is in out_set only from the next poll (game_loop_unix)."""
    player = server.player()
    server.step(2)
    player.expect(GREETING)
    return player


def _create(server, name):
    """Make a new warrior through the stock nanny; it stands in the mud school."""
    player = _greet(server)
    player.do(name, "Did I get that right, %s (Y/N)?" % name)
    player.do("y", "Give me a password for %s:" % name)
    player.do(PASSWORD, "Please retype password:")
    player.do(PASSWORD, "What is your race (help for more information)?")
    player.do("human", "What is your sex (M/F)?")
    player.do("m", "Select a class [")
    player.do("warrior", "Which alignment (G/N/E)?")
    player.do("n", "Customize (Y/N)?")
    player.do("n", "Your choice?")
    player.do("sword", "[Hit Return to continue]")
    player.do("", WELCOME)
    player.expect(PROMPT)
    return player


def _quit(player):
    player.send("quit")
    player.step_until(QUIT)


def _make_pfile(server, name, **fields):
    """Create ``name`` through the nanny, quit, then set pfile fields."""
    player = _create(server, name)
    _quit(player)
    player.close()
    return _edit_pfile(server.workdir / "player" / name, **fields)


def _edit_pfile(path, **fields):
    lines = path.read_text(encoding="latin-1").split("\n")
    for key, value in fields.items():
        hits = [i for i, line in enumerate(lines) if line.split(" ", 1)[0] == key]
        assert hits, "pfile has no %s line" % key
        lines[hits[0]] = "%s %s" % (key, value)
    path.write_text("\n".join(lines), encoding="latin-1")
    return path


def _login(server, name, immortal=False):
    """Log an existing character in, one pass per line."""
    player = _greet(server)
    player.do(name, "Password:")
    if immortal:
        player.do(PASSWORD, "Welcome Immortal!")
        player.expect("[Hit Return to continue]")  # the end of the imotd
        player.do("", "[Hit Return to continue]")  # the motd
    else:
        player.do(PASSWORD, "[Hit Return to continue]")
    player.do("", WELCOME)
    player.expect(PROMPT)
    return player


def _install_pfile(pfile, workdir):
    target = pathlib.Path(workdir) / "player"
    target.mkdir(parents=True, exist_ok=True)
    (target / pfile.name).write_bytes(pfile.read_bytes())


def test_build_produces_a_binary(tmp_path):
    out = tmp_path / "stock_c"
    stray = out / "src" / "stray.c"
    for attempt in range(2):  # a second run starts from a fresh copy
        done = subprocess.run(
            [sys.executable, str(KIT / "build.py"), "--out", str(out)],
            capture_output=True,
            text=True,
            timeout=600,
        )
        assert done.returncode == 0, done.stderr[-3000:]
        binary = pathlib.Path(done.stdout.strip().splitlines()[-1])
        assert binary == out / "src" / "rom"
        assert binary.is_file()
        assert binary.stat().st_mode & 0o111
        assert not stray.exists()
        stray.write_text("left over from the first run\n")
    for sub in ("src", "area", "player", "gods", "log", "doc"):
        assert (out / sub).is_dir()


def test_boots_and_greets(tmp_path, servers):
    server = servers(tmp_path / "w", lockstep=False)
    deadline = time.monotonic() + BOOT_TIMEOUT
    while True:
        server.check_alive()
        try:
            player = server.player()
            break
        except OSError:
            assert time.monotonic() < deadline, "game port never opened"
            time.sleep(0.05)
    player.expect(GREETING, timeout=BOOT_TIMEOUT)


def test_lockstep_runs_one_pass_per_byte(tmp_path, servers):
    server = servers(tmp_path / "w")
    server.step(4)
    assert server.passes == 4

    player = _greet(server)
    player.send("Harness")
    time.sleep(0.5)  # no control byte: the server must not run the line
    while player._read(0.05):
        pass
    assert "Did I get that right" not in player.out[player.mark :]

    server.step()
    player.expect("Did I get that right, Harness (Y/N)?")


def test_server_exits_when_the_controller_closes(tmp_path, servers):
    server = servers(tmp_path / "w")
    server.step()
    server.ctl.close()
    server.ctl = None
    assert server.proc.wait(timeout=READ_TIMEOUT) == 0
    assert "Lockstep: controller closed" in _log_tail(server.workdir)


def test_without_rom_harness_there_are_no_harness_commands(tmp_path, servers):
    maker = servers(tmp_path / "maker")
    pfile = _make_pfile(maker, "Harnessimp", Levl=60)
    _install_pfile(pfile, tmp_path / "plain")

    # Plain stock: no ROM_* variable, real-time passes, no stepping.
    server = servers(tmp_path / "plain", lockstep=False, harness=False)
    deadline = time.monotonic() + BOOT_TIMEOUT
    while True:
        server.check_alive()
        try:
            imp = server.player()
            break
        except OSError:
            assert time.monotonic() < deadline, "game port never opened"
            time.sleep(0.05)
    imp.expect(GREETING, timeout=BOOT_TIMEOUT)
    # Read each reply to its end before the next line: stock's
    # read_from_buffer skips every newline after a line, so two empty
    # lines that arrive together count as one.
    for line, text in (
        ("Harnessimp", "Password:"),
        (PASSWORD, "[Hit Return to continue]"),  # the imotd
        ("", "[Hit Return to continue]"),  # the motd
        ("", WELCOME),
    ):
        imp.send(line)
        imp.expect(text)
    imp.expect(PROMPT)

    imp.send("rngstat")
    assert "Huh?" in imp.expect(PROMPT)
    imp.send("wizhelp")
    listing = imp.expect(PROMPT)
    assert "prefix" in listing
    assert "rngseed" not in listing and "rngstat" not in listing


def test_same_seed_same_rng_count_after_boot(tmp_path, servers):
    maker = servers(tmp_path / "maker", seed=1)
    pfile = _make_pfile(maker, "Harnessimp", Levl=60)

    counts = []
    for run_dir in ("a", "b"):
        workdir = tmp_path / run_dir
        _install_pfile(pfile, workdir)
        server = servers(workdir, seed=SEED)
        imp = _login(server, "Harnessimp", immortal=True)
        reply = imp.do("rngstat", PROMPT)
        found = re.search(r"RNG calls: (\d+)\n\r", reply)
        assert found, reply
        counts.append(int(found.group(1)))
        server.stop()
    assert counts[0] == counts[1]
    assert counts[0] > 0


def test_imp_can_be_made_from_a_new_character(tmp_path, servers):
    server = servers(tmp_path / "w")
    player = _create(server, "Harnessimp")
    player.send("save")
    player.step_until("Saving. Remember that ROM has automatic saving now.")
    _quit(player)

    pfile = server.workdir / "player" / "Harnessimp"
    assert "Levl 1\n" in pfile.read_text(encoding="latin-1")
    _edit_pfile(pfile, Levl=60)

    imp = _login(server, "Harnessimp", immortal=True)
    listing = imp.do("wizhelp", "rngseed")
    assert "advance" in listing
    imp.expect("rngstat")


def test_a_64bit_sanity_session(tmp_path, servers):
    server = servers(tmp_path / "w")
    _make_pfile(server, "Harnessmort", Levl=5, Room=3044)

    mortal = _login(server, "Harnessmort")
    mortal.do("look", "Poor Alley")
    mortal.send("kill beggar")
    mortal.step_until("the beggar")
    server.step(20)
    server.check_alive()

    for _ in range(10):
        mortal.send("flee")
        found, _chunk = mortal.step_until(
            "You flee from combat!", "PANIC! You couldn't escape!", "You aren't fighting anyone."
        )
        if found != "PANIC! You couldn't escape!":
            break
    mortal.send("recall")
    mortal.step_until("Temple")
    mortal.send("save")
    mortal.step_until("Saving. Remember that ROM has automatic saving now.")
    _quit(mortal)
    server.check_alive()

    # The server still takes new players after the session.
    _greet(server)
    server.check_alive()
