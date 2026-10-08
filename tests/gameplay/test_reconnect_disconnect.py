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
from types import MethodType, SimpleNamespace

from helpers import make_pc, run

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


# --- Fix round 1 (task review): three items found on top of this task. ---


def test_deny_log_line_uses_descriptor_host(monkeypatch, booted_world, caplog):
    """nanny.con_get_name logged self.addrport() ("ip:port") for a denied
    character; stock logs d->host. d.host is "127.0.0.1" here (addrport()
    would be "127.0.0.1:4000")."""
    d = _client(monkeypatch)
    d.command_list = ["Denied"]
    d.cmd_ready = True

    monkeypatch.setattr(
        handler_pc.Pc,
        "load_stub",
        classmethod(lambda cls, name: {"is_banned": True, "name": name}),
    )

    with caplog.at_level("INFO", logger="rom24.nanny"):
        nanny.con_get_name(d)

    [record] = [r for r in caplog.records if "Denying access" in r.message]
    assert record.message == "Denying access to Denied@127.0.0.1"


class _StandInDesc:
    """Descriptor stand-in that process_input can drive: one queued line,
    bound to a nanny-style ``connected`` state (same shape as
    test_error_boundaries._LiveDesc)."""

    def __init__(self, line, state):
        self.active = True
        self.command_list = [line]
        self.cmd_ready = True
        self.character = None
        self.original = None
        self.snoop_by = None
        self.sent = []
        self.send_buffer = ""
        self.connected = MethodType(state, self)

    def is_connected(self, state):
        return self.connected == MethodType(state, self)

    def get_command(self):
        cmd = self.command_list.pop(0) if self.command_list else None
        self.cmd_ready = bool(self.command_list)
        return cmd

    def send(self, text):
        self.sent.append(text)

    def addrport(self):
        return "test@host"

    def password_mode_off(self):
        pass

    def password_mode_on(self):
        pass

    def set_connected(self, state):
        self.connected = MethodType(state, self)


def test_closing_first_descriptor_does_not_skip_second_in_same_pass(monkeypatch):
    """comm.process_input iterated merc.descriptor_list directly; a close
    mid-pass (close_socket removes its descriptor from that same list)
    shifted the next descriptor into the slot the for-loop had already
    consumed, skipping it for this pass. Two descriptors: the first's
    3rd/4th wrong password closes it; the second's queued line must still
    run in the same comm.process_input() call."""

    class _PwdDummy:
        def __init__(self):
            self.failed_attempts = 3
            self.stub = {"pwd": "rightpwd"}

        def send(self, text):
            pass

    processed = []

    def _marker_state(self):
        processed.append(self.get_command())

    d1 = _StandInDesc("wrongpwd", state=nanny.con_get_old_password)
    d1.character = _PwdDummy()
    d1.character.desc = d1

    d2 = _StandInDesc("hello", state=_marker_state)

    monkeypatch.setattr(merc, "descriptor_list", [d1, d2])

    comm.process_input()

    assert d1.active is False
    assert d1 not in merc.descriptor_list
    # Before the fix: d1's close shifted d2 into the already-visited slot,
    # so d2's line never ran this pass.
    assert processed == ["hello"]
    assert d2.cmd_ready is False


def test_relogin_without_reboot_rejoins_room_exactly_once(monkeypatch, booted_world):
    """(Found during Task 11.) A quit-then-relogin in the same process (no
    reboot) left the saved room id valid, but nanny.con_read_motd's
    `room.put(ch)` was gated by `ch._environment != room.instance_id` -
    always False for a room fetched by that exact id, so it never ran. The
    player's id was never re-added to the room's people list; the next
    room.get(ch) (eg. a move) then raised KeyError."""
    monkeypatch.setattr(merc, "descriptor_list", [])
    pc = make_pc(name="Requitter", room_vnum=3001)  # Temple of Mota: "south" is a known-good exit (test_movement.py)
    run(pc, "quit")  # saves while still in the room, then extracts; the
    # room itself survives (no reboot) with the same instance id.

    d = TelnetClient(_FakeSock(), ("127.0.0.1", 4000))
    comm.init_descriptor(d)
    loaded = handler_pc.Pc.load("Requitter")
    assert loaded is not None
    loaded.captured = []
    loaded.send = lambda text: loaded.captured.append(text)
    loaded.desc = d
    d.character = loaded

    # Before the fix: `loaded` resolves ch.in_room fine (environment still
    # points at the live school room) but was never added to its people
    # list, so this ran without error...
    nanny.con_read_motd(d)

    room = loaded.in_room
    assert room is not None
    assert room.inventory.count(loaded.instance_id) == 1
    before = room.instance_id

    # ...and this is where it crashed: room.get(ch) (handler_ch.CH's move
    # path) raised KeyError because `loaded` was never actually in
    # room.inventory.
    run(loaded, "south")
    assert loaded.in_room is not None and loaded.in_room.instance_id != before
