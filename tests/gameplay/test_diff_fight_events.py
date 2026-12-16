"""Divergences the combat event sweep found (tools/difftest/scenarios/
fight_events.py; parity wave 4, Task 14). Stock is ROM 2.4b6
(.superpowers/ref/rom24b6/src)."""

import select

import pytest
from helpers import make_pc

from rom24 import comm, instance, merc, nanny, pyom
from rom24.miniboa.asyncio import TelnetServer
from rom24.miniboa.telnet import TelnetClient

ROOM = 3008  # The Defunct Reception: empty, lit, indoors, not safe


def _gone(pc):
    if pc.instance_id in instance.characters:
        pc.fighting = None
        pc.extract(True)


# fight_events step 832 (`stat char Pardner` after the thief's link
# dropped in a fight): stock "Timer: 0", port "Timer: 1". Stock
# game_loop_unix resets the idle timer for every descriptor whose socket
# is readable (comm.c 736-738), and a socket at end of file is readable:
# the reset runs before read_from_descriptor fails and the link closes
# (739-746). A write that fails (795-800) closes the link with no reset.
# Fix round 1: the port marks a client whose read failed (miniboa's poll
# catches ConnectionLost) and resets the timer when it closes that link.
# Since parity wave 5 Task 5 the input pass closes it in real time too:
# the polls before that pass leave a listed descriptor alone
# (pyom.on_disconnect).


class _Sock:
    """A socket for one TelnetClient: recv gives end of file, fails like a
    reset connection (read="error"), or gives more input (read="more");
    send succeeds, or fails like a reset connection."""

    def __init__(self, fileno, send_fails=False, read="eof"):
        self._fileno = fileno
        self.send_fails = send_fails
        self.read = read
        self.sent = []
        self.closed = False

    def fileno(self):
        return self._fileno

    def recv(self, n):
        if self.read == "error":
            raise ConnectionResetError(104, "Connection reset by peer")
        if self.read == "more":
            return b"x"
        return b""  # the client hung up

    def send(self, data):
        if self.send_fails:
            raise ConnectionResetError(104, "Connection reset by peer")
        self.sent.append(data)
        return len(data)

    def close(self):
        self.closed = True


@pytest.fixture
def wired(monkeypatch, booted_world, quiet_pulses):
    """A playing pc on a TelnetClient, and a TelnetServer wired as pyom
    wires it (on_disconnect = pyom.on_disconnect), with select replaced:
    every client it is asked about is readable and writable."""
    monkeypatch.setattr(merc, "descriptor_list", [])
    made = []

    def _make(name, send_fails=False, read="eof"):
        pc = make_pc(name=name, room_vnum=ROOM)
        d = TelnetClient(_Sock(7, send_fails, read), ("127.0.0.1", 4007))
        comm.init_descriptor(d)
        d.send_buffer = ""  # drop the greeting
        d.character = pc
        pc.desc = d
        pc.send = d.send
        d.set_connected(nanny.con_playing)
        server = TelnetServer.__new__(TelnetServer)
        server.clients = {d.fileno: d}
        server.server_fileno = 99
        server.timeout = 0.0
        server.on_disconnect = pyom.on_disconnect
        made.append(pc)
        return pc, d, server

    def fake_select(recv, send, err, timeout):
        # The clients are readable and writable; the listener is not.
        return [f for f in recv if f != 99], list(send), []

    monkeypatch.setattr(select, "select", fake_select)
    yield _make
    for pc in made:
        _gone(pc)


def test_a_hang_up_resets_the_idle_timer_in_lockstep(wired, discord):
    """Lockstep: the pass's poll reads end of file, then its input pass
    closes the link (comm.c 736-746)."""
    pc, d, server = wired("Hangerup")
    pc.timer = 3
    server.poll()  # recv gives b"": ConnectionLost
    assert not d.active
    comm.game_pulse()
    assert pc.desc is None  # the link is gone; the body stays
    assert pc.timer == 0
    assert discord.drain() == []


def test_a_hang_up_resets_the_idle_timer_in_real_time(wired, discord):
    """Real time: miniboa polls several times a pulse. The next poll's
    on_disconnect leaves the listed link alone, and the input pass closes
    it, as stock does (comm.c 731-747; parity wave 5 Task 5)."""
    pc, d, server = wired("Hangerrt")
    pc.timer = 3
    server.poll()  # end of file: the client goes inactive
    server.poll()  # on_disconnect: the link waits for the input pass
    assert pc.desc is d
    comm.game_pulse()  # the input pass: comm.close_lost_socket
    assert pc.desc is None
    assert pc.timer == 0
    assert discord.drain() == []


@pytest.mark.parametrize("closer", ["lockstep", "real time"])
@pytest.mark.parametrize("loss", ["read error", "flood kick"])
def test_every_failed_read_resets_the_idle_timer(wired, discord, loss, closer):
    """Stock game_loop_unix resets the timer for a readable socket (comm.c
    736-738), then read_from_descriptor fails (739-746) on end of file, on
    a read error (1088-1092) or on the input overflow kick (1040-1049).
    The end of file is tested above; these are the other two (wave 4
    parked minor 4). The flood kick: the input cap was full when the last
    input pass ended, and more input came."""
    read = "error" if loss == "read error" else "more"
    pc, d, server = wired("Hangerrd", read=read)
    pc.timer = 3
    if loss == "flood kick":
        d.recv_buffer = "x" * 1014  # a full inbuf (INPUT_CAP) ...
        d.full_at_pass = True  # ... left full by the last input pass
    server.poll()  # the read fails: ConnectionLost
    assert not d.active
    assert d.input_lost
    if loss == "flood kick":
        assert b"PUT A LID ON IT" in b"".join(d.sock.sent)
    if closer == "real time":
        server.poll()  # on_disconnect: the link waits for the input pass
        assert pc.desc is d
    comm.game_pulse()  # the input pass: comm.close_lost_socket
    assert pc.desc is None
    assert pc.timer == 0
    assert discord.drain() == []


@pytest.mark.parametrize("closer", ["input pass", "poll then pass"])
def test_a_failed_write_keeps_the_idle_timer(wired, discord, closer):
    """comm.c 795-800: a failed write saves the character and closes the
    link; the socket was not readable, so the timer is not reset."""
    pc, d, server = wired("Hangerwr", send_fails=True)
    pc.timer = 3
    d.send("Some output.\n")
    d.socket_send()  # the write fails: miniboa marks the client inactive
    assert not d.active
    if closer == "poll then pass":
        server.poll()  # on_disconnect: the link waits for the input pass
        assert pc.desc is d
    comm.game_pulse()  # the input pass: comm.close_lost_socket
    assert pc.desc is None
    assert pc.timer == 3
    assert discord.drain() == []
