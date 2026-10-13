"""Wave 4 Task 1: one stock game-loop pass per pulse (comm.game_pulse).

Stock comm.c game_loop_unix (659-850) makes one pass per pulse, four
pulses a second. One pass, in order:

- select, and new connections;
- the input pass: for each descriptor, `fcommand = FALSE`; read input
  (`timer = 0` if bytes came); `--daze` if > 0; `if (wait > 0) { --wait;
  continue; }`; then read_from_buffer reads ONE line, and the pager, the
  nanny or interpret runs it;
- update_handler();
- the output pass: process_output for each descriptor with a line read
  or output waiting;
- sleep to the next quarter second.

So WAIT_STATE(n) holds a player's next line for n pulses, and the line
runs in pulse n + 1. A player runs at most one line per pulse. The port
ran its input pass on every miniboa poll (about 5 per pulse) and counted
wait down in update_handler, after the input pass. A lagged line ran 1 to
2 pulses early, and typed-ahead lines ran 5 times faster than stock
(wave-4 backlog items 32 and 37).

Each pass here is `comm.game_pulse()`, as the real loop runs it. The
pulse counters are pinned so no area, mob, violence or tick update runs:
only the input pass, the descriptor countdown and the output pass.
"""
import contextlib
import signal
import socket
import time
from types import SimpleNamespace

import pytest

from helpers import _room, make_pc, spawn_mob
from rom24 import comm, const, game_utils, instance, merc, update

ROOM = 3008  # The Defunct Reception: empty, lit, not safe
CITYGUARD = 3068


# The quiet_pulses and connect fixtures live in tests/gameplay/conftest.py.


def _queue(d, *lines):
    """Lines the client typed, waiting in miniboa's input queue."""
    d.command_list.extend(lines)
    d.cmd_ready = True


def _wire(d):
    """What reached d's socket since the last call, "\\r\\n" as "\\n"."""
    text = b"".join(d.sock.sent).decode("cp1252").replace("\r\n", "\n")
    d.sock.sent.clear()
    return text


def _gone(*things):
    for thing in things:
        if thing is not None and thing.instance_id in instance.characters:
            thing.fighting = None
            thing.extract(True)


def test_lag_holds_for_wait_pulses_then_runs_the_next_pulse(
    booted_world, discord, connect, quiet_pulses, monkeypatch
):
    """bash in pass 0 sets wait to bash's beats (24). Each later input
    pass counts it down and skips the line, so kick runs in pass 25. kick
    sets wait to 12, so say runs in pass 25 + 12 + 1 = 38. The port ran
    kick in pass 24 and say in pass 36 (wave-4 backlog item 37).

    The bash roll is forced (do_bash reads game_utils.number_range(1,
    100); stock reads number_percent()), so the bash always lands (item
    38: the old test passed only by luck)."""
    real_range = game_utils.number_range
    monkeypatch.setattr(
        game_utils,
        "number_range",
        lambda a, b: 1 if (a, b) == (1, 100) else real_range(a, b),
    )
    room = _room(ROOM)
    pc = make_pc(name="Pulselag", room_vnum=ROOM, level=10)
    pc.learned["bash"] = 100
    pc.learned["kick"] = 100
    mob = spawn_mob(CITYGUARD, room, level=1)
    mob.hit = mob.max_hit = 10_000
    d = connect(pc)
    try:
        _queue(d, "bash cityguard", "kick", "say done")
        bash_beats = const.skill_table["bash"].beats
        kick_beats = const.skill_table["kick"].beats
        assert (bash_beats, kick_beats) == (24, 12)

        ran = {}
        out = ""
        for n in range(45):
            head = d.command_list[0] if d.command_list else None
            comm.game_pulse()
            out += _wire(d)
            if head is not None and (not d.command_list or d.command_list[0] != head):
                ran[head] = n

        assert "You slam into" in out
        assert "You say 'done'" in out
        assert ran == {
            "bash cityguard": 0,
            "kick": bash_beats + 1,
            "say done": bash_beats + 1 + kick_beats + 1,
        }
        assert ran == {"bash cityguard": 0, "kick": 25, "say done": 38}
        assert discord.drain() == []
    finally:
        _gone(mob, pc)


def test_one_line_per_player_per_pulse(booted_world, discord, connect, quiet_pulses):
    """Stock read_from_buffer reads one line per descriptor per pass. A
    second typed-ahead line waits, in order, for the next pulse."""
    pc = make_pc(name="Pulseone", room_vnum=ROOM)
    d = connect(pc)
    try:
        _queue(d, "say one", "say two")
        comm.game_pulse()
        out = _wire(d)
        assert "You say 'one'" in out
        assert "two" not in out
        assert d.command_list == ["say two"]

        comm.game_pulse()
        assert "You say 'two'" in _wire(d)
        assert d.command_list == []
        assert discord.drain() == []
    finally:
        _gone(pc)


def test_thirty_players_each_typing_five_lines_finish_in_five_pulses(
    booted_world, discord, connect, quiet_pulses
):
    """Review Focus 2: thirty connections each paste five lines. Each
    pulse runs one line for every player, so all of them have run after
    five pulses. Every player sees its own lines echoed in order, one per
    pulse, and none is dropped."""
    letters = "abcdefghijklmnopqrstuvwxyz"
    pcs = [
        make_pc(name="Crowd" + letters[i % 26] + letters[i // 26], room_vnum=ROOM)
        for i in range(30)
    ]
    try:
        ds = [connect(pc) for pc in pcs]
        for d in ds:
            _queue(d, *("say %d" % n for n in range(1, 6)))
        seen = {d: "" for d in ds}
        for pulse in range(1, 6):
            comm.game_pulse()
            for d in ds:
                seen[d] += _wire(d)
                own = [n for n in range(1, 6) if "You say '%d'" % n in seen[d]]
                assert own == list(range(1, pulse + 1)), (d.character.name, pulse)
        for d in ds:
            assert d.command_list == []
            text = seen[d]
            spots = [text.index("You say '%d'" % n) for n in range(1, 6)]
            assert spots == sorted(spots)
        assert discord.drain() == []
    finally:
        _gone(*pcs)


def test_output_reaches_the_socket_in_the_same_pass(
    booted_world, discord, connect, quiet_pulses
):
    """Stock's output pass (process_output, comm.c 785-803) writes the
    pass's output and the prompt before the pass ends. Nothing is left in
    the send buffer, and nothing is left pending: a miniboa poll before
    the next pulse sends no second prompt."""
    pc = make_pc(name="Pulseout", room_vnum=ROOM)
    d = connect(pc)
    try:
        _queue(d, "say hi")
        comm.game_pulse()
        assert d.send_buffer == ""
        assert _wire(d) == "You say 'hi'\n\n<P> "

        # What TelnetServer.poll() does for each client between pulses.
        if d.send_pending:
            d.socket_send()
        assert _wire(d) == ""

        # A pulse with no line and no output writes nothing.
        comm.game_pulse()
        assert _wire(d) == ""
        assert discord.drain() == []
    finally:
        _gone(pc)


def test_daze_counts_down_in_the_input_pass(booted_world, discord, connect, quiet_pulses):
    """comm.c 750-751: `if (d->character != NULL && d->character->daze >
    0) --d->character->daze;`, in the input pass, before the wait check.
    So daze counts down in the same pass a wait holds the line, and
    update_handler (update.pulse_once) no longer counts either down."""
    pc = make_pc(name="Pulsedaze", room_vnum=ROOM)
    d = connect(pc)
    try:
        pc.daze, pc.wait = 3, 2
        _queue(d, "say held")

        update.pulse_once()
        assert (pc.daze, pc.wait) == (3, 2)

        comm.process_input()
        assert (pc.daze, pc.wait) == (2, 1)
        assert d.command_list == ["say held"]

        comm.game_pulse()
        assert (pc.daze, pc.wait) == (1, 0)
        assert d.command_list == ["say held"]  # the pass that took wait to 0 skips

        comm.game_pulse()
        assert (pc.daze, pc.wait) == (0, 0)
        assert d.command_list == []
        assert "You say 'held'" in _wire(d)
        assert discord.drain() == []
    finally:
        _gone(pc)


# --- comm.c game_loop_unix 807-847: sync to the clock ------------------------
#
# Stock sleeps until last_time + 1/PULSE_PER_SECOND (807-845), then sets
# last_time to the time it woke (847), right before the next pass. So
# pass starts are never less than a pulse apart, and a late pass is not
# made up: missed pulses are dropped. The port's loop sleeps in miniboa's
# select (server.timeout) and starts a pass when one is due.


def _run_loop(monkeypatch, passes, pass_ms):
    """Run comm.game_loop on a fake millisecond clock until `passes`
    passes have run. The fake poll sleeps out server.timeout; pass n
    takes pass_ms(n) of clock time. Returns the pass start times and,
    for each poll, (clock, server.timeout, due)."""
    clock = {"now": 10_000}
    starts, polls = [], []

    def poll():
        now = clock["now"]
        polls.append((now, server.timeout, update.previous_pulse + merc.MILLISECONDS_PER_PULSE))
        clock["now"] += round(server.timeout * 1000)  # select sleeps out its timeout
        if len(polls) > 10 * passes:
            monkeypatch.setattr(comm, "done", True)  # a runaway loop ends the test

    def pulse(out_set=None):
        starts.append(clock["now"])
        clock["now"] += pass_ms(len(starts) - 1)
        if len(starts) == passes:
            monkeypatch.setattr(comm, "done", True)

    server = SimpleNamespace(port=4000, poll=poll, timeout=0.05)
    monkeypatch.setattr(comm, "done", False)
    monkeypatch.setattr(merc, "current_time", merc.current_time)  # tick_clock moves it
    monkeypatch.setattr(comm.db, "boot_db", lambda: None)
    monkeypatch.setattr(comm.instance, "save", lambda: None)
    monkeypatch.setattr(comm.lifecycle, "on_boot", lambda *a, **k: None)
    monkeypatch.setattr(comm.lifecycle, "on_shutdown", lambda *a, **k: None)
    monkeypatch.setattr(update, "previous_pulse", -1)
    monkeypatch.setattr(update, "get_precise_time", lambda: clock["now"])
    monkeypatch.setattr(comm, "game_pulse", pulse)
    monkeypatch.setattr(comm, "process_input", lambda: pytest.fail("input outside a pulse"))
    monkeypatch.setattr(update, "update_handler", lambda: pytest.fail("update outside a pulse"))

    comm.game_loop(server)
    return starts, polls


def _assert_stock_sync(starts, polls):
    """Every poll sleeps no further than the next due pass, and pass
    starts are never less than a pulse apart."""
    for now, timeout, due in polls:
        assert 0 <= timeout <= max(0, due - now) / 1000, (now, timeout, due)
    gaps = [b - a for a, b in zip(starts, starts[1:])]
    assert min(gaps) >= merc.MILLISECONDS_PER_PULSE, gaps


def test_game_loop_runs_one_pass_per_pulse(booted_world, monkeypatch):
    """Polls between passes sleep until the next pass is due, then one
    pass runs. The first pass is due one pulse after the loop starts.
    Input and the update loop run only inside a pass."""
    starts, polls = _run_loop(monkeypatch, 8, lambda n: 10)

    assert starts == [10_249 + 250 * n for n in range(8)]
    assert len(polls) == 8  # one sleep per pass: no busy polling
    _assert_stock_sync(starts, polls)


def test_game_loop_drops_the_pulses_a_stall_missed(booted_world, monkeypatch):
    """After a 5 s stall, one pass runs at once, and the next runs a full
    pulse later. The port used to run every missed pulse back to back."""
    stall = 2
    starts, polls = _run_loop(monkeypatch, 6, lambda n: 5_000 if n == stall else 10)

    assert starts[stall + 1] == starts[stall] + 5_000
    assert starts[stall + 2] == starts[stall + 1] + 250
    assert starts[stall + 3] == starts[stall + 2] + 250
    assert [timeout for _, timeout, _ in polls].count(0) == 1  # one poll without a sleep
    _assert_stock_sync(starts, polls)


def test_game_loop_after_a_slow_pass_waits_a_pulse_from_the_next_start(
    booted_world, monkeypatch
):
    """A 300 ms pass: the next pass starts as soon as it ends, and the one
    after that a full pulse later (stock sets last_time when it wakes,
    comm.c 847)."""
    starts, polls = _run_loop(monkeypatch, 4, lambda n: 300 if n == 1 else 10)

    assert starts == [10_249, 10_499, 10_799, 11_049]
    _assert_stock_sync(starts, polls)


def test_a_wall_clock_step_back_does_not_stall_the_pulse(booted_world, monkeypatch):
    """Final review Minor 4. The pulse sleep read the wall clock
    (time.time), so a clock stepped back one hour made the loop sleep an
    hour, and with input held for the pulse the whole game froze. The
    pulse now runs on time.monotonic. current_time, the game's clock
    (what stock reads from gettimeofday), stays on the wall clock."""
    wall = {"now": 1_700_000_000.0}
    mono = {"now": 5_000.0}
    starts, timeouts, game_times = [], [], []
    passes = 4

    def poll():
        timeouts.append(server.timeout)
        wall["now"] += server.timeout  # select sleeps out its timeout
        mono["now"] += server.timeout
        if len(timeouts) > 10 * passes:
            monkeypatch.setattr(comm, "done", True)  # a runaway loop ends the test

    def pulse(out_set=None):
        starts.append(round(mono["now"] * 1000))
        game_times.append(merc.current_time)
        wall["now"] += 0.01
        mono["now"] += 0.01
        if len(starts) == 1:
            wall["now"] -= 3600  # the system clock steps back an hour
        if len(starts) == passes:
            monkeypatch.setattr(comm, "done", True)

    server = SimpleNamespace(port=4000, poll=poll, timeout=0.05)
    monkeypatch.setattr(time, "time", lambda: wall["now"])
    monkeypatch.setattr(time, "monotonic", lambda: mono["now"])
    monkeypatch.setattr(comm, "done", False)
    monkeypatch.setattr(comm, "harness_epoch", None)
    monkeypatch.setattr(comm, "harness_passes", 0)
    monkeypatch.setattr(merc, "current_time", merc.current_time)  # tick_clock moves it
    monkeypatch.setattr(merc, "boot_time", merc.boot_time)
    monkeypatch.setattr(comm.db, "boot_db", lambda: None)
    monkeypatch.setattr(comm.instance, "save", lambda: None)
    monkeypatch.setattr(comm.lifecycle, "on_boot", lambda *a, **k: None)
    monkeypatch.setattr(comm.lifecycle, "on_shutdown", lambda *a, **k: None)
    monkeypatch.setattr(update, "previous_pulse", -1)
    monkeypatch.setattr(comm, "game_pulse", pulse)

    comm.game_loop(server)

    assert len(starts) == passes
    pulse_s = merc.MILLISECONDS_PER_PULSE / 1000
    assert max(timeouts) <= pulse_s, timeouts
    gaps = [b - a for a, b in zip(starts, starts[1:])]
    assert gaps == [merc.MILLISECONDS_PER_PULSE] * (passes - 1), gaps
    # The game's clock follows the wall clock, step and all.
    assert game_times[1] <= game_times[0] - 3599


# --- comm.c 792-793 and 879: no client can freeze the output pass -----------


class _Hung(BaseException):
    """The deadline's alarm. Not an OSError (miniboa catches socket.error)
    and not an Exception (boundary.guard swallows those)."""


@contextlib.contextmanager
def _deadline(seconds):
    def ring(signum, frame):
        raise _Hung("blocked for %s s" % seconds)

    old = signal.signal(signal.SIGALRM, ring)
    signal.setitimer(signal.ITIMER_REAL, seconds)
    try:
        yield
    finally:
        signal.setitimer(signal.ITIMER_REAL, 0)
        signal.signal(signal.SIGALRM, old)


@pytest.fixture
def stuck_peer():
    """A real localhost TCP connection: the accepted socket (what miniboa
    hands init_descriptor) and a peer that never reads. Small buffers
    make it fill fast."""
    listener = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    listener.bind(("127.0.0.1", 0))
    listener.listen(1)
    peer = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    peer.setsockopt(socket.SOL_SOCKET, socket.SO_RCVBUF, 4096)
    peer.connect(listener.getsockname())
    accepted, addr = listener.accept()
    listener.close()
    accepted.setsockopt(socket.SOL_SOCKET, socket.SO_SNDBUF, 4096)
    yield accepted, addr
    accepted.close()
    peer.close()


def _fill(sock):
    """Send until the socket can take no more."""
    sock.setblocking(False)
    try:
        while True:
            sock.send(b"x" * 65536)
    except BlockingIOError:
        pass


def test_a_client_that_never_reads_cannot_freeze_the_game(
    booted_world, discord, connect, quiet_pulses, stuck_peer
):
    """Stock comm.c 879 makes every client socket non-blocking (FNDELAY).
    A write to a client that stopped reading then fails at once, and
    stock closes that client (process_output fails, 795-800). The port's
    client sockets were blocking, so 8 MB of output to such a client
    blocked the output pass, and the whole game, for good."""
    sock, addr = stuck_peer
    pc = make_pc(name="Pulsestuck", room_vnum=ROOM)
    d = connect(pc, sock, addr)
    try:
        d.send_buffer = "x" * 8_000_000
        d.send_pending = True
        started = time.monotonic()
        with _deadline(2.0):
            comm.game_pulse()
        assert time.monotonic() - started < 2.0
        assert not d.active  # the failed write drops the client, as stock does
        assert discord.drain() == []
    finally:
        _gone(pc)


def test_closing_a_client_that_never_reads_cannot_freeze_the_game(
    booted_world, discord, connect, stuck_peer
):
    """close_socket flushes what is waiting (stock write_to_descriptor).
    On a blocking socket to a client that stopped reading, that blocked."""
    sock, addr = stuck_peer
    pc = make_pc(name="Pulseclose", room_vnum=ROOM)
    d = connect(pc, sock, addr)
    try:
        d.send_buffer = "x" * 8_000_000
        with _deadline(2.0):
            comm.close_socket(d)
        assert d not in merc.descriptor_list
        assert discord.drain() == []
    finally:
        _gone(pc)


def test_a_socket_that_cannot_take_output_keeps_it_for_a_later_pass(
    booted_world, discord, connect, quiet_pulses, stuck_peer
):
    """Stock's output pass writes only to a socket select() put in
    out_set (comm.c 792-793). A full socket keeps its output, and its
    client, until it can take more. Without the check, the write failed
    and the client was dropped."""
    sock, addr = stuck_peer
    pc = make_pc(name="Pulsefull", room_vnum=ROOM)
    d = connect(pc, sock, addr)
    try:
        _fill(sock)
        _queue(d, "say waiting")
        comm.game_pulse()
        assert d.active
        assert "You say 'waiting'" in d.send_buffer
        assert discord.drain() == []
    finally:
        _gone(pc)


def test_one_broken_descriptor_does_not_cost_the_others_their_output(
    booted_world, discord, connect, quiet_pulses
):
    """Each descriptor's output runs under its own guard, as each
    command does. A failure is reported, reaches only that player, and
    does not count toward the halt breaker."""
    from rom24 import boundary

    alpha = make_pc(name="Pulsebroke", room_vnum=ROOM)
    bravo = make_pc(name="Pulsefine", room_vnum=ROOM)
    da, db_ = connect(alpha), connect(bravo)
    try:
        def broken():
            raise RuntimeError("output broke")

        # Newest first: da is walked after db_, so break db_ (walked first).
        assert merc.descriptor_list == [db_, da]
        db_.socket_send = broken
        _queue(da, "say still here")
        _queue(db_, "say lost")
        comm.game_pulse()

        assert "You say 'still here'" in _wire(da)
        [post] = discord.drain()
        assert "RuntimeError: output broke" in post
        assert "subsystem=output" in post
        assert boundary.breaker.tripped is False and len(boundary.breaker._times) == 0
    finally:
        _gone(alpha, bravo)
