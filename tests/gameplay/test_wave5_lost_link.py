"""Parity wave 5 Task 5 (backlog Robustness 3): a lost link closes in the
input pass, in real time too. Stock is ROM 2.4b6
(.superpowers/ref/rom24b6/src).

Stock game_loop_unix closes a connection whose read failed inside the
input pass, in descriptor-list order (comm.c 731-747). The walk resets
each descriptor's fcommand as it reaches it (733). close_socket then
tells the room "$n has lost $s link." through act (992), and
write_to_buffer starts a listener's empty output with "\\n\\r" only when
that listener read no line this pass (1471-1476). So a listener walked
before the lost link gets the message on a line of its own. A listener
walked after it still has fcommand set from the last pass, and gets no
leading line break.

In real time miniboa polls several times a pulse. The poll that reads
end of file only marks the client inactive. The next poll used to close
the link at once (pyom.on_disconnect), between two passes, while every
listener who typed a command in the last pass still had fcommand set.
The message then ran on after that listener's prompt. Now the close waits
for the input pass, as in stock.

The port sends every line end as "\\r\\n" (ruled 2026-10-12, Task 8 fix
round 1). So stock's "\\n\\r" is "\\r\\n" in the bytes below.
"""

import os
import select
import socket
import time

import pytest
from helpers import make_pc

from rom24 import comm, handler_pc, instance, merc, nanny, pyom, settings
from rom24.flags import CommFlag
from rom24.miniboa.asyncio import TelnetServer
from rom24.miniboa.telnet import TelnetClient

ROOM = 3008  # The Defunct Reception: empty, lit, indoors, not safe

# Watcher's bytes for the pass that closes Revb: the act line (comm.c
# 992), then process_output's blank line (COMM_COMPACT off) and the
# prompt (comm.c 1270-1275). WATCHER_FIRST has write_to_buffer's leading
# line break (1471-1476); WATCHER_AFTER does not.
WATCHER_FIRST = b"\r\nRevb has lost his link.\r\n\r\n<P> "
WATCHER_AFTER = b"Revb has lost his link.\r\n\r\n<P> "


def _gone(*pcs):
    for pc in pcs:
        if pc is not None and pc.instance_id in instance.characters:
            pc.fighting = None
            pc.extract(True)


def _play(d, pc):
    """Put a fresh descriptor in CON_PLAYING for pc, wired the way login
    wires it, with its greeting dropped and a fixed prompt."""
    d.send_buffer = ""
    d.send_pending = False
    d.character = pc
    pc.desc = d
    pc.send = d.send
    d.set_connected(nanny.con_playing)
    pc.prompt = "<P> "
    pc.comm |= CommFlag.PROMPT
    pc.comm &= ~CommFlag.COMPACT
    return d


class _Sock:
    """A socket for one TelnetClient. recv has nothing yet (read="none")
    or gives end of file (read="eof"): the client hung up. send keeps
    what it was given."""

    def __init__(self, fileno):
        self._fileno = fileno
        self.read = "none"
        self.sent = []
        self.closed = False

    def fileno(self):
        return self._fileno

    def setblocking(self, flag):
        pass

    def recv(self, n):
        if self.read == "eof":
            return b""  # the client hung up
        raise BlockingIOError(11, "Resource temporarily unavailable")

    def send(self, data):
        self.sent.append(data)
        return len(data)

    def close(self):
        self.closed = True


@pytest.fixture
def two_wired(monkeypatch, booted_world, quiet_pulses):
    """Watcher and Revb, playing in one room, on two TelnetClients that
    ONE TelnetServer serves, wired with on_disconnect =
    pyom.on_disconnect and no keep hook, so these tests pin
    on_disconnect's own check for a listed descriptor (pyom.pyom also
    sets the keep hook; tests/gameplay/test_wave6_socket_lifetime.py
    covers it). select is replaced: every client is readable and
    writable, and the listener is not. Watcher's descriptor is first in
    merc.descriptor_list unless watcher_first is False. Each pc's .desc
    is its TelnetClient, whose .sock is a _Sock."""
    monkeypatch.setattr(merc, "descriptor_list", [])
    made = []

    def _make(watcher_first=True):
        watcher = make_pc(name="Watcher", room_vnum=ROOM)
        revb = make_pc(name="Revb", room_vnum=ROOM)
        revb.sex = merc.SEX_MALE
        made.extend([watcher, revb])
        dw = TelnetClient(_Sock(7), ("127.0.0.1", 4007))
        dr = TelnetClient(_Sock(8), ("127.0.0.1", 4008))
        # init_descriptor puts the newest first (stock new_descriptor).
        for d in (dr, dw) if watcher_first else (dw, dr):
            comm.init_descriptor(d)
        _play(dw, watcher)
        _play(dr, revb)
        assert merc.descriptor_list == ([dw, dr] if watcher_first else [dr, dw])
        server = TelnetServer.__new__(TelnetServer)
        server.clients = {dw.fileno: dw, dr.fileno: dr}
        server.server_fileno = 99
        server.timeout = 0.0
        server.on_disconnect = pyom.on_disconnect
        return watcher, revb, server

    def fake_select(recv, send, err, timeout):
        # The clients are readable and writable; the listener is not.
        return [f for f in recv if f != 99], list(send), []

    monkeypatch.setattr(select, "select", fake_select)
    yield _make
    _gone(*made)


def _watcher_types_look(watcher):
    """Pass 1: Watcher types "look", so fcommand is still set when the
    pass ends (stock resets it only when the next input pass reaches
    Watcher, comm.c 733). Returns Watcher's socket, emptied."""
    dw = watcher.desc
    dw.command_list = ["look"]
    dw.cmd_ready = True
    comm.game_pulse()
    assert dw.fcommand
    assert b"Defunct Reception" in b"".join(dw.sock.sent)
    dw.sock.sent.clear()
    return dw.sock


@pytest.mark.parametrize(
    "watcher_first, heard",
    [(True, WATCHER_FIRST), (False, WATCHER_AFTER)],
    ids=["watcher before revb", "watcher after revb"],
)
def test_the_lost_link_line_lands_as_stock_puts_it(two_wired, discord, watcher_first, heard):
    """The real-time poll order: poll, poll, then the pass. The second
    poll must leave Revb's link for the input pass, which closes it in
    list order (comm.c 731-747)."""
    watcher, revb, server = two_wired(watcher_first)
    dr = revb.desc
    sock = _watcher_types_look(watcher)
    dr.sock.read = "eof"
    server.poll()  # end of file: Revb's client goes inactive
    assert not dr.active
    server.poll()  # on_disconnect: Revb's link must not close yet
    assert revb.desc is dr
    assert dr in merc.descriptor_list
    assert sock.sent == []
    comm.game_pulse()  # the input pass closes Revb, in list order
    assert revb.desc is None
    assert dr not in merc.descriptor_list
    assert b"".join(sock.sent) == heard
    assert discord.drain() == []


def test_the_idle_timer_resets_and_the_link_closes_once(two_wired, discord, monkeypatch):
    """Stock closes a descriptor once (close_socket frees it, comm.c
    1022-1023). The input pass closes Revb; the polls before and after it
    do not close it again. The idle timer resets (comm.c 736-738)."""
    watcher, revb, server = two_wired()
    dr = revb.desc
    revb.timer = 3
    closes = []
    real = comm.close_lost_socket
    monkeypatch.setattr(comm, "close_lost_socket", lambda d: (closes.append(d), real(d)))
    dr.sock.read = "eof"
    server.poll()
    server.poll()
    assert closes == []
    comm.game_pulse()
    assert closes == [dr]
    server.poll()
    server.poll()
    assert closes == [dr]
    assert revb.timer == 0
    assert dr.sock.closed
    assert dr.fileno not in server.clients
    heard = b"".join(watcher.desc.sock.sent)
    assert heard.count(b"Revb has lost his link.") == 1
    assert discord.drain() == []


def test_an_unlisted_descriptor_closes_at_once(two_wired, discord):
    """A descriptor already gone from merc.descriptor_list cannot reach
    the input pass, so on_disconnect still closes it in the poll. Here
    the list lost Revb's descriptor some other way, then the client hung
    up: the second poll closes the link, before any pass."""
    watcher, revb, server = two_wired()
    dr = revb.desc
    merc.descriptor_list.remove(dr)
    dr.sock.read = "eof"
    server.poll()
    server.poll()  # on_disconnect: closed now
    assert revb.desc is None
    assert dr.character is None
    assert dr.sock.closed
    assert dr.fileno not in server.clients
    assert discord.drain() == []


def test_a_quit_still_closes_in_the_poll(two_wired, discord):
    """quit closes its own descriptor (close_socket takes it off the
    list); the next poll's on_disconnect finds nothing left to close and
    miniboa drops the client."""
    watcher, revb, server = two_wired()
    dr = revb.desc
    dr.command_list = ["quit"]
    dr.cmd_ready = True
    comm.game_pulse()
    assert dr not in merc.descriptor_list
    assert not dr.active
    server.poll()
    assert dr.fileno not in server.clients
    assert dr.sock.closed
    assert watcher.desc in merc.descriptor_list
    assert discord.drain() == []


# --- A real TelnetServer and real sockets -----------------------------------


@pytest.fixture
def net(booted_world, monkeypatch, quiet_pulses):
    """A real TelnetServer on a free localhost port, wired as pyom wires
    it. Yields (server, dial), where dial() connects a peer and returns
    (peer, the server's new descriptor)."""
    monkeypatch.setattr(merc, "descriptor_list", [])
    monkeypatch.setattr(settings, "PROXY_PROTOCOL", False, raising=False)
    # Not the first player ever, so no promotion to implementor.
    open(os.path.join(settings.PLAYER_DIR, "someone"), "w").close()
    server = TelnetServer(port=0, address="127.0.0.1", timeout=0)
    server.on_connect = comm.init_descriptor
    server.on_disconnect = pyom.on_disconnect
    server.keep_inactive = pyom.keep_inactive  # as pyom.pyom wires it (wave 6 Task 2)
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

    yield server, dial, poll_until
    for d in list(merc.descriptor_list):
        comm.close_socket(d)
    for peer in peers:
        peer.close()
    server.stop()


def _read(peer, wait=0.2):
    """Every byte the server has sent peer, until it stops for `wait`."""
    chunks = []
    while True:
        ready, _, _ = select.select([peer], [], [], wait)
        if not ready:
            break
        data = peer.recv(65536)
        if not data:
            break
        chunks.append(data)
    return b"".join(chunks)


def test_a_real_hang_up_closes_in_the_input_pass(net, discord):
    """Real sockets, in the live loop's order. Once the peer hangs up,
    miniboa's next poll keeps Revb's client, its socket open, while the
    game keeps the descriptor listed (pyom.keep_inactive; wave 6 Task 2).
    The input pass then saves Revb and closes the link (comm.c 739-746),
    and Watcher, walked first, hears the message on its own line."""
    server, dial, poll_until = net
    watcher = make_pc(name="Watcher", room_vnum=ROOM)
    revb = make_pc(name="Revb", room_vnum=ROOM)
    revb.sex = merc.SEX_MALE
    pfile = os.path.join(handler_pc.pfile_dir("Revb"), "player.json")
    try:
        peer_r, dr = dial()
        peer_w, dw = dial()
        _play(dw, watcher)
        _play(dr, revb)
        assert merc.descriptor_list == [dw, dr]
        _read(peer_w)
        _read(peer_r)
        peer_w.sendall(b"look\r\n")
        poll_until(lambda: dw.cmd_ready)
        comm.game_pulse()
        assert b"Defunct Reception" in _read(peer_w)
        assert not os.path.exists(pfile)

        peer_r.close()
        poll_until(lambda: not dr.active)  # end of file
        server.poll()  # the keep hook holds the client
        assert server.clients.get(dr.fileno) is dr
        assert dr.sock.fileno() != -1  # stock holds it until close_socket
        assert dr in merc.descriptor_list  # the game has not closed it
        assert revb.desc is dr
        assert _read(peer_w, wait=0.05) == b""

        comm.game_pulse()
        assert revb.desc is None
        assert dr not in merc.descriptor_list
        assert dr.sock.fileno() == -1  # close_socket closed it (comm.c 1022)
        assert os.path.exists(pfile)
        assert _read(peer_w) == WATCHER_FIRST
        server.poll()  # on_disconnect: miniboa drops the client
        assert dr not in server.clients.values()
        assert discord.drain() == []
    finally:
        _gone(watcher, revb)
