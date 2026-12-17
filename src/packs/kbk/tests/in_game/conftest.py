import os

import pytest
from helpers import make_pc

from rom24 import comm, instance, merc, settings
from rom24.miniboa.telnet import TelnetClient


@pytest.fixture
def players(booted_world):
    """players(name, ghost=False, **make_pc's): each is gone after the test."""
    made = []

    def make(name, ghost=False, level=50, **more):
        ch = make_pc(name=name, level=level, **more)
        ch.hit = ch.max_hit = ch.mana = ch.max_mana = ch.max_move = ch.move = 1000
        if ghost:
            ch.packs["kbk"].die_for_good("CON-DIE", 0)
        made.append(ch)
        return ch

    yield make
    for ch in made:
        if ch.instance_id in instance.characters:
            ch.fighting = None
            ch.position = merc.POS_STANDING
            ch.extract(True)


@pytest.fixture
def said():
    def said(ch):
        text = "".join(ch.captured)
        ch.captured.clear()
        return text

    return said


class _Sock:
    sent = b""

    def fileno(self):
        return 1

    def send(self, data):
        self.sent += data
        return len(data)

    def close(self):
        pass


@pytest.fixture
def new_player(booted_world, monkeypatch):
    """new_player(): a new connection, and type_in(line), which gives what the
    game sent back. Each character it makes is gone after the test."""
    monkeypatch.setattr(merc, "descriptor_list", [])
    open(os.path.join(settings.PLAYER_DIR, "someone"), "w").close()  # not the first player ever
    made = []

    def connect():
        d = TelnetClient(_Sock(), ("127.0.0.1", 4000))
        comm.init_descriptor(d)
        made.append(d)

        def type_in(line):
            d.sock.sent = b""
            d.command_list.append(line)
            d.cmd_ready = True
            comm.process_input()
            d.socket_send()
            return d.sock.sent.decode("cp1252")

        return d, type_in

    yield connect
    for d in made:
        if d.character is not None and d.character.instance_id in instance.characters:
            d.character.extract(True)


@pytest.fixture(autouse=True)
def no_room_affects_left():
    """A room affect a test lays (snare, ice slick, globe of darkness...)
    stays on the shared world; take each away after the test."""
    yield
    from rom24 import handler_room

    for room in handler_room.affected_rooms[:]:
        for paf in room.affected[:]:
            room.affect_remove(paf)
