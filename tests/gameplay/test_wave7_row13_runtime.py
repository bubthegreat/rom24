"""Wave 7 Task 13 (Row 13, network and login): the runtime edits of the
typing commit.

tools/typing_ast_diff reports three edits in that commit. None changes
behavior, and these tests pin that:

- comm.stop_idling's one test is split in two, with a Living alias
  between them, so the type checker sees ch as a Living past the
  was_in_room test (a nanny.CharDummy has no was_in_room). The tests run
  in the same order, so each path returns where it did. Stock is comm.c
  stop_idling (2315-2330).
- TelnetClient.__init__ starts overflowed and closing at False (wave-6
  backlog Typing 10). comm reads both with getattr(d, ..., False), so a
  new client acts as before.
- terminal.Xlator subclasses dict[str, tuple[str, ...]], not a bare dict:
  it is still a dict that maps a code to its tuple of terminal strings.
"""

import pytest
from helpers import _room, make_pc

from rom24 import comm, handler_pc, instance, merc, nanny
from rom24.miniboa import terminal
from rom24.miniboa.telnet import TelnetClient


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


@pytest.fixture
def playing_desc(booted_world, monkeypatch):
    """A TelnetClient wired by init_descriptor and set to con_playing."""
    monkeypatch.setattr(merc, "descriptor_list", [])
    d = TelnetClient(_FakeSock(), ("127.0.0.1", 4000))
    comm.init_descriptor(d)
    d.send_buffer = ""  # drop the greeting
    d.set_connected(nanny.con_playing)
    yield d
    comm.close_socket(d)


def _gone(*pcs):
    for pc in pcs:
        if pc is not None and pc.instance_id in instance.characters:
            pc.fighting = None
            pc.extract(True)


def test_stop_idling_with_no_character_does_nothing():
    comm.stop_idling(None)


def test_stop_idling_leaves_a_char_dummy_alone(playing_desc):
    # A CharDummy has no was_in_room, so getattr gives None and the first
    # test returns, even with a playing desc. Past that test the code
    # reads Living-only fields.
    dummy = nanny.CharDummy()
    dummy.name = "Dummyidle"
    dummy.desc = playing_desc
    before = dict(vars(dummy))
    comm.stop_idling(dummy)
    assert vars(dummy) == before


def test_stop_idling_leaves_a_player_who_is_not_in_limbo(playing_desc):
    pc = make_pc(name="Idlenotvoid", room_vnum=merc.ROOM_VNUM_SCHOOL)
    try:
        pc.desc = playing_desc
        pc.was_in_room = _room(merc.ROOM_VNUM_TEMPLE)
        pc.timer = 5
        comm.stop_idling(pc)
        assert pc.in_room is _room(merc.ROOM_VNUM_SCHOOL)
        assert pc.was_in_room is _room(merc.ROOM_VNUM_TEMPLE)
        assert pc.timer == 5
    finally:
        _gone(pc)


def test_stop_idling_leaves_a_player_in_no_room(playing_desc):
    # The second test's first half: a character in no room returns there,
    # as the one test did, with no AttributeError.
    pc = handler_pc.Pc("Idlenoroom")
    try:
        pc.desc = playing_desc
        pc.was_in_room = _room(merc.ROOM_VNUM_SCHOOL)
        pc.timer = 7
        assert pc.in_room is None
        comm.stop_idling(pc)
        assert pc.in_room is None
        assert pc.was_in_room is _room(merc.ROOM_VNUM_SCHOOL)
        assert pc.timer == 7
    finally:
        pc.instance_destructor()


def test_stop_idling_brings_a_voided_player_back(playing_desc):
    pc = make_pc(name="Idlevoided", room_vnum=merc.ROOM_VNUM_LIMBO)
    watcher = make_pc(name="Idlewatcher", room_vnum=merc.ROOM_VNUM_SCHOOL)
    try:
        pc.desc = playing_desc
        pc.was_in_room = _room(merc.ROOM_VNUM_SCHOOL)
        pc.timer = 12
        comm.stop_idling(pc)
        assert pc.in_room is _room(merc.ROOM_VNUM_SCHOOL)
        assert pc.was_in_room is None
        assert pc.timer == 0
        assert watcher.captured == ["Idlevoided has returned from the void.\n"]
    finally:
        _gone(pc, watcher)


def test_a_new_telnet_client_is_neither_overflowed_nor_closing():
    d = TelnetClient(_FakeSock(), ("127.0.0.1", 4000))
    assert vars(d)["overflowed"] is False
    assert vars(d)["closing"] is False


def test_a_new_client_takes_output_and_closes_as_before(booted_world, monkeypatch):
    monkeypatch.setattr(merc, "descriptor_list", [])
    d = TelnetClient(_FakeSock(), ("127.0.0.1", 4000))
    comm.init_descriptor(d)
    d.send_buffer = ""
    d.send("Hello there.\n")
    assert d.send_buffer == "\r\nHello there.\r\n"
    assert d.overflowed is False
    comm.close_socket(d)
    assert d.closing is True
    assert d.overflowed is False
    assert d not in merc.descriptor_list


def test_xlator_is_still_a_dict_that_translates_codes():
    assert issubclass(terminal.Xlator, dict)
    xl = terminal.Xlator({"[[": ("<",) * 9, "]]": (">",) * 9})
    assert xl.xlat("a[[b]]c", 5) == "a<b>c"
    assert dict(xl) == {"[[": ("<",) * 9, "]]": (">",) * 9}
