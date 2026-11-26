"""Parity wave 7 Task 5: the output, network and text minors that wave 6
deferred (wave-7 backlog, "Deferred minors from wave 6": Tasks 1, 1b, 1c,
2 and 3b). Stock is ROM 2.4b6 (.superpowers/ref/rom24b6/src). Each test
names the stock lines it follows; the POLLNVAL tests are port-only
robustness, with no stock counterpart.

The port sends every line end as "\\r\\n" (ruled 2026-10-12, Task 8 fix
round 1). So stock's "\\n\\r" is "\\r\\n" in the bytes below.
"""

import fcntl
import logging
import os
import socket

import pytest
from helpers import _room, make_pc, run, spawn_item
from test_wave5_lost_link import _play, _read
from test_wave6_output_cap import (  # noqa: F401  (wire and wired_pc are fixtures)
    CAP,
    OTHER_ROOM,
    OVERFLOW,
    _closed,
    _line,
    wire,
    wired_pc,
)
from test_wave6_socket_lifetime import high_fds  # noqa: F401  (fixture)

from rom24 import comm, game_utils, handler_pc, merc, pyom, settings, update
from rom24.miniboa import asyncio as mb
from rom24.miniboa.telnet import TelnetClient

JUKEBOX_VNUM = 3200
MUSIC_ROOM = 3001


# --- Task 1: the overflow of a text into an empty queue -------------------


@pytest.mark.parametrize(
    "fcommand, sent",
    [
        (False, b"\r\n"),  # stock's leading "\n\r" is in the buffer at the close
        (True, b""),  # a line read this pass: no leading line, an empty buffer
    ],
)
def test_an_overflow_into_an_empty_queue_flushes_stocks_leading_line_break(
    wired_pc, discord, caplog, fcommand, sent
):
    """Stock write_to_buffer: "\\n\\r" goes into the empty buffer first
    (comm.c 1471-1476). Then the text would reach 32000, so stock calls
    close_socket (1485-1488), whose flush writes the buffer (966-967).
    With fcommand set, the buffer stays empty, and close_socket writes
    nothing (outtop is 0)."""
    pc, d, watcher = wired_pc
    d.fcommand = fcommand
    assert d.queued_output() == 0
    d.send("x" * CAP)
    assert _closed(pc, d)
    assert caplog.text.count(OVERFLOW) == 1
    assert d.sock.bytes() == sent
    assert d.queued_output() == 0
    assert "Revb has lost his link." in watcher.desc.send_buffer
    assert discord.drain() == []


def test_a_snooper_sees_the_leading_line_break_of_an_overflow(wire, discord, caplog):
    """Stock close_socket's flush runs process_output (966-967), and its
    snoop sends the name, "> " and the buffer (1290-1296): the "\\n\\r".
    Then the snooper hears that the victim left (969-970)."""
    pc, d = wire("Revb", 8)
    imm, dsn = wire("Snoopy", 9, room=OTHER_ROOM, level=60)
    d.snoop_by = dsn
    d.fcommand = False
    dsn.fcommand = False
    pc.send("x" * CAP)
    assert _closed(pc, d)
    assert d.sock.bytes() == b"\r\n"
    assert dsn.send_buffer == "\r\nRevb> \r\nYour victim has left the game.\r\n"
    assert caplog.text.count(OVERFLOW) == 1
    assert discord.drain() == []


def test_a_held_overflow_into_an_empty_queue_flushes_the_line_break_at_the_close(
    wired_pc, discord, caplog, monkeypatch
):
    """In the update pass the close waits until the pass ends (the port's
    hold). The "\\n\\r" stock put into the buffer is still what the close
    sends, and nothing written after the overflow."""
    pc, d, watcher = wired_pc

    def pulse_once():
        pc.send("x" * CAP)  # overflows; the input pass cleared fcommand (comm.c 733)
        pc.send("You are hungry.\n")  # goes nowhere

    monkeypatch.setattr(update, "pulse_once", pulse_once)
    comm.game_pulse()
    assert _closed(pc, d)
    assert d.sock.bytes() == b"\r\n"
    assert b"Revb has lost his link." in watcher.desc.sock.bytes()
    assert caplog.text.count(OVERFLOW) == 1
    assert discord.drain() == []


# --- Task 1: a page that itself overflows ---------------------------------


PAGER = b"[Hit Return to continue]\r\n"  # comm.c 1225, with the port's line end


def _overflow_a_page(wired_pc, free):
    """Queue all but `free` characters, then run `help` at scroll 3. Its
    first page is over 100 characters, so it overflows. Returns what went
    out on the socket."""
    pc, d, watcher = wired_pc
    pc.lines = 3
    before = b"x" * (CAP - free)
    d.queue_output(before.decode())
    _line(d, "help")
    assert _closed(pc, d)
    assert "Revb has lost his link." in watcher.desc.send_buffer
    return before, d.sock.bytes()


def test_a_page_that_overflows_closes_the_link_when_the_line_ends(wired_pc, discord, caplog):
    """`help` pages its text (page_to_char, show_string). Its first page
    would make the queue reach 32000, so the descriptor closes once the
    line is done (the port's hold; stock closes inside write_to_buffer).
    The page is never queued, the output before it still goes out
    (close_socket's flush, comm.c 966-967), and the character is
    link-dead.

    Here only 10 characters are free. Stock's flush runs process_output,
    which writes "[Hit Return to continue]\\n\\r" (26 characters) while
    showstr_point is set (1224-1225). That write overflows too, and stock's
    write_to_buffer calls close_socket again (1485-1488), which writes the
    line again, without end, until the stack runs out. The port drops the
    line (the descriptor is overflowed, and close_socket marks it closing),
    so it sends only the output before the page."""
    before, sent = _overflow_a_page(wired_pc, 10)
    assert sent == before
    assert caplog.text.count(OVERFLOW) == 1
    assert discord.drain() == []


@pytest.mark.xfail(
    strict=True,
    reason='wave-7 backlog, "Found in wave 7": an overflow close of a paging '
    "descriptor drops stock's pager line",
)
def test_a_page_that_overflows_with_room_for_the_pager_line(wired_pc, discord, caplog):
    """100 characters are free: the page does not fit, but the pager line
    does. Stock's close_socket flush (966-967) runs process_output, which
    writes "[Hit Return to continue]\\n\\r" while showstr_point is set
    (1224-1225): 31900 + 26 < 32000. So stock sends the output before the
    page, then the pager line. The port sends only the output before the
    page. Strict: the backlog fix makes this pass, and then this mark must
    go."""
    before, sent = _overflow_a_page(wired_pc, 100)
    assert caplog.text.count(OVERFLOW) == 1
    assert discord.drain() == []
    assert sent == before + PAGER


# --- Task 1: TelnetClient.send and write_to_buffer queue the same way -----


def test_send_and_write_to_buffer_queue_through_queue_encoded(wired_pc, monkeypatch):
    """Both queue the converted text with TelnetClient.queue_encoded, and
    mark output as due. write_to_buffer adds its leading line break first
    (comm.c 1471-1476)."""
    pc, d, _ = wired_pc
    seen = []
    real = TelnetClient.queue_encoded

    def spy(self, text):
        seen.append((self, text))
        real(self, text)

    monkeypatch.setattr(TelnetClient, "queue_encoded", spy)
    raw = TelnetClient(_NullSock(), ("127.0.0.1", 4998))
    raw.send_buffer = ""
    raw.send("a\n\rb[[x]]")
    assert seen == [(raw, "a\r\nb[x]")]
    assert raw.send_pending
    d.send_pending = False
    d.fcommand = False
    pc.send("a\n\rb[[x]]")
    assert seen[1:] == [(d, "\r\na\r\nb[x]")]
    assert d.send_buffer == "\r\na\r\nb[x]"
    assert d.send_pending


def test_write_to_buffer_hands_send_s_wrap_and_terminal_on(wired_pc):
    """write_to_buffer (installed as d.send) takes TelnetClient.send's own
    parameters, wrap and terminal, and hands them to the conversion, by
    position or by name (final fix wave C15: the signature names them)."""
    pc, d, _ = wired_pc
    text = "alpha beta gamma [[x]]"
    plain = d.encode_for_queue(text)
    wrapped = d.encode_for_queue(text, 6, "")
    assert wrapped != plain
    d.fcommand = True  # no leading line break (comm.c 1471-1476)
    for call in (lambda: d.send(text, 6, ""), lambda: d.send(text, wrap=6, terminal="")):
        before = d.send_buffer
        call()
        assert d.send_buffer[len(before):] == wrapped
    before = d.send_buffer
    d.send(text)
    assert d.send_buffer[len(before):] == plain


class _NullSock:
    def fileno(self):
        return 4999

    def send(self, data):
        return len(data)

    def close(self):
        pass


# --- Task 1b: the BUFFER counts the whole text ----------------------------


@pytest.mark.parametrize(
    "pieces, stock",
    [
        (["a[", "[b"], "a[b"),  # the port's "[[" escape, split: stock's one "["
        (["a]", "]b"], "a]b"),
        (["ab\r", "\ncd"], "ab\n\rcd"),  # a "\r\n" split: one line end, stock's 2
        (["ab\n", "\rcd"], "ab\n\rcd"),  # a "\n\r" split
        (["[", "[", "[", "["], "[["),
        (["x[", "[", "[y"], "x[[y"),
    ],
)
def test_a_piece_split_across_two_adds_counts_as_stocks_text(pieces, stock):
    """Stock add_buf measures strlen(buffer->string) + strlen(string)
    (recycle.c 601): the whole text it holds. The port's escapes and line
    ends become stock's characters over the whole text, also when one is
    split between two adds."""
    buf = game_utils.Buffer()
    for piece in pieces:
        assert buf.add(piece)
    assert buf.length == len(stock)
    assert buf.length == game_utils._stock_strlen(buf.string)


def test_a_split_colour_code_counts_as_what_it_sends(monkeypatch):
    """With colour codes on, a code counts as what it sends (the BUFFER's
    measure, game_utils._stock_strlen), also when it is split."""
    monkeypatch.setattr(settings, "COLOR_CODES", True)
    whole = game_utils._stock_strlen("a[rb")
    assert whole != 3  # "[r" is a code
    buf = game_utils.Buffer()
    buf.add("a[")
    buf.add("rb")
    assert buf.length == whole


def test_the_cut_uses_the_whole_texts_count(caplog):
    """A split "[[" at the cut: stock's text is one character shorter than
    the two pieces counted apart (16383, + NUL = 16384: an overflow), so
    the last piece still fits (recycle.c 601-615)."""
    buf = game_utils.Buffer()
    assert buf.add("x" * 16380 + "[")
    assert buf.add("[y")  # stock: 16380 + "[y" = 16382, + NUL = 16383 < 16384
    assert buf.length == 16382
    assert buf.string == "x" * 16380 + "[[y"
    assert "buffer overflow" not in caplog.text


# --- Task 1c: parse_gen_groups reads gen_data only after a lookup ---------


def test_an_unknown_name_needs_no_gen_data(booted_world, discord):
    """Stock reads ch->gen_data only inside `if (gn != -1)` and
    `if (sn != -1)` (skills.c 691-694, 725-728) and after `gn != -1 &&`
    (771-772, 787-788). So a name no lookup finds gets its message, with
    or without gen_data."""
    pc = make_pc(name="Gennone")
    try:
        assert pc.gen_data is None
        pc.captured.clear()
        assert pc.parse_gen_groups("add nosuchthing") is True
        assert pc.captured == ["No skills or groups by that name...\n"]
        pc.captured.clear()
        assert pc.parse_gen_groups("drop nosuchthing") is True
        assert pc.captured == ["You haven't bought any such skill or group.\n"]
        assert discord.drain() == []
    finally:
        pc.extract(True)


@pytest.mark.parametrize("line", ["add combat", "add fast healing", "drop combat", "drop fast healing"])
def test_a_found_name_without_gen_data_still_raises(booted_world, line):
    """gen_data is set from CON_DEFAULT_CHOICE to "done" (nanny), the only
    time this runs. Without it, a found name keeps its failure mode: the
    AttributeError that reading None raised."""
    pc = make_pc(name="Gennone")
    try:
        with pytest.raises(AttributeError, match="no gen_data"):
            pc.parse_gen_groups(line)
    finally:
        pc.extract(True)


# --- Task 2: a listener closed behind the server's back -------------------


def test_a_dead_listener_gives_up_its_number_and_logs_once(high_fds, caplog, monkeypatch):  # noqa: F811
    """POLLNVAL on the listener (its number 1024 or more, so the poll
    path): one ERROR, and the socket gives up its number unclosed
    (detach). Once given up, the listener can never accept, so it is
    polled no more: no ERROR line every ACCEPT_RETRY. stop() then cannot
    close the number, which another file may hold by now."""
    server = mb.TelnetServer(port=0, address="127.0.0.1", timeout=0)
    server.server_socket.close()
    peer, listener = high_fds()
    number = listener.fileno()
    assert number >= 1024
    server.server_socket = listener
    server.server_fileno = number
    polled = []
    real_wait_fds = mb.wait_fds

    def spy(rlist, wlist, timeout, *args, **kwargs):
        polled.extend(rlist)
        return real_wait_fds(rlist, wlist, timeout, *args, **kwargs)

    monkeypatch.setattr(mb, "wait_fds", spy)
    other = None
    try:
        os.close(number)  # behind the server's back
        with caplog.at_level(logging.DEBUG, logger=mb.__name__):
            server.poll()
            assert listener.fileno() == -1  # given up, not closed
            for _ in range(3):
                server.accept_retry_at = 0.0
                server.poll()
            # Another file takes the number.
            other = socket.socket(fileno=fcntl.fcntl(peer.fileno(), fcntl.F_DUPFD, number))
            assert other.fileno() == number
            server.accept_retry_at = 0.0
            server.poll()
        errors = [r for r in caplog.records if r.name == mb.__name__ and r.levelno >= logging.ERROR]
        assert len(errors) == 1
        assert "POLLNVAL" in errors[0].getMessage()
        assert str(number) in errors[0].getMessage()
        assert polled.count(number) == 1
        server.stop()
        os.fstat(number)  # still open: stop() closed nothing it gave up
    finally:
        if other is not None:
            other.close()
        server.stop()


# --- Task 2: the game closes a POLLNVAL'd client in the input pass --------


@pytest.fixture
def high_net(booted_world, monkeypatch, quiet_pulses, high_fds):  # noqa: F811
    """A real TelnetServer wired as pyom.pyom wires it (init_descriptor,
    pyom.on_disconnect, the keep hook pyom.keep_inactive), and a way to
    put a playing pc on a client whose descriptor is 1024 or more."""
    monkeypatch.setattr(merc, "descriptor_list", [])
    monkeypatch.setattr(settings, "PROXY_PROTOCOL", False, raising=False)
    server = mb.TelnetServer(port=0, address="127.0.0.1", timeout=0)
    server.on_connect = comm.init_descriptor
    server.on_disconnect = pyom.on_disconnect
    server.keep_inactive = pyom.keep_inactive
    made = []

    def connect(pc):
        peer, high = high_fds()
        d = TelnetClient(high, ("127.0.0.1", 5100 + len(made)))
        server.clients[d.fileno] = d
        comm.init_descriptor(d)
        _play(d, pc)
        made.append((peer, d))
        return peer, d

    yield server, connect
    for _, d in made:
        comm.close_socket(d)
        if d.sock.fileno() != -1:
            d.sock.detach()  # never close a number another file may hold
    server.stop()


def test_a_pollnval_client_is_closed_by_the_game_and_saved(high_net, discord, caplog):
    """The poll finds Revb's socket closed behind its back (POLLNVAL),
    gives up the number and deactivates the client. The keep hook keeps
    it while the game lists it. The next game pass closes it as a lost
    link in the input pass (comm.c 739-746): Revb is saved, the room
    hears it, and nothing raises. The poll after that drops the client."""
    server, connect = high_net
    watcher = make_pc(name="Watcher", room_vnum=3008)
    revb = make_pc(name="Revb", room_vnum=3008)
    revb.sex = merc.SEX_MALE
    pfile = os.path.join(handler_pc.pfile_dir("Revb"), "player.json")
    try:
        peer_w, _ = connect(watcher)
        _, dr = connect(revb)
        number = dr.fileno
        assert not os.path.exists(pfile)
        os.close(number)  # behind the server's back
        with caplog.at_level(logging.WARNING, logger=mb.__name__):
            server.poll()
        assert not dr.active
        assert dr.sock.fileno() == -1  # given up, not closed
        assert dr in merc.descriptor_list  # the game closes it, not the poll
        assert server.clients[number] is dr  # kept (pyom.keep_inactive)

        comm.game_pulse()
        assert dr not in merc.descriptor_list
        assert revb.desc is None
        assert os.path.exists(pfile)  # saved (close_lost_socket, comm.c 742-743)
        assert b"Revb has lost his link.\r\n" in _read(peer_w)
        server.poll()
        assert number not in server.clients
        assert discord.drain() == []
    finally:
        for pc in (watcher, revb):
            if pc.in_room is not None:
                pc.extract(True)


# --- Task 3b: capitalize is ASCII, as stock's LOWER and UPPER -------------


@pytest.mark.parametrize(
    "text, stock",
    [
        ("a SHINY Jukebox", "A shiny jukebox"),
        ("ÉCLAIR BOX", "Éclair box"),  # LOWER leaves a byte outside A-Z as it is
        ("éclair box", "éclair box"),  # and UPPER one outside a-z
        ("ßig box", "ßig box"),  # str.capitalize makes "Ssig box"
        ("", ""),
    ],
)
def test_capitalize_is_stocks_ascii_one(text, stock):
    """Stock capitalize (db.c 3241-3251): LOWER on every character, then
    UPPER on the first (merc.h 1804-1805: only 'A'-'Z' and 'a'-'z')."""
    assert game_utils.capitalize(text) == stock


def test_play_list_capitalizes_like_stock_outside_ascii(booted_world):
    """music.c 261-262: capitalize(buf) on the jukebox's short
    description. A letter outside ASCII keeps its case."""
    pc = make_pc(name="Lister", room_vnum=MUSIC_ROOM)
    juke = spawn_item(JUKEBOX_VNUM, _room(MUSIC_ROOM))
    old = juke.short_descr
    try:
        juke.short_descr = "éTOILE Jukebox"
        out = run(pc, "play list")
        assert "étoile jukebox has the following songs available:" in out
        assert "Étoile" not in out
    finally:
        juke.short_descr = old
        juke.extract()
        pc.extract(True)
