"""Parity wave 5 Task 4: polling keeps working once a file descriptor
reaches 1024 (backlog Robustness 1).

select.select raises ValueError for any file descriptor of 1024 or above
(FD_SETSIZE). MAX_CONNECTIONS is 1000, so the port can reach that limit.
Stock ROM 2.4b6 uses select too, with the same 1024 limit, but has no
1000-connection setting, so stock never hits this.

rom24.miniboa.asyncio.wait_fds uses select.select below the limit (so
every test double that patches select.select keeps working) and
select.poll at or above it.
"""

import resource
import socket

import pytest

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
