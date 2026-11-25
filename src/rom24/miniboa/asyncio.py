# -*- coding: utf-8 -*- line endings: unix -*-
# ------------------------------------------------------------------------------
#   miniboa/async.py
#   Copyright 2009 Jim Storch
#   Licensed under the Apache License, Version 2.0 (the "License"); you may
#   not use this file except in compliance with the License. You may obtain a
#   copy of the License at http://www.apache.org/licenses/LICENSE-2.0
#   Unless required by applicable law or agreed to in writing, software
#   distributed under the License is distributed on an "AS IS" BASIS, WITHOUT
#   WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied. See the
#   License for the specific language governing permissions and limitations
#   under the License.
# ------------------------------------------------------------------------------
# Changes made by pR0Ps.CM[at]gmail[dot]com on 18/07/2012
# -Updated for use with Python 3.x
# -Repackaged into a single file to simplify distribution
# -Other misc fixes and changes
#
# Report any bugs in this implementation to me (email above)
# ------------------------------------------------------------------------------
# Additional changes by Quixadhal on 2014.06.16
# -Re-split code into multiple files, for ease of maintenance
# -Rewrote terminal system
# ------------------------------------------------------------------------------

"""
Handle Asynchronous Telnet Connections.
"""

from __future__ import annotations

import ipaddress
import socket
import select
import sys
import time
import logging
from typing import TYPE_CHECKING, cast

logger = logging.getLogger(__name__)

from rom24 import settings
from rom24.miniboa.telnet import TelnetClient
from rom24.miniboa.telnet import ConnectionLost

if TYPE_CHECKING:
    from collections.abc import Callable, Sequence, ValuesView
    from typing import Protocol, TypeVar

    class _HasFileno(Protocol):
        """What select.select takes besides a number: an object with fileno()."""

        def fileno(self) -> int: ...

    # A file descriptor number, or an object with fileno() (a socket).
    _Fd = TypeVar("_Fd", bound="int | _HasFileno")

    # A PROXY header once it is whole: its size in bytes, and the client's
    # (host, port), or None for a header that names no client.
    type ProxyHeader = tuple[int, tuple[str, int] | None]

# select.select raises ValueError for any file descriptor of 1024 or above
# (FD_SETSIZE). Stock game_loop_unix uses select too, with the same limit
# (comm.c 698), and has no connection cap of its own. It relies on the soft
# RLIMIT_NOFILE, which is usually 1024: accept fails with EMFILE first
# (comm.c 869-871, "New_descriptor: accept"), so no descriptor reaches 1024.
# The port cannot rely on that. The soft limit depends on how the server is
# started, and it may be far above 1024. MAX_CONNECTIONS counts clients,
# not descriptor numbers, so a client's descriptor can reach 1024. From
# there, wait_fds uses poll (parity wave 5 Task 4, backlog Robustness 1).
_SELECT_LIMIT = 1024


def _fd(item: int | _HasFileno) -> int:
    return item if isinstance(item, int) else item.fileno()


def wait_fds(
    rlist: Sequence[_Fd], wlist: Sequence[_Fd], timeout: float | None, invalid: list[_Fd] | None = None
) -> tuple[list[_Fd], list[_Fd]]:
    """select.select for the read and write lists, or select.poll once any
    descriptor reaches FD_SETSIZE (1024). Below the limit this is exactly
    select.select, so every test double that patches select.select keeps
    working. rlist and wlist hold file descriptor numbers or objects with
    fileno(), as select.select takes; the ready lists it returns hold the
    same objects it was given, in the same two forms select.select uses.

    The poll path builds its ready lists as select.select does: in the
    order the items were given, a duplicate kept (backlog Tests 9).

    select.poll gives POLLNVAL for a number that is not open: its socket
    was closed behind the server's back. select.select would raise. When
    invalid is a list, the poll path appends each such item to it, from
    rlist and then wlist, in order; such an item is in neither ready
    list (backlog Robustness 1). The select path is unchanged."""
    if all(_fd(i) < _SELECT_LIMIT for i in (*rlist, *wlist)):
        readable, writable, _ = select.select(rlist, wlist, [], timeout)
        return readable, writable
    poller = select.poll()
    masks: dict[int, int] = {}
    for item in rlist:
        masks[_fd(item)] = masks.get(_fd(item), 0) | select.POLLIN
    for item in wlist:
        masks[_fd(item)] = masks.get(_fd(item), 0) | select.POLLOUT
    for fd, mask in masks.items():
        poller.register(fd, mask)
    events = dict(poller.poll(None if timeout is None else timeout * 1000))
    in_mask = select.POLLIN | select.POLLHUP | select.POLLERR
    out_mask = select.POLLOUT | select.POLLERR
    readable = [item for item in rlist if events.get(_fd(item), 0) & in_mask]
    writable = [item for item in wlist if events.get(_fd(item), 0) & out_mask]
    if invalid is not None:
        for item in (*rlist, *wlist):
            if events.get(_fd(item), 0) & select.POLLNVAL:
                invalid.append(item)
    return readable, writable


## Cap sockets to 512 on Windows because winsock can only process 512 at time
if sys.platform == "win32":
    MAX_CONNECTIONS = 500
## Cap connections to 1000 on Linux. This counts clients, not descriptor
## numbers: wait_fds polls past select's 1024 limit, so a client's
## descriptor may be 1024 or more.
else:
    MAX_CONNECTIONS = 1000

# --[ PROXY protocol ]----------------------------------------------------------
#
# Behind a TCP proxy, every connection comes from the proxy's address. With
# settings.PROXY_PROTOCOL on, the proxy first sends a PROXY protocol header
# (haproxy.org/download/2.0/doc/proxy-protocol.txt) that names the real
# client. The accept path reads it before the greeting, so d.host (what ban
# and the logs read) is the client's address (wave-3 backlog item 2).

PROXY_V1_MAX = 107  # the longest v1 header, its "\r\n" included
PROXY_V2_SIG = b"\r\n\r\n\x00\r\nQUIT\n"
# Seconds a connection may take to send its whole header before it is closed.
PROXY_HEADER_TIMEOUT = 5.0
# Seconds the listener sits out the selects after a failed accept: one
# pulse (merc.h PULSE_PER_SECOND 4).
ACCEPT_RETRY = 0.25


def parse_proxy_header(data: bytes) -> ProxyHeader | None:
    """The PROXY protocol header (v1 or v2) at the start of data.

    Returns None while more bytes are needed. Once the header is whole,
    returns (length, address): its size in bytes, and the client's
    (host, port), or None for a header that names no client (v1 UNKNOWN,
    v2 LOCAL, a v2 family without addresses); then the socket's own
    address stands. Raises ValueError for anything else."""
    if not data:
        return None
    if PROXY_V2_SIG.startswith(data[:12]):
        return _parse_proxy_v2(data)
    if b"PROXY ".startswith(data[:6]):
        return _parse_proxy_v1(data)
    raise ValueError("no PROXY header")


def _parse_proxy_v1(data: bytes) -> ProxyHeader | None:
    """The text header: "PROXY TCP4 <src> <dst> <sport> <dport>", then
    CRLF (or TCP6 for IPv6, or UNKNOWN)."""
    end = data.find(b"\r\n", 0, PROXY_V1_MAX)
    if end < 0:
        if len(data) >= PROXY_V1_MAX:
            raise ValueError("no line end within %d bytes" % PROXY_V1_MAX)
        return None
    try:
        line = data[:end].decode("ascii")
    except UnicodeDecodeError:
        raise ValueError("a v1 header outside ASCII") from None
    fields = line.split(" ")
    if fields[1:2] == ["UNKNOWN"]:
        return end + 2, None
    if len(fields) != 6 or fields[1] not in ("TCP4", "TCP6"):
        raise ValueError("a bad v1 header %r" % line)
    _, proto, src, dst, sport, dport = fields
    version = 4 if proto == "TCP4" else 6
    if any(ipaddress.ip_address(addr).version != version for addr in (src, dst)):
        raise ValueError("a %s header with another address family" % proto)
    if not all(port.isdigit() and int(port) <= 65535 for port in (sport, dport)):
        raise ValueError("a bad port in %r" % line)
    return end + 2, (_client_host(ipaddress.ip_address(src)), int(sport))


def _client_host(ip: ipaddress.IPv4Address | ipaddress.IPv6Address) -> str:
    """The client address as d.host keeps it. An IPv4 client that an IPv6
    proxy names as ::ffff:a.b.c.d is a.b.c.d, so an IPv4 ban matches."""
    if ip.version == 6 and ip.ipv4_mapped is not None:
        return str(ip.ipv4_mapped)
    return str(ip)


def _parse_proxy_v2(data: bytes) -> ProxyHeader | None:
    """The signature, version and command (one byte), family and protocol
    (one byte), the length of what follows (two bytes), then the
    addresses and any TLVs."""
    if len(data) < 16:
        return None
    version, command = data[12] >> 4, data[12] & 0x0F
    if version != 2 or command > 1:
        raise ValueError("a bad v2 version and command 0x%02x" % data[12])
    end = 16 + int.from_bytes(data[14:16], "big")
    if len(data) < end:
        return None
    if command == 0:
        return end, None  # LOCAL: the proxy's own connection (a health check)
    family, block = data[13] >> 4, data[16:end]
    if family == 1:  # AF_INET: source, destination, source port, destination port
        if len(block) < 12:
            raise ValueError("a v2 IPv4 block of %d bytes" % len(block))
        return end, (socket.inet_ntop(socket.AF_INET, block[:4]), int.from_bytes(block[8:10], "big"))
    if family == 2:  # AF_INET6
        if len(block) < 36:
            raise ValueError("a v2 IPv6 block of %d bytes" % len(block))
        host = _client_host(ipaddress.IPv6Address(block[:16]))
        return end, (host, int.from_bytes(block[32:34], "big"))
    return end, None  # AF_UNSPEC or AF_UNIX: no client address


def _proxy_wanted(data: bytes) -> int:
    """How many more bytes the header in data may still need. A v1 header
    ends at its line end, so the read may take some input behind it."""
    if len(data) >= 16 and data[:12] == PROXY_V2_SIG:
        return max(1, 16 + int.from_bytes(data[14:16], "big") - len(data))
    return max(1, PROXY_V1_MAX - len(data))


class _ProxyWaiting(object):
    """An accepted connection whose PROXY header has not all come yet."""

    sock: socket.socket
    addr_tup: tuple[str, int]
    data: bytes
    started: float

    def __init__(self, sock: socket.socket, addr_tup: tuple[str, int]) -> None:
        self.sock = sock
        self.addr_tup = addr_tup
        self.data = b""
        self.started = time.monotonic()


def _give_up(sock: socket.socket | None) -> None:
    """Make sock let go of its descriptor number without closing it
    (socket.detach). A test stand-in with no detach is left as it is."""
    detach = getattr(sock, "detach", None)
    if detach is not None:
        detach()


def _wants_input(client: TelnetClient) -> bool:
    """Whether poll should read client now (TelnetClient.wants_input)."""
    # TelnetClient.wants_input (a bound method); a test double may have none.
    wants = cast("Callable[[], bool] | None", getattr(client, "wants_input", None))
    return True if wants is None else wants()


# --[ Telnet Server ]-----------------------------------------------------------


## Default connection handler
def _on_connect(client: TelnetClient) -> None:
    """
    Placeholder new connection handler.
    """
    logger.info(
        "++ Opened connection to {}, sending greeting...".format(client.addrport())
    )
    client.send("Greetings from Miniboa-py3!\n")


## Default disconnection handler
def _on_disconnect(client: TelnetClient) -> None:
    """
    Placeholder lost connection handler.
    """
    logger.info("-- Lost connection to %s", client.addrport())


class TelnetServer(object):
    """
    Poll sockets for new connections and sending/receiving data from clients.
    """

    port: int
    address: str
    on_connect: Callable[[TelnetClient], None]
    on_disconnect: Callable[[TelnetClient], None]
    max_connections: int
    timeout: float
    server_socket: socket.socket
    # None once the listener gave up its number (_not_open).
    server_fileno: int | None
    clients: dict[int, TelnetClient]
    out_set: set[TelnetClient] | None
    poll_sends: bool
    proxy_pending: dict[int, _ProxyWaiting]
    keep_inactive: Callable[[TelnetClient], bool]
    # Set after a failed accept (poll); read with a default before that.
    accept_retry_at: float

    def __init__(
        self,
        port: int = 23,
        address: str = "",
        on_connect: Callable[[TelnetClient], None] = _on_connect,
        on_disconnect: Callable[[TelnetClient], None] = _on_disconnect,
        max_connections: int = MAX_CONNECTIONS,
        timeout: float = 0.05,
    ) -> None:
        """
        Create a new Telnet Server.

        port -- Port to listen for new connection on.  On UNIX-like platforms,
            you made need root access to use ports under 1025.

        address -- Address of the LOCAL network interface to listen on.  You
            can usually leave this blank unless you want to restrict traffic
            to a specific network device.  This will usually NOT be the same
            as the Internet address of your server.

        on_connect -- function to call with new telnet connections

        on_disconnect -- function to call when a client's connection dies,
            either through a terminated session or client.active being set
            to False.

        max_connections -- maximum simultaneous the server will accept at once

        timeout -- amount of time that Poll() will wait from user input
            before returning.  Also frees a slice of CPU time.
        """

        self.port = port
        self.address = address
        self.on_connect = on_connect
        self.on_disconnect = on_disconnect
        self.max_connections = min(max_connections, MAX_CONNECTIONS)
        self.timeout = timeout

        server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)

        try:
            server_socket.bind((address, port))
            server_socket.listen(5)
        except socket.error as err:
            logger.critical("Unable to create the server socket: " + str(err))
            raise

        self.server_socket = server_socket
        self.server_fileno = server_socket.fileno()

        ## Dictionary of active clients,
        ## key = file descriptor, value = TelnetClient instance
        self.clients = {}
        ## Lockstep only: the clients whose socket could take output at
        ## the last poll, before its accept (stock's out_set; see poll).
        ## None when the poll writes output itself (real time).
        self.out_set = None
        ## Whether poll writes waiting output itself. Lockstep mode turns
        ## this off: stock writes only in the output pass.
        self.poll_sends = True
        ## Connections waiting for their PROXY header, by file descriptor
        self.proxy_pending = {}
        ## The keep hook: keep_inactive(client) is true for an inactive
        ## client that poll must keep, its socket open, because its owner
        ## closes it later. Nothing is kept by default; pyom sets the hook
        ## (pyom.keep_inactive: the game still lists the descriptor).
        self.keep_inactive = lambda c: False

    def stop(self) -> None:
        """
        Disconnects the clients and shuts down the server
        """
        for clients in self.client_list():
            clients.sock.close()
        for waiting in self._pending().values():
            waiting.sock.close()
        self.server_socket.close()
        ## TODO: Anything else need doing?

    def client_count(self) -> int:
        """
        Returns the number of active connections.
        """
        return len(self.clients)

    def client_list(self) -> ValuesView[TelnetClient]:
        """
        Returns a list of connected clients.
        """
        return self.clients.values()

    def poll(self) -> None:
        """
        Perform a non-blocking scan of recv and send states on the server
        and client connection sockets.  Process new connection requests,
        read incomming data, and send outgoing data.  Sends and receives may
        be partial.
        """
        ## Build a list of connections to test for receive data pending
        recv_list: list[int] = []
        # After a failed accept (EMFILE), the waiting connection keeps the
        # listener readable, so select would return at once, pass after
        # pass. Stock polls its sockets once a pulse (comm.c 698-708), so
        # the listener sits out the selects until a pulse has gone by.
        # A listener that gave up its number (POLLNVAL, _not_open) has
        # server_fileno None and is never polled again.
        if self.server_fileno is not None and time.monotonic() >= getattr(self, "accept_retry_at", 0.0):
            recv_list.append(self.server_fileno)
        pending = self._pending()
        for fileno, waiting in list(pending.items()):
            if time.monotonic() - waiting.started > PROXY_HEADER_TIMEOUT:
                self._drop_pending(fileno, "no whole PROXY header in time")
            else:
                recv_list.append(fileno)

        del_list: list[int] = []  # list of clients to delete after polling
        # A server built without __init__ (a test double) has no hook.
        keep = getattr(self, "keep_inactive", None)

        for client in self.clients.values():
            if client.active:
                # A client whose input cap holds whole lines is not read
                # until the game runs one (stock reads only what fits).
                if _wants_input(client):
                    recv_list.append(client.fileno)
            elif keep is not None and keep(client):
                # Stock holds a socket until close_socket closes it
                # (comm.c 1022); a lost link closes in the input pass
                # (739-746). Until the game closes this one, the client
                # stays, its socket open, so no new connection gets its
                # number (parity wave 6 Task 2). No on_disconnect, no
                # close, no delete. It is in neither list below: nothing
                # more is read from it or written to it.
                continue
            else:
                # Defense in depth: on_disconnect (comm.close_socket) runs
                # game logic we don't control from here. If it raises, the
                # dead client must still be removed and closed, and every
                # other client's recv/send this pass must not be skipped -
                # otherwise one bad disconnect stalls every connected
                # player's I/O, pass after pass, until the circuit breaker
                # finally halts the whole server.
                try:
                    self.on_disconnect(client)
                except Exception:
                    logger.exception(
                        "on_disconnect raised for client %s; removing it anyway.",
                        client.fileno,
                    )
                del_list.append(client.fileno)
                client.sock.close()

        ## Delete inactive connections from the dictionary
        for client in del_list:
            del self.clients[client]

        ## Build a list of connections that need to send data. Lockstep
        ## mode (poll_sends off) sends nothing here: stock writes only in
        ## the output pass (comm.c 785-803).
        send_list: list[int] = []
        if getattr(self, "poll_sends", True):
            for client in self.clients.values():
                if client.active and client.send_pending:
                    send_list.append(client.fileno)

        ## Get active socket file descriptors from select.select() (or
        ## select.poll once a descriptor reaches 1024; wait_fds).
        invalid: list[int] = []
        try:
            rlist, slist = wait_fds(recv_list, send_list, self.timeout, invalid=invalid)
        except select.error as err:
            ## If we can't even use select(), game over man, game over
            logger.critical("SELECT socket error '{}'".format(str(err)))
            raise
        for fileno in invalid:
            self._not_open(fileno)

        # Lockstep fidelity only. Stock game_loop_unix takes out_set from
        # the select at the top of the pass (comm.c 683-698), before the
        # accept (707-708), and the output pass writes only to sockets in
        # it (788-793). So a new connection is greeted in the next pass,
        # and a socket full now keeps its output for a later pass. The
        # snapshot holds only while nothing writes between it and the
        # output pass, which is exactly when this poll sends nothing
        # (lockstep). In real time the poll's own sends below would make
        # it stale (a socket they fill would still look writable, and the
        # output pass would drop that player on EAGAIN), so there is none:
        # the real-time output pass takes a fresh select. A separate
        # zero-timeout select, as the main select is real time's sleep.
        self.out_set = None if getattr(self, "poll_sends", True) else self._out_set()

        ## Process socket file descriptors with data to receive
        for sock_fileno in rlist:

            ## If it's coming from the server's socket then this is a new
            ## connection request.
            if sock_fileno == self.server_fileno:

                try:
                    sock, addr_tup = self.server_socket.accept()
                except OSError as err:
                    # Stock new_descriptor (comm.c 869-873): perror, then
                    # return. (err[0] raised TypeError on an OSError, so
                    # EMFILE, which leaves the listener readable, made
                    # every poll raise.)
                    logger.error("ACCEPT socket error: %s", err)
                    self.accept_retry_at = time.monotonic() + ACCEPT_RETRY
                    continue

                # Check for maximum connections
                if self.client_count() + len(pending) >= self.max_connections:
                    logger.warning("Refusing new connection, maximum already in use.")
                    sock.close()
                    continue

                if settings.PROXY_PROTOCOL:
                    # The client is made, and greeted, once the header is in.
                    sock.setblocking(False)
                    pending[sock.fileno()] = _ProxyWaiting(sock, addr_tup)
                    continue

                self._add_client(sock, addr_tup)

            elif sock_fileno in pending:
                self._read_proxy_header(sock_fileno)

            else:
                ## Call the connection's recieve method
                try:
                    self.clients[sock_fileno].socket_recv()
                except ConnectionLost:
                    self.clients[sock_fileno].input_lost = True
                    self.clients[sock_fileno].deactivate()

        ## Process sockets with data to send
        for sock_fileno in slist:
            client = self.clients[sock_fileno]
            ## A read that failed in this poll took the client out of the
            ## output set and dropped its output (stock comm.c 741, 744).
            ## The socket stays open for the game to close (Task 2); only
            ## the write is skipped.
            if client.active:
                client.socket_send()

    def _not_open(self, fileno: int) -> None:
        """select.poll gave POLLNVAL for fileno: its socket was closed
        behind the server's back (backlog Robustness 1). The number may
        already belong to another file, so the socket gives it up unclosed
        (detach), and no later close can reach that file. Nothing raises:
        a raise here would reach the circuit breaker.

        - A client is deactivated, with one WARNING line. The game then
          closes it as a lost link (comm.process_input), and a later poll
          drops it.
        - A connection still waiting for its PROXY header is dropped.
        - The listener logs one ERROR and gives up its number too, so
          stop() cannot close a file that now has it. A socket that gave
          up its number can never accept again, so the listener is not
          polled again (server_fileno None): no ERROR line each
          ACCEPT_RETRY, and no poll of a number another file may hold.
        """
        client = self.clients.get(fileno)
        pending = self._pending()
        if client is not None:
            if client.active:  # a client in both lists comes back twice
                logger.warning(
                    "POLLNVAL on descriptor %d (%s): its socket was closed "
                    "elsewhere. Dropping the client.",
                    fileno,
                    client.addrport(),
                )
                _give_up(client.sock)
                client.deactivate()
        elif fileno in pending:
            _give_up(pending[fileno].sock)
            self._drop_pending(fileno, "descriptor %d is not open (POLLNVAL)" % fileno)
        elif fileno == self.server_fileno:
            logger.error("POLLNVAL on the listener's descriptor %d: it is not open.", fileno)
            # A server built without __init__ (a test double) may have no socket.
            _give_up(getattr(self, "server_socket", None))
            self.server_fileno = None

    def _out_set(self) -> set[TelnetClient]:
        """The active clients whose socket can take output now, as client
        objects (a file descriptor number can be reused). Only real
        sockets are selected: the output pass counts a test double, which
        cannot block, as writable on its own."""
        socks: dict[socket.socket, TelnetClient] = {}
        for client in self.clients.values():
            sock = getattr(client, "sock", None)
            if client.active and isinstance(sock, socket.socket) and sock.fileno() >= 0:
                socks[sock] = client
        if not socks:
            return set()
        _, out = wait_fds([], list(socks), 0)
        return {socks[sock] for sock in out}

    def _add_client(self, sock: socket.socket, addr_tup: tuple[str, int]) -> TelnetClient:
        """Make the client, add it to our dictionary, and call the handler
        (which greets it)."""
        new_client = TelnetClient(sock, addr_tup)
        self.clients[new_client.fileno] = new_client
        self.on_connect(new_client)
        return new_client

    def _pending(self) -> dict[int, _ProxyWaiting]:
        """The connections waiting for their PROXY header. A server built
        without __init__ (a test double) has none yet."""
        if getattr(self, "proxy_pending", None) is None:
            self.proxy_pending = {}
        return self.proxy_pending

    def _drop_pending(self, fileno: int, why: str) -> None:
        waiting = self._pending().pop(fileno)
        logger.warning(
            "Closing %s:%s: %s.", waiting.addr_tup[0], waiting.addr_tup[1], why
        )
        waiting.sock.close()

    def _read_proxy_header(self, fileno: int) -> None:
        """Read more of a waiting connection's PROXY header. Once it is
        whole, make the client with the address it names (d.sock stays the
        real socket), greet it, and hand it the input that came behind the
        header. A connection that closes first, or sends anything but a
        well-formed header, is closed."""
        waiting = self._pending()[fileno]
        try:
            data = waiting.sock.recv(_proxy_wanted(waiting.data))
        except (BlockingIOError, InterruptedError):
            return
        except socket.error as err:
            self._drop_pending(fileno, "PROXY header read failed (%s)" % err)
            return
        if not data:
            # Health check probes connect and close; no warning for those.
            self._pending().pop(fileno).sock.close()
            return
        waiting.data += data
        try:
            header = parse_proxy_header(waiting.data)
        except ValueError as err:
            self._drop_pending(fileno, "bad PROXY header (%s)" % err)
            return
        if header is None:
            return
        length, client_addr = header
        del self._pending()[fileno]
        new_client = self._add_client(waiting.sock, client_addr or waiting.addr_tup)
        rest = waiting.data[length:]
        if rest and new_client.active:
            new_client.receive(rest)
