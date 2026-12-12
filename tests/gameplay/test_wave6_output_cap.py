"""Parity wave 6 Task 1 (owner decision 2, 2026-10-14; backlog Tests 6,
7 and 8): stock's 32000-byte output close. Stock is ROM 2.4b6
(.superpowers/ref/rom24b6/src).

Stock comm.c write_to_buffer (1460-1508):
- The first text into an empty buffer of a descriptor that read no line
  this pass gets "\\n\\r" first (1471-1476).
- The buffer grows from 2000 by doubling. When the text would make it
  reach 32000 (outtop + length >= outsize, and outsize is already
  32000), stock logs bug("Buffer overflow. Closing.") and calls
  close_socket (1481-1489). The text that overflowed is never added.

The port measures its whole pending queue: the unsent backlog plus this
pass's text (owner, 2026-10-14). It counts the text as it is queued: a
"\\n" goes out as "\\r\\n" (2 characters), as stock's "\\n\\r" counts 2.
Telnet commands (IAC ...) go out raw: they are never measured and never
refused.

Port safety, beyond stock: while a line runs in the input pass, or the
update pass runs, an overflow closes its descriptor when that line or
pass ends. Stock closes at once, and then its nanny and its loops use the
freed descriptor and character (recycle.c free_descriptor sets
d->next = descriptor_free). The port sends nothing more to a descriptor
once it overflows.

The port sends every line end as "\\r\\n" (ruled 2026-10-12, Task 8 fix
round 1).
"""

import logging
import os
import socket

import pytest
from helpers import make_pc

from rom24 import comm, handler_game, instance, merc, nanny, settings, update
from rom24.miniboa.telnet import GA, IAC, TelnetClient
from rom24.flags import CommFlag, WizFlag

ROOM = 3008  # The Defunct Reception: empty, lit, indoors, not safe
OTHER_ROOM = 3001  # The Temple of Mota: the snooper waits away from ROOM
CAP = 32000  # stock comm.c write_to_buffer 1485: outsize stops at 32000
OVERFLOW = "Buffer overflow. Closing."


def _gone(*pcs):
    for pc in pcs:
        if pc is not None and pc.instance_id in instance.characters:
            pc.fighting = None
            pc.extract(True)


def _play(d, pc):
    """Put a fresh descriptor in CON_PLAYING for pc, wired the way login
    wires it, with its greeting dropped and a fixed prompt."""
    d.send_buffer = ""
    d.send_pending = False
    d.character = pc
    pc.desc = d
    pc.send = d.send
    d.set_connected(nanny.con_playing)
    pc.prompt = "<P> "
    pc.comm |= CommFlag.PROMPT
    pc.comm &= ~CommFlag.COMPACT
    return d


class _Sock:
    """A socket for one TelnetClient. send takes up to `take` bytes a
    call (all of them when take is None; none when it is 0, a client
    that stopped reading) and keeps what it took."""

    def __init__(self, fileno, take=None):
        self._fileno = fileno
        self.take = take
        self.sent = []

    def fileno(self):
        return self._fileno

    def setblocking(self, flag):
        pass

    def recv(self, n):
        raise BlockingIOError(11, "Resource temporarily unavailable")

    def send(self, data):
        n = len(data) if self.take is None else min(self.take, len(data))
        if n:
            self.sent.append(bytes(data[:n]))
        return n

    def close(self):
        pass

    def bytes(self):
        return b"".join(self.sent)


@pytest.fixture
def wire(monkeypatch, booted_world, quiet_pulses):
    """wire(name, fileno, room) makes a playing pc in `room` on its own
    TelnetClient (newest first in merc.descriptor_list, as stock's
    new_descriptor puts it). Each pc is extracted at teardown."""
    monkeypatch.setattr(merc, "descriptor_list", [])
    made = []

    def _wire(name, fileno, room=ROOM, sex=merc.SEX_MALE, level=10):
        pc = make_pc(name=name, room_vnum=room, level=level)
        pc.sex = sex
        made.append(pc)
        d = TelnetClient(_Sock(fileno), ("127.0.0.1", 4000 + fileno))
        comm.init_descriptor(d)
        _play(d, pc)
        return pc, d

    yield _wire
    _gone(*made)


@pytest.fixture
def wired_pc(wire):
    """Revb on d, and Watcher in the same room on a descriptor of its
    own (merc.descriptor_list is [Watcher's, d])."""
    pc, d = wire("Revb", 8)
    watcher, _ = wire("Watcher", 7)
    return pc, d, watcher


def _closed(pc, d):
    """d is closed the way close_socket leaves a playing character:
    off the list, inactive, and the character link-dead."""
    return d not in merc.descriptor_list and not d.active and pc.desc is None


# --- comm.c write_to_buffer 1478-1494: the cap ---------------------------


def test_output_that_would_reach_32000_closes_like_stock(wired_pc, discord, caplog):
    pc, d, watcher = wired_pc  # a playing pc and a watcher in the same room
    d.queue_output("x" * 31990)
    d.send("0123456789")  # 31990 + 10 == 32000: stock closes (comm.c 1478-1494)
    assert pc.desc is None
    assert "Buffer overflow. Closing." in caplog.text
    assert "0123456789" not in d.send_buffer  # the overflow text is never queued
    assert "has lost" in watcher.desc.send_buffer
    assert discord.drain() == []
    # close_socket wrote what was queued before (comm.c 966-967), and
    # never the text that overflowed.
    assert d.sock.bytes() == b"x" * 31990
    assert _closed(pc, d)
    assert "Revb has lost his link.\r\n" in watcher.desc.send_buffer


def test_output_one_below_the_cap_is_kept(wired_pc, discord):
    pc, d, _ = wired_pc
    d.queue_output("x" * 31989)
    d.send("0123456789")  # 31999 < 32000
    assert pc.desc is d
    assert d.queued_output() == 31999
    assert discord.drain() == []


def test_the_cap_counts_the_text_as_queued(wired_pc, discord, caplog):
    """A "\\n" queues as "\\r\\n": 7 characters typed, 10 queued."""
    pc, d, _ = wired_pc
    d.queue_output("x" * 31990)
    text = "abcd\n\n\n"
    assert len(text) < CAP - 31990  # under the gap as typed
    d.send(text)  # "abcd\r\n\r\n\r\n": 10 characters queued, 32000 in all
    assert _closed(pc, d)
    assert OVERFLOW in caplog.text
    assert discord.drain() == []


@pytest.mark.parametrize(
    "fcommand, closes",
    [
        (False, True),  # "\r\n" + 31998 == 32000: stock's leading "\n\r" counts
        (True, False),  # a line read this pass: no leading line break, 31998
    ],
)
def test_the_leading_line_break_counts(wired_pc, discord, caplog, fcommand, closes):
    """Stock write_to_buffer 1471-1476 puts "\\n\\r" into an empty buffer
    of a descriptor that read no line this pass, before the length check
    (1481)."""
    pc, d, _ = wired_pc
    d.fcommand = fcommand
    assert d.queued_output() == 0
    d.send("x" * (CAP - 2))
    assert _closed(pc, d) is closes
    assert (OVERFLOW in caplog.text) is closes
    if not closes:
        assert d.queued_output() == CAP - 2
    assert discord.drain() == []


def test_telnet_commands_are_never_measured_or_refused(wired_pc, discord, caplog):
    """IAC text goes out raw (write_to_buffer's first check). It never
    closes the link, even past the cap, and is always queued. Once queued
    it is part of the pending queue, so the next game text counts it."""
    pc, d, _ = wired_pc
    d.queue_output("x" * (CAP - 1))
    d.send(IAC + GA)
    assert pc.desc is d
    assert d.queued_output() == CAP + 1
    assert d.send_buffer.endswith(IAC + GA)
    assert OVERFLOW not in caplog.text
    d.send("x")  # the whole queue counts (owner, 2026-10-14)
    assert _closed(pc, d)
    assert discord.drain() == []


def test_a_stuck_reader_is_closed_and_its_queue_released(wired_pc, discord, caplog):
    """Review Focus 2: a client that stops reading is closed once its
    queue reaches 32000, its character goes link-dead and the room hears
    it, and the queue is freed at once (stock free_descriptor frees
    outbuf, recycle.c 137)."""
    pc, d, watcher = wired_pc
    d.sock.take = 0  # the client reads nothing
    for _ in range(400):
        if not d.active:
            break
        d.send("x" * 99 + "\n")  # 101 characters queued a message
    assert _closed(pc, d)
    assert d.queued_output() == 0
    assert d.sock.sent == []
    assert caplog.text.count(OVERFLOW) == 1
    assert "Revb has lost his link." in watcher.desc.send_buffer
    assert discord.drain() == []


def test_writes_after_the_close_do_nothing(wired_pc, discord, caplog):
    pc, d, _ = wired_pc
    d.queue_output("x" * 31990)
    d.send("0123456789")
    assert _closed(pc, d)
    sent = d.sock.bytes()
    d.send("more")
    d.send(IAC + GA)
    d.socket_send()  # the output pass's process_output, as a caller might
    assert d.queued_output() == 0
    assert d.sock.bytes() == sent
    assert caplog.text.count(OVERFLOW) == 1
    assert discord.drain() == []


# --- safe closes: the output pass, the snoop, act loops, close_socket ----


def test_an_overflow_on_the_prompt_closes_in_the_output_pass(wired_pc, discord, caplog):
    """The prompt overflows inside process_output. The close (and its
    flush) runs there; process_output then has nothing left to write."""
    pc, d, _ = wired_pc
    d.queue_output("x" * (CAP - 5))
    d.fcommand = True  # a line was read this pass: the prompt is due
    with caplog.at_level(logging.INFO):
        comm.process_output_pass()
    # "\r\n" (COMM_COMPACT off) fits; "<P> " would make 32001.
    assert _closed(pc, d)
    assert d.sock.bytes() == b"x" * (CAP - 5) + b"\r\n"
    assert "SEND error" not in caplog.text
    assert caplog.text.count(OVERFLOW) == 1
    assert discord.drain() == []


def test_a_full_snooper_is_closed_without_breaking_the_snoop(wire, discord, caplog):
    """Stock process_output 1290-1296 writes the name, "> " and the text
    to the snooper. When the name fills the snooper's queue, close_socket
    clears d->snoop_by, and stock's next write_to_buffer(d->snoop_by)
    reads a NULL. The port keeps the snooper it started with, so the
    other two writes go to the closed snooper and do nothing."""
    pc, d = wire("Revb", 8)
    imm, dsn = wire("Snoopy", 9, room=OTHER_ROOM, level=60)
    merc.descriptor_list[:] = [d, dsn]  # d's output (and its snoop) goes first
    d.snoop_by = dsn
    dsn.queue_output("x" * (CAP - 3))
    pc.send("hello\n")
    comm.process_output_pass()
    assert _closed(imm, dsn)
    assert d.snoop_by is None  # close_socket unhooked the snoop (comm.c 974-982)
    assert b"hello\r\n" in d.sock.bytes()  # the snooped player's output still went out
    assert caplog.text.count(OVERFLOW) == 1
    assert discord.drain() == []
    assert pc.desc is d


def test_act_to_a_room_of_full_listeners_closes_each_one(wire, discord, caplog):
    """act walks the room; each listener it fills is closed in turn, and
    its "has lost his link." goes to the others (one more listener
    filled, one more close, inside the first one's act)."""
    speaker, ds = wire("Watcher", 7)
    first, d1 = wire("Revb", 8)
    second, d2 = wire("Lisa", 9, sex=merc.SEX_FEMALE)
    for d in (d1, d2):
        d.queue_output("x" * (CAP - 10))
    handler_game.act("$n waves happily.", speaker, None, None, merc.TO_ROOM)
    assert _closed(first, d1)
    assert _closed(second, d2)
    assert caplog.text.count(OVERFLOW) == 2
    heard = ds.send_buffer
    assert "Revb has lost his link." in heard
    assert "Lisa has lost her link." in heard
    assert discord.drain() == []


def test_a_wiznet_listener_closed_by_net_death_skips_no_other_listener(wire, discord, caplog):
    """A lost link closes in the input pass, outside any hold (comm.py
    process_input, close_lost_socket). Its close_socket tells WIZ_LINKS
    "Net death has claimed $N." (comm.c 993). That line fills the first
    listener, which closes at once, inside wiznet's walk of the
    descriptor list (act_wiz.c wiznet 158-171). The walk must still reach
    the second listener, in list order, with stock's text."""
    lost, dlost = wire("Lost", 7)
    first, d1 = wire("Imma", 8, room=OTHER_ROOM, sex=merc.SEX_FEMALE, level=60)
    second, d2 = wire("Immb", 9, room=OTHER_ROOM, level=60)
    for imm in (first, second):
        imm.wiznet |= WizFlag.ON
        imm.wiznet |= WizFlag.LINKS
    merc.descriptor_list[:] = [dlost, d1, d2]  # the first listener is walked first
    d1.queue_output("x" * (CAP - 10))  # "Net death has claimed Lost.\r\n" overflows
    dlost.deactivate()  # the socket failed
    comm.process_input()
    assert _closed(lost, dlost)
    assert _closed(first, d1)
    assert caplog.text.count(OVERFLOW) == 1
    # The nested close of the first listener tells the second one first
    # (its room, then wiznet). Then the outer walk reaches it.
    assert d2.send_buffer == (
        "\r\nImma has lost her link.\r\n"
        "Net death has claimed Imma.\r\n"
        "Net death has claimed Lost.\r\n"
    )
    assert second.desc is d2
    assert discord.drain() == []


def test_a_closing_descriptor_that_pages_closes_once(wired_pc, discord, caplog):
    """Stock close_socket flushes with process_output(d, FALSE), which
    writes "[Hit Return to continue]" for paged text (comm.c 966-967,
    1223-1224). Near the cap that write overflows, and stock's
    close_socket would call itself again. The port drops that line: the
    descriptor is closing already."""
    pc, d, _ = wired_pc
    d.showstr_point = "the rest of a long help\n"
    d.queue_output("x" * (CAP - 10))
    comm.close_socket(d)
    assert _closed(pc, d)
    assert OVERFLOW not in caplog.text
    assert d.sock.bytes() == b"x" * (CAP - 10)
    assert discord.drain() == []


# --- the input pass: an overflow closes when its line ends ---------------


def _line(d, text):
    d.command_list.append(text)
    d.cmd_ready = True
    comm.process_input()


def test_an_overflow_in_a_command_closes_when_the_line_ends(wired_pc, discord, caplog):
    pc, d, watcher = wired_pc
    d.queue_output("x" * (CAP - 10))
    _line(d, "say hello there")
    assert _closed(pc, d)
    assert caplog.text.count(OVERFLOW) == 1
    heard = watcher.desc.send_buffer
    # do_say tells the room first (act_comm.c 754), then the speaker,
    # whose line overflows; the close comes once the line is done.
    assert heard.index("Revb says 'hello there'") < heard.index("Revb has lost his link.")
    assert d.queued_output() == 0
    assert discord.drain() == []


def test_a_listener_filled_by_a_command_closes_when_the_line_ends(wire, discord, caplog):
    """A channel loop over merc.descriptor_list: the full listener is
    closed after the line, so the loop never loses its place and every
    other listener still hears it."""
    speaker, ds = wire("Watcher", 7)
    full, dfull = wire("Revb", 8)
    other, dother = wire("Lisa", 9, sex=merc.SEX_FEMALE)
    # wire() made [Lisa's, Revb's, Watcher's] (newest first)
    merc.descriptor_list[:] = [ds, dfull, dother]  # Revb is walked before Lisa
    dfull.queue_output("x" * (CAP - 10))
    _line(ds, "gossip all hear this")
    assert _closed(full, dfull)
    assert "Watcher gossips 'all hear this'" in dother.send_buffer
    assert "Revb has lost his link." in dother.send_buffer
    assert caplog.text.count(OVERFLOW) == 1
    assert discord.drain() == []


def test_an_overflow_in_the_update_pass_closes_when_the_pass_ends(wired_pc, discord, caplog, monkeypatch):
    pc, d, watcher = wired_pc
    d.queue_output("x" * (CAP - 10))
    seen = []

    def pulse_once():
        pc.send("You are hungry.\n")  # overflows
        seen.append(d in merc.descriptor_list and pc.desc is d)  # still open: held
        pc.send("You are thirsty.\n")  # goes nowhere

    monkeypatch.setattr(update, "pulse_once", pulse_once)
    comm.game_pulse()
    assert seen == [True]
    assert _closed(pc, d)
    assert b"hungry" not in d.sock.bytes() and b"thirsty" not in d.sock.bytes()
    assert b"Revb has lost his link." in watcher.desc.sock.bytes()  # the output pass sent it
    assert caplog.text.count(OVERFLOW) == 1
    assert discord.drain() == []


# --- the nanny: the step finishes, then the close ------------------------


class _FakeSock:
    """Just enough of a socket for TelnetClient: captures what gets sent."""

    def __init__(self):
        self.sent = []

    def fileno(self):
        return 1

    def send(self, data):
        self.sent.append(data)
        return len(data)

    def close(self):
        pass


def _type(d, line):
    """One input line through the input pass, then one output pass."""
    d.command_list.append(line)
    d.cmd_ready = True
    comm.process_input()
    d.socket_send()


def _connect():
    d = TelnetClient(_FakeSock(), ("127.0.0.1", 4000))
    comm.init_descriptor(d)
    d.send_buffer = ""  # drop the greeting
    return d


def _creation(name):
    return [name, "y", "secret1", "secret1", "human", "m", "warrior", "n", "n", "sword", ""]


def _registered(name):
    pcs = [p for p in instance.players.values() if p.name == name]
    ids = list(instance.instances_by_player.get(name, []))
    return pcs, ids


@pytest.fixture
def logins(booted_world, monkeypatch, quiet_pulses):
    monkeypatch.setattr(merc, "descriptor_list", [])
    # Not the first player ever, so no promotion to implementor.
    open(os.path.join(settings.PLAYER_DIR, "someone"), "w").close()
    made = []

    def _create_and_quit(name):
        d = _connect()
        for line in _creation(name):
            _type(d, line)
        assert d.is_connected(nanny.con_playing)
        while d.showstr_point is not None:
            _type(d, "")  # page through the newbie help
        _type(d, "quit")
        assert _registered(name) == ([], [])

    def _log_in(name):
        """A new connection at the motd, with `name` loaded."""
        d = _connect()
        _type(d, name)
        _type(d, "secret1")
        assert d.is_connected(nanny.con_read_motd)
        made.append(d)
        return d

    yield _create_and_quit, _log_in, made
    for d in made:
        ch = d.character
        if ch is not None and d.is_connected(nanny.con_playing):
            _gone(ch)
        else:
            comm.close_socket(d)
    for pc in list(instance.players.values()):
        if pc.name in ("Ovfmotd", "Ovfrelink"):
            _gone(pc)


def test_an_overflow_at_the_motd_leaves_the_character_link_dead(logins, discord, caplog):
    """Stock CON_READ_MOTD writes the welcome, then puts the character in
    the world. A close at that write would free the character (stock
    free_char) while the step went on to place it. The port finishes the
    step, then closes: the character is link-dead in the world, as for
    any player whose link drops."""
    create_and_quit, log_in, _ = logins
    create_and_quit("Ovfmotd")
    d = log_in("Ovfmotd")
    ch = d.character
    d.queue_output("x" * (CAP - 10))
    _type(d, "")  # the motd's Return
    assert d not in merc.descriptor_list and not d.active
    assert ch.instance_id in instance.global_instances  # never freed
    assert _registered("Ovfmotd") == ([ch], [ch.instance_id])
    assert ch.in_room is not None and ch.instance_id in ch.in_room.people
    assert ch.desc is None
    assert caplog.text.count(OVERFLOW) == 1
    assert discord.drain() == []


def test_an_overflow_at_reconnecting_keeps_the_character(logins, discord, caplog):
    """Stock check_reconnect binds the link-dead character to the new
    descriptor, then writes "Reconnecting." while the descriptor is still
    in the nanny (comm.c 2257-2268). A close at that write would free the
    character that is in the world. The port finishes the reconnect, then
    closes: the character is link-dead again."""
    create_and_quit, log_in, made = logins
    create_and_quit("Ovfrelink")
    d = log_in("Ovfrelink")
    _type(d, "")
    ch = d.character
    assert d.is_connected(nanny.con_playing)
    comm.close_socket(d)  # the link drops
    assert ch.desc is None
    d2 = _connect()
    made.append(d2)
    _type(d2, "Ovfrelink")
    assert d2.is_connected(nanny.con_get_old_password)
    # Room for the password prompt's "\r\n" and the echo-on telnet
    # command, not for "Reconnecting. Type replay to see missed tells.".
    d2.queue_output("x" * (CAP - 20))
    _type(d2, "secret1")
    assert d2 not in merc.descriptor_list and not d2.active
    assert ch.instance_id in instance.global_instances  # never freed
    assert _registered("Ovfrelink") == ([ch], [ch.instance_id])
    assert ch.in_room is not None and ch.instance_id in ch.in_room.people
    assert ch.desc is None
    assert caplog.text.count(OVERFLOW) == 1
    assert discord.drain() == []


# --- backlog Tests 6, 7 and 8: the send queue ----------------------------


def _count_send_buffer_reads(monkeypatch):
    """Every read of TelnetClient's send_buffer property (a read joins
    the whole queue) goes into the list returned."""
    reads = []
    prop = TelnetClient.send_buffer

    def counted(self):
        reads.append(self)
        return prop.fget(self)

    monkeypatch.setattr(TelnetClient, "send_buffer", property(counted, prop.fset))
    return reads


def test_close_lost_socket_drops_the_queue_without_joining_it(wired_pc, discord, monkeypatch):
    """Backlog Tests 6: close_lost_socket asked hasattr(d, "send_buffer"),
    and reading that property joins the whole queue (about 5 ms at 16 MB,
    once per close). Stock drops the output with outtop = 0 (comm.c
    742-745)."""
    pc, d, _ = wired_pc
    reads = _count_send_buffer_reads(monkeypatch)
    d.queue_output("ab")
    d.queue_output("cd")
    d.deactivate()  # the socket failed
    comm.close_lost_socket(d)
    assert reads == []
    assert d.queued_output() == 0
    assert _closed(pc, d)
    assert discord.drain() == []


def test_a_pass_never_joins_a_queue(wire, discord, monkeypatch):
    """Backlog Tests 7: no per-pass code reads the send_buffer property,
    which joins the queue. With the socket not writable, a whole pass
    leaves the two queued messages as two chunks. With it writable, the
    next pass sends them, still without a read."""
    pc, wired = wire("Revb", 8)
    merc.descriptor_list.remove(wired)  # pc moves to a real socket
    a, b = socket.socketpair()
    d = TelnetClient(a, ("127.0.0.1", 4010))
    try:
        comm.init_descriptor(d)
        _play(d, pc)
        reads = _count_send_buffer_reads(monkeypatch)
        d.send("first message\n")
        d.send("second message\n")
        assert len(d._out) == 2
        comm.game_pulse(out_set=[])  # lockstep's snapshot: d's socket is not writable
        assert len(d._out) > 1
        assert d.queued_output() == len("\r\nfirst message\r\nsecond message\r\n")
        comm.game_pulse(out_set=[d])  # now it is
        assert d.queued_output() == 0
        assert b.recv(4096).startswith(b"\r\nfirst message\r\nsecond message\r\n")
        assert reads == []
        assert pc.desc is d
        assert discord.drain() == []
    finally:
        comm.close_socket(d)
        b.close()


def test_a_partial_send_can_split_a_line_end():
    """Backlog Tests 8: a send boundary between the "\\r" and the "\\n".
    TCP does not care where a send ends; the next send starts with the
    "\\n"."""
    d = TelnetClient(_Sock(7, take=3), ("127.0.0.1", 4000))
    d.send_buffer = ""
    d.send("ab\ncd\n")
    while d.queued_output():
        d.socket_send()
    assert d.sock.sent[0] == b"ab\r"
    assert d.sock.sent[1].startswith(b"\n")
    assert d.sock.bytes() == b"ab\r\ncd\r\n"


def test_encode_for_queue_is_what_send_queues():
    d = TelnetClient(_Sock(7), ("127.0.0.1", 4000))
    d.send_buffer = ""
    for text in ("one\ntwo", "a\n\rb", "c\r\nd", "plain", "[[x]]\n"):
        expected = d.encode_for_queue(text)
        d.send_buffer = ""
        d.send(text)
        assert d.send_buffer == expected
    assert d.encode_for_queue("one\ntwo") == "one\r\ntwo"


def test_the_cap_is_stocks():
    assert comm.OUTPUT_CAP == CAP
