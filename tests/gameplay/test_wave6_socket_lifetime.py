"""Parity wave 6 Task 2: a lost connection's socket stays open until the
game closes it (owner decision 3, 2026-10-14; wave-6 backlog Owner
decision 3, Robustness 1, Tests 9 and 10). Stock is ROM 2.4b6
(.superpowers/ref/rom24b6/src).

Stock holds a socket until close_socket closes it (comm.c 1022,
`close(dclose->descriptor)`). A failed read closes it in the input pass
(game_loop_unix 739-746). So no new connection can get the number of a
descriptor that is still in descriptor_list.

In real time, miniboa polls several times a pulse. The poll that reads
end of file marks the client inactive. Before this task, the next poll
dropped the client and closed its OS socket at once, while the game
still listed the descriptor until the input pass (parity wave 5 Task 5).
For under one pulse, a new connection could get the same number. Now
pyom gives miniboa a keep hook (pyom.keep_inactive): a client whose
descriptor is still listed stays in the server's table, its socket open,
until the game closes it.

The port sends every line end as "\\r\\n" (ruled 2026-10-12, Task 8 fix
round 1). So stock's "\\n\\r" is "\\r\\n" in the bytes below.
"""

import fcntl
import logging
import os
import resource
import select
import signal
import socket
import sys
import time

import pytest
from helpers import make_pc
from test_wave5_lost_link import ROOM, WATCHER_FIRST, _gone, _play, _read

from rom24 import comm, handler_pc, instance, merc, pyom, settings
from rom24.miniboa import asyncio as mb
from rom24.miniboa.telnet import TelnetClient

SNOOP_ROOM = 3001  # the snooper watches from another room
VICTIM_LEFT = b"Your victim has left the game.\r\n"  # stock close_socket 969-970


@pytest.fixture
def net(booted_world, monkeypatch, quiet_pulses):
    """A real TelnetServer on a free localhost port, wired as pyom.pyom
    wires it: comm.init_descriptor, pyom.on_disconnect (each call is
    noted) and the keep hook pyom.keep_inactive. Yields (server, dial,
    poll_until, disconnects). dial() connects a peer and returns (peer,
    the server's new descriptor)."""
    monkeypatch.setattr(merc, "descriptor_list", [])
    monkeypatch.setattr(settings, "PROXY_PROTOCOL", False, raising=False)
    # Not the first player ever, so no promotion to implementor.
    open(os.path.join(settings.PLAYER_DIR, "someone"), "w").close()
    server = mb.TelnetServer(port=0, address="127.0.0.1", timeout=0)
    server.on_connect = comm.init_descriptor
    disconnects = []

    def on_disconnect(d):
        disconnects.append(d)
        pyom.on_disconnect(d)

    server.on_disconnect = on_disconnect
    server.keep_inactive = pyom.keep_inactive
    port = server.server_socket.getsockname()[1]
    peers = []

    def poll_until(done, seconds=3.0):
        deadline = time.monotonic() + seconds
        while not done():
            if time.monotonic() > deadline:
                pytest.fail("the server never got there")
            server.timeout = 0.01
            server.poll()

    def dial():
        before = set(server.clients.values())
        peer = socket.create_connection(("127.0.0.1", port), timeout=2)
        peers.append(peer)
        poll_until(lambda: set(server.clients.values()) - before)
        [d] = set(server.clients.values()) - before
        return peer, d

    yield server, dial, poll_until, disconnects
    for d in list(merc.descriptor_list):
        comm.close_socket(d)
    for peer in peers:
        peer.close()
    server.stop()


def _pfile(name):
    return os.path.join(handler_pc.pfile_dir(name), "player.json")


def test_a_lost_link_keeps_its_socket_until_the_input_pass(net, discord, caplog):
    """The real-time order: the hang-up, two polls, a new connection, the
    input pass, then the poll after it. The socket stays open, and the
    client stays in miniboa's table, until close_socket closes it (stock
    comm.c 1022) in the input pass (739-746). So the new connection gets
    another number. The next poll then drops the client and calls
    on_disconnect once, which finds nothing left to close."""
    server, dial, poll_until, disconnects = net
    watcher = make_pc(name="Watcher", room_vnum=ROOM)
    revb = make_pc(name="Revb", room_vnum=ROOM)
    revb.sex = merc.SEX_MALE
    try:
        peer_r, dr = dial()
        peer_w, dw = dial()
        _play(dw, watcher)
        _play(dr, revb)
        assert merc.descriptor_list == [dw, dr]
        _read(peer_w)
        _read(peer_r)
        assert not os.path.exists(_pfile("Revb"))

        peer_r.close()
        poll_until(lambda: not dr.active)  # end of file
        assert dr.input_lost
        server.poll()
        server.poll()
        assert dr.sock.fileno() != -1, "the poll closed the socket the game still lists"
        assert server.clients.get(dr.fileno) is dr
        assert dr in merc.descriptor_list
        assert revb.desc is dr
        assert disconnects == []

        # A new connection now gets another descriptor number.
        peer_n, dn = dial()
        assert dn.fileno != dr.fileno
        assert server.clients[dr.fileno] is dr
        assert merc.descriptor_list == [dn, dw, dr]
        assert disconnects == []
        assert _read(peer_w, wait=0.05) == b""

        comm.game_pulse()  # the input pass closes Revb (close_lost_socket)
        assert dr not in merc.descriptor_list
        assert revb.desc is None
        assert dr.sock.fileno() == -1  # close_socket closed it (comm.c 1022)
        assert os.path.exists(_pfile("Revb"))  # saved first (comm.c 742-743)
        assert _read(peer_w) == WATCHER_FIRST
        assert server.clients.get(dr.fileno) is dr  # until the next poll
        assert disconnects == []

        server.poll()
        assert dr.fileno not in server.clients
        assert disconnects == [dr]
        server.poll()
        assert disconnects == [dr]

        # The second close did nothing: no second message, no error, and
        # the new connection is untouched.
        assert _read(peer_w, wait=0.05) == b""
        assert revb.instance_id in instance.characters  # link-dead in the world
        assert server.clients[dn.fileno] is dn and dn.active
        assert merc.descriptor_list == [dn, dw]
        assert "on_disconnect raised" not in caplog.text
        assert discord.drain() == []
    finally:
        _gone(watcher, revb)


def test_a_quit_client_is_dropped_at_the_next_poll(net, discord):
    """quit closes its own descriptor (close_socket takes it off the list
    and closes the socket, comm.c 1022). The keep hook does not hold it:
    the next poll drops the client and calls on_disconnect, as before."""
    server, dial, poll_until, disconnects = net
    revb = make_pc(name="Revb", room_vnum=ROOM)
    try:
        peer_r, dr = dial()
        _play(dr, revb)
        _read(peer_r)
        peer_r.sendall(b"quit\r\n")
        poll_until(lambda: dr.cmd_ready)
        comm.game_pulse()
        assert dr not in merc.descriptor_list
        assert not dr.active
        assert dr.sock.fileno() == -1
        server.poll()
        assert dr.fileno not in server.clients
        assert disconnects == [dr]
        assert discord.drain() == []
    finally:
        _gone(revb)


def test_an_unlisted_lost_link_is_closed_at_the_next_poll(net, discord):
    """A descriptor already gone from merc.descriptor_list cannot reach
    the input pass. The keep hook does not hold it, so the poll after the
    hang-up closes it (pyom.on_disconnect), closes its socket and drops
    the client, as before."""
    server, dial, poll_until, disconnects = net
    revb = make_pc(name="Revb", room_vnum=ROOM)
    try:
        peer_r, dr = dial()
        _play(dr, revb)
        _read(peer_r)
        merc.descriptor_list.remove(dr)
        peer_r.close()
        poll_until(lambda: not dr.active)
        assert dr.sock.fileno() != -1
        server.poll()
        assert disconnects == [dr]
        assert dr.fileno not in server.clients
        assert dr.sock.fileno() == -1
        assert revb.desc is None
        assert discord.drain() == []
    finally:
        _gone(revb)


def test_an_overflow_close_is_dropped_at_the_next_poll(net, discord, caplog):
    """Wave 6 Task 1: output that would reach 32000 characters closes
    the descriptor (stock comm.c write_to_buffer 1485-1488). close_socket
    takes it off the list and closes the socket, so the keep hook does not
    hold it: the next poll drops the client."""
    server, dial, poll_until, disconnects = net
    revb = make_pc(name="Revb", room_vnum=ROOM)
    try:
        peer_r, dr = dial()
        _play(dr, revb)
        _read(peer_r)
        with caplog.at_level(logging.ERROR, logger="rom24.comm"):
            dr.send("x" * comm.OUTPUT_CAP)
        assert "Buffer overflow. Closing." in caplog.text
        assert dr not in merc.descriptor_list
        assert dr.sock.fileno() == -1
        server.poll()
        assert dr.fileno not in server.clients
        assert disconnects == [dr]
        assert discord.drain() == []
    finally:
        _gone(revb)


def test_a_snooper_hears_its_victim_leave_once(net, discord):
    """Stock close_socket (comm.c 967-982): the snooper gets "Your victim
    has left the game." and the link is cut. On the deferred close the
    victim's output is dropped first (comm.c 744, outtop = 0), so the
    snooper gets that line alone, once: not at the polls before the input
    pass, and not again at the close the poll after it repeats."""
    server, dial, poll_until, disconnects = net
    snooper = make_pc(name="Snooper", room_vnum=SNOOP_ROOM, level=60)
    revb = make_pc(name="Revb", room_vnum=ROOM)
    try:
        peer_r, dr = dial()
        peer_s, ds = dial()
        _play(dr, revb)
        _play(ds, snooper)
        dr.snoop_by = ds
        _read(peer_r)
        _read(peer_s)

        peer_r.close()
        poll_until(lambda: not dr.active)
        server.poll()
        server.poll()
        assert dr.snoop_by is ds
        assert _read(peer_s, wait=0.05) == b""

        comm.game_pulse()
        heard = _read(peer_s)
        assert heard.count(VICTIM_LEFT) == 1
        assert heard.startswith(b"\r\n" + VICTIM_LEFT)  # write_to_buffer 1471-1476
        assert dr.snoop_by is None
        assert ds.snoop_by is None

        server.poll()
        server.poll()
        assert disconnects == [dr]
        assert _read(peer_s, wait=0.05) == b""
        assert discord.drain() == []
    finally:
        _gone(snooper, revb)


def test_pyom_wires_the_keep_hook(monkeypatch):
    """pyom.pyom gives the server the keep hook: a client is kept while
    its descriptor is in merc.descriptor_list, and only then."""
    made = []

    class _Server:
        def __init__(self, port):
            made.append(self)

    monkeypatch.setattr(pyom, "TelnetServer", _Server)
    monkeypatch.setattr(pyom, "init_monitoring", lambda: None)
    monkeypatch.setattr(pyom, "game_loop", lambda server: None)
    # The boot runs before the game loop, in comm.boot_game (wave 7).
    monkeypatch.setattr(pyom.comm, "boot_game", lambda server: None)
    monkeypatch.setattr(signal, "signal", lambda signum, handler: None)
    monkeypatch.setattr(sys, "path", list(sys.path))
    pyom.pyom()
    [server] = made
    assert server.keep_inactive is pyom.keep_inactive
    assert server.on_disconnect is pyom.on_disconnect

    listed, unlisted = object(), object()
    monkeypatch.setattr(merc, "descriptor_list", [listed])
    assert pyom.keep_inactive(listed) is True
    assert pyom.keep_inactive(unlisted) is False


# --- miniboa alone ----------------------------------------------------------


def test_a_kept_client_is_in_no_list_and_keeps_its_socket(monkeypatch):
    """miniboa with a keep hook (and no merc): an inactive client the hook
    keeps gets no on_disconnect, no close and no delete, and it is in
    neither the read list nor the send list, so nothing is read from it
    or written to it. Once the hook lets it go, the next poll closes and
    drops it. A client the hook does not keep is closed at once."""
    disconnected = []
    pairs = [socket.socketpair() for _ in range(2)]
    server = mb.TelnetServer(
        port=0, address="127.0.0.1", on_disconnect=disconnected.append, timeout=0
    )
    try:
        (kept_peer, kept_sock), (gone_peer, gone_sock) = pairs
        kept = TelnetClient(kept_sock, ("127.0.0.1", 5001))
        gone = TelnetClient(gone_sock, ("127.0.0.1", 5002))
        server.clients = {kept.fileno: kept, gone.fileno: gone}
        held = [kept]
        server.keep_inactive = lambda c: c in held
        kept.send("waiting output\r\n")
        assert kept.send_pending
        kept_peer.sendall(b"look\r\n")
        kept.deactivate()
        gone.deactivate()

        lists = []
        real_wait_fds = mb.wait_fds

        def spy(rlist, wlist, timeout, *args, **kwargs):
            lists.append((list(rlist), list(wlist)))
            return real_wait_fds(rlist, wlist, timeout, *args, **kwargs)

        monkeypatch.setattr(mb, "wait_fds", spy)
        server.poll()
        server.poll()
        assert disconnected == [gone]
        assert gone.sock.fileno() == -1
        assert gone.fileno not in server.clients
        assert server.clients[kept.fileno] is kept
        assert kept.sock.fileno() != -1
        assert all(kept.fileno not in r and kept.fileno not in w for r, w in lists)
        assert kept.bytes_sent == 0 and kept.bytes_received == 0
        kept_peer.setblocking(False)
        with pytest.raises(BlockingIOError):
            kept_peer.recv(100)  # nothing was written to it

        held.clear()
        server.poll()
        assert disconnected == [gone, kept]
        assert kept.fileno not in server.clients
        assert kept.sock.fileno() == -1
    finally:
        server.stop()
        for pair in pairs:
            for s in pair:
                s.close()


def test_the_keep_hook_defaults_to_keeping_nothing():
    """A server nobody gives a hook keeps no inactive client (miniboa
    never imports merc)."""
    server = mb.TelnetServer(port=0, address="127.0.0.1", timeout=0)
    try:
        assert server.keep_inactive(object()) is False
    finally:
        server.stop()


# --- POLLNVAL (backlog Robustness 1) ----------------------------------------


@pytest.fixture
def high_fds():
    """Room for descriptors of 1024 or more, and a way to make one: a
    socket object that owns a free descriptor number at or above 1024
    (fcntl F_DUPFD takes the lowest free number from 1024 up, so it never
    replaces an open one). Each socket made is closed afterward, unless
    its number was given up (detached)."""
    soft, hard = resource.getrlimit(resource.RLIMIT_NOFILE)
    if hard < 1100:
        pytest.skip("the hard RLIMIT_NOFILE is below 1100")
    if soft < 1100:
        resource.setrlimit(resource.RLIMIT_NOFILE, (min(hard, 4096), hard))
    made = []

    def make():
        a, b = socket.socketpair()
        high = socket.socket(fileno=fcntl.fcntl(b.fileno(), fcntl.F_DUPFD, 1024))
        b.close()
        made.extend([a, high])
        return a, high

    yield make
    for s in made:
        s.close()
    resource.setrlimit(resource.RLIMIT_NOFILE, (soft, hard))


def test_wait_fds_reports_pollnval(high_fds):
    """select.poll gives POLLNVAL for a registered number that is not
    open. wait_fds puts each item whose number came back so in
    `invalid` (both lists, in order), and in neither ready list. Without
    `invalid` it still returns."""
    _, high = high_fds()
    number = high.detach()
    os.close(number)  # no socket object owns this number now
    invalid = []
    assert mb.wait_fds([number], [number], 0, invalid=invalid) == ([], [])
    assert invalid == [number, number]
    assert mb.wait_fds([number], [number], 0) == ([], [])


def test_the_select_path_is_unchanged(monkeypatch):
    """Below 1024 wait_fds is select.select, `invalid` or not."""
    seen = []

    def fake_select(r, w, x, t):
        seen.append((list(r), list(w), t))
        return list(r), list(w), []

    monkeypatch.setattr(mb.select, "select", fake_select)
    invalid = []
    assert mb.wait_fds([7], [8], 0.25, invalid=invalid) == ([7], [8])
    assert seen == [([7], [8], 0.25)]
    assert invalid == []


def test_a_client_closed_behind_the_servers_back_is_dropped(high_fds, caplog):
    """A registered client's descriptor (1024 or more, so the poll path)
    is closed behind the server's back: os.close on the very number its
    socket holds. The poll logs one WARNING and deactivates the client;
    nothing raises (a raise would reach the circuit breaker). The client's
    socket gives up the number unclosed: it may already belong to another
    file. The next poll hands the client to on_disconnect once and drops
    it."""
    disconnected = []
    server = mb.TelnetServer(
        port=0, address="127.0.0.1", on_disconnect=disconnected.append, timeout=0
    )
    _, high = high_fds()
    client = TelnetClient(high, ("127.0.0.1", 5003))
    number = client.fileno
    try:
        assert number >= 1024
        server.clients[number] = client
        os.close(number)  # behind the server's back
        with caplog.at_level(logging.WARNING, logger=mb.__name__):
            server.poll()
        warnings = [r for r in caplog.records if r.name == mb.__name__]
        assert len(warnings) == 1
        assert warnings[0].levelno == logging.WARNING
        assert "POLLNVAL" in warnings[0].getMessage()
        assert str(number) in warnings[0].getMessage()
        assert not client.active
        assert client.sock.fileno() == -1  # the number is given up, not closed
        server.poll()
        assert disconnected == [client]
        assert number not in server.clients
        server.poll()
        assert disconnected == [client]
        assert len([r for r in caplog.records if r.name == mb.__name__]) == 1
    finally:
        # Never let this socket object close the number: another file may
        # hold it by now.
        if client.sock.fileno() != -1:
            client.sock.detach()
        server.stop()


class _NvalPoll:
    """A stand-in for select.poll: every registered number in `nval`
    comes back POLLNVAL, and nothing else is ready."""

    def __init__(self, nval):
        self.nval = nval
        self.registered = {}

    def register(self, fd, mask):
        self.registered[fd] = mask

    def poll(self, timeout=None):
        return [(fd, select.POLLNVAL) for fd in self.registered if fd in self.nval]


class _DetachSock:
    """A socket stand-in that notes detach and close."""

    def __init__(self, fileno):
        self._fileno = fileno
        self.detached = False
        self.closed = False

    def fileno(self):
        return -1 if self.detached or self.closed else self._fileno

    def detach(self):
        self.detached = True
        return self._fileno

    def close(self):
        self.closed = True


def test_pollnval_on_a_waiting_proxy_connection_or_the_listener(monkeypatch, caplog):
    """The other registered numbers: a connection still waiting for its
    PROXY header is dropped, its number given up unclosed; the listener
    gives up its number too and is never polled again (wave 7 Task 5),
    so a dead listener cannot spin the loop or log again. Each logs once,
    and nothing raises."""
    monkeypatch.setattr(mb.select, "poll", lambda: _NvalPoll({1500, 1600}))
    server = mb.TelnetServer.__new__(mb.TelnetServer)
    server.clients = {}
    server.server_socket = _DetachSock(1500)
    server.server_fileno = 1500
    server.timeout = 0
    waiting = mb._ProxyWaiting(_DetachSock(1600), ("127.0.0.1", 5004))
    server.proxy_pending = {1600: waiting}
    with caplog.at_level(logging.WARNING, logger=mb.__name__):
        server.poll()
    assert server.proxy_pending == {}
    assert waiting.sock.detached
    assert server.server_socket.detached and not server.server_socket.closed
    assert server.server_fileno is None
    messages = [r.getMessage() for r in caplog.records if r.name == mb.__name__]
    assert len(messages) == 2
    assert all("POLLNVAL" in m for m in messages)
    server.poll()  # the listener is polled no more: no second line
    assert len([r for r in caplog.records if r.name == mb.__name__]) == 2


# --- The poll path's ready lists (backlog Tests 9) --------------------------


def test_the_poll_path_keeps_order_and_duplicates_as_select_does(high_fds):
    """select.select returns its ready items in the order it was given
    them, duplicates kept, each in the form it was given (an object or a
    number). The poll path (any number of 1024 or more) does the same."""
    lows = [socket.socketpair() for _ in range(3)]
    try:
        for peer, _ in lows:
            peer.sendall(b"x")
        l1, l2, l3 = (s for _, s in lows)
        r, w, _ = select.select([l3, l1, l3, l2.fileno()], [l2, l1, l2], [], 0.5)
        assert r == [l3, l1, l3, l2.fileno()]
        assert w == [l2, l1, l2]
    finally:
        for pair in lows:
            for s in pair:
                s.close()

    highs = [high_fds() for _ in range(3)]
    for peer, _ in highs:
        peer.sendall(b"x")
    h1, h2, h3 = (s for _, s in highs)
    readable, writable = mb.wait_fds([h3, h1, h3, h2.fileno()], [h2, h1, h2], 0.5)
    assert readable == [h3, h1, h3, h2.fileno()]
    assert writable == [h2, h1, h2]
