"""A raw telnet player connection for the differential runner.

The client never answers the server's telnet negotiation. The port asks
DO TTYPE and DO NAWS at connect, and with no answer it sends nothing
more and keeps its defaults. Both servers send IAC WILL/WONT ECHO around
password prompts; the client ignores those too. Every IAC sequence is
stripped as it arrives (normalize.IacFilter), so ``text`` is plain
latin-1 text. Every read has a timeout.
"""

import select
import socket
import time

from tools.difftest import normalize
from tools.difftest.servers import HarnessError


class Client:
    def __init__(self, server, port, timeout, source=None):
        """``source`` is the local address to connect from (default: the
        system's choice, 127.0.0.1). Linux routes all of 127.0.0.0/8 to
        the loopback, so "127.0.0.2" connects as another host."""
        self.server = server  # "stock" or "port", for messages
        source_address = (source, 0) if source else None
        self.sock = socket.create_connection(("127.0.0.1", port), timeout=timeout, source_address=source_address)
        self.sock.setsockopt(socket.IPPROTO_TCP, socket.TCP_NODELAY, 1)
        self.sock.setblocking(False)
        self.filter = normalize.IacFilter()
        self.raw = b""
        self.text = ""
        self.closed = False

    def send_line(self, line):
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

    def pump(self, wait=0.0):
        """Read everything that has arrived. ``wait`` is how long to wait
        for the first byte; after that only what is already there is read."""
        if self.closed:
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
    def sequences(self):
        """Each telnet sequence the server sent, as (place in text, name)."""
        return self.filter.sequences

    def close(self):
        try:
            self.sock.close()
        except OSError:
            pass
