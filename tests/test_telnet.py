"""Telnet client byte handling: odd bytes from one player must not raise. No real sockets."""

import logging
import select

import pytest

from rom24.miniboa.asyncio import TelnetServer
from rom24.miniboa.telnet import ConnectionLost, TelnetClient


class _FakeSock:
    """Just enough of a socket for TelnetClient: canned recv data, captured sends."""

    def __init__(self, incoming=b""):
        self.incoming = incoming
        self.sent = []

    def fileno(self):
        return -1

    def recv(self, size):
        data, self.incoming = self.incoming[:size], self.incoming[size:]
        return data

    def send(self, data):
        self.sent.append(data)
        return len(data)


def test_undecodable_byte_does_not_raise():
    # 0x81 has no cp1252 mapping: a strict decode raises UnicodeDecodeError.
    client = TelnetClient(_FakeSock(b"look\x81\n"), ("127.0.0.1", 4000))
    client.socket_recv()
    assert client.command_list == ["look�"]
    assert client.cmd_ready is True


def test_unencodable_character_does_not_raise():
    # "🙏" (and U+FFFD from a replaced decode) has no cp1252 byte.
    sock = _FakeSock()
    client = TelnetClient(sock, ("127.0.0.1", 4000))
    client.send_buffer = "hi 🙏�"
    client.socket_send()
    assert sock.sent == [b"hi ??"]
    assert client.send_buffer == ""


class _FakeClientSock:
    """Just enough of a socket for poll()'s disconnect path: close()."""

    def __init__(self):
        self.closed = False

    def close(self):
        self.closed = True


class _FakeClient:
    def __init__(self, fileno, active):
        self.fileno = fileno
        self.active = active
        self.sock = _FakeClientSock()
        self.send_pending = False


def test_on_disconnect_crash_does_not_stall_other_clients(monkeypatch, caplog):
    """Task 15 fix round 3, defense in depth: on_disconnect (wired to
    comm.close_socket) runs game logic this layer doesn't control. If it
    raises, poll() must still remove/close the dead client and must not
    abort before building recv_list/send_list for everyone else - or one
    bad disconnect stalls every connected player's I/O, pass after pass,
    until the circuit breaker finally halts the whole server.

    No real socket: TelnetServer is built with __new__ (skips __init__,
    which binds a real listening socket), and select.select is
    monkeypatched out.
    """
    server = TelnetServer.__new__(TelnetServer)
    dead = _FakeClient(fileno=1, active=False)
    alive = _FakeClient(fileno=2, active=True)
    server.clients = {1: dead, 2: alive}
    server.server_fileno = 99
    server.timeout = 0.01

    def boom(client):
        raise KeyError("boom - stands in for close_socket's KeyError")

    server.on_disconnect = boom
    watched = []

    def fake_select(recv, send, err, timeout):
        watched.append(list(recv))
        return [], [], []

    monkeypatch.setattr(select, "select", fake_select)

    with caplog.at_level("ERROR", logger="rom24.miniboa.asyncio"):
        server.poll()  # before the fix: the KeyError propagated straight out

    assert 1 not in server.clients, "the dead client was never removed"
    assert 2 in server.clients, "the other client was wrongly dropped too"
    assert dead.sock.closed is True
    # The alive client's input was still watched this same pass.
    assert watched and 2 in watched[0], "select never saw the alive client"
    [record] = [r for r in caplog.records if "on_disconnect raised" in r.getMessage()]
    assert record.exc_info is not None and record.exc_info[0] is KeyError


class _ResetSock(_FakeSock):
    """A socket whose peer has gone: a reset on each read and write."""

    def recv(self, size: int) -> bytes:
        raise ConnectionResetError(104, "Connection reset by peer")

    def send(self, data: bytes) -> int:
        raise BrokenPipeError(32, "Broken pipe")


def test_a_peer_reset_is_a_lost_connection_not_an_error(caplog: pytest.LogCaptureFixture) -> None:
    """A player whose link drops (a reset, a broken pipe) is an everyday
    event of a live game: the connection is lost, and nothing is logged at
    ERROR (which the error log and its reports would carry)."""
    client = TelnetClient(_ResetSock(), ("127.0.0.1", 4000))
    with caplog.at_level(logging.DEBUG):
        with pytest.raises(ConnectionLost):
            client.socket_recv()
        client.send_buffer = "hi"
        client.socket_send()
    assert client.active is False
    assert [r for r in caplog.records if r.levelno >= logging.WARNING] == []
