"""Wave 4 Task 4: network input parity, telnet GA and the PROXY protocol
(wave-4 backlog items 26, 29 and 30; wave-3 backlog item 2), and three
fixes from the Task 1 re-review (the snoop pass, the save on a failed
write, and a real socket under the PROXY parse).

Every test runs a real TelnetServer on a free localhost port, wired as
pyom wires it, and a real client socket (the "peer"). Bytes go through
the server's poll (miniboa's accept and read) and comm.game_pulse (the
input pass, the update pass and the output pass), as on the live server.

Stock comm.c:
- read_from_descriptor (1031-1098): input goes into a 1024-byte inbuf,
  and a read takes only what fits (1014 bytes). When the last pass left
  the inbuf full and more input comes, stock logs "<host> input
  overflow!", writes "\\n\\r*** PUT A LID ON IT!!! ***\\n\\r" and
  closes the connection (1040-1049), lagged or not.
- read_from_buffer (1105-1213): a line ends at "\\n" or "\\r", and every
  "\\n" and "\\r" right after it is skipped. Spaces are kept. Only
  printable ASCII is kept.
- nanny (1554-1555) skips leading spaces.
- process_output (1229-1290): IAC GA after the prompt, only for
  COMM_TELNET_GA.
- game_loop_unix (739-746, 788-801): the output pass checks each
  descriptor as it walks. A failed read or write saves a playing
  character, then closes the connection.
"""
import errno
import hashlib
import logging
import os
import select
import socket
import threading
import time

import pytest

from helpers import make_pc
from rom24 import comm, handler_pc, hotfix, instance, merc, nanny, pyom, settings, update
from rom24.miniboa import asyncio as miniboa_asyncio
from rom24.miniboa import telnet
from rom24.miniboa.asyncio import TelnetServer
from test_game_pulse import _deadline, _fill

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

    def dial(self, rcvbuf=None):
        peer = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        if rcvbuf is not None:
            # Before connect, so the small window is what the server sees.
            peer.setsockopt(socket.SOL_SOCKET, socket.SO_RCVBUF, rcvbuf)
        peer.settimeout(2)
        peer.connect(("127.0.0.1", self.port))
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

    def accept(self, rcvbuf=None):
        """Dial, and poll until the server has made the new descriptor."""
        before = set(self.server.clients.values())
        peer = self.dial(rcvbuf)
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
    server.keep_inactive = pyom.keep_inactive  # as pyom.pyom wires it (wave 6 Task 2)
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


def _loop(net, d, pulses, polls=3, heard=None, peer=None, until=None):
    """The game loop's shape: polls (accept, read, send) between pulses.
    game_loop polls once a pulse when no input comes, and more often when
    input wakes its select. Stops early once d is closed, or once
    until(heard) is true."""
    text = ""
    for _ in range(pulses):
        for _ in range(polls):
            net.server.timeout = 0.01
            net.server.poll()
        if d not in merc.descriptor_list:
            break
        comm.game_pulse()
        if peer is not None:
            text += net.read(peer, wait=0)
            if until is not None and until(text):
                break
    return text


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
    waits in the inbuf (read_from_buffer 1205-1206). So "\\r\\n\\r\\n" sent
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


def test_a_password_made_with_a_trailing_space_needs_it(net, quiet_pulses, discord):
    """A password made now keeps its trailing space, as in stock (nanny
    skips only leading spaces). The stripped fallback does not let the
    password in without it."""
    _create_and_quit(net, "Netpwkept", "secret1 ")
    peer, d = net.accept()
    _line(net, peer, d, "Netpwkept")
    assert d.is_connected(nanny.con_get_old_password)
    assert "Wrong password." in _line(net, peer, d, "secret1")
    assert d not in merc.descriptor_list
    assert discord.drain() == []


def test_a_wrong_password_with_a_trailing_space_fails(net, quiet_pulses, discord):
    """The fallback strips spaces only. Another password, with or without
    a trailing space, is still wrong."""
    _create_and_quit(net, "Netpwwrong", "secret1")
    peer, d = net.accept()
    _line(net, peer, d, "Netpwwrong")
    assert "Wrong password." in _line(net, peer, d, "secret2 ")
    assert d not in merc.descriptor_list
    assert discord.drain() == []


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


# --- comm.c read_from_descriptor 1031-1098: the input cap -------------------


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
            for _ in range(3):  # game_loop polls several times a pulse
                net.server.timeout = 0.01
                net.server.poll()
                most = max(most, _unread(d))
                if first_queue is None and d.command_list:
                    first_queue = len(d.command_list)
            if d not in merc.descriptor_list:
                break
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
    """A line that does not end within 1014 bytes fills the inbuf. At the
    next pass's read, more input waits, so stock logs "<host> input
    overflow!", writes "*** PUT A LID ON IT!!! ***" and closes the
    connection (comm.c 1040-1049). A playing character is saved first
    (comm.c 742-743)."""
    pc = make_pc(name="Netflood", room_vnum=ROOM)
    peer, d = net.accept()
    _play(d, pc)
    assert not os.path.exists(_pfile("Netflood"))
    try:
        with caplog.at_level(logging.INFO):
            peer.sendall(b"say " + b"x" * 2044 + b"\r\n")
            net.poll(lambda: _unread(d) >= 1014)
            _loop(net, d, 5)
        assert d not in merc.descriptor_list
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


def test_a_lagged_player_with_a_full_inbuf_is_kicked_when_more_comes(
    net, quiet_pulses, discord, caplog
):
    """Stock checks a full inbuf at each pass's read, in any lag state: a
    lagged player who pastes more than fits is kicked once more input
    waits (comm.c 1040-1049). The check uses what the last pass left, so
    the polls between pulses never kick on their own."""
    pc = make_pc(name="Netlagged", room_vnum=ROOM)
    peer, d = net.accept()
    _play(d, pc)
    pc.wait = 40
    lines = ["say %02d %s" % (n, "y" * 50) for n in range(30)]
    paste = "".join(line + "\r\n" for line in lines).encode()
    assert 1700 < len(paste) < 1900
    try:
        with caplog.at_level(logging.INFO):
            peer.sendall(paste)
            net.poll(lambda: _unread(d) >= 1014)
            for _ in range(3):
                net.server.timeout = 0.01
                net.server.poll()
            assert d.active and d in merc.descriptor_list  # no pass yet
            _loop(net, d, 5)
        heard = net.read(peer)
        assert d not in merc.descriptor_list
        assert "\n*** PUT A LID ON IT!!! ***\n" in heard
        assert "You say" not in heard
        assert "127.0.0.1 input overflow!" in caplog.text
        assert os.path.exists(_pfile("Netlagged"))
        assert pc.desc is None
        assert discord.drain() == []
    finally:
        _gone(pc)


def test_a_full_inbuf_with_no_more_input_waits_out_the_lag(net, quiet_pulses, discord):
    """Stock kicks a full inbuf only when more input comes. Lines that
    fill it exactly, with nothing more behind them, wait out the lag and
    then run, one a pulse."""
    pc = make_pc(name="Netwaits", room_vnum=ROOM)
    peer, d = net.accept()
    _play(d, pc)
    pc.wait = 4
    lines = ["say %02d %s" % (n, "w" * 70) for n in range(13)]
    paste = "".join(line + "\n" for line in lines).encode()
    assert len(paste) == 1014
    try:
        peer.sendall(paste)
        net.poll(lambda: _unread(d) >= 1014)
        heard = _loop(net, d, 4 + 13 + 3, peer=peer, until=lambda t: lines[-1][4:] in t)
        heard += net.read(peer)
        spots = [heard.find("You say '%s'" % line[4:]) for line in lines]
        assert -1 not in spots and spots == sorted(spots)
        assert "PUT A LID" not in heard
        assert d.active and d in merc.descriptor_list
        assert discord.drain() == []
    finally:
        _gone(pc)


# --- telnet subnegotiation, echo and warnings --------------------------------


def test_an_endless_subnegotiation_is_cut_at_64_bytes(
    net, quiet_pulses, discord, monkeypatch
):
    """A subnegotiation (IAC SB ... IAC SE) keeps at most 64 bytes. The
    limit held only for plain bytes, so endless "IAC IAC" pairs (an
    escaped 255) inside one were all kept. unread() stayed 0, so the input
    cap never slowed the reads, and the quadratic append of 3 MB from one
    socket took about a minute of game-loop time. The buffer is checked
    after every byte."""
    pc = make_pc(name="Netsubneg", room_vnum=ROOM)
    peer, d = net.accept()
    _play(d, pc)
    most = 0
    sniff = telnet.TelnetClient._iac_sniffer

    def sniff_and_measure(self, byte):
        nonlocal most
        sniff(self, byte)
        most = max(most, len(self.telnet_sb_buffer))

    monkeypatch.setattr(telnet.TelnetClient, "_iac_sniffer", sniff_and_measure)
    try:
        peer.sendall(b"\xff\xfa\x1f" + b"\xff\xff" * 5000)
        net.poll(lambda: d.bytes_received >= 3 + 2 * 5000)
        assert most <= 64
        peer.sendall(b"\xff\xf0say hi\r\n")
        net.poll(lambda: d.cmd_ready)
        comm.game_pulse()
        assert "You say 'hi'" in net.read(peer)
        assert discord.drain() == []
    finally:
        _gone(pc)


SB_80 = b"\x18" + (b"pad" * 27)[:79]  # an 80-byte subnegotiation payload


def test_a_long_subnegotiation_does_not_leak_into_the_command_line(
    net, quiet_pulses, discord
):
    """Final review Minor 1. At the 64-byte cap the subnegotiation was
    ended, so the rest of an 80-byte one became typed input:
    "IAC SB <80 bytes> IAC SE look" queued 'dpadpadpadpadpadlook'. Past the
    cap the port now stays in the subnegotiation and drops each byte until
    IAC SE."""
    assert len(SB_80) == 80
    pc = make_pc(name="Netlongsb", room_vnum=ROOM)
    peer, d = net.accept()
    _play(d, pc)
    try:
        peer.sendall(b"\xff\xfa" + SB_80 + b"\xff\xf0look\r\n")
        net.poll(lambda: d.cmd_ready)
        assert d.command_list == ["look"]
        assert d.recv_buffer == ""
        assert discord.drain() == []
    finally:
        _gone(pc)


def test_a_capped_subnegotiation_ends_at_iac_se_and_the_next_one_parses(
    net, quiet_pulses, discord
):
    """A subnegotiation cut at the cap still ends at IAC SE. Its cut-off
    text is dropped, not decoded. The next subnegotiation after it is
    decoded normally (here a terminal type)."""
    pc = make_pc(name="Netnextsb", room_vnum=ROOM)
    peer, d = net.accept()
    _play(d, pc)
    before = d.terminal_type
    try:
        peer.sendall(b"\xff\xfa\x18\x00" + b"z" * 78 + b"\xff\xf0")
        net.poll(lambda: d.bytes_received >= 2 + 80 + 2)
        assert d.telnet_got_sb is False
        assert d.terminal_type == before  # the cut-off one is dropped
        peer.sendall(b"\xff\xfa\x18\x00xterm\xff\xf0look\r\n")
        net.poll(lambda: d.cmd_ready)
        assert d.terminal_type == "xterm"
        assert d.command_list == ["look"]
        assert discord.drain() == []
    finally:
        _gone(pc)


def test_a_subnegotiation_that_never_ends_stays_at_the_cap(
    net, quiet_pulses, discord, monkeypatch
):
    """An IAC SB with no IAC SE never grows its buffer past 64 bytes,
    for plain bytes as for escaped 255s. Its bytes never become typed
    input."""
    pc = make_pc(name="Netopensb", room_vnum=ROOM)
    peer, d = net.accept()
    _play(d, pc)
    most = 0
    sniff = telnet.TelnetClient._iac_sniffer

    def sniff_and_measure(self, byte):
        nonlocal most
        sniff(self, byte)
        most = max(most, len(self.telnet_sb_buffer))

    monkeypatch.setattr(telnet.TelnetClient, "_iac_sniffer", sniff_and_measure)
    try:
        body = b"x" * 600 + b"\xff\xff" * 2000 + b"say hi\r\n" * 20
        peer.sendall(b"\xff\xfa\x18" + body)
        net.poll(lambda: d.bytes_received >= 3 + len(body))
        assert most == telnet.SB_MAX
        assert d.telnet_got_sb is True
        assert d.command_list == [] and d.recv_buffer == ""
        assert discord.drain() == []
    finally:
        _gone(pc)


def test_a_client_cannot_turn_on_the_echo(net, quiet_pulses, discord):
    """An unasked IAC DO ECHO turned the server's echo on, and every byte
    read was then echoed into the output. The port echoes only when it
    asks to (the password prompt's IAC WILL ECHO echoes nothing), and stock
    never echoes on a client's request. The request is refused (IAC WONT
    ECHO)."""
    pc = make_pc(name="Netecho", room_vnum=ROOM)
    peer, d = net.accept()
    _play(d, pc)
    try:
        peer.sendall(b"\xff\xfd\x01say hi\r\n")
        net.poll(lambda: d.cmd_ready)
        assert d.telnet_echo is False
        comm.game_pulse()
        heard = net.read(peer)
        assert "\xff\xfc\x01" in heard  # IAC WONT ECHO
        assert "You say 'hi'" in heard
        assert "say hi" not in heard  # no echo of the typed line
        assert discord.drain() == []
    finally:
        _gone(pc)


def test_invalid_telnet_commands_log_one_warning(net, quiet_pulses, discord, caplog):
    """Each "IAC <not a command>" pair logged a WARNING, so 1 MB of them
    wrote about 500,000 log lines. One per connection is enough."""
    pc = make_pc(name="Netwarn", room_vnum=ROOM)
    peer, d = net.accept()
    _play(d, pc)
    try:
        with caplog.at_level(logging.WARNING):
            peer.sendall(b"\xff\x01" * 1000 + b"say hi\r\n")
            net.poll(lambda: d.cmd_ready)
        warned = [r for r in caplog.records if "invalid 2 byte command" in r.getMessage()]
        assert len(warned) == 1
        comm.game_pulse()
        assert "You say 'hi'" in net.read(peer)
        assert discord.drain() == []
    finally:
        _gone(pc)



TOGGLE = b"\xff\xfd\x03\xff\xfe\x03"  # IAC DO SGA, IAC DONT SGA: each gets a reply


def _send_in_background(peer, data):
    """peer sends data from another thread (sendall blocks while the
    server is not reading)."""

    def send():
        try:
            peer.sendall(data)
        except OSError:
            pass  # the test closed the peer

    sender = threading.Thread(target=send, daemon=True)
    sender.start()
    return sender


def _output_hold():
    return getattr(telnet, "OUTPUT_HOLD", 64 * 1024)


def _flood_a_full_socket(net):
    """A connection at the name prompt (not logged in) whose peer never
    reads, with the server's socket already full: select never calls it
    writable, so nothing is ever sent and every reply stays queued."""
    peer, d = net.accept(rcvbuf=4096)
    d.sock.setsockopt(socket.SOL_SOCKET, socket.SO_SNDBUF, 4096)
    _fill(d.sock)
    data = TOGGLE * (1024 * 1024 // len(TOGGLE))
    _send_in_background(peer, data)
    return d, data


def test_a_reply_flood_to_a_client_that_never_reads_stops_at_the_output_hold(net, discord):
    """Each telnet request (IAC DO SGA, IAC DONT SGA, ...) gets a reply in
    send_buffer, and telnet bytes do not count toward the input cap. A
    client that never reads grew send_buffer without end (2 MB of
    requests: 66 s of CPU). The server now stops reading a client while
    its waiting output is over OUTPUT_HOLD (64 KB). That only slows its
    input: nothing is closed. Telnet replies go out raw: they are never
    measured and never refused. Once queued, they do count toward the
    next game text's 32000-character close (comm.c 1485)."""
    d, data = _flood_a_full_socket(net)
    most, idle, last = 0, 0, -1
    with _deadline(2.0):
        while idle < 30 and d.bytes_received < len(data):
            net.server.timeout = 0.01
            net.server.poll()
            most = max(most, len(d.send_buffer))
            idle = idle + 1 if d.bytes_received == last else 0
            last = d.bytes_received
    assert most > _output_hold()  # the hold was reached
    assert most <= _output_hold() + 2048  # the hold, plus one read's replies
    assert d.bytes_received < len(data)  # the rest waits in the socket
    assert d.active and d in merc.descriptor_list
    assert discord.drain() == []


def test_a_reply_flood_costs_time_in_line_with_its_size(net, discord, monkeypatch):
    """With the hold raised out of the way, 1 MB of requests to a client
    that never reads is read, and its 1 MB of replies queued, within 2 s.
    Each reply used to be added to send_buffer on its own, copying the
    whole buffer each time, so the cost grew with the square of the flood
    (1 MB: 22 s). Replies are now added once per read."""
    monkeypatch.setattr(telnet, "OUTPUT_HOLD", 8 * 1024 * 1024, raising=False)
    d, data = _flood_a_full_socket(net)
    with _deadline(2.0):
        while d.bytes_received < len(data):
            net.server.timeout = 0.01
            net.server.poll()
    assert len(d.send_buffer) >= len(data) - 4096  # every reply is kept
    assert d.active and d in merc.descriptor_list
    assert discord.drain() == []


def _read_fast(peer, stop):
    """A reader that takes everything as fast as it comes."""
    peer.settimeout(0.05)
    while not stop.is_set():
        try:
            if not peer.recv(65536):
                return
        except socket.timeout:
            continue
        except OSError:
            return


def test_a_big_queue_to_a_fast_reader_does_not_freeze_the_loop(net, quiet_pulses, discord):
    """Output piles up for a client that is not reading (channels, other
    players), then the client reads fast. _flush sends while each send
    makes progress, and each send encoded the whole queue again: 16 MB
    took 170-450 encodes, 11-24 s with the loop frozen. A send now encodes
    only SEND_SLICE characters (cp1252 is one byte each, so the count sent
    still indexes the queue). The queue goes out, or the client is dropped
    once a send finds its socket full (EAGAIN), as stock's
    write_to_descriptor closes it (comm.c 1528-1533); either way, fast."""
    pc = make_pc(name="Netburst", room_vnum=ROOM)
    peer, d = net.accept()
    _play(d, pc)
    d.sock.setsockopt(socket.SOL_SOCKET, socket.SO_SNDBUF, 16384)
    line = "x" * 78 + "\r\n"
    # write_to_buffer closes at 32000 (stock comm.c 1485); 16 MB goes in raw, as telnet replies do.
    d.queue_output(line * (16 * 1024 * 1024 // len(line)))
    d.send_pending = True
    stop = threading.Event()
    reader = threading.Thread(target=_read_fast, args=(peer, stop), daemon=True)
    reader.start()
    try:
        with _deadline(1.5):
            while d.send_buffer and d.active:
                net.server.timeout = 0.01
                net.server.poll()
        assert discord.drain() == []
    finally:
        stop.set()
        reader.join(1)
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


def _byte_by_byte(net, peer, data):
    for i in range(len(data)):
        peer.sendall(data[i:i + 1])
        time.sleep(0.002)
        for _ in range(2):
            net.server.timeout = 0.005
            net.server.poll()


def test_a_v1_header_one_byte_at_a_time(net, monkeypatch, discord):
    """A header split over many reads is put together before the
    client is made; one byte short, there is no client yet."""
    monkeypatch.setattr(settings, "PROXY_PROTOCOL", True, raising=False)
    peer = net.dial()
    net.poll(lambda: _pending(net))
    header = b"PROXY TCP4 203.0.113.7 10.0.0.1 51234 4000\r\n"
    _byte_by_byte(net, peer, header[:-1])
    assert net.server.clients == {}
    _byte_by_byte(net, peer, header[-1:] + b"Xyzzy\r\n")
    net.poll(lambda: net.server.clients)
    [d] = net.server.clients.values()
    assert (d.address, d.host) == ("203.0.113.7", "203.0.113.7")
    net.poll(lambda: d.command_list)
    assert d.command_list == ["Xyzzy"]
    assert type(d.sock) is socket.socket
    assert discord.drain() == []


def test_a_v2_header_one_byte_at_a_time(net, monkeypatch, discord):
    monkeypatch.setattr(settings, "PROXY_PROTOCOL", True, raising=False)
    peer = net.dial()
    net.poll(lambda: _pending(net))
    header = _v2(1, 0x11, _inet(socket.AF_INET, "198.51.100.9", "10.0.0.1", 40000, 4000))
    _byte_by_byte(net, peer, header[:-1])
    assert net.server.clients == {}
    _byte_by_byte(net, peer, header[-1:] + b"Xyzzy\r\n")
    net.poll(lambda: net.server.clients)
    [d] = net.server.clients.values()
    assert d.host == "198.51.100.9"
    net.poll(lambda: d.command_list)
    assert d.command_list == ["Xyzzy"]
    assert discord.drain() == []


@pytest.mark.parametrize(
    "header",
    [
        b"PROXY TCP6 ::ffff:203.0.113.7 ::ffff:10.0.0.1 51234 4000\r\n",
        _v2(1, 0x21, _inet(socket.AF_INET6, "::ffff:203.0.113.7", "::ffff:10.0.0.1", 51234, 4000)),
    ],
    ids=["v1", "v2"],
)
def test_an_ipv4_mapped_proxy_address_is_the_ipv4_address(net, monkeypatch, discord, header):
    """A proxy on an IPv6 socket names an IPv4 client as ::ffff:a.b.c.d.
    d.host is a.b.c.d, so a ban of the IPv4 address matches it."""
    monkeypatch.setattr(settings, "PROXY_PROTOCOL", True, raising=False)
    peer, d = _accept_behind_proxy(net, header)
    assert (d.address, d.port, d.host) == ("203.0.113.7", 51234, "203.0.113.7")
    assert discord.drain() == []


class _AcceptFails:
    """The listening socket, but accept() fails as it does when the
    process is out of file descriptors."""

    def __init__(self, sock):
        self._sock = sock

    def accept(self):
        raise OSError(errno.EMFILE, "Too many open files")

    def __getattr__(self, name):
        return getattr(self._sock, name)


def test_an_accept_error_does_not_stop_the_poll(
    net, quiet_pulses, discord, caplog, monkeypatch
):
    """Stock new_descriptor logs a failed accept (perror) and returns
    (comm.c 869-873). The port's handler read err[0] on an OSError, which
    raised TypeError. With EMFILE the listener stays readable, so every
    poll raised, and the breaker would halt the server."""
    pc = make_pc(name="Netaccept", room_vnum=ROOM)
    peer, d = net.accept()
    _play(d, pc)
    try:
        monkeypatch.setattr(net.server, "server_socket", _AcceptFails(net.server.server_socket))
        net.dial()  # the listener is readable now
        peer.sendall(b"say hi\r\n")
        with caplog.at_level(logging.ERROR):
            net.server.timeout = 0.2
            net.server.poll()
        assert "ACCEPT socket error" in caplog.text
        assert "Too many open files" in caplog.text
        assert d.command_list == ["say hi"]
        assert discord.drain() == []
    finally:
        _gone(pc)


def test_a_failing_accept_does_not_spin_the_loop(net, quiet_pulses, discord, caplog, monkeypatch):
    """With EMFILE the connection waits in the listen queue, so the
    listener stays readable, and each poll's select returned at once: the
    loop spun, about 12,000 polls and ERROR lines a second. Stock polls
    its sockets once a pulse (comm.c 698-708), so it logs about once a
    pulse. The listener now sits out the selects for a pulse after a
    failed accept."""
    pc = make_pc(name="Netspin", room_vnum=ROOM)
    peer, d = net.accept()
    _play(d, pc)
    try:
        monkeypatch.setattr(net.server, "server_socket", _AcceptFails(net.server.server_socket))
        net.dial()  # the listener is readable now
        with caplog.at_level(logging.ERROR):
            for _ in range(100):
                net.server.timeout = 0
                net.server.poll()
        errors = [r for r in caplog.records if "ACCEPT socket error" in r.getMessage()]
        assert 1 <= len(errors) <= 3
        peer.sendall(b"say hi\r\n")
        net.poll(lambda: d.cmd_ready)
        assert d.command_list == ["say hi"]  # the other sockets are still read

        # Descriptors free again: once the pulse has gone by, the listener
        # is back in the selects, and the connection that waited is let in.
        monkeypatch.setattr(net.server, "server_socket", net.server.server_socket._sock)
        net.poll(lambda: len(net.server.clients) == 2)
        [waited] = [c for c in net.server.clients.values() if c is not d]
        assert waited.active and waited in merc.descriptor_list
        assert discord.drain() == []
    finally:
        _gone(pc)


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
    started = time.monotonic()
    peer = net.dial()
    net.poll(lambda: _pending(net))

    def closed():
        net.read(peer, wait=0)
        return peer in net.closed

    net.poll(closed)
    assert time.monotonic() - started >= 0.2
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


def test_a_playing_client_that_hangs_up_is_saved_first(net, quiet_pulses, discord):
    """Stock comm.c 739-746: when a read fails (here, end of file), a
    playing character is saved, then the connection closes. The port's
    poll marks the client inactive, and the input pass saves it
    (close_lost_socket; parity wave 5 Task 5)."""
    pc = make_pc(name="Nethangup", room_vnum=ROOM)
    peer, d = net.accept()
    _play(d, pc)
    assert not os.path.exists(_pfile("Nethangup"))
    try:
        peer.close()
        net.poll(lambda: not d.active)
        assert not os.path.exists(_pfile("Nethangup"))
        comm.game_pulse()
        assert d not in merc.descriptor_list
        assert os.path.exists(_pfile("Nethangup"))
        assert pc.desc is None  # link-dead
        assert discord.drain() == []
    finally:
        _gone(pc)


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
