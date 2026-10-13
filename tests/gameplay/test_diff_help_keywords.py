"""Divergences the help_keywords differential sweep found (parity wave 4,
Task 12; docs/superpowers/audits/2026-10-12-diff-help_keywords.md).

Stock ROM 2.4b6 has no colour codes: send_to_char and page_to_char
(comm.c) write help text byte for byte. The port sends every line through
its colour pass (miniboa telnet.send -> terminal.color_convert). That
pass read "[H" in "[Hit Return to continue]" (the MOTD and IMOTD helps,
rom.are 259-275) as cursor home, and "[G" in "[God]" (the DIKU help, help.are)
as bold green, so the text lost those two characters and the player's
cursor jumped. The help sweep showed it (hunks 12.1, 265.1, 266.1 and the
motd at every login).

These tests read the bytes a real TelnetClient would put on the wire.
"""

import pytest

from rom24 import comm, instance, nanny, settings
from rom24.miniboa.telnet import TelnetClient

from tests.gameplay.helpers import make_pc, run


class _FakeSock:
    def __init__(self, fileno=-1):
        self.sent = []
        self._fileno = fileno

    def fileno(self):
        return self._fileno

    def send(self, data):
        self.sent.append(data)
        return len(data)

    def close(self):
        pass


def _on_the_wire(pc, fileno):
    """Bind pc to a real TelnetClient, so its output takes the colour pass."""
    d = TelnetClient(_FakeSock(fileno), ("127.0.0.1", 4000 + fileno))
    comm.init_descriptor(d)
    d.send_buffer = ""
    d.character = pc
    pc.desc = d
    pc.send = d.send
    d.set_connected(nanny.con_playing)
    return d


def _wire_text(d, pc, command):
    d.send_buffer = ""
    pc.interpret(command)
    return d.send_buffer


@pytest.mark.parametrize("colour_codes", [False, True], ids=["stock-text", "colour-codes"])
@pytest.mark.parametrize(
    "command, stock_line",
    [
        # help.are, the DIKU help (act_info.c do_help; do_credits shows it too).
        ("help diku", "Hans Henrik Staerfeldt           [God] (bombman@freja.diku.dk)"),
        ("credits", "Hans Henrik Staerfeldt           [God] (bombman@freja.diku.dk)"),
        # rom.are, the MOTD help: its last line.
        ("help motd", "[Hit Return to continue]"),
        ("motd", "[Hit Return to continue]"),
        # rom.are, the IMOTD help (level 52): its last line.
        ("help imotd", " [Hit Return to continue]"),
    ],
)
def test_help_text_reaches_the_client_as_stock_wrote_it(
    booted_world, monkeypatch, colour_codes, command, stock_line
):
    """Stock prints help text as it is (act_info.c do_help 1787-1793 adds it
    to a buffer; page_to_char sends it). In either colour setting the port
    must send the same line, with no escape code in it."""
    monkeypatch.setattr(settings, "COLOR_CODES", colour_codes, raising=False)
    pc = make_pc(name="Helpwire", level=60)
    d = _on_the_wire(pc, fileno=31)
    try:
        text = _wire_text(d, pc, command)
        assert "\x1b" not in text, repr(text)
        assert stock_line + "\r\n" in text, repr(text)
    finally:
        pc.desc = None
        if pc.instance_id in instance.characters:
            pc.extract(True)


def test_colour_codes_are_off_by_default():
    """Stock ROM 2.4b6 has no colour codes. The port's colour pass is a port
    extra, so it is off unless the owner turns it on (Global Constraints:
    port extras are "off by default behind settings toggles")."""
    assert settings.COLOR_CODES is False
