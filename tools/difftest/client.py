"""A raw telnet player connection for the differential runner.

The client never answers the server's telnet negotiation. The port asks
DO TTYPE and DO NAWS at connect, and with no answer it sends nothing
more and keeps its defaults. Both servers send IAC WILL/WONT ECHO around
password prompts; the client ignores those too. Every IAC sequence is
stripped as it arrives (normalize.IacFilter), so ``text`` is plain
latin-1 text. Every read has a timeout.

A stuck reader (parity wave 6, Task 1d) is a client that stops reading:
``rcvbuf`` sets a small SO_RCVBUF before the connect, and ``reading =
False`` makes ``pump`` read nothing. Its own kernel buffer then fills
first, and the server's send buffer next, so the server's pending output
grows (stock comm.c write_to_buffer 1478-1494 closes it at 32000).
"""

from __future__ import annotations

import select
import socket
import time

from tools.difftest import normalize
from tools.difftest.servers import HarnessError


class Client:
    """One telnet connection to a server (stock or port). It collects what the server sends in `raw` and `text`."""

    server: str
    sock: socket.socket
    filter: normalize.IacFilter
    raw: bytes
    text: str
    closed: bool
    reading: bool
    connection: int  # the login's connection number; scenario.Session.login sets it after the connect

    def __init__(
        self, server: str, port: int, timeout: float, source: str | None = None, rcvbuf: int | None = None
    ) -> None:
        """``source`` is the local address to connect from (default: the
        system's choice, 127.0.0.1). Linux routes all of 127.0.0.0/8 to
        the loopback, so "127.0.0.2" connects as another host.

        ``rcvbuf`` is the SO_RCVBUF to set before the connect (None: the
        system's default). It must come before the connect: the receive
        window and its scale are offered in the handshake."""
        self.server = server  # "stock" or "port", for messages
        if rcvbuf is None:
            source_address = (source, 0) if source else None
            self.sock = socket.create_connection(("127.0.0.1", port), timeout=timeout, source_address=source_address)
        else:
            self.sock = _connect_small(port, timeout, source, rcvbuf)
        self.sock.setsockopt(socket.IPPROTO_TCP, socket.TCP_NODELAY, 1)
        self.sock.setblocking(False)
        self.filter = normalize.IacFilter()
        self.raw = b""
        self.text = ""
        self.closed = False
        self.reading = True  # False: pump reads nothing (a stuck reader)

    def send_line(self, line: str) -> None:
        """Send one line with stock's line end. A dead socket is noticed
        by the next read (``closed``)."""
        if self.closed:
            return
        data = line.encode("latin-1") + b"\n"
        deadline = time.monotonic() + 5.0
        while data:
            try:
                sent = self.sock.send(data)
            except BlockingIOError:
                if time.monotonic() > deadline:
                    raise HarnessError(self.server, "the player socket took no input in 5 s") from None
                select.select([], [self.sock], [], 0.05)
                continue
            except OSError:
                self.closed = True
                return
            data = data[sent:]

    def pump(self, wait: float = 0.0) -> bool:
        """Read everything that has arrived. ``wait`` is how long to wait
        for the first byte; after that only what is already there is read.
        A client that is not ``reading`` reads nothing, and so it cannot
        see a close either."""
        if self.closed or not self.reading:
            return False
        got = False
        timeout = wait
        while True:
            ready, _, _ = select.select([self.sock], [], [], timeout)
            if not ready:
                return got
            try:
                data = self.sock.recv(65536)
            except BlockingIOError:
                return got
            except OSError:
                data = b""
            if not data:
                self.closed = True
                return got
            got = True
            self.raw += data
            self.text += self.filter.feed(data).decode("latin-1")
            timeout = 0.0

    @property
    def sequences(self) -> list[tuple[int, str]]:
        """Each telnet sequence the server sent, as (place in text, name)."""
        return self.filter.sequences

    def close(self) -> None:
        """Close the socket. An error on close is ignored."""
        try:
            self.sock.close()
        except OSError:
            pass


def _connect_small(port: int, timeout: float, source: str | None, rcvbuf: int) -> socket.socket:
    """A connected socket whose SO_RCVBUF was set before the connect."""
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    try:
        sock.setsockopt(socket.SOL_SOCKET, socket.SO_RCVBUF, int(rcvbuf))
        sock.settimeout(timeout)
        if source:
            sock.bind((source, 0))
        sock.connect(("127.0.0.1", port))
    except OSError:
        sock.close()
        raise
    return sock
