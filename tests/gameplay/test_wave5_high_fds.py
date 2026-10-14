"""Parity wave 5 Task 4: polling keeps working once a file descriptor
reaches 1024 (backlog Robustness 1).

select.select raises ValueError for any file descriptor of 1024 or above
(FD_SETSIZE). Stock ROM 2.4b6 uses select too, with the same limit (comm.c
698). It relies on the soft RLIMIT_NOFILE, usually 1024, so accept fails
with EMFILE first (comm.c 869-871). The port's soft limit may be far
higher, and MAX_CONNECTIONS counts clients, not descriptor numbers, so a
client's descriptor can reach 1024.

rom24.miniboa.asyncio.wait_fds uses select.select below the limit (so
every test double that patches select.select keeps working) and
select.poll at or above it.
"""

import resource
import socket
import time

import pytest

from rom24 import comm
from rom24.miniboa import asyncio as mb


@pytest.fixture
def high_fd_pair():
    soft, hard = resource.getrlimit(resource.RLIMIT_NOFILE)
    if hard < 1100:
        pytest.skip("the hard RLIMIT_NOFILE is below 1100")
    resource.setrlimit(resource.RLIMIT_NOFILE, (min(hard, 4096), hard))
    held = []
    try:
        while True:
            a, b = socket.socketpair()
            held += [a, b]
            if b.fileno() >= 1024:
                break
        yield a, b
    finally:
        for s in held:
            s.close()
        resource.setrlimit(resource.RLIMIT_NOFILE, (soft, hard))


def test_a_socket_at_or_above_1024_is_polled(high_fd_pair):
    a, b = high_fd_pair
    a.sendall(b"look\r\n")
    readable, writable = mb.wait_fds([b], [b], 0.5)
    assert b in readable
    assert b in writable


def test_below_1024_it_is_plain_select(monkeypatch):
    seen = []

    def fake_select(r, w, x, t):
        seen.append((list(r), list(w), t))
        return list(r), list(w), []

    monkeypatch.setattr(mb.select, "select", fake_select)
    assert mb.wait_fds([7], [8], 0.25) == ([7], [8])
    assert seen == [([7], [8], 0.25)]


def _poll_until(server, done, what, tries=200):
    """Poll the server until done() holds (each poll waits up to its own
    timeout), or fail naming what never happened."""
    for _ in range(tries):
        server.poll()
        if done():
            return
    pytest.fail("%s never happened" % what)


def _recv_until(sock, needle, server, seconds=5.0):
    """Read sock, polling the server between reads, until needle arrives."""
    sock.settimeout(0.05)
    got = b""
    deadline = time.monotonic() + seconds
    while needle not in got and time.monotonic() < deadline:
        server.poll()
        try:
            got += sock.recv(4096)
        except socket.timeout:
            pass
    return got


def _no_select(*args, **kwargs):
    raise ValueError("filedescriptor out of range in select()")


def test_the_server_poll_serves_a_client_at_or_above_1024(monkeypatch):
    """The live network path, TelnetServer.poll, with a client whose
    descriptor is 1024 or more: accept, write, read, the output pass and
    the hang-up all keep working. select.select is made to raise, as it
    does for such a descriptor, so every step must go through poll."""
    soft, hard = resource.getrlimit(resource.RLIMIT_NOFILE)
    if hard < 1100:
        pytest.skip("the hard RLIMIT_NOFILE is below 1100")
    resource.setrlimit(resource.RLIMIT_NOFILE, (min(hard, 4096), hard))
    disconnected = []
    held = []
    server = None
    try:
        # The listener first, so it keeps a low descriptor.
        server = mb.TelnetServer(
            port=0, address="127.0.0.1", on_disconnect=disconnected.append, timeout=0.01
        )
        port = server.server_socket.getsockname()[1]
        while True:
            a, b = socket.socketpair()
            held += [a, b]
            if b.fileno() >= 1023:
                break

        c1 = socket.create_connection(("127.0.0.1", port))
        held.append(c1)
        _poll_until(server, lambda: server.client_count() == 1, "the accept of c1")
        (high,) = server.clients.values()
        assert high.fileno >= 1024

        monkeypatch.setattr(mb.select, "select", _no_select)

        # Write: the greeting reaches c1.
        assert b"Greetings" in _recv_until(c1, b"Greetings", server)

        # Read: c1's line is taken in.
        c1.sendall(b"look\r\n")
        _poll_until(server, lambda: high.unread() > 0, "the read of c1's line")

        # Accept: a second client still gets in.
        c2 = socket.create_connection(("127.0.0.1", port))
        held.append(c2)
        _poll_until(server, lambda: server.client_count() == 2, "the accept of c2")

        # The output pass: the high client counts as writable.
        assert high in comm._writable([high])
        assert high in server._out_set()

        # The hang-up: the read fails and the client goes inactive, then
        # the next poll hands it to on_disconnect once and removes it.
        c1.close()
        _poll_until(server, lambda: high.input_lost, "the read of c1's hang-up")
        assert not high.active
        server.poll()
        assert disconnected == [high]
        assert high not in server.clients.values()
        server.poll()
        assert disconnected == [high]
    finally:
        for s in held:
            s.close()
        if server is not None:
            server.stop()
        resource.setrlimit(resource.RLIMIT_NOFILE, (soft, hard))
