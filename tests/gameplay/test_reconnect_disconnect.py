"""Task 15: reconnect crash and disconnect output flush.

Bug 1: comm.check_reconnect logs ``d.host``, but no descriptor has ``host``
(nothing in init_descriptor ever sets it). A link-dead player reconnecting
raised AttributeError, so reconnect was broken.

Bug 2: the miniboa deactivate path dropped pending output. A message queued
right before a disconnect (deny access, wizlocked, newlocked, ...) never
reached the client because nothing flushed ``send_buffer`` to the socket.

Stock reference: comm.c init_descriptor (sets d->host), check_reconnect
(logs "%s@%s reconnected.", ch->name, d->host), close_socket (flushes outbuf
with write_to_descriptor before the descriptor goes away).
"""
from types import SimpleNamespace

from helpers import make_pc

from rom24 import comm, handler_pc, merc, nanny
from rom24.miniboa.telnet import TelnetClient


class _FakeSock:
    """Just enough of a socket for TelnetClient: captures what gets sent."""

    def __init__(self):
        self.sent = []

    def fileno(self):
        return -1

    def send(self, data):
        self.sent.append(data)
        return len(data)


def _client(monkeypatch):
    """A real TelnetClient, wired up by init_descriptor, over a fake socket."""
    monkeypatch.setattr(merc, "descriptor_list", [])
    d = TelnetClient(_FakeSock(), ("127.0.0.1", 4000))
    comm.init_descriptor(d)
    d.send_buffer = ""  # drop the random greeting; tests assert on later output
    return d


def test_link_dead_pc_reconnects_without_raising(monkeypatch, booted_world):
    pc = make_pc(name="Reconnector")
    pc.desc = None  # link-dead: the player's old descriptor is gone

    d = _client(monkeypatch)
    d.character = SimpleNamespace(name="Reconnector")

    # Before the fix: AttributeError, TelnetClient has no attribute 'host'.
    result = comm.check_reconnect(d, "Reconnector", True)

    assert result is True
    assert d.character is pc
    assert pc.desc is d
    assert pc.captured[-1] == "Reconnecting. Type replay to see missed tells.\n"


def test_denied_character_receives_message_before_close(monkeypatch, booted_world):
    d = _client(monkeypatch)
    d.command_list = ["Denied"]
    d.cmd_ready = True

    monkeypatch.setattr(
        handler_pc.Pc,
        "load_stub",
        classmethod(lambda cls, name: {"is_banned": True, "name": name}),
    )

    nanny.con_get_name(d)  # denied: sends a message, then closes

    assert d.active is False
    assert d not in merc.descriptor_list
    # Before the fix: deactivate() dropped send_buffer, so nothing reached
    # the fake socket here.
    sent = b"".join(d.sock.sent).decode("cp1252")
    assert "You have been denied access." in sent
