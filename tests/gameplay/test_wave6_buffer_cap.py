"""Parity wave 6 Task 1b (owner, 2026-11-23: "add the stock cut for those
lists with an error"): stock's 16384-character BUFFER cut. Stock is ROM
2.4b6 (.superpowers/ref/rom24b6/src).

Stock recycle.c:
- buf_size (502-505): 16, 32, 64, 128, 256, 1024, 2048, 4096, 8192,
  16384. get_size (509-520) gives the first size >= its value, or -1 past
  16384 (MAX_BUF, recycle.h 34).
- new_buf (522-543): a buffer starts at get_size(BASE_BUF), 1024
  (recycle.h 36).
- add_buf (589-627): an overflowed buffer takes nothing more. Else
  len = strlen(text) + strlen(new) + 1, and while len >= size the size
  grows one step. Past 16384 the size goes back to the size it had before
  this add, the state becomes BUFFER_OVERFLOW, bug("buffer overflow past
  size %d") logs that size, and the new text is not added.
- clear_buf (630-634): the text is emptied and the state is BUFFER_SAFE
  again; the size stays.

So a piece is kept only while the text with it stays at 16382 characters
or fewer. The cut falls between whole pieces, and every later piece is
dropped. Stock text ends each line in "\\n\\r", 2 characters, so the
port's "\\n" counts 2. The port's "[[" escape is stock's "[", 1.

The port sends every line end as "\\r\\n" (ruled 2026-10-12, Task 8 fix
round 1), and page_to_char with `scroll 0` sends the whole text at once.
"""

import logging

import pytest
from helpers import _room, make_pc, run, spawn_item, spawn_mob

from rom24 import comm, game_utils, handler_game, instance, merc, nanny
from rom24.miniboa.telnet import TelnetClient
from rom24.flags import CommFlag

ROOM = 3008  # The Defunct Reception: empty, lit, indoors, not safe
MOB_ROOM = 3001  # The Temple of Mota: the mwhere mobs wait here
BAG = 3032  # midgaard "a bag", an open container
SMALL_SWORD = 3021  # "sword small": a plain item for the bag
CITYGUARD = 3068  # midgaard "cityguard guard"
MAX_BUF = 16384  # stock recycle.h 34


def _overflows(caplog):
    """The stock bug() lines add_buf logged (recycle.c 611), as
    (level, message)."""
    return [
        (r.levelno, r.getMessage())
        for r in caplog.records
        if r.getMessage().startswith("buffer overflow past size")
    ]


def _stock_cut(pieces):
    """What stock's add_buf keeps of pieces added in order. Each piece is
    written with its line ends as the port queues them ("\\r\\n", the same
    2 characters as stock's "\\n\\r"). A piece is kept while the text plus
    it plus 1 stays under 16384; after the first one that does not fit,
    nothing more is kept."""
    kept, length = [], 0
    for piece in pieces:
        if length + len(piece) + 1 >= MAX_BUF:
            break
        kept.append(piece)
        length += len(piece)
    return "".join(kept)


def _gone(*chars):
    for ch in chars:
        if ch is not None and ch.instance_id in instance.characters:
            ch.fighting = None
            ch.extract(True)


# --- the helper: stock recycle.c add_buf -----------------------------------


def test_a_new_buffer_starts_empty_at_1024():
    buf = game_utils.Buffer()
    assert buf.string == ""
    assert buf.size == 1024  # new_buf: get_size(BASE_BUF)


def test_a_piece_is_kept_up_to_16382_characters_then_the_buffer_overflows(caplog):
    buf = game_utils.Buffer()
    assert buf.add("x" * 16000) is True
    assert buf.add("y" * 382) is True  # 16382 + 1 < 16384: kept
    assert buf.string == "x" * 16000 + "y" * 382
    assert buf.size == MAX_BUF
    assert _overflows(caplog) == []
    assert buf.add("z") is False  # 16383 + 1 reaches 16384: dropped
    assert buf.string == "x" * 16000 + "y" * 382
    assert _overflows(caplog) == [(logging.ERROR, "buffer overflow past size 16384")]
    # Every later add is dropped, even a short one, and logs nothing more.
    assert buf.add("") is False
    assert buf.add("a") is False
    assert buf.string == "x" * 16000 + "y" * 382
    assert len(_overflows(caplog)) == 1


def test_an_empty_piece_still_fits_at_16382(caplog):
    """add_buf's "+ 1" counts the NUL: an empty add at 16382 is 16383."""
    buf = game_utils.Buffer()
    buf.add("x" * 16382)
    assert buf.add("") is True
    assert _overflows(caplog) == []


@pytest.mark.parametrize(
    "first, second, size",
    [
        (0, 16383, 1024),  # one add jumps every step from 1024: logged at 1024
        (5000, 11383, 8192),  # grown to 8192 first, then the add jumps past 16384
        (9000, 7383, 16384),  # already at 16384 when it overflows
    ],
)
def test_the_error_names_the_size_before_the_add(caplog, first, second, size):
    """recycle.c 607-611: buffer->size = oldsize, then bug() prints it."""
    buf = game_utils.Buffer()
    if first:
        assert buf.add("x" * first) is True
    assert buf.size == size
    assert buf.add("y" * second) is False  # first + second + 1 == 16384
    assert buf.size == size
    assert buf.string == "x" * first
    assert _overflows(caplog) == [(logging.ERROR, "buffer overflow past size %d" % size)]


def test_a_line_end_counts_as_stocks_two_characters(caplog):
    """Stock lines end in "\\n\\r" (2); the port's "\\n" is 1 character in
    Python but 2 in stock's text."""
    buf = game_utils.Buffer()
    assert buf.add("x" * 16380 + "\n") is True  # stock 16382
    assert buf.add("y") is False
    assert len(_overflows(caplog)) == 1


def test_the_ports_bracket_escape_counts_as_stocks_one_bracket(caplog):
    """The port writes a literal "[" as "[[" (settings.COLOR_CODES off);
    stock's text holds one "["."""
    buf = game_utils.Buffer()
    assert buf.add("[[" * 8191) is True  # stock "[" * 8191
    assert buf.add("x" * 8191) is True  # 16382
    assert buf.add("y") is False
    assert len(_overflows(caplog)) == 1


def test_clear_empties_the_text_and_keeps_the_size(caplog):
    """clear_buf (630-634): the replay buffer is cleared, not freed, so its
    size stays and the next overflow names it."""
    buf = game_utils.Buffer()
    buf.add("x" * 3000)
    assert buf.size == 4096
    buf.clear()
    assert buf.string == ""
    assert buf.size == 4096
    assert buf.add("y" * 16383) is False
    assert _overflows(caplog) == [(logging.ERROR, "buffer overflow past size 4096")]
    buf.clear()  # BUFFER_SAFE again
    assert buf.add("ok") is True
    assert buf.string == "ok"


# --- real sites, through the command, with scroll 0 ------------------------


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
    pc.comm |= CommFlag.PROMPT
    pc.comm &= ~CommFlag.COMPACT
    return d


class _Sock:
    """A socket for one TelnetClient that takes everything it is sent."""

    def __init__(self, fileno):
        self._fileno = fileno
        self.sent = []

    def fileno(self):
        return self._fileno

    def setblocking(self, flag):
        pass

    def recv(self, n):
        raise BlockingIOError(11, "Resource temporarily unavailable")

    def send(self, data):
        self.sent.append(bytes(data))
        return len(data)

    def close(self):
        pass


@pytest.fixture
def wire(monkeypatch, booted_world, quiet_pulses):
    """wire(name, fileno, level) makes a playing pc in ROOM on its own
    TelnetClient, with scroll 0. Each pc is extracted at teardown."""
    monkeypatch.setattr(merc, "descriptor_list", [])
    made = []

    def _wire(name, fileno, level=10):
        pc = make_pc(name=name, room_vnum=ROOM, level=level)
        made.append(pc)
        d = TelnetClient(_Sock(fileno), ("127.0.0.1", 4000 + fileno))
        comm.init_descriptor(d)
        _play(d, pc)
        pc.lines = 0  # scroll 0: page_to_char sends it all at once
        return pc, d

    yield _wire
    _gone(*made)


def _line(d, text):
    """One input line through the input pass. A line was read, so the
    output gets no leading line break."""
    d.send_buffer = ""
    d.command_list.append(text)
    d.cmd_ready = True
    comm.process_input()
    return d.send_buffer


def _open(pc, d):
    return d in merc.descriptor_list and d.active and pc.desc is d


@pytest.mark.parametrize("count", [240, 500])
def test_mwhere_is_cut_at_stocks_line_and_the_link_stays(wire, discord, caplog, count):
    """act_wiz.c do_mwhere (1966-1990): one add_buf per line (1981). 240
    lines pass 16384; 500 lines would pass 32000, which closed a scroll 0
    link before (comm.c write_to_buffer 1481-1489)."""
    imm, d = wire("Bufimm", 8, level=merc.MAX_LEVEL)
    room = _room(MOB_ROOM)
    mobs = [spawn_mob(CITYGUARD, room) for _ in range(count)]
    try:
        for mob in mobs:
            mob.name = "zzbufmob"
        # Stock walks char_list, newest first; every line is alike but its count.
        lines = [
            "%3d) [%5d] %-28s [%5d] %s\r\n" % (n, CITYGUARD, mob.short_descr, MOB_ROOM, room.name)
            for n, mob in enumerate(reversed(mobs), 1)
        ]
        whole = "".join(lines)
        assert len(whole) >= (32000 if count == 500 else MAX_BUF)
        out = _line(d, "mwhere zzbufmob")
        assert out == _stock_cut(lines)
        assert len(out) < MAX_BUF - 1
        assert _open(imm, d)
        assert "Buffer overflow. Closing." not in caplog.text
        assert _overflows(caplog) == [(logging.ERROR, "buffer overflow past size 16384")]
        assert discord.drain() == []
    finally:
        _gone(*mobs)


def test_look_in_a_huge_container_is_cut_between_stocks_pieces(wire, discord, caplog):
    """act_info.c show_list_to_char (206-219): a combining viewer's line
    is three adds, the count column, the text and "\\n\\r". The cut can fall
    after the column: stock then shows the column with no text after it."""
    pc, d = wire("Bufbagger", 8)
    pc.comm |= CommFlag.COMBINE
    bag = spawn_item(BAG, pc)
    for i in range(160):
        item = spawn_item(SMALL_SWORD, bag)
        item.short_descr = ("token %03d " % i).ljust(100, "t")  # 100 characters, each its own line
    pieces = []
    for item_id in bag.inventory:
        pieces += ["     ", instance.items[item_id].short_descr, "\r\n"]
    out = _line(d, "look in bag")
    header = "A bag holds:\r\n"
    assert out.startswith(header)
    assert out[len(header):] == _stock_cut(pieces)
    # 153 whole lines (107 each, 16371), then 16376 with the next column;
    # the next text would reach 16477.
    assert out.endswith("t\r\n     ")
    assert _open(pc, d)
    assert _overflows(caplog) == [(logging.ERROR, "buffer overflow past size 16384")]
    assert discord.drain() == []


def test_help_drops_a_text_too_long_for_the_buffer(wire, discord, caplog, monkeypatch):
    """act_info.c do_help (1778-1793): the separator, the keyword, "\\n\\r"
    and the text are each one add. A text that cannot fit is dropped whole,
    so stock shows its keyword line alone."""
    pc, d = wire("Bufreader", 8)
    short = handler_game.HELP_DATA()
    short.keyword = "ZZBUF ONE"
    short.text = "A short help.\n"
    huge = handler_game.HELP_DATA()
    huge.keyword = "ZZBUF TWO"
    huge.text = "y" * 20000 + "\n"
    monkeypatch.setattr(merc, "help_list", [short, huge])
    out = _line(d, "help zzbuf")
    assert out == (
        "ZZBUF ONE\r\nA short help.\r\n"
        "\r\n============================================================\r\n\r\n"
        "ZZBUF TWO\r\n"
    )
    assert _open(pc, d)
    # The buffer was still 1024 when the 20002-character text came.
    assert _overflows(caplog) == [(logging.ERROR, "buffer overflow past size 1024")]
    assert discord.drain() == []


def test_the_tell_replay_buffer_is_cut_and_cleared_like_stock(wire, discord, caplog):
    """act_comm.c do_tell (886-888): a tell to an AFK player is one add_buf
    to pcdata->buffer. do_replay (258-265) pages it and clear_buf empties
    it, so the next tell is kept again."""
    victim, d = wire("Afkbuffy", 8)
    victim.comm |= CommFlag.AFK
    teller = make_pc(name="Tellsend", room_vnum=ROOM)
    try:
        lines = []
        for i in range(80):
            message = ("m%03d " % i).ljust(200, "x")
            run(teller, "tell afkbuffy %s" % message)
            lines.append("Tellsend tells you '%s'\r\n" % message)  # 223 each
        # 73 lines (16279) fit; the 74th would make 16502 + 1.
        assert _overflows(caplog) == [(logging.ERROR, "buffer overflow past size 16384")]
        out = _line(d, "replay")
        assert out == _stock_cut(lines)
        assert out == "".join(lines[:73])
        assert _open(victim, d)
        # clear_buf: BUFFER_SAFE again, so the next tell is kept.
        run(teller, "tell afkbuffy one more")
        assert _line(d, "replay") == "Tellsend tells you 'one more'\r\n"
        assert len(_overflows(caplog)) == 1
        assert _line(d, "replay") == "You have no tells to replay.\r\n"
        assert discord.drain() == []
    finally:
        _gone(teller)
