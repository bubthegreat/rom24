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
import select
import sys
from types import MethodType, SimpleNamespace

import pytest
from helpers import make_pc, run, spawn_item, spawn_mob

from rom24 import comm, handler_game, handler_pc, instance, merc, nanny, pyom, settings
from rom24.miniboa.asyncio import TelnetServer
from rom24.miniboa.telnet import TelnetClient


class _FakeSock:
    """Just enough of a socket for TelnetClient: captures what gets sent."""

    def __init__(self, fileno=-1):
        self.sent = []
        self.closed = False
        self._fileno = fileno

    def fileno(self):
        return self._fileno

    def send(self, data):
        self.sent.append(data)
        return len(data)

    def close(self):
        self.closed = True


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
    # Fix round 3: check_reconnect now rebinds ch.send to the new
    # descriptor's send too, so this reaches d's buffer, not pc.captured
    # (make_pc's original send, which nothing drives any more).
    assert pc.send == d.send
    # TelnetClient.send() turns "\n" into "\r\n"; match without the
    # trailing newline so the line ending doesn't matter here.
    assert "Reconnecting. Type replay to see missed tells." in d.send_buffer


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
    assert "You are denied access." in sent  # stock comm.c 1585-1592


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
    wrong password closes it (stock closes on the first one); the second's
    queued line must still run in the same comm.process_input() call."""

    class _PwdDummy:
        def __init__(self):
            self.name = "Wrongpass"
            self.pwd = "rightpwd"  # what con_get_old_password checks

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


# --- Fix round 2 (task review): close_socket never cleared ch.desc, or ---
# --- freed a half-loaded login. ---


def test_playing_pc_drop_leaves_them_link_dead_in_the_room(monkeypatch, booted_world):
    """A real socket drop (pyom's server.on_disconnect -> close_socket)
    while CON_PLAYING must leave the character in the world, link-dead:
    stock's close_socket acts "$n has lost $s link." and sets
    ch->desc = NULL - it does not extract them."""
    monkeypatch.setattr(merc, "descriptor_list", [])
    pc = make_pc(name="Linkdropper")
    witness = make_pc(name="Linkwitness")
    room = pc.in_room
    before_count = room.inventory.count(pc.instance_id)

    d = _StandInDesc("", state=nanny.con_playing)
    d.character = pc
    pc.desc = d
    merc.descriptor_list.append(d)

    comm.close_socket(d)

    assert pc.desc is None
    assert pc.instance_id in instance.players, "the character was wrongly extracted"
    assert room.inventory.count(pc.instance_id) == before_count, "the PC left the room"
    assert "has lost" in "".join(witness.captured).lower()


def test_relogin_after_real_drop_reconnects_same_pc_no_duplicate(monkeypatch, booted_world):
    """Before the fix, ch.desc was never cleared on a real drop, so
    check_reconnect's `not ch.desc` never matched; re-login ran Pc.load()
    and created a second Pc (and would have rebuilt a second pet), while
    the first stayed in the world as a ghost."""
    monkeypatch.setattr(merc, "descriptor_list", [])
    pc = make_pc(name="Dropper")
    pet = spawn_mob(3062, pc.in_room)  # a fido, standing in for a real pet
    pet.master = pc.instance_id
    pet.leader = pc.instance_id
    pet.act.set_bit(merc.ACT_PET)
    pc.pet = pet.instance_id
    before_ids = set(instance.characters.keys())

    d = _StandInDesc("", state=nanny.con_playing)
    d.character = pc
    pc.desc = d
    merc.descriptor_list.append(d)
    comm.close_socket(d)  # the real drop

    assert pc.desc is None  # otherwise check_reconnect below can't match

    d2 = TelnetClient(_FakeSock(), ("127.0.0.1", 4000))
    comm.init_descriptor(d2)
    d2.character = SimpleNamespace(name="Dropper")

    assert comm.check_reconnect(d2, "Dropper", True) is True
    assert d2.character is pc, "a second Pc.load() ran instead of reusing this one"
    assert pc.desc is d2
    assert pc.send == d2.send
    assert "Reconnecting. Type replay to see missed tells." in d2.send_buffer

    # No second Pc, and (since con_read_motd/restore_pet never ran again)
    # no second pet either.
    assert set(instance.characters.keys()) == before_ids
    assert pc.pet == pet.instance_id


def test_drop_during_nanny_before_playing_leaves_no_pc_behind(monkeypatch, booted_world):
    """A socket dropped while still in nanny (password accepted, pfile
    already loaded into instance.characters/players, but not yet
    CON_PLAYING - eg. during the 2FA or MOTD step) must not leave a
    half-loaded Pc registered forever. Stock frees it directly
    (free_char); the port's equivalent is to extract it."""
    monkeypatch.setattr(merc, "descriptor_list", [])
    ch = make_pc(name="Halfloaded")  # stands in for Pc.load()'s result, mid-login
    ch_id = ch.instance_id

    d = _StandInDesc("", state=nanny.con_read_motd)  # reached, but not yet CON_PLAYING
    d.character = ch
    ch.desc = d
    merc.descriptor_list.append(d)

    comm.close_socket(d)

    assert ch_id not in instance.characters, "a half-loaded Pc was left behind"
    assert ch_id not in instance.players
    assert d.character is None


def test_quit_still_extracts_and_closes_cleanly(monkeypatch, booted_world):
    """do_quit already extracts (which clears ch.desc.character) before
    calling close_socket; close_socket's new link-loss/free handling must
    not double-fire a second "lost link" message or re-extract."""
    monkeypatch.setattr(merc, "descriptor_list", [])
    pc = make_pc(name="Quitter")
    witness = make_pc(name="Quitwitness")
    pc_id = pc.instance_id

    run(pc, "quit")

    witness_text = "".join(witness.captured).lower()
    assert "has left the game" in witness_text
    assert "lost" not in witness_text, "close_socket double-handled an already-extracted quit"
    assert pc_id not in instance.characters
    assert pc_id not in instance.players


# --- Fix round 3 (task review): two CRITICAL regressions from round 2, ---
# --- plus con_break_connect's broken duplicate-name check. ---


def test_drop_while_waiting_for_motd_after_relogin_does_not_crash(monkeypatch, booted_world):
    """(CRITICAL) A real quit-then-relogin without a reboot, driven through
    the real nanny.con_get_old_password -> handler_pc.Pc.load() path (not
    make_pc), dropped while still waiting at the MOTD (not yet CON_PLAYING).

    ch._environment still points at the live room from before the quit
    (Task 15 fix round 1's fix made that room.put() happen - but only
    inside con_read_motd, which has not run yet here). So `ch.in_room`
    resolves to a real Room, even though this ch's id was never added to
    its `inventory`. Before this fix, close_socket's `extract(True)` call
    raised KeyError there (Living.extract -> self.in_room.get(self)).
    """
    monkeypatch.setattr(merc, "descriptor_list", [])
    monkeypatch.setattr(settings, "ENCRYPT_PASSWORD", False)
    pc = make_pc(name="Motdwaiter", room_vnum=3001)
    run(pc, "quit")  # saves while still in room 3001, then extracts; the
    # room survives (no reboot) with the same instance id.

    d = TelnetClient(_FakeSock(), ("127.0.0.1", 4000))
    comm.init_descriptor(d)
    d.character = SimpleNamespace(
        name="Motdwaiter",
        stub={"pwd": "rightpwd", "auth": None},
        pwd="rightpwd",  # what con_get_old_password checks
        auth=None,
        desc=d,
        failed_attempts=0,
        send=d.send,
    )
    d.command_list = ["rightpwd"]
    d.cmd_ready = True

    nanny.con_get_old_password(d)  # the real relogin path: handler_pc.Pc.load() runs here

    assert d.is_connected(nanny.con_read_motd), "did not reach the MOTD step"
    loaded = d.character
    assert loaded.name == "Motdwaiter"
    loaded_id = loaded.instance_id
    # Task 20: off the char_list until CON_READ_MOTD (stock), but it still
    # holds its instance id.
    assert loaded_id not in instance.characters
    assert instance.global_instances.get(loaded_id) is loaded

    comm.close_socket(d)  # the drop, right here - this is what crashed

    assert loaded_id not in instance.global_instances, "a half-loaded Pc was left behind"
    assert loaded_id not in instance.characters
    assert loaded_id not in instance.players
    assert d.character is None
    assert d not in merc.descriptor_list
    assert d.active is False


def test_reconnect_rebinds_send_to_the_new_socket(monkeypatch, booted_world):
    """(CRITICAL) check_reconnect rebound ch.desc but not ch.send, so every
    line sent to a reconnected player went to the dead old descriptor's
    buffer - one nanny login path (nanny.py/save.py) always binds
    ch.send = <that descriptor>.send, and check_reconnect must too."""
    monkeypatch.setattr(merc, "descriptor_list", [])
    pc = make_pc(name="Silentdropper")

    old_sock = _FakeSock()
    d_old = TelnetClient(old_sock, ("127.0.0.1", 4000))
    comm.init_descriptor(d_old)
    d_old.character = pc
    pc.desc = d_old
    pc.send = d_old.send  # the real binding every login path makes
    d_old.set_connected(nanny.con_playing)

    comm.close_socket(d_old)  # the real drop
    assert pc.desc is None

    new_sock = _FakeSock()
    d_new = TelnetClient(new_sock, ("127.0.0.1", 4001))
    comm.init_descriptor(d_new)
    d_new.send_buffer = ""  # drop the greeting
    d_new.character = SimpleNamespace(name="Silentdropper")

    assert comm.check_reconnect(d_new, "Silentdropper", True) is True
    assert pc.desc is d_new
    assert pc.send == d_new.send, "ch.send still points at the dead descriptor"

    assert "Reconnecting." in d_new.send_buffer
    d_new.miniboa_send()
    assert b"Reconnecting." in b"".join(new_sock.sent)

    old_buffer_before = d_old.send_buffer
    pc.send("test output\n")
    assert "test output" in d_new.send_buffer
    assert d_old.send_buffer == old_buffer_before, "output kept going to the dead old buffer"


def test_second_login_of_playing_character_can_kick_and_reconnect(monkeypatch, booted_world):
    """(Ruled in) con_break_connect's duplicate-name check compared a
    string to a character object (`ch.name != chname` where `chname` was
    the object itself), so it never matched and the old session was never
    kicked. check_playing's own "already playing" / Y-or-N prompt already
    worked; con_break_connect's "Y" branch is what was broken."""
    monkeypatch.setattr(merc, "descriptor_list", [])
    pc = make_pc(name="Doubled")

    old_sock = _FakeSock()
    d_old = TelnetClient(old_sock, ("127.0.0.1", 4000))
    comm.init_descriptor(d_old)
    d_old.character = pc
    pc.desc = d_old
    pc.send = d_old.send
    d_old.set_connected(nanny.con_playing)

    new_sock = _FakeSock()
    d_new = TelnetClient(new_sock, ("127.0.0.1", 4001))
    comm.init_descriptor(d_new)

    assert comm.check_playing(d_new, "Doubled") is True
    assert d_new.is_connected(nanny.con_break_connect)
    assert "already playing" in d_new.send_buffer.lower()
    assert "do you wish to connect anyway" in d_new.send_buffer.lower()

    d_new.send_buffer = ""
    d_new.character = SimpleNamespace(name="Doubled")
    d_new.command_list = ["y"]
    d_new.cmd_ready = True

    nanny.con_break_connect(d_new)

    assert pc.desc is d_new, "the old session was not kicked and reconnected"
    assert d_new.is_connected(nanny.con_playing)
    assert "Reconnecting." in d_new.send_buffer
    assert pc.send == d_new.send


# --- Fix round 4 (round-3 re-review): close_socket ran twice on the same ---
# --- descriptor; link-dead output piled up; drop failures skipped Discord. ---


def _playing_client(pc, fileno):
    """A real TelnetClient over a fake socket, in CON_PLAYING, bound to pc
    the way every login path binds it (d.character, ch.desc, ch.send)."""
    d = TelnetClient(_FakeSock(fileno), ("127.0.0.1", 4000 + fileno))
    comm.init_descriptor(d)
    d.send_buffer = ""  # drop the greeting
    d.character = pc
    pc.desc = d
    pc.send = d.send
    d.set_connected(nanny.con_playing)
    return d


def _server(monkeypatch, *clients):
    """A real TelnetServer, wired as pyom wires it (on_disconnect =
    pyom.on_disconnect, which runs comm.close_socket inside a boundary
    guard). No real socket: it is built with __new__ (which skips the
    listening-socket bind) and select.select is replaced. The fake select
    reports every client with pending output as writable, and records what
    poll() asked it to watch.

    Fix round 5: this used to wire comm.close_socket directly. Then a raise
    in close_socket during poll() reached only miniboa's last-resort except,
    which logs it and nothing more, so a test's `discord.drain() == []`
    could never see it. Through pyom.on_disconnect the guard reports it to
    Discord, the same as on the live server."""
    server = TelnetServer.__new__(TelnetServer)
    server.clients = {c.fileno: c for c in clients}
    server.server_fileno = 99
    server.timeout = 0.0
    server.on_disconnect = pyom.on_disconnect
    calls = []

    def fake_select(recv, send, err, timeout):
        calls.append((list(recv), list(send)))
        return [], list(send), []

    monkeypatch.setattr(select, "select", fake_select)
    return server, calls


def test_break_connect_then_next_poll_keeps_the_new_session(
    monkeypatch, booted_world, discord, caplog
):
    """(CRITICAL) con_break_connect's "Y" branch closes d_old, then
    check_reconnect binds the character to d_new. close_socket only marked
    d_old inactive: d_old kept .character = pc, still CON_PLAYING. The next
    real TelnetServer.poll() calls on_disconnect (close_socket) for every
    inactive client, so the playing branch ran again and set pc.desc = None,
    undoing the reconnect. Stock frees the descriptor (free_descriptor), so
    its close_socket can never run twice.

    Fix round 5: the second login now runs the real nanny steps
    (con_get_name, con_get_old_password -> check_playing ->
    CON_BREAK_CONNECT) instead of a stubbed character and a direct
    check_playing call."""
    monkeypatch.setattr(merc, "descriptor_list", [])
    monkeypatch.setattr(settings, "ENCRYPT_PASSWORD", False)
    pc = make_pc(name="Pollkept", room_vnum=3001)
    pc.pwd = "rightpwd"
    pc.save(force=True)  # the pfile con_get_name reads the login stub from
    witness = make_pc(name="Pollwitness", room_vnum=3001)
    d_old = _playing_client(pc, fileno=1)
    d_new = TelnetClient(_FakeSock(2), ("127.0.0.1", 4002))
    comm.init_descriptor(d_new)

    for line in ("Pollkept", "rightpwd"):
        d_new.command_list = [line]
        d_new.cmd_ready = True
        d_new.connected()  # con_get_name, then con_get_old_password
    assert d_new.is_connected(nanny.con_break_connect)
    assert "already playing" in d_new.send_buffer.lower()
    d_new.command_list = ["y"]
    d_new.cmd_ready = True
    d_new.connected()  # con_break_connect
    assert pc.desc is d_new

    server, _ = _server(monkeypatch, d_old, d_new)
    server.poll()  # the real next pass: on_disconnect(d_old) runs here

    assert pc.desc is d_new, "the next poll's close_socket(d_old) unbound the new session"
    assert d_new.character is pc
    assert d_old not in merc.descriptor_list
    assert d_old.active is False
    assert d_old.fileno not in server.clients
    seen = "".join(witness.captured)
    assert "has reconnected" in seen
    assert "lost" not in seen.split("has reconnected")[-1], "'lost link' shown after the reconnect"

    pc.send("Later output.\n")
    server.poll()
    assert b"Later output." in b"".join(d_new.sock.sent)

    # The unbound session also made quit extract the character twice.
    with caplog.at_level("WARNING"):
        pc.interpret("quit")
    assert pc.instance_id not in instance.characters
    assert "not in a room" not in caplog.text
    assert discord.drain() == []


def test_disconnect_command_shows_lost_link_exactly_once(monkeypatch, booted_world, discord):
    """do_disconnect closes the victim's descriptor; the next poll then ran
    close_socket on it again, so the room saw "has lost its link" twice and
    wiznet showed "Net death" twice."""
    monkeypatch.setattr(merc, "descriptor_list", [])
    imm = make_pc(name="Discimm", room_vnum=3001, level=merc.MAX_LEVEL)
    victim = make_pc(name="Discvictim", room_vnum=3001)
    # The immortal gets a real descriptor (wiznet walks descriptor_list) but
    # keeps make_pc's capturing send, so the test can read what it saw.
    d_imm = TelnetClient(_FakeSock(1), ("127.0.0.1", 4001))
    comm.init_descriptor(d_imm)
    d_imm.send_buffer = ""
    d_imm.character = imm
    imm.desc = d_imm
    d_imm.set_connected(nanny.con_playing)
    imm.wiznet.set_bit(merc.WIZ_ON)
    imm.wiznet.set_bit(merc.WIZ_LINKS)
    d_victim = _playing_client(victim, fileno=2)

    assert "Ok." in run(imm, "disconnect Discvictim")
    server, _ = _server(monkeypatch, d_imm, d_victim)
    server.poll()

    seen = "".join(imm.captured)
    assert seen.count("has lost") == 1, seen
    assert seen.count("Net death") == 1, seen
    assert victim.desc is None
    assert discord.drain() == []


def test_motd_drop_with_a_filled_container_leaves_nothing_behind(monkeypatch, booted_world):
    """A drop at the MOTD frees the half-loaded character the way stock
    free_char does: every carried object, and everything inside a carried
    container, is extracted. No item and no global id may be left behind."""
    monkeypatch.setattr(merc, "descriptor_list", [])
    monkeypatch.setattr(settings, "ENCRYPT_PASSWORD", False)
    pc = make_pc(name="Bagcarrier", room_vnum=3001)
    bag = spawn_item(3032, pc)
    spawn_item(3022, bag)
    run(pc, "quit")  # saves the bag and its contents, then extracts
    items_before = set(instance.items)
    globals_before = set(instance.global_instances)

    d = TelnetClient(_FakeSock(), ("127.0.0.1", 4000))
    comm.init_descriptor(d)
    d.character = SimpleNamespace(
        name="Bagcarrier",
        stub={"pwd": "rightpwd", "auth": None},
        pwd="rightpwd",  # what con_get_old_password checks
        auth=None,
        desc=d,
        failed_attempts=0,
        send=d.send,
    )
    d.command_list = ["rightpwd"]
    d.cmd_ready = True
    nanny.con_get_old_password(d)  # the real relogin: Pc.load() runs here
    assert d.is_connected(nanny.con_read_motd)
    loaded = d.character
    [bag_id] = loaded.inventory
    assert instance.items[bag_id].inventory, "the bag came back empty; the test proves nothing"

    comm.close_socket(d)

    assert set(instance.items) == items_before, "items were left behind"
    assert set(instance.global_instances) == globals_before, "global ids were left behind"
    assert loaded.instance_id not in instance.characters
    assert d.character is None


def test_link_dead_pc_output_is_dropped_not_buffered(monkeypatch, booted_world):
    """Stock send_to_char writes nothing while ch->desc is NULL. The port
    left ch.send bound to the dead descriptor's send, so a link-dead PC's
    output piled up in a buffer nothing would ever flush."""
    monkeypatch.setattr(merc, "descriptor_list", [])
    pc = make_pc(name="Deadbuffer")
    d = _playing_client(pc, fileno=1)
    comm.close_socket(d)  # the real drop
    assert pc.desc is None
    sent_at_close = list(d.sock.sent)
    captured_at_close = list(pc.captured)

    pc.send("You are hungry.\n")

    assert d.send_buffer == "", "a link-dead PC's output was buffered on the dead descriptor"
    assert d.sock.sent == sent_at_close
    assert pc.captured == captured_at_close
    assert pc.send != d.send


def test_close_socket_twice_is_a_noop_the_second_time(monkeypatch, booted_world):
    """miniboa's poll() calls on_disconnect (close_socket) for any inactive
    client, including one game code already closed. Stock frees the
    descriptor after one close; the port must make the second call do
    nothing: no second "lost link", no second snoop notice, no state change."""
    monkeypatch.setattr(merc, "descriptor_list", [])
    pc = make_pc(name="Twiceclosed")
    witness = make_pc(name="Twicewitness")
    room = pc.in_room
    d = _playing_client(pc, fileno=1)
    d_snoop = TelnetClient(_FakeSock(2), ("127.0.0.1", 4002))
    comm.init_descriptor(d_snoop)
    d_snoop.send_buffer = ""
    d.snoop_by = d_snoop

    comm.close_socket(d)
    assert "has lost" in "".join(witness.captured)
    assert "Your victim has left the game." in d_snoop.send_buffer
    after_first = (list(witness.captured), d_snoop.send_buffer, list(d.sock.sent))

    comm.close_socket(d)  # what the next poll's on_disconnect does

    assert (list(witness.captured), d_snoop.send_buffer, list(d.sock.sent)) == after_first
    assert pc.desc is None
    assert pc.instance_id in instance.players
    assert room.inventory.count(pc.instance_id) == 1
    assert d.character is None
    assert d.original is None


def test_close_socket_failure_still_drops_the_descriptor(monkeypatch, booted_world):
    """A raise partway through close_socket must still take d out of
    descriptor_list and mark it inactive. Otherwise a ghost descriptor stays
    listed, and check_playing tells the player's next login "That character
    is already playing" for a session that no longer exists."""
    monkeypatch.setattr(merc, "descriptor_list", [])
    pc = make_pc(name="Ghostdesc")
    d = _playing_client(pc, fileno=1)

    def broken_act(*args, **kwargs):
        raise RuntimeError("act broke")

    monkeypatch.setattr(handler_game, "act", broken_act)
    with pytest.raises(RuntimeError):
        comm.close_socket(d)

    assert d not in merc.descriptor_list
    assert d.active is False
    d2 = TelnetClient(_FakeSock(2), ("127.0.0.1", 4002))
    comm.init_descriptor(d2)
    assert comm.check_playing(d2, "Ghostdesc") is False


def test_free_unplaced_character_clears_the_closing_descriptor(monkeypatch, booted_world):
    """_free_unplaced_character cleared ch.desc.character - whatever
    descriptor the character happens to point at - instead of the
    descriptor being closed. Here they differ: the closing d must end with
    no character, and the other descriptor must be left alone."""
    monkeypatch.setattr(merc, "descriptor_list", [])
    ch = make_pc(name="Otherdesc")
    d = _StandInDesc("", state=nanny.con_read_motd)  # mid-login, not playing
    d.character = ch
    other = _StandInDesc("", state=nanny.con_playing)
    other.character = ch
    ch.desc = other
    merc.descriptor_list.append(d)

    comm.close_socket(d)

    assert ch.instance_id not in instance.characters
    assert d.character is None
    assert other.character is ch, "close_socket cleared another descriptor's character"


def test_disconnect_failure_is_reported_to_discord(monkeypatch, booted_world, discord):
    """pyom wires miniboa's on_disconnect. A close_socket failure there was
    only logged by miniboa's last-resort except, never reported. Guarded at
    the wiring site, it reaches Discord like every other contained failure,
    and the descriptor is still dropped."""
    servers = []

    class _NoSocketServer:
        def __init__(self, port):
            servers.append(self)

    monkeypatch.setattr(pyom, "TelnetServer", _NoSocketServer)
    monkeypatch.setattr(pyom, "init_monitoring", lambda: None)
    monkeypatch.setattr(pyom, "game_loop", lambda server: None)
    # The boot runs before the game loop, in comm.boot_game (wave 7).
    monkeypatch.setattr(pyom.comm, "boot_game", lambda server: None)
    monkeypatch.setattr(pyom.signal, "signal", lambda *args: None)
    monkeypatch.setattr(sys, "path", list(sys.path))
    pyom.pyom()
    [server] = servers

    monkeypatch.setattr(merc, "descriptor_list", [])
    pc = make_pc(name="Reportdrop")
    d = _playing_client(pc, fileno=1)
    # on_disconnect closes only a descriptor already off the list; a
    # listed one waits for the input pass (parity wave 5 Task 5).
    merc.descriptor_list.remove(d)

    def broken_act(*args, **kwargs):
        raise RuntimeError("act broke")

    monkeypatch.setattr(handler_game, "act", broken_act)
    server.on_disconnect(d)  # must not raise

    posts = discord.drain()
    assert len(posts) == 1, posts
    assert "RuntimeError" in posts[0]
    assert "close_socket" in posts[0]
    # close_socket ran up to the broken act: it unbound pc first, so the
    # player can reconnect (the test took d off the list itself above).
    assert pc.desc is None
    assert d.active is False


# --- Fix round 5 (round-4 re-review): a raise in close_socket's playing ---
# --- branch locked the player out until reboot. ---


def test_drop_failure_in_playing_branch_still_lets_the_player_reconnect(
    monkeypatch, booted_world, discord
):
    """close_socket's playing branch cleared ch.desc only AFTER act and
    wiznet. If either raised, the finally still unlisted d, but pc.desc
    stayed bound to the dead d. Then on relogin check_playing found no
    listed session, and check_reconnect skipped pc because pc.desc was not
    None. The relogin fell through to Pc.load, which made a second Pc with
    the same instance id; con_read_motd then raised "Instance already
    present in room inventory" on every input until a reboot.

    Here act raises once, on the real drop path: a real poll() marks the
    link lost, and the input pass closes it (comm.process_input, since
    parity wave 5 Task 5). The player then relogs through the real
    con_get_name and con_get_old_password, and must get the original
    character back."""
    monkeypatch.setattr(merc, "descriptor_list", [])
    monkeypatch.setattr(settings, "ENCRYPT_PASSWORD", False)
    pc = make_pc(name="Lockedout", room_vnum=3001)
    pc.pwd = "rightpwd"
    pc.save(force=True)  # the pfile con_get_name reads the login stub from
    room = pc.in_room
    d_old = _playing_client(pc, fileno=1)

    real_act = handler_game.act
    broke = []

    def act_breaks_once(*args, **kwargs):
        if not broke:
            broke.append(args[0])
            raise RuntimeError("act broke once")
        return real_act(*args, **kwargs)

    monkeypatch.setattr(handler_game, "act", act_breaks_once)

    d_old.active = False  # miniboa saw the socket die
    server, _ = _server(monkeypatch, d_old)
    server.poll()  # on_disconnect(d_old): it waits for the input pass
    assert d_old in merc.descriptor_list
    comm.process_input()  # close_lost_socket: the guard contains the raise

    assert broke == ["$n has lost $s link."]
    posts = discord.drain()
    assert len(posts) == 1, posts
    assert "RuntimeError: act broke once" in posts[0]
    assert "close_socket" in posts[0]
    assert d_old not in merc.descriptor_list
    assert d_old.fileno not in server.clients

    d_new = TelnetClient(_FakeSock(2), ("127.0.0.1", 4002))
    comm.init_descriptor(d_new)
    server.clients[d_new.fileno] = d_new
    d_new.command_list = ["Lockedout"]
    d_new.cmd_ready = True
    nanny.con_get_name(d_new)
    assert d_new.is_connected(nanny.con_get_old_password)
    d_new.command_list = ["rightpwd"]
    d_new.cmd_ready = True
    nanny.con_get_old_password(d_new)

    assert d_new.character is pc, "relogin loaded a second Pc instead of reconnecting"
    assert d_new.is_connected(nanny.con_playing)
    assert pc.desc is d_new
    assert instance.characters[pc.instance_id] is pc
    assert [p for p in instance.players.values() if p.name == "Lockedout"] == [pc]
    assert room.inventory.count(pc.instance_id) == 1
    server.poll()
    assert b"Reconnecting." in b"".join(d_new.sock.sent)
    assert len(discord.drain()) == 1, "a second failure was reported"
