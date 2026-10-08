"""Wave 2 Task 9: help matching and the text pager.

Stock reference: act_info.c do_help / do_scroll; comm.c page_to_char,
show_string, game_loop's input dispatch and process_output.

Bug 1: do_help matched by substring and printed every hit with ch.send.
Stock matches each help's keyword list with is_name, puts a separator line
between hits, and shows the keyword line only for a help with level >= 0.

Bug 2: there was no pager, so `scroll` did nothing. Stock page_to_char keeps
long output on the descriptor and shows ch->lines lines at a time.
`scroll N` stores N - 2 in ch->lines (default PAGELEN, 22). While text is
waiting, process_output writes "[Hit Return to continue]" in place of the
prompt. The next input line goes to show_string, not to the interpreter:
an empty line shows the next page, and any other input drops the rest.
"""
from types import SimpleNamespace

import pytest
from helpers import make_pc, run, spawn_item, spawn_mob

from rom24 import comm, handler_game, handler_pc, instance, merc, nanny, notes
from rom24.miniboa.telnet import TelnetClient

CONTINUE = "[Hit Return to continue]\n"
LONG_TEXT = "\n".join("Pager line %02d" % i for i in range(1, 31))


def _lines(first, last):
    return "".join("Pager line %02d\n" % i for i in range(first, last + 1))


class _FakeSock:
    """Just enough of a socket for TelnetClient: captures what gets sent."""

    def __init__(self, fileno):
        self.sent = []
        self._fileno = fileno

    def fileno(self):
        return self._fileno

    def send(self, data):
        self.sent.append(data)
        return len(data)

    def close(self):
        pass


@pytest.fixture(autouse=True)
def _own_descriptor_list(monkeypatch):
    monkeypatch.setattr(merc, "descriptor_list", [])


@pytest.fixture
def add_help(monkeypatch):
    """Add a help entry for one test only (merc.help_list is session-wide)."""
    monkeypatch.setattr(merc, "help_list", list(merc.help_list))

    def _add(keyword, text, level=-1):
        entry = handler_game.HELP_DATA()
        entry.keyword = keyword
        entry.text = text
        entry.level = level
        merc.help_list.append(entry)
        return entry

    return _add


def _connect(pc, fileno=1):
    """A real TelnetClient over a fake socket, in CON_PLAYING, bound to pc
    the way every login path binds it."""
    d = TelnetClient(_FakeSock(fileno), ("127.0.0.1", 4000 + fileno))
    comm.init_descriptor(d)
    d.send_buffer = ""  # drop the greeting
    d.character = pc
    pc.desc = d
    pc.send = d.send
    d.set_connected(nanny.con_playing)
    return d


def _flush(d):
    """One output pass: the patched socket_send is comm.process_output."""
    start = len(d.sock.sent)
    d.socket_send()
    return b"".join(d.sock.sent[start:]).decode("cp1252").replace("\r\n", "\n")


def _type(d, line):
    """Send one input line through the game loop's input pass, then flush."""
    d.command_list.append(line)
    d.cmd_ready = True
    comm.process_input()
    return _flush(d)


def _gone(ch):
    if ch.instance_id in instance.characters:
        ch.extract(True)


# --- do_help matching ---------------------------------------------------------


def test_help_matches_keywords_with_is_name_not_substring(booted_world, add_help, discord):
    add_help("PAGERZEBRA STRIPES", "Zebra help.")
    add_help("XPAGERZEB", "Substring only; must not show.")
    pc = make_pc(name="Helpmatcher")
    try:
        out = run(pc, "help pagerzeb")
        assert out == "Zebra help.\n", out
        assert "No help on that word." in run(pc, "help agerzebra")
        assert discord.drain() == []
    finally:
        _gone(pc)


def test_help_joins_matches_with_a_separator_and_keyword_for_level_0(
    booted_world, add_help, discord
):
    add_help("PAGERTWIN ONE", "First twin.", level=0)
    add_help("PAGERTWIN TWO", "Second twin.", level=-1)
    pc = make_pc(name="Helptwins")
    try:
        d = _connect(pc)  # in CON_PLAYING, so every match shows

        out = _type(d, "help pagertwin")

        assert out.startswith(
            "PAGERTWIN ONE\nFirst twin.\n"
            "\n============================================================\n\n"
            "Second twin.\n"
        ), out
        assert discord.drain() == []
    finally:
        _gone(pc)


def test_help_shows_only_the_first_match_outside_play(booted_world, add_help, discord):
    """Stock's "small hack": during login (not CON_PLAYING or CON_GEN_GROUPS)
    do_help stops after the first match. make_pc's stand-in descriptor is in
    no nanny state."""
    add_help("PAGERTWIN ONE", "First twin.", level=-1)
    add_help("PAGERTWIN TWO", "Second twin.", level=-1)
    pc = make_pc(name="Helplogin")
    try:
        assert run(pc, "help pagertwin") == "First twin.\n"
        assert discord.drain() == []
    finally:
        _gone(pc)


def test_help_joins_all_words_of_the_argument(booted_world, add_help, discord):
    """Stock rebuilds `help a b` as the single phrase 'a b'."""
    add_help("'PAGER PHRASE' OTHER", "Phrase help.")
    pc = make_pc(name="Helpphrase")
    try:
        assert run(pc, "help Pager   Phrase") == "Phrase help.\n"
        assert discord.drain() == []
    finally:
        _gone(pc)


def test_help_from_a_mob_without_a_descriptor_does_not_crash(booted_world, add_help, discord):
    add_help("PAGERMOBHELP", "Mob help.")
    pc = make_pc(name="Helpmobwatch")
    mob = spawn_mob(3068, pc.in_room)
    try:
        assert mob.desc is None
        mob.interpret("help pagermobhelp")  # stock page_to_char: no desc, no output
        assert discord.drain() == []
    finally:
        _gone(mob)
        _gone(pc)


# --- the pager, driven through the real input and output passes --------------


def test_scroll_10_shows_8_lines_then_the_continue_prompt(booted_world, add_help, discord):
    """Stock do_scroll stores 10 - 2 in ch->lines, so a page is 8 lines."""
    add_help("PAGERLONG", LONG_TEXT)
    pc = make_pc(name="Pagerten")
    try:
        d = _connect(pc)
        pc.prompt = "<PROMPTMARK> "
        assert "Scroll set to 10 lines." in _type(d, "scroll 10")
        assert pc.lines == 8

        out = _type(d, "help pagerlong")

        assert out == _lines(1, 8) + CONTINUE, out
        assert "PROMPTMARK" not in out
        assert discord.drain() == []
    finally:
        _gone(pc)


def test_blank_line_shows_the_next_page_and_the_last_page_ends_paging(
    booted_world, add_help, discord
):
    add_help("PAGERLONG", LONG_TEXT)
    pc = make_pc(name="Pagerblank")
    try:
        d = _connect(pc)
        pc.prompt = "<PROMPTMARK> "
        _type(d, "scroll 10")
        _type(d, "help pagerlong")

        assert _type(d, "") == _lines(9, 16) + CONTINUE
        assert _type(d, "") == _lines(17, 24) + CONTINUE
        last = _type(d, "")

        assert last.startswith(_lines(25, 30)), last
        assert CONTINUE not in last
        assert "PROMPTMARK" in last  # paging is over: the normal prompt is back
        assert "You currently display 10 lines per page." in _type(d, "scroll")
        assert discord.drain() == []
    finally:
        _gone(pc)


def test_any_input_aborts_paging_and_is_not_run_as_a_command(
    booted_world, add_help, discord
):
    add_help("PAGERLONG", LONG_TEXT)
    pc = make_pc(name="Pagerquit")
    try:
        d = _connect(pc)
        _type(d, "scroll 10")
        _type(d, "help pagerlong")

        out = _type(d, "q")

        assert "Pager line" not in out
        assert d.showstr_point is None

        _type(d, "help pagerlong")
        out = _type(d, "scroll 20")  # aborts the page; does not change scroll

        assert "Scroll set" not in out
        assert pc.lines == 8
        assert "You currently display 10 lines per page." in _type(d, "scroll")
        assert discord.drain() == []
    finally:
        _gone(pc)


def test_scroll_0_shows_everything_at_once(booted_world, add_help, discord):
    add_help("PAGERLONG", LONG_TEXT)
    pc = make_pc(name="Pagerzero")
    try:
        d = _connect(pc)
        pc.prompt = "<PROMPTMARK> "
        assert "Paging disabled." in _type(d, "scroll 0")

        out = _type(d, "help pagerlong")

        assert out.startswith(_lines(1, 30)), out
        assert CONTINUE not in out
        assert "PROMPTMARK" in out
        assert d.showstr_point is None
        assert discord.drain() == []
    finally:
        _gone(pc)


def test_default_page_is_pagelen_lines(booted_world, add_help, discord):
    add_help("PAGERLONG", LONG_TEXT)
    pc = make_pc(name="Pagerdefault")
    try:
        d = _connect(pc)
        assert pc.lines == merc.PAGELEN == 22

        assert _type(d, "help pagerlong") == _lines(1, 22) + CONTINUE
        assert discord.drain() == []
    finally:
        _gone(pc)


def test_text_that_fits_one_page_ends_paging_at_once(booted_world, add_help, discord):
    add_help("PAGERSHORT", "\n".join("Pager line %02d" % i for i in range(1, 9)))
    pc = make_pc(name="Pagerfits")
    try:
        d = _connect(pc)
        pc.prompt = "<PROMPTMARK> "
        _type(d, "scroll 10")

        out = _type(d, "help pagershort")

        assert out.startswith(_lines(1, 8)), out
        assert CONTINUE not in out
        assert d.showstr_point is None
        assert discord.drain() == []
    finally:
        _gone(pc)


def test_link_drop_mid_page_leaves_no_paging_after_reconnect(booted_world, add_help, discord):
    add_help("PAGERLONG", LONG_TEXT)
    pc = make_pc(name="Pagerdropper")
    try:
        d_old = _connect(pc, fileno=1)
        _type(d_old, "scroll 10")
        assert CONTINUE in _type(d_old, "help pagerlong")

        comm.close_socket(d_old)  # the socket drops mid-page

        assert d_old.showstr_point is None
        d_new = TelnetClient(_FakeSock(2), ("127.0.0.1", 4002))
        comm.init_descriptor(d_new)
        d_new.character = SimpleNamespace(name="Pagerdropper")
        assert comm.check_reconnect(d_new, "Pagerdropper", True) is True
        _flush(d_new)

        # The line runs as a command: no page is waiting on the new socket.
        assert "You currently display 10 lines per page." in _type(d_new, "scroll")
        assert discord.drain() == []
    finally:
        _gone(pc)


def test_switched_immortal_pages_through_the_descriptor(booted_world, add_help, discord):
    """Stock do_switch copies ch->lines to the mob, and show_string reads
    d->character->lines.

    Task 16 fix round 2: substitute_alias now dispatches as d->character
    (the active body), not the original, and process_output's prompt uses
    d->character too (bust_a_prompt no longer crashes on the original's
    missing desc). The whole exchange now drives the real input path
    (comm.process_input -> nanny.con_playing -> substitute_alias), not
    direct .interpret() calls.
    """
    add_help("PAGERLONG", LONG_TEXT)
    imm = make_pc(name="Pagerswitch", level=merc.MAX_LEVEL)
    mob = spawn_mob(3068, imm.in_room, level=10)
    mob.name = "pagerswitchmob"  # other tests leave cityguards in this room
    try:
        d = _connect(imm)
        _type(d, "scroll 10")

        _type(d, "switch pagerswitchmob")
        assert d.character is mob
        assert mob.lines == 8
        d.send_buffer = ""

        out = _type(d, "help pagerlong")

        assert out == _lines(1, 8) + CONTINUE, out
        assert _type(d, "") == _lines(9, 16) + CONTINUE
        assert _type(d, "q") == ""
        assert d.showstr_point is None

        _type(d, "return")
        assert d.character is imm

        assert discord.drain() == []
    finally:
        _gone(mob)
        _gone(imm)


# --- page_to_char at a non-help stock call site ------------------------------


def test_note_read_pages_the_note_text(booted_world, monkeypatch, discord):
    """Stock parse_note sends the header with send_to_char and pages the text."""
    comm.tick_clock()
    note = notes.Note(
        notes.NOTE_NOTE,
        sender="Pagerauthor",
        date="Today",
        date_stamp=merc.current_time,
        to_list="all",
        subject="Long one",
        text="".join("Pager line %02d\n" % i for i in range(1, 31)),
    )
    monkeypatch.setitem(notes.boards, notes.NOTE_NOTE, [note])
    pc = make_pc(name="Pagerreader")
    try:
        d = _connect(pc)
        _type(d, "scroll 10")

        out = _type(d, "note read 0")

        assert out == (
            "[  0] Pagerauthor: Long one\nToday\nTo: all\n" + _lines(1, 8) + CONTINUE
        ), out
        assert _type(d, "") == _lines(9, 16) + CONTINUE
        assert discord.drain() == []
    finally:
        _gone(pc)


def test_replay_pages_the_saved_tells(booted_world, discord):
    pc = make_pc(name="Pagerreplay")
    try:
        d = _connect(pc)
        _type(d, "scroll 10")
        pc.buffer = ["Pager line %02d\n" % i for i in range(1, 31)]

        assert _type(d, "replay") == _lines(1, 8) + CONTINUE
        assert pc.buffer == []
        assert discord.drain() == []
    finally:
        _gone(pc)


def test_inventory_list_is_paged(booted_world, discord):
    """Stock show_list_to_char sends "Nothing." with send_to_char and pages
    the object list."""
    pc = make_pc(name="Pagerpacker")
    try:
        pc.comm.rem_bit(merc.COMM_COMBINE)  # one line per bag
        for _ in range(10):
            spawn_item(3032, pc)
        d = _connect(pc)
        _type(d, "scroll 10")

        out = _type(d, "inventory")

        assert out.startswith("You are carrying:\n"), out
        assert out.endswith(CONTINUE), out
        assert len(out.splitlines()) == 1 + 8 + 1, out  # header, one page, prompt
        last = _type(d, "")
        assert last.startswith("     a bag\n" * 2), last  # the last two bags
        assert CONTINUE not in last
        assert d.showstr_point is None
        assert discord.drain() == []
    finally:
        _gone(pc)


# --- the scroll setting itself ------------------------------------------------


def test_scroll_setting_survives_save_and_load(booted_world, discord):
    pc = make_pc(name="Pagersaver")
    loaded = None
    try:
        assert "Scroll set to 30 lines." in run(pc, "scroll 30")
        pc.save(force=True)

        loaded = handler_pc.Pc.load("Pagersaver")

        assert loaded.lines == 28
        assert discord.drain() == []
    finally:
        _gone(pc)
        if loaded is not None and loaded.instance_id in instance.characters:
            loaded.instance_destructor()


def test_channels_shows_the_scroll_setting(booted_world, discord):
    """Stock do_channels prints "You display %d lines of scroll." when
    ch->lines is not PAGELEN. The port's `"..." % ch.lines + 2` raised
    TypeError for every such character."""
    pc = make_pc(name="Pagerchannels")
    try:
        run(pc, "scroll 30")
        assert "You display 30 lines of scroll." in run(pc, "channels")
        run(pc, "scroll 0")
        assert "Scroll buffering is off." in run(pc, "channels")
        assert discord.drain() == []
    finally:
        _gone(pc)
