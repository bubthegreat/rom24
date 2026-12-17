"""Fixtures shared by the gameplay tests that drive comm.game_pulse()
with real TelnetClients (moved here from test_game_pulse.py)."""

import pytest
from test_new_character_login import _FakeSock

from rom24 import comm, merc, nanny, update
from rom24.flags import CommFlag
from rom24.miniboa.telnet import TelnetClient


@pytest.fixture
def quiet_pulses(monkeypatch):
    """Pin every pulse counter, so update.pulse_once() fires no area, mob,
    violence, tick or music update in this test."""
    for counter in ("pulse_area", "pulse_npc", "pulse_violence", "pulse_point", "pulse_music"):
        monkeypatch.setattr(update, counter, 10**6)
    monkeypatch.setattr(update, "aggr_update", lambda: None)


@pytest.fixture
def connect(monkeypatch):
    """An empty descriptor list for one test, and a way to connect a pc to
    a real TelnetClient in CON_PLAYING, wired the way login wires it."""
    monkeypatch.setattr(merc, "descriptor_list", [])

    def _connect(pc, sock=None, addr=("127.0.0.1", 4000)):
        d = TelnetClient(sock if sock is not None else _FakeSock(), addr)
        comm.init_descriptor(d)
        d.send_buffer = ""  # drop the greeting
        d.character = pc
        pc.desc = d
        pc.send = d.send
        d.set_connected(nanny.con_playing)
        pc.prompt = "<P> "
        pc.comm |= CommFlag.PROMPT
        pc.comm &= ~CommFlag.COMPACT
        return d

    return _connect
