"""Wave 4 Task 7: lockstep mode, the virtual clock and the harness commands.

The differential harness steps the stock C server and the port side by
side, one game-loop pass at a time, with the same random numbers. The C
half is tools/stock_c/patches/0002-harness.patch; tools/stock_c/README.md
is the contract the port must match:

- PYROM_HARNESS=1 turns the harness on. Unset, the command table and the
  game loop are exactly as before.
- PYROM_LOCKSTEP_PORT: listen on 127.0.0.1:<port> before boot, accept one
  controller after boot, then run one pass per control byte and echo the
  byte back after the pass's output. When the controller closes, stop.
- PYROM_EPOCH: current_time = epoch + passes / PULSE_PER_SECOND, where
  passes counts completed passes. Boot sees the epoch itself.
- rngseed <n> and rngstat: level 60, POS_DEAD, LOG_NORMAL, shown.
  rngseed prints nothing; rngstat prints "RNG calls: <count>\\n\\r".
"""
import contextlib
import logging
import os
import select
import socket
import subprocess
import sys
import threading
import time
from collections import OrderedDict
from types import SimpleNamespace

import pytest

from helpers import _room, make_pc, run
from rom24 import (
    comm,
    game_utils,
    hotfix,
    interp,
    living,
    merc,
    nanny,
    packs,
    pyom,
    settings,
    stock_rng,
    update,
)
from rom24.miniboa import TelnetServer
from rom24.miniboa.telnet import TelnetClient

ROOM = 3008  # The Defunct Reception: empty, lit, not safe
FAR_ROOM = 3005  # The Temple Square
EPOCH = 1_700_000_000
COMMANDS = os.path.join(settings.PACKS_DIR, "core", "commands")


def _free_port():
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.bind(("127.0.0.1", 0))
        return s.getsockname()[1]


def _connect(port, deadline=5.0):
    """The controller: connect as soon as the server listens."""
    end = time.monotonic() + deadline
    while True:
        try:
            sock = socket.create_connection(("127.0.0.1", port), timeout=deadline)
            sock.settimeout(deadline)
            return sock
        except ConnectionRefusedError:
            if time.monotonic() > end:
                raise
            time.sleep(0.01)


def _recv_exactly(sock, n):
    data = b""
    while len(data) < n:
        chunk = sock.recv(n - len(data))
        if not chunk:
            break
        data += chunk
    return data


@contextlib.contextmanager
def _loop(monkeypatch, env):
    """Run comm.boot_game, then comm.game_loop, in a thread (pyom.pyom()
    runs them in that order), with boot, the save and Discord
    stubbed out and game_pulse recording each pass and the clock it saw.
    Yields (events, controller or None, thread). On the way out the loop
    is told to stop and joined, before monkeypatch puts the real game
    back."""
    for name in ("PYROM_HARNESS", "PYROM_EPOCH", "PYROM_LOCKSTEP_PORT"):
        monkeypatch.delenv(name, raising=False)
    for name, value in env.items():
        monkeypatch.setenv(name, value)
    for name in ("harness_epoch", "harness_passes", "lockstep_listen", "lockstep_sock"):
        monkeypatch.setattr(comm, name, getattr(comm, name))
    monkeypatch.setattr(comm, "done", False)
    monkeypatch.setattr(comm, "shutdown_reason", None)
    monkeypatch.setattr(merc, "current_time", merc.current_time)
    events = []
    monkeypatch.setattr(comm.db, "boot_db", lambda: events.append(("boot", merc.current_time)))
    monkeypatch.setattr(comm.instance, "save", lambda: None)
    monkeypatch.setattr(comm.lifecycle, "on_boot", lambda *a, **k: None)
    monkeypatch.setattr(
        comm.lifecycle, "on_shutdown", lambda *a, **k: events.append(("shutdown", a[1]))
    )
    monkeypatch.setattr(comm, "tick_clock", _recording(comm.tick_clock, events, "tick"))
    monkeypatch.setattr(
        comm, "game_pulse", lambda out_set=None: events.append(("pass", merc.current_time))
    )
    monkeypatch.setattr(update, "previous_pulse", -1)
    server = SimpleNamespace(port=4000, timeout=0.05)

    def poll():
        events.append(("poll", server.timeout))
        time.sleep(server.timeout)  # miniboa's select sleeps out its timeout

    server.poll = poll
    errors = []

    def target():
        try:
            comm.boot_game(server)
            comm.game_loop(server)
        except BaseException as err:  # reported by the test, not lost in the thread
            errors.append(err)

    thread = threading.Thread(target=target, daemon=True)
    thread.start()
    controller = None
    try:
        if env.get("PYROM_HARNESS") == "1" and "PYROM_LOCKSTEP_PORT" in env:
            controller = _connect(int(env["PYROM_LOCKSTEP_PORT"]))
        yield events, controller, thread
    finally:
        if controller is not None:
            controller.close()
        comm.done = True
        thread.join(5)
        assert not thread.is_alive(), "the game loop did not stop"
        assert errors == []


def _recording(func, events, tag):
    def wrapper():
        events.append((tag,))
        return func()

    return wrapper


def _passes(events):
    return [e for e in events if e[0] == "pass"]


def _wait_for(predicate, deadline=5.0):
    end = time.monotonic() + deadline
    while not predicate():
        assert time.monotonic() < end, "timed out"
        time.sleep(0.005)


def test_one_pass_per_control_byte(booted_world, monkeypatch, caplog):
    """README "Lockstep protocol": no pass runs until a byte comes. Each
    byte runs one pass (the clock, then the socket poll with no sleep,
    then game_pulse), and the same byte comes back after it. Bytes sent
    together run that many passes and come back in order. When the
    controller closes, the loop ends cleanly."""
    env = {"PYROM_HARNESS": "1", "PYROM_LOCKSTEP_PORT": str(_free_port())}
    with caplog.at_level(logging.INFO, logger="rom24.comm"):
        with _loop(monkeypatch, env) as (events, controller, thread):
            time.sleep(0.2)
            assert _passes(events) == []  # no byte, no pass

            controller.sendall(b"\x07")
            assert _recv_exactly(controller, 1) == b"\x07"
            assert len(_passes(events)) == 1  # the pass ran before the ack
            boot = [e[0] for e in events].index("boot")
            assert [e[0] for e in events[boot + 1 :]] == ["tick", "poll", "pass"]
            assert ("poll", 0) in events  # the poll does not sleep

            controller.sendall(b"abc")
            assert _recv_exactly(controller, 3) == b"abc"
            assert len(_passes(events)) == 4

            controller.close()
            thread.join(5)
            assert not thread.is_alive()
            assert comm.done is True
            assert events[-1] == ("shutdown", "lockstep controller closed")
            assert len(_passes(events)) == 4
    assert "Lockstep: controller connected." in caplog.text
    assert "Lockstep: controller closed; shutting down." in caplog.text


def test_virtual_clock_advances_a_second_per_four_passes(booted_world, monkeypatch):
    """README "Virtual clock": boot sees current_time = PYROM_EPOCH, and
    the pass the k-th byte runs sees EPOCH + (k - 1) / 4."""
    env = {
        "PYROM_HARNESS": "1",
        "PYROM_EPOCH": str(EPOCH),
        "PYROM_LOCKSTEP_PORT": str(_free_port()),
    }
    with _loop(monkeypatch, env) as (events, controller, thread):
        controller.sendall(bytes(range(9)))
        assert _recv_exactly(controller, 9) == bytes(range(9))
        assert events[0] == ("tick",)
        assert ("boot", EPOCH) in events
        clocks = [clock for _, clock in _passes(events)]
        assert clocks == [EPOCH] * 4 + [EPOCH + 1] * 4 + [EPOCH + 2]


def test_virtual_clock_runs_in_real_time_without_lockstep(booted_world, monkeypatch):
    """README: the virtual clock works without lockstep too, with passes
    in real time. Each completed pass counts."""
    env = {"PYROM_HARNESS": "1", "PYROM_EPOCH": str(EPOCH)}
    with _loop(monkeypatch, env) as (events, controller, thread):
        _wait_for(lambda: len(_passes(events)) >= 6)
        comm.done = True
    clocks = [clock for _, clock in _passes(events)]
    assert clocks[:6] == [EPOCH] * 4 + [EPOCH + 1] * 2
    assert ("boot", EPOCH) in events


def test_without_the_harness_switch_the_loop_is_real_time_and_the_clock_is_real(
    booted_world, monkeypatch
):
    """PYROM_EPOCH and PYROM_LOCKSTEP_PORT do nothing without
    PYROM_HARNESS=1: no listener, passes by the wall clock, and
    current_time from time.time()."""
    port = _free_port()
    env = {"PYROM_EPOCH": str(EPOCH), "PYROM_LOCKSTEP_PORT": str(port)}
    with _loop(monkeypatch, env) as (events, controller, thread):
        _wait_for(lambda: len(_passes(events)) >= 2)
        with pytest.raises(ConnectionRefusedError):
            socket.create_connection(("127.0.0.1", port), timeout=1).close()
        comm.done = True
    now = int(time.time())
    assert all(abs(clock - now) < 60 for _, clock in _passes(events))
    assert comm.lockstep_sock is None


def test_tcp_nodelay_on_player_sockets_only_in_lockstep(booted_world, monkeypatch):
    """README "Lockstep protocol" 7: in lockstep mode each player socket
    gets TCP_NODELAY, so a pass's output is sent before its ack. Not
    otherwise."""
    monkeypatch.setattr(merc, "descriptor_list", [])
    with socket.create_server(("127.0.0.1", 0)) as listener:
        port = listener.getsockname()[1]

        def accept():
            peer = socket.create_connection(("127.0.0.1", port))
            sock, addr = listener.accept()
            return peer, sock, addr

        def nodelay(lockstep):
            monkeypatch.setattr(comm, "lockstep_sock", lockstep)
            peer, sock, addr = accept()
            with peer, sock:
                comm.init_descriptor(TelnetClient(sock, addr))
                return sock.getsockopt(socket.IPPROTO_TCP, socket.TCP_NODELAY)

        assert nodelay(None) == 0
        assert nodelay(object()) != 0


# --- rngseed and rngstat -----------------------------------------------------


def _load_harness_commands(monkeypatch):
    """Import the two command files the way packs.load_pack_code does,
    into a copy of cmd_table that monkeypatch puts back afterward."""
    monkeypatch.setattr(interp, "cmd_table", OrderedDict(interp.cmd_table))
    for name in ("do_rngseed", "do_rngstat"):
        monkeypatch.setattr(living.Living, name, None, raising=False)
        packs._import_file(os.path.join(COMMANDS, name + ".py"), "test_harness_" + name)


def _gone(*chars):
    for ch in chars:
        ch.extract(True)


def test_rngseed_and_rngstat_exist_only_with_the_harness_env(booted_world, discord, monkeypatch):
    """README "Harness commands". With PYROM_HARNESS unset the commands do
    not exist, so "rngseed" is no command. With PYROM_HARNESS=1 both are
    level 60, POS_DEAD, LOG_NORMAL and shown, ranked after every stock
    command. rngseed <n> is srandom(atoi(n)) and zeroes the count, and
    prints nothing; rngstat prints "RNG calls: <count>"."""
    monkeypatch.delenv("PYROM_HARNESS", raising=False)
    assert "rngseed" not in interp.cmd_table
    assert "rngstat" not in interp.cmd_table
    _load_harness_commands(monkeypatch)
    assert "rngseed" not in interp.cmd_table  # importing them without the switch adds nothing
    assert "rngstat" not in interp.cmd_table

    monkeypatch.setenv("PYROM_HARNESS", "1")
    _load_harness_commands(monkeypatch)
    for name in ("rngseed", "rngstat"):
        cmd = interp.cmd_table[name]
        assert (cmd.level, cmd.position, cmd.log, cmd.show) == (
            merc.ML,
            merc.POS_DEAD,
            merc.LOG_NORMAL,
            1,
        )
        assert name not in interp.COMMAND_ORDER  # after every stock command
    assert interp.find_command("rngs", merc.ML).name == "rngseed"
    assert interp.find_command("r", merc.ML).name == "rest"
    assert interp.find_command("rngseed", merc.ML - 1) is None

    imp = make_pc(name="Rngimp", room_vnum=ROOM, level=merc.ML)
    try:
        assert run(imp, "rngseed 5") == ""
        assert stock_rng.calls == 0
        got = [stock_rng.random() for _ in range(3)]
        stock_rng.srandom(5)
        assert got == [stock_rng.random() for _ in range(3)]

        game_utils.number_range(1, 100)
        game_utils.number_bits(3)
        count = stock_rng.calls
        assert count >= 2
        assert run(imp, "rngstat") == "RNG calls: %d\n" % count
        assert run(imp, "rngseed 0") == ""
        assert run(imp, "rngstat") == "RNG calls: 0\n"
        assert discord.drain() == []
    finally:
        _gone(imp)


def test_rngseed_seeds_like_srandom_of_atoi(booted_world, discord, monkeypatch):
    """Stock do_rngseed: one_argument, then srandom(atoi(arg)). The stream
    after "rngseed 77" is glibc's stream for seed 77, and the counter
    starts again at 0."""
    monkeypatch.setenv("PYROM_HARNESS", "1")
    _load_harness_commands(monkeypatch)
    imp = make_pc(name="Rngseeder", room_vnum=ROOM, level=merc.ML)
    try:
        stock_rng.srandom(77)
        want = [stock_rng.random() for _ in range(5)]
        for line in ("rngseed 77", "rngseed  77abc", "rngseed '77'"):
            game_utils.number_mm()
            run(imp, line)
            assert stock_rng.calls == 0
            assert [stock_rng.random() for _ in range(5)] == want, line
        assert discord.drain() == []
    finally:
        _gone(imp)


def test_harness_commands_log_and_snoop_like_normal_commands(
    booted_world, discord, monkeypatch, caplog
):
    """README "Harness commands": they are LOG_NORMAL, so under log all
    the line is logged ("Log <name>: rngstat") and a snooper gets
    "% rngstat"."""
    monkeypatch.setenv("PYROM_HARNESS", "1")
    _load_harness_commands(monkeypatch)
    monkeypatch.setattr(settings, "LOGALL", True)
    imp = make_pc(name="Harnessimp", room_vnum=ROOM, level=merc.ML)
    snooped = []
    imp.desc.snoop_by = SimpleNamespace(send=snooped.append)
    try:
        with caplog.at_level(logging.INFO):
            run(imp, "rngstat")
            run(imp, "rngseed 5")
        assert "Log Harnessimp: rngstat" in caplog.text
        assert "Log Harnessimp: rngseed 5" in caplog.text
        assert "".join(snooped) == "% rngstat\n% rngseed 5\n"
        assert discord.drain() == []
    finally:
        imp.desc.snoop_by = None
        _gone(imp)


def test_the_port_reads_its_game_port_from_the_environment(tmp_path):
    """The differential runner (Task 8) starts the port on a free port
    with PYROM_PORT. Unset, the port is 1337 as before. A fresh process
    imports settings, so this test's own settings stay as they are."""
    env = dict(os.environ)
    for name in ("PYROM_WORLD_DIR", "PYROM_PLAYER_DIR", "PYROM_SYSTEM_DIR"):
        env[name] = str(tmp_path / name)
    code = "from rom24 import settings; print(settings.PORT)"

    def port(value):
        env.pop("PYROM_PORT", None)
        if value is not None:
            env["PYROM_PORT"] = value
        out = subprocess.run(
            [sys.executable, "-c", code], env=env, check=True, capture_output=True, text=True
        )
        return out.stdout.strip()

    assert port("4123") == "4123"
    assert port(None) == "1337"


# --- Boot time under the virtual clock ---------------------------------------


def test_time_shows_the_virtual_boot_time(booted_world, discord, monkeypatch):
    """Stock main() sets str_boot_time = ctime(&current_time) before boot,
    after the harness patch's harness_init has set current_time to
    ROM_EPOCH. So `time` shows the epoch as the start-up time. The port
    showed the wall clock (pyom.startup_time)."""
    monkeypatch.setattr(merc, "boot_time", merc.boot_time)
    env = {
        "PYROM_HARNESS": "1",
        "PYROM_EPOCH": str(EPOCH),
        "PYROM_LOCKSTEP_PORT": str(_free_port()),
    }
    with _loop(monkeypatch, env) as (events, controller, thread):
        controller.sendall(b"x")
        assert _recv_exactly(controller, 1) == b"x"
    # stock ctime(): "%a %b %e %H:%M:%S %Y", the day padded with a space
    started = time.strftime("%a %b %e %H:%M:%S %Y", time.localtime(EPOCH))
    assert started == time.ctime(EPOCH)
    pc = make_pc(name="Harnesstime", room_vnum=ROOM)
    try:
        out = run(pc, "time")
        assert "ROM started up at %s\n\nThe system time is " % started in out
        assert discord.drain() == []
    finally:
        _gone(pc)


# --- Real sockets, one lockstep pass at a time -------------------------------
#
# Stock game_loop_unix makes one select at the top of each pass (comm.c
# 683-698). Its out_set decides who gets output in the output pass
# (788-793), and the accept runs after it (707-708). So:
# - a new connection gets its greeting in the pass after its accept;
# - a socket that was full at the top of the pass keeps its output, even
#   if it drains before the output pass;
# - output goes out only in the output pass, never in the poll.
# The port's poll keeps that select's result as server.out_set.


@pytest.fixture
def lockstep(booted_world, monkeypatch):
    """A real TelnetServer on a free localhost port, wired as pyom wires
    it, with an empty descriptor list, the pulse counters pinned (no area,
    mob, violence, tick or music update), and a lockstep controller on a
    socketpair. step() runs one comm.lockstep_step and reads its ack."""
    monkeypatch.setattr(merc, "descriptor_list", [])
    for counter in ("pulse_area", "pulse_npc", "pulse_violence", "pulse_point", "pulse_music"):
        monkeypatch.setattr(update, counter, 10**6)
    monkeypatch.setattr(hotfix, "poll_files", lambda: None)
    monkeypatch.setattr(update, "aggr_update", lambda: None)
    monkeypatch.setattr(merc, "current_time", merc.current_time)
    for name in ("harness_epoch", "harness_passes", "lockstep_sock"):
        monkeypatch.setattr(comm, name, getattr(comm, name))
    server = TelnetServer(port=0, address="127.0.0.1")
    server.on_connect = comm.init_descriptor
    server.on_disconnect = pyom.on_disconnect
    server.keep_inactive = pyom.keep_inactive  # as pyom.pyom wires it (wave 6 Task 2)
    controller, game_side = socket.socketpair()
    controller.settimeout(5)
    comm.lockstep_sock = game_side
    peers = []

    def connect(rcvbuf=None):
        peer = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        if rcvbuf:
            peer.setsockopt(socket.SOL_SOCKET, socket.SO_RCVBUF, rcvbuf)
        peer.connect(server.server_socket.getsockname())
        peers.append(peer)
        return peer

    def step():
        controller.sendall(b"s")
        assert comm.lockstep_step(server) is True
        assert controller.recv(1) == b"s"

    try:
        yield SimpleNamespace(server=server, connect=connect, step=step)
    finally:
        for peer in peers:
            peer.close()
        server.stop()
        controller.close()
        game_side.close()


def _read(peer, wait=0.3):
    """What the peer can read within `wait` seconds of quiet."""
    out = b""
    while select.select([peer], [], [], wait)[0]:
        chunk = peer.recv(65536)
        if not chunk:
            break
        out += chunk
    return out


def _player(lockstep, name):
    """A playing character on a real connection: connect, accept (one
    pass), and bind a Pc to the new descriptor the way login does."""
    peer = lockstep.connect()
    before = list(merc.descriptor_list)
    lockstep.step()
    [d] = [d for d in merc.descriptor_list if d not in before]
    pc = make_pc(name=name, room_vnum=ROOM)
    d.character = pc
    pc.desc = d
    pc.send = d.send
    d.set_connected(nanny.con_playing)
    pc.prompt = "<P> "
    pc.comm.set_bit(merc.COMM_PROMPT)
    pc.comm.rem_bit(merc.COMM_COMPACT)
    d.send_buffer = ""  # drop the greeting
    d.send_pending = False
    return peer, d, pc


def test_a_new_connection_is_greeted_in_the_pass_after_its_accept(lockstep, discord):
    """The pass that accepts a socket made its out_set before the accept,
    so the greeting waits for the next pass (README "Stock timing to
    expect"). Then all of the pass's output leaves the server before the
    ack: nothing is left in the descriptor's buffer when the ack comes."""
    peer = lockstep.connect()
    lockstep.step()  # pass 1: the accept
    [d] = merc.descriptor_list
    assert "By what name" in d.send_buffer  # made, not sent
    assert _read(peer) == b""

    lockstep.step()  # pass 2: the greeting
    assert d.send_buffer == ""
    assert b"By what name" in _read(peer)
    assert peer.getsockopt(socket.IPPROTO_TCP, socket.TCP_NODELAY) == 0  # the client's own
    assert d.sock.getsockopt(socket.IPPROTO_TCP, socket.TCP_NODELAY) != 0
    assert discord.drain() == []


def test_a_socket_full_at_the_poll_keeps_its_output_until_the_next_pass(lockstep, discord):
    """The output pass uses the poll's snapshot, not a fresh select: a
    socket that could take nothing at the top of the pass gets nothing
    this pass, even if its client drained it before the output pass."""
    peer = lockstep.connect(rcvbuf=4096)
    lockstep.step()
    [d] = merc.descriptor_list
    d.sock.setsockopt(socket.SOL_SOCKET, socket.SO_SNDBUF, 4096)
    lockstep.step()
    _read(peer)
    server = lockstep.server
    try:
        d.sock.send(b"x" * 10_000_000)  # fill it (non-blocking: a part goes)
    except BlockingIOError:
        pass
    while select.select([], [d.sock], [], 0)[1]:
        try:
            d.sock.send(b"x" * 65536)
        except BlockingIOError:
            break
    d.send("Held for a pass.\n")

    # One pass, split open: the poll, the client drains, then game_pulse.
    server.timeout = 0
    server.poll_sends = False
    server.poll()
    assert d not in server.out_set
    deadline = time.monotonic() + 5
    while not select.select([], [d.sock], [], 0)[1]:
        peer.recv(1 << 20)
        assert time.monotonic() < deadline
    comm.game_pulse(server.out_set)
    assert "Held for a pass." in d.send_buffer

    lockstep.step()  # the next pass: now it is in the snapshot
    assert d.send_buffer == ""
    assert b"Held for a pass." in _read(peer)
    assert discord.drain() == []


def test_a_snooper_walked_after_its_victim_gets_the_snoop_in_the_same_pass(
    lockstep, discord
):
    """The output pass decides who is due as it walks (comm.c 789-791):
    the victim's process_output gives its snooper the snoop text, and the
    snooper, walked later, sends it in the same pass, as its socket was
    in the poll's out_set. The snooper is in another room and the victim
    types nothing, so the snooper has no output of its own before the
    output pass: only a due test made during the walk sends it."""
    s_peer, s_d, snooper = _player(lockstep, "Lockspy")
    v_peer, v_d, victim = _player(lockstep, "Lockvictim")
    t_peer, t_d, talker = _player(lockstep, "Locktalker")
    try:
        snooper.in_room.get(snooper)
        _room(FAR_ROOM).put(snooper)
        # newest first: the talker, then the victim, then the snooper
        assert merc.descriptor_list == [t_d, v_d, s_d]
        v_d.snoop_by = s_d
        t_peer.sendall(b"say watched\r\n")
        time.sleep(0.05)
        lockstep.step()
        assert b"Locktalker says 'watched'" in _read(v_peer)
        seen = _read(s_peer)
        assert b"Lockvictim> " in seen
        assert b"Locktalker says 'watched'" in seen
        assert discord.drain() == []
    finally:
        v_d.snoop_by = None
        _gone(victim, snooper, talker)


def test_a_lost_link_shows_in_the_pass_its_socket_closed_with_one_prompt(lockstep, discord):
    """Stock reads a closed socket in the input pass of the pass whose
    select saw it, closes it there (comm.c 739-746: save, outtop = 0,
    close_socket), and the room's "$n has lost $s link." goes out in that
    pass's output pass with one prompt. The port's poll wrote it itself,
    with a prompt of its own, a pass late."""
    a_peer, a_d, alpha = _player(lockstep, "Locklost")
    b_peer, b_d, bravo = _player(lockstep, "Lockstays")
    try:
        _read(b_peer)
        a_peer.close()
        b_peer.sendall(b"say still here\r\n")
        time.sleep(0.05)
        lockstep.step()  # the pass whose poll sees the closed socket

        seen = _read(b_peer).decode("latin-1")
        assert "Locklost has lost its link." in seen  # make_pc: neuter
        assert "You say 'still here'" in seen
        assert seen.count("<P> ") == 1
        assert a_d not in merc.descriptor_list
        assert alpha.desc is None
        assert discord.drain() == []

        lockstep.step()  # the next poll closes the socket, and sends nothing
        assert _read(b_peer) == b""
        assert a_d.fileno not in lockstep.server.clients
    finally:
        _gone(alpha, bravo)


def test_the_poll_sends_output_only_outside_lockstep(lockstep, discord):
    """Real time keeps miniboa's poll writing waiting output between
    passes; lockstep turns that off, so output goes out only in the
    output pass."""
    peer = lockstep.connect()
    lockstep.step()
    lockstep.step()
    _read(peer)
    [d] = merc.descriptor_list
    server = lockstep.server

    d.send("Between passes.\n")
    server.timeout = 0
    server.poll_sends = False
    server.poll()
    assert _read(peer, 0.1) == b""
    assert server.out_set == {d}  # lockstep: the pass's snapshot
    server.poll_sends = True
    server.poll()
    assert b"Between passes." in _read(peer)
    # Real time: the poll's own writes would make a snapshot stale, so it
    # keeps none, and the output pass takes a fresh select.
    assert server.out_set is None
    assert discord.drain() == []


def _fill(sock):
    """Send until the socket can take no more."""
    try:
        while True:
            sock.send(b"x" * 65536)
    except BlockingIOError:
        pass


def test_real_time_keeps_a_client_whose_socket_the_poll_left_full(
    lockstep, discord, monkeypatch
):
    """One real-time comm.game_loop iteration (no harness). miniboa's poll
    writes waiting output itself (poll_sends on), after its select. A
    snapshot of writable sockets taken before those writes is stale, so
    the real-time output pass takes a fresh select (game_pulse() with no
    out_set), as before Task 7. A socket the poll left full keeps its
    client and the pass's new output for a later pass. Writing to it
    would fail with EAGAIN and drop the player (stock's failed
    write_to_descriptor). Stock never writes between its select and its
    output pass; only lockstep, where the poll sends nothing, uses the
    poll's snapshot."""
    server = lockstep.server
    peer = lockstep.connect(rcvbuf=4096)
    lockstep.step()
    [d] = merc.descriptor_list
    d.sock.setsockopt(socket.SOL_SOCKET, socket.SO_SNDBUF, 4096)
    lockstep.step()  # greeted
    _read(peer)

    monkeypatch.setattr(comm, "lockstep_sock", None)  # real time
    for name in ("PYROM_HARNESS", "PYROM_EPOCH", "PYROM_LOCKSTEP_PORT"):
        monkeypatch.delenv(name, raising=False)
    monkeypatch.setattr(comm, "done", False)
    monkeypatch.setattr(comm, "shutdown_reason", None)
    monkeypatch.setattr(merc, "boot_time", merc.boot_time)
    monkeypatch.setattr(comm.db, "boot_db", lambda: None)
    monkeypatch.setattr(comm.instance, "save", lambda: None)
    monkeypatch.setattr(comm.lifecycle, "on_boot", lambda *a, **k: None)
    monkeypatch.setattr(comm.lifecycle, "on_shutdown", lambda *a, **k: None)
    monkeypatch.setattr(update, "previous_pulse", 0)
    monkeypatch.setattr(update, "get_precise_time", lambda: 10_000)  # a pass is due now
    server.poll_sends = True

    d.send("Held output.\n")  # waiting: the real-time poll writes it
    real_poll = server.poll

    def poll():
        real_poll()
        # The poll's writes can leave the socket full. Fill it here, after
        # the poll's select, so that is certain.
        _fill(d.sock)
        d.send("After the poll.\n")  # this pass's new output

    real_pulse = comm.game_pulse
    passes = []

    def pulse(*args, **kwargs):
        passes.append((args, kwargs))
        real_pulse(*args, **kwargs)
        comm.done = True  # one iteration

    monkeypatch.setattr(server, "poll", poll)
    monkeypatch.setattr(comm, "game_pulse", pulse)

    comm.boot_game(server)
    comm.game_loop(server)

    assert len(passes) == 1
    assert d.active and d in merc.descriptor_list
    assert "After the poll." in d.send_buffer
    assert b"Held output." in _read(peer)  # the poll's write, then the fill

    comm.game_pulse()  # drained: the next pass sends it
    assert d.send_buffer == ""
    assert b"After the poll." in _read(peer)
    assert discord.drain() == []
