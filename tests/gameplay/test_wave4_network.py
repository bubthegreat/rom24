"""Wave 4 Task 4: network input parity, telnet GA and the PROXY protocol
(wave-4 backlog items 26, 29 and 30; wave-3 backlog item 2), and three
fixes from the Task 1 re-review (the snoop pass, the save on a failed
write, and a real socket under the PROXY parse).

Every test runs a real TelnetServer on a free localhost port, wired as
pyom wires it, and a real client socket (the "peer"). Bytes go through
the server's poll (miniboa's accept and read) and comm.game_pulse (the
input pass, the update pass and the output pass), as on the live server.

Stock comm.c:
- read_from_descriptor (1010-1060): input goes into a 1024-byte inbuf,
  and a read takes only what fits (1014 bytes). When the inbuf is full
  and more input comes, stock logs "<host> input overflow!", writes
  "\\n\\r*** PUT A LID ON IT!!! ***\\n\\r" and closes the connection.
- read_from_buffer (1105-1213): a line ends at "\\n" or "\\r", and every
  "\\n" and "\\r" right after it is skipped. Spaces are kept. Only
  printable ASCII is kept.
- nanny (1554-1555) skips leading spaces.
- process_output (1229-1290): IAC GA after the prompt, only for
  COMM_TELNET_GA.
- game_loop_unix (739-745, 785-803): the output pass checks each
  descriptor as it walks. A failed read or write saves a playing
  character, then closes the connection.
"""
import hashlib
import logging
import os
import select
import socket
import time

import pytest

from helpers import make_pc
from rom24 import comm, handler_pc, hotfix, instance, merc, nanny, pyom, settings, update
from rom24.miniboa import asyncio as miniboa_asyncio
from rom24.miniboa.asyncio import TelnetServer

ROOM = 3008  # The Defunct Reception: empty, lit, not safe
GA = "\xff\xf9"  # IAC GA
V2_SIG = b"\r\n\r\n\x00\r\nQUIT\n"  # the PROXY protocol v2 signature


@pytest.fixture
def quiet_pulses(monkeypatch):
    """Pin every pulse counter, so update.pulse_once() fires no area, mob,
    violence, tick or music update in this test."""
    for counter in ("pulse_area", "pulse_npc", "pulse_violence", "pulse_point", "pulse_music"):
        monkeypatch.setattr(update, counter, 10**6)
    monkeypatch.setattr(hotfix, "poll_files", lambda: None)
    monkeypatch.setattr(update, "aggr_update", lambda: None)


class _Net:
    """A real TelnetServer on a free localhost port, and the peers
    (client sockets) dialed to it."""

    def __init__(self, server):
        self.server = server
        self.port = server.server_socket.getsockname()[1]
        self.peers = []
        self.closed = set()

    def dial(self):
        peer = socket.create_connection(("127.0.0.1", self.port), timeout=2)
        self.peers.append(peer)
        return peer

    def poll(self, done, seconds=3.0):
        """Run the server's poll until done() is true."""
        deadline = time.monotonic() + seconds
        while not done():
            if time.monotonic() > deadline:
                pytest.fail("the server never got there: %r" % (done.__doc__ or done))
            self.server.timeout = 0.01
            self.server.poll()

    def accept(self):
        """Dial, and poll until the server has made the new descriptor."""
        before = set(self.server.clients.values())
        peer = self.dial()
        self.poll(lambda: set(self.server.clients.values()) - before)
        [d] = set(self.server.clients.values()) - before
        return peer, d

    def read(self, peer, wait=0.05):
        """What the server sent peer since the last read, "\\r\\n" as
        "\\n". Notes in self.closed when the server closed it."""
        chunks = []
        while peer not in self.closed:
            ready, _, _ = select.select([peer], [], [], wait)
            if not ready:
                break
            try:
                data = peer.recv(65536)
            except ConnectionResetError:
                data = b""
            if not data:
                self.closed.add(peer)
                break
            chunks.append(data)
        return b"".join(chunks).decode("cp1252").replace("\r\n", "\n")


@pytest.fixture
def net(booted_world, monkeypatch):
    monkeypatch.setattr(merc, "descriptor_list", [])
    monkeypatch.setattr(settings, "PROXY_PROTOCOL", False, raising=False)
    # Not the first player ever, so no promotion to implementor.
    open(os.path.join(settings.PLAYER_DIR, "someone"), "w").close()
    server = TelnetServer(port=0, address="127.0.0.1", timeout=0)
    server.on_connect = comm.init_descriptor
    server.on_disconnect = pyom.on_disconnect
    n = _Net(server)
    yield n
    for d in list(server.clients.values()):
        comm.close_socket(d)
    for peer in n.peers:
        peer.close()
    server.stop()


def _play(d, pc):
    """Put a fresh descriptor in CON_PLAYING for pc, wired the way login
    wires it, with its greeting dropped."""
    d.send_buffer = ""
    d.send_pending = False
    d.character = pc
    pc.desc = d
    pc.send = d.send
    d.set_connected(nanny.con_playing)
    pc.prompt = "<P> "
    pc.comm.set_bit(merc.COMM_PROMPT)
    pc.comm.rem_bit(merc.COMM_COMPACT)
    return d


def _line(net, peer, d, text):
    """peer types one line. The server reads it, and one pulse runs it.
    Returns what peer heard."""
    peer.sendall(text.encode("cp1252") + b"\r\n")
    net.poll(lambda: d.cmd_ready or not d.active)
    comm.game_pulse()
    return net.read(peer)


def _unread(d):
    """What the client holds unread: the partial line, and each queued
    line with its line end."""
    return len(d.recv_buffer) + sum(len(line) + 1 for line in d.command_list)


def _pfile(name):
    return os.path.join(handler_pc.pfile_dir(name), "player.json")


def _gone(*things):
    for thing in things:
        if thing is not None and thing.instance_id in instance.characters:
            thing.fighting = None
            thing.extract(True)


# --- comm.c read_from_buffer 1105-1213: line ends and spaces ---------------


def test_cr_only_ends_a_line(net, quiet_pulses, discord):
    """Stock ends a line at "\\r" as well as "\\n". miniboa ended one only
    at "\\n", so a client that sends a bare CR was never heard. Telnet
    sends a bare CR as CR NUL (RFC 854); the NUL belongs to the line end."""
    pc = make_pc(name="Netcr", room_vnum=ROOM)
    peer, d = net.accept()
    _play(d, pc)
    try:
        peer.sendall(b"say one\r")
        net.poll(lambda: d.command_list == ["say one"])
        comm.game_pulse()
        assert "You say 'one'" in net.read(peer)

        peer.sendall(b"say two\r\x00")
        net.poll(lambda: d.command_list == ["say two"])
        comm.game_pulse()
        assert "You say 'two'" in net.read(peer)
        assert d.command_list == [] and d.recv_buffer == ""
        assert discord.drain() == []
    finally:
        _gone(pc)


def test_lf_cr_and_crlf_each_end_one_line(net, quiet_pulses, discord):
    """LF, CR, CRLF and LFCR each end exactly one line."""
    pc = make_pc(name="Netends", room_vnum=ROOM)
    peer, d = net.accept()
    _play(d, pc)
    try:
        peer.sendall(b"say one\nsay two\rsay three\r\nsay four\n\r")
        net.poll(lambda: len(d.command_list) >= 4)
        assert d.command_list == ["say one", "say two", "say three", "say four"]
        assert d.recv_buffer == ""
        for _ in range(4):
            comm.game_pulse()
        heard = net.read(peer)
        spots = [heard.index("You say '%s'" % word) for word in ("one", "two", "three", "four")]
        assert spots == sorted(spots)
        assert heard.count("<P> ") == 4  # one prompt per line: no blank line
        assert discord.drain() == []
    finally:
        _gone(pc)


def test_two_line_ends_in_a_row_are_one_line_end(net, quiet_pulses, discord):
    """Stock skips every "\\n" and "\\r" after a line end while the line
    waits in the inbuf (read_from_buffer 1201-1203). So "\\r\\n\\r\\n" sent
    together is one line end. Return typed after the line ran is a new,
    blank line: it gets a fresh prompt."""
    pc = make_pc(name="Netdouble", room_vnum=ROOM)
    peer, d = net.accept()
    _play(d, pc)
    try:
        peer.sendall(b"say one\r\n\r\n\n\rsay two\n\n")
        net.poll(lambda: len(d.command_list) >= 2 and d.recv_buffer == "")
        assert d.command_list == ["say one", "say two"]
        comm.game_pulse()
        comm.game_pulse()
        heard = net.read(peer)
        assert "You say 'one'" in heard and "You say 'two'" in heard
        assert heard.count("<P> ") == 2

        peer.sendall(b"\r\n")
        net.poll(lambda: d.command_list == [""])
        comm.game_pulse()
        assert net.read(peer) == "\n<P> "
        assert discord.drain() == []
    finally:
        _gone(pc)


def test_trailing_spaces_are_kept(net, quiet_pulses, discord):
    """Stock keeps the spaces in a line; interpret skips the ones before
    the command word. miniboa stripped both ends of every line."""
    pc = make_pc(name="Netspaces", room_vnum=ROOM)
    peer, d = net.accept()
    _play(d, pc)
    try:
        assert "You say 'hi   '" in _line(net, peer, d, "say hi   ")
        assert "You say 'there'" in _line(net, peer, d, "   say there")
        assert discord.drain() == []
    finally:
        _gone(pc)


def test_the_nanny_skips_leading_spaces(net, quiet_pulses, discord):
    """Stock nanny (comm.c 1554-1555) skips the spaces before the
    answer, so "   y" at "Did I get that right" is a yes."""
    peer, d = net.accept()
    assert "Did I get that right, Netlead" in _line(net, peer, d, "  Netlead")
    assert "Give me a password for Netlead" in _line(net, peer, d, "   y")
    assert d.is_connected(nanny.con_get_new_password)
    assert discord.drain() == []


def _create_and_quit(net, name, password):
    """Character creation through the real nanny, then quit (a pfile)."""
    peer, d = net.accept()
    for text in [name, "y", password, password, "human", "m", "warrior", "n", "n", "sword", ""]:
        _line(net, peer, d, text)
    assert d.is_connected(nanny.con_playing), name
    while d.showstr_point is not None:
        _line(net, peer, d, "")
    _line(net, peer, d, "quit")
    assert d not in merc.descriptor_list


def test_password_with_trailing_space_typed_still_logs_in(
    net, quiet_pulses, discord, monkeypatch
):
    """miniboa stripped every line before wave 4, so every password made
    then was hashed without spaces at its ends. Now the spaces are kept,
    so the check tries the typed line first (stock), then the line with
    its spaces stripped. A player who types a trailing space still gets
    in."""
    monkeypatch.setattr(settings, "ENCRYPT_PASSWORD", True)
    _create_and_quit(net, "Netpwspace", "secret1")
    with open(os.path.join(handler_pc.pfile_dir("Netpwspace"), "login.json")) as fp:
        assert hashlib.sha512(b"secret1").hexdigest() in fp.read()

    peer, d = net.accept()
    try:
        assert "Password: " in _line(net, peer, d, "Netpwspace")
        heard = _line(net, peer, d, "secret1 ")
        assert "Wrong password." not in heard
        assert d.is_connected(nanny.con_read_motd)
        _line(net, peer, d, "")
        assert d.is_connected(nanny.con_playing)
        assert d.character.name == "Netpwspace"
        assert discord.drain() == []
    finally:
        if d.is_connected(nanny.con_playing):
            _gone(d.character)


# --- telnet commands and bytes outside ASCII --------------------------------


def test_iac_in_the_middle_of_a_line_is_removed(net, quiet_pulses, discord):
    """Telnet commands inside a line (IAC NOP, and a NAWS subnegotiation)
    are taken out, and the line around them stays whole."""
    pc = make_pc(name="Netiac", room_vnum=ROOM)
    peer, d = net.accept()
    _play(d, pc)
    try:
        peer.sendall(b"say he\xff\xf1l\xff\xfa\x1f\x00\x64\x00\x30\xff\xf0lo\r\n")
        net.poll(lambda: d.cmd_ready)
        assert d.command_list == ["say hello"]
        assert (d.columns, d.rows) == (100, 48)
        comm.game_pulse()
        assert "You say 'hello'" in net.read(peer)
        assert discord.drain() == []
    finally:
        _gone(pc)


def test_bytes_outside_ascii_are_dropped(net, quiet_pulses, discord):
    """Stock read_from_buffer keeps a byte only if isascii && isprint:
    "\\xe9" (e acute), "\\x81" (no cp1252 letter) and BEL go."""
    pc = make_pc(name="Netascii", room_vnum=ROOM)
    peer, d = net.accept()
    _play(d, pc)
    try:
        peer.sendall(b"say h\xe9llo w\x81or\x07ld\r\n")
        net.poll(lambda: d.cmd_ready)
        comm.game_pulse()
        assert "You say 'hllo world'" in net.read(peer)
        assert discord.drain() == []
    finally:
        _gone(pc)


# --- comm.c read_from_descriptor 1010-1060: the input cap -------------------


def test_a_5kb_paste_runs_every_line_without_a_kick(net, quiet_pulses, discord):
    """Stock reads only what fits in the inbuf (1014 bytes), so the rest
    of a long paste waits in the socket, and every line runs, one per
    pulse. miniboa read 2048 bytes at a time and queued all of them."""
    pc = make_pc(name="Netpaste", room_vnum=ROOM)
    peer, d = net.accept()
    _play(d, pc)
    lines = ["say %02d %s" % (n, "x" * 90) for n in range(52)]
    paste = "".join(line + "\r\n" for line in lines).encode()
    assert len(paste) > 5 * 1024
    try:
        peer.sendall(paste)
        heard, most, first_queue = "", 0, None
        for _ in range(len(lines) + 20):
            net.server.timeout = 0.01
            net.server.poll()
            most = max(most, _unread(d))
            if first_queue is None and d.command_list:
                first_queue = len(d.command_list)
            comm.game_pulse()
            heard += net.read(peer, wait=0)
            if lines[-1][4:] in heard:
                break
        heard += net.read(peer)
        spots = [heard.find("You say '%s'" % line[4:]) for line in lines]
        assert -1 not in spots
        assert spots == sorted(spots)
        assert "PUT A LID" not in heard
        assert d.active and d in merc.descriptor_list
        assert most <= 1014
        assert first_queue < len(lines)  # the rest waited in the socket
        assert discord.drain() == []
    finally:
        _gone(pc)


def test_a_single_2kb_line_kicks_with_put_a_lid_on_it(net, quiet_pulses, discord, caplog):
    """A line that does not end within 1014 bytes fills the inbuf. When
    more input comes, stock logs "<host> input overflow!", writes "*** PUT
    A LID ON IT!!! ***" and closes the connection. A playing character is
    saved first (comm.c 741-742)."""
    pc = make_pc(name="Netflood", room_vnum=ROOM)
    peer, d = net.accept()
    _play(d, pc)
    assert not os.path.exists(_pfile("Netflood"))
    try:
        with caplog.at_level(logging.INFO):
            peer.sendall(b"say " + b"x" * 2044 + b"\r\n")
            net.poll(lambda: d not in merc.descriptor_list)
        heard = net.read(peer)
        assert "\n*** PUT A LID ON IT!!! ***\n" in heard
        assert "You say" not in heard
        assert peer in net.closed
        assert "127.0.0.1 input overflow!" in caplog.text
        assert os.path.exists(_pfile("Netflood"))
        assert pc.desc is None  # link-dead, as close_socket leaves a player
        assert discord.drain() == []
    finally:
        _gone(pc)


# --- comm.c process_output 1277-1278: IAC GA --------------------------------


def test_ga_only_with_comm_telnet_ga(net, quiet_pulses, discord):
    """Stock sends IAC GA after the prompt only for COMM_TELNET_GA, which
    only `flag char <name> comm telnet_ga` sets. process_output sends it,
    after the prompt or the blank line where the prompt would be. The port
    sent it after every custom prompt (wave-4 backlog item 26)."""
    imm = make_pc(name="Netga", room_vnum=ROOM, level=60)
    peer, d = net.accept()
    _play(d, imm)
    try:
        assert _line(net, peer, d, "say plain") == "You say 'plain'\n\n<P> "

        _line(net, peer, d, "flag char Netga comm telnet_ga")
        assert imm.comm.is_set(merc.COMM_TELNET_GA)
        assert _line(net, peer, d, "say ahead") == "You say 'ahead'\n\n<P> " + GA

        imm.comm.rem_bit(merc.COMM_PROMPT)
        assert _line(net, peer, d, "say bare") == "You say 'bare'\n\n" + GA
        assert discord.drain() == []
    finally:
        _gone(imm)


# --- the PROXY protocol (wave-3 backlog item 2) -----------------------------


def _v2(command, family, body):
    return V2_SIG + bytes([0x20 | command, family]) + len(body).to_bytes(2, "big") + body


def _inet(family, src, dst, sport, dport):
    return (
        socket.inet_pton(family, src)
        + socket.inet_pton(family, dst)
        + sport.to_bytes(2, "big")
        + dport.to_bytes(2, "big")
    )


def _pending(net):
    return getattr(net.server, "proxy_pending", {})


def _accept_behind_proxy(net, header):
    """Dial with the PROXY setting on. Until the header comes, the server
    makes no descriptor and sends no greeting. Then send the header, with
    a first line right behind it."""
    peer = net.dial()
    net.poll(lambda: _pending(net))
    for _ in range(3):
        net.server.poll()
    assert net.server.clients == {} and merc.descriptor_list == []
    assert net.read(peer) == ""
    peer.sendall(header + b"Xyzzy\r\n")
    net.poll(lambda: net.server.clients)
    [d] = net.server.clients.values()
    assert _pending(net) == {}
    return peer, d


def _assert_greeted(net, peer, d):
    assert type(d.sock) is socket.socket  # comm._writable gates only real sockets
    assert d in merc.descriptor_list and d.active
    assert d.command_list == ["Xyzzy"]  # input behind the header is the first line
    net.server.poll()
    heard = net.read(peer)
    assert any(g.text[1:20] in heard for g in merc.greeting_list)


@pytest.mark.parametrize(
    "header, host, port",
    [
        (b"PROXY TCP4 203.0.113.7 10.0.0.1 51234 4000\r\n", "203.0.113.7", 51234),
        (b"PROXY TCP6 2001:db8::7 2001:db8::1 51234 4000\r\n", "2001:db8::7", 51234),
    ],
    ids=["tcp4", "tcp6"],
)
def test_proxy_v1_header_sets_the_client_address(net, monkeypatch, discord, header, host, port):
    """With PYROM_PROXY_PROTOCOL on, the accept path reads the text
    header "PROXY TCP4 <src> <dst> <sport> <dport>\\r\\n" before the
    greeting. d.host (what ban and the logs read) is the real client."""
    monkeypatch.setattr(settings, "PROXY_PROTOCOL", True, raising=False)
    peer, d = _accept_behind_proxy(net, header)
    assert (d.address, d.port, d.host) == (host, port, host)
    _assert_greeted(net, peer, d)
    assert discord.drain() == []


@pytest.mark.parametrize(
    "header, host",
    [
        (_v2(1, 0x11, _inet(socket.AF_INET, "198.51.100.9", "10.0.0.1", 40000, 4000)), "198.51.100.9"),
        (
            _v2(1, 0x21, _inet(socket.AF_INET6, "2001:db8::9", "2001:db8::1", 40000, 4000)
                + b"\x04\x00\x01\x00"),  # a NOOP TLV after the addresses
            "2001:db8::9",
        ),
        (_v2(0, 0x00, b""), None),  # LOCAL (a health check): the socket's own address
    ],
    ids=["inet", "inet6-tlv", "local"],
)
def test_proxy_v2_header_sets_the_client_address(net, monkeypatch, discord, header, host):
    """The binary header: the v2 signature, version 2 and the command, the
    family, the length, then the addresses (and any TLVs)."""
    monkeypatch.setattr(settings, "PROXY_PROTOCOL", True, raising=False)
    peer, d = _accept_behind_proxy(net, header)
    if host is None:
        assert (d.address, d.port) == peer.getsockname()
    else:
        assert (d.address, d.port, d.host) == (host, 40000, host)
    _assert_greeted(net, peer, d)
    assert discord.drain() == []


def test_proxy_header_with_the_setting_off_is_a_normal_line(net, quiet_pulses, discord):
    """With the setting off (the default), the accept path is as before:
    the greeting goes out at once, and a PROXY header is only a line typed
    at the name prompt."""
    peer, d = net.accept()
    assert d.address == "127.0.0.1"
    assert d.send_buffer  # the greeting, made at accept
    d.send_buffer = ""
    heard = _line(net, peer, d, "PROXY TCP4 203.0.113.7 10.0.0.1 51234 4000")
    assert "Illegal name, try another." in heard
    assert d.host == "127.0.0.1" and d.active
    assert discord.drain() == []


@pytest.mark.parametrize(
    "header",
    [
        b"Xyzzy\r\n",  # no header at all
        b"PROXY TCP4 203.0.113.300 10.0.0.1 51234 4000\r\n",  # not an address
        b"PROXY TCP4 203.0.113.7 10.0.0.1 51234\r\n",  # a field missing
        b"PROXY TCP4 203.0.113.7 10.0.0.1 51234 99999\r\n",  # not a port
        b"PROXY TCP4 " + b"9" * 120,  # no line end within 107 bytes
        V2_SIG + b"\x11\x11\x00\x0c" + bytes(12),  # version 1 in a v2 header
        V2_SIG + b"\x21\x11\x00\x04" + bytes(4),  # too short for two IPv4 addresses
    ],
    ids=["no-header", "bad-address", "short", "bad-port", "no-line-end", "v2-version", "v2-short"],
)
def test_malformed_proxy_header_with_the_setting_on_closes_the_connection(
    net, monkeypatch, discord, caplog, header
):
    """With the setting on, a connection whose first bytes are not a
    well-formed PROXY header is closed before the greeting. It never gets
    a descriptor."""
    monkeypatch.setattr(settings, "PROXY_PROTOCOL", True, raising=False)
    peer = net.dial()
    with caplog.at_level(logging.WARNING):
        peer.sendall(header)
        heard = ""

        def closed():
            nonlocal heard
            heard += net.read(peer, wait=0)
            return peer in net.closed

        net.poll(closed)
    assert heard == ""
    assert net.server.clients == {} and merc.descriptor_list == []
    assert _pending(net) == {}
    assert "PROXY" in caplog.text
    assert discord.drain() == []


def test_a_connection_that_sends_no_proxy_header_is_closed_in_time(net, monkeypatch, discord):
    """A connection that never sends its header (one that bypassed the
    proxy) is closed once PROXY_HEADER_TIMEOUT passes."""
    monkeypatch.setattr(settings, "PROXY_PROTOCOL", True, raising=False)
    monkeypatch.setattr(miniboa_asyncio, "PROXY_HEADER_TIMEOUT", 0.2, raising=False)
    peer = net.dial()
    net.poll(lambda: _pending(net))
    started = time.monotonic()

    def closed():
        net.read(peer, wait=0)
        return peer in net.closed

    net.poll(closed)
    assert time.monotonic() - started >= 0.15
    assert net.server.clients == {} and _pending(net) == {}
    assert discord.drain() == []


# --- comm.c game_loop_unix 785-803: the output pass -------------------------


def test_a_snooper_walked_after_the_victim_gets_the_snoop_text_in_the_same_pass(
    net, quiet_pulses, discord
):
    """Stock checks `d->fcommand || d->outtop > 0` for each descriptor as
    the output pass walks to it (comm.c 789-793). The victim's
    process_output writes the snoop text into the snooper's buffer, so a
    snooper walked after the victim sends it in the same pass, though it
    had no output of its own when the pass began."""
    imm = make_pc(name="Netsnooper", room_vnum=3001, level=60)
    victim = make_pc(name="Netvictim", room_vnum=ROOM)
    talker = make_pc(name="Nettalker", room_vnum=ROOM)
    peer_i, di = net.accept()
    _play(di, imm)
    peer_v, dv = net.accept()
    _play(dv, victim)
    peer_t, dt = net.accept()
    _play(dt, talker)
    assert merc.descriptor_list == [dt, dv, di]  # newest first: the snooper is walked last
    dv.snoop_by = di
    try:
        peer_t.sendall(b"say hello\r\n")
        net.poll(lambda: dt.cmd_ready)
        comm.game_pulse()
        assert "Nettalker says 'hello'" in net.read(peer_v)  # the victim typed nothing
        heard = net.read(peer_i)
        assert "Netvictim> " in heard
        assert "Nettalker says 'hello'" in heard
        assert discord.drain() == []
    finally:
        dv.snoop_by = None
        _gone(imm, victim, talker)


def test_a_playing_client_dropped_by_a_failed_write_is_saved_first(
    net, quiet_pulses, discord
):
    """Stock comm.c 795-800: when process_output fails, a playing
    character is saved (save_char_obj), then the connection closes. The
    port only marked the client inactive, so the character went link-dead
    unsaved."""
    pc = make_pc(name="Netdropped", room_vnum=ROOM)
    peer, d = net.accept()
    _play(d, pc)
    assert not os.path.exists(_pfile("Netdropped"))
    try:
        d.sock.shutdown(socket.SHUT_WR)  # every write now fails (EPIPE)
        peer.sendall(b"say anyone there?\r\n")
        net.poll(lambda: d.cmd_ready)
        comm.game_pulse()
        assert os.path.exists(_pfile("Netdropped"))
        assert d not in merc.descriptor_list
        assert pc.desc is None  # link-dead, as close_socket leaves a player
        assert discord.drain() == []
    finally:
        _gone(pc)
