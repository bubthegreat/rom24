"""Parity wave 7 Task 5: the output, network and text minors that wave 6
deferred (wave-7 backlog, "Deferred minors from wave 6": Tasks 1, 1b, 1c,
2 and 3b). Stock is ROM 2.4b6 (.superpowers/ref/rom24b6/src). Each test
names the stock lines it follows; the POLLNVAL tests are port-only
robustness, with no stock counterpart.

The port sends every line end as "\\r\\n" (ruled 2026-10-12, Task 8 fix
round 1). So stock's "\\n\\r" is "\\r\\n" in the bytes below.
"""

import pytest
from helpers import make_pc
from test_wave6_output_cap import (  # noqa: F401  (wire and wired_pc are fixtures)
    CAP,
    OTHER_ROOM,
    OVERFLOW,
    _closed,
    _line,
    wire,
    wired_pc,
)

from rom24 import comm, game_utils, settings, update
from rom24.miniboa.telnet import TelnetClient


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


def test_a_page_that_overflows_closes_the_link_when_the_line_ends(wired_pc, discord, caplog):
    """`help` pages its text (page_to_char, show_string). Its first page
    would make the queue reach 32000, so the descriptor closes once the
    line is done (the port's hold; stock closes inside write_to_buffer).
    The page is never queued, the output before it still goes out
    (close_socket's flush, comm.c 966-967), the rest of the text is
    dropped with the descriptor, and the character is link-dead.

    Stock's flush also writes "[Hit Return to continue]" here, as the
    pager is still set (1224-1225). The port does not yet: see "Found in
    wave 7" in the wave-7 backlog. This test allows both."""
    pc, d, watcher = wired_pc
    pc.lines = 3  # the help's first page is far over 10 characters
    before = b"x" * (CAP - 10)
    d.queue_output(before.decode())
    _line(d, "help")
    assert _closed(pc, d)
    assert d.showstr_point is None
    assert d.sock.bytes() in (before, before + b"[Hit Return to continue]\r\n")
    assert "Revb has lost his link." in watcher.desc.send_buffer
    assert caplog.text.count(OVERFLOW) == 1
    assert discord.drain() == []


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
