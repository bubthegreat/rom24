"""Parity wave 7 Task 3: the login handoff (wave-7 backlog Robustness 7
and 8).

Stock ROM 2.4b6 has no instance ids. A character who logs in again gets
their own objects (save.c fread_obj makes a new object for each one the
pfile holds), and no object is lost or duplicated. The port gives a
character the same instance id at each login, and its objects name that
id as their holder. So a Pc left over from an earlier login, with the
same id, must never act on the new login's Pc or objects.

Robustness 7: a login dropped at the MOTD is freed by
comm._free_unplaced_character (stock free_char, recycle.c 342-381). If
that free raised partway, the old Pc stayed registered under its id, the
closed descriptor still held it, and its inventory still listed the
objects the free did not reach. The next login of that character keeps
those live objects (Pc._load_pfile_object, wave-6 Task 3). Then a second
free of the old Pc extracted the objects the new Pc now holds, and its
instance_destructor() took the new Pc off the char list and out of
global_instances, because both Pcs use one id. A late Pc.__del__ of the
old Pc did the same through its `instance.players.get(id)` check.

Robustness 8: one carried object whose extract raised stopped that free,
so the objects after it were never freed, and the Pc stayed registered.
Stock free_char frees every carried object (recycle.c 353-357). Now each
object's extract is guarded on its own, and each failure is reported.
"""
import os

import pytest
from helpers import spawn_item

from rom24 import comm, handler_item, handler_pc, instance, merc, nanny, settings
from rom24.miniboa.telnet import TelnetClient

SWORD = 3021  # midgaard "a small sword" (weapon, level 0)
BAG = 3032  # midgaard "a bag" (container)


# --- copied from tests/gameplay/test_wave5_pfile_ids.py --------------------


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
    """One input line through the game loop's input pass, then one output
    pass. Returns what reached the socket."""
    start = len(d.sock.sent)
    d.command_list.append(line)
    d.cmd_ready = True
    comm.process_input()
    d.socket_send()
    return b"".join(d.sock.sent[start:]).decode("cp1252").replace("\r\n", "\n")


@pytest.fixture
def logins(booted_world, monkeypatch, tmp_path):
    """Opens connections at the "Name:" prompt, wired the way the game loop
    wires them. Each one is closed (its character extracted) afterwards."""
    # Every pfile here goes to this test's tmp dir, never src/data/players.
    player_dir = os.path.realpath(settings.PLAYER_DIR)
    assert player_dir.startswith(os.path.realpath(str(tmp_path)) + os.sep)
    monkeypatch.setattr(merc, "descriptor_list", [])
    # Not the first player ever, so no promotion to implementor.
    open(os.path.join(settings.PLAYER_DIR, "someone"), "w").close()
    made = []

    def connect():
        d = TelnetClient(_FakeSock(), ("127.0.0.1", 4000))
        comm.init_descriptor(d)
        d.send_buffer = ""  # drop the greeting
        made.append(d)
        return d

    yield connect
    for d in made:
        ch = d.character
        if (
            d.is_connected(nanny.con_playing)
            and ch is not None
            and ch.instance_id in instance.characters
        ):
            ch.extract(True)
        comm.close_socket(d)


# con_get_name, con_confirm_new_name, con_get_new_password,
# con_confirm_new_password, con_get_new_race, con_get_new_sex,
# con_get_new_class, con_get_alignment, con_default_choice,
# con_pick_weapon, and a Return for con_read_motd.
def _creation(name):
    return [name, "y", "secret1", "secret1", "human", "m", "warrior", "n", "n", "sword", ""]


def _settle(d):
    """Run any line still queued, and page through paged text (the newbie
    help), which takes every line until it ends."""
    while d.cmd_ready:
        comm.process_input()
    while d.showstr_point is not None:
        _type(d, "")


def _play(d, line):
    """Type a command once in the game."""
    _settle(d)
    return _type(d, line)


def _enter_game(d, name):
    """Create `name` on d and enter the game."""
    for line in _creation(name):
        _type(d, line)
    assert d.is_connected(nanny.con_playing)
    _settle(d)
    return d.character


def _log_in(logins, name):
    """A new connection that logs `name` back in and enters the game."""
    d = logins()
    _type(d, name)
    _type(d, "secret1")
    assert d.is_connected(nanny.con_read_motd)
    _type(d, "")
    assert d.is_connected(nanny.con_playing)
    _settle(d)
    return d


def _held_ids(ch):
    """Every object id ch holds: carried, worn, and inside carried
    containers, at any depth."""
    ids = set()
    stack = list(ch.inventory) + [i for i in ch.equipped.values() if i]
    while stack:
        item_id = stack.pop()
        if item_id in ids:
            continue
        ids.add(item_id)
        stack.extend(getattr(instance.items[item_id], "inventory", []) or [])
    return ids


def _quit(d):
    """Quit (which saves) and wait until the connection is gone."""
    _play(d, "quit")
    _settle(d)
    assert not d.active


# --- this task's helpers ----------------------------------------------------


def _saved_player_with_gear(logins, name):
    """A finished character with a pfile, logged out. It carries a worn
    sword, a sword, and a bag that holds a sword."""
    d = logins()
    ch = _enter_game(d, name)
    spawn_item(SWORD, ch)
    out = _play(d, "wield small")
    assert "You wield a small sword." in out
    spawn_item(SWORD, ch)
    bag = spawn_item(BAG, ch)
    spawn_item(SWORD, bag)
    _quit(d)


def _at_the_motd(logins, name):
    """A connection that logs `name` in and waits at the MOTD."""
    d = logins()
    _type(d, name)
    _type(d, "secret1")
    assert d.is_connected(nanny.con_read_motd)
    return d


def _registered(ch):
    """Whether ch is the character the game files under its id: on the
    char list (players, characters, the by-name index) and in
    global_instances."""
    pc_id = ch.instance_id
    return (
        instance.players.get(pc_id) is ch
        and instance.characters.get(pc_id) is ch
        and instance.global_instances.get(pc_id) is ch
        and pc_id in instance.instances_by_player.get(ch.name, [])
    )


# --- Robustness 7, path 1: a second free of the old Pc ----------------------


def test_a_second_free_of_the_old_pc_leaves_the_new_login_alone(
    logins, monkeypatch, discord
):
    """The first free of a login dropped at the MOTD raises partway. The
    same character logs in again and keeps the objects that free did not
    reach. Then the old descriptor is closed once more (miniboa hands it
    to on_disconnect, which runs close_socket again), and so the old Pc is
    freed a second time. That free must not touch the new Pc's objects or
    take the new Pc off the char list or out of global_instances."""
    _saved_player_with_gear(logins, "Handoff")
    first = _at_the_motd(logins, "Handoff")
    old = first.character
    pc_id = old.instance_id

    # The first free extracts the first carried object, then raises: the
    # old Pc stays registered, and still lists the other objects.
    real_free = comm._free_unplaced_character
    calls = []

    def free_raises_partway(ch):
        calls.append(ch)
        if len(calls) == 1:
            instance.items[ch.inventory[0]].extract()
            raise RuntimeError("the free failed partway")
        return real_free(ch)

    monkeypatch.setattr(comm, "_free_unplaced_character", free_raises_partway)
    first.active = False  # the client's read failed (miniboa marks it)
    comm.process_input()  # the input pass closes it (close_lost_socket)
    assert first not in merc.descriptor_list
    assert first.character is old
    assert instance.global_instances.get(pc_id) is old
    kept = list(old.inventory)
    assert len(kept) >= 2
    (post,) = discord.drain()
    assert "RuntimeError: the free failed partway" in post

    d = _log_in(logins, "Handoff")
    new = d.character
    assert new.instance_id == pc_id
    assert set(kept) <= set(new.inventory), "the new login kept the live objects"
    held = _held_ids(new)
    carried = list(new.inventory)
    worn = dict(new.equipped)
    room = new.in_room
    assert pc_id in room.inventory

    comm.close_socket(first)  # the second free of the old Pc
    assert [ch for ch in calls if ch is old] == [old, old]

    assert _registered(new)
    assert new.inventory == carried
    assert new.equipped == worn
    for item_id in held:
        assert item_id in instance.items, item_id
    for item_id in carried:
        assert instance.items[item_id].in_living is new
    assert new.in_room is room
    assert pc_id in room.inventory
    assert discord.drain() == [post]  # drain() lists every post so far
    # The handoff left the old Pc inert: it lists nothing and has no id.
    assert old.inventory == []
    assert old.instance_id is None
    _quit(d)


# --- Robustness 7, path 2: a late Pc.__del__ of the old Pc ------------------


def test_a_late_del_of_the_old_pc_leaves_the_new_login_alone(
    logins, monkeypatch, discord
):
    """A login dropped at the MOTD is freed (stock free_char), but its Pc
    object is still alive: a reference cycle keeps it until the garbage
    collector runs, which can be after the same character logs in again
    with the same id. Its __del__ then must not take the new Pc off
    players, characters or global_instances.

    logging.Logger has no trace method, so today Pc.__del__ stops at its
    first line (an AttributeError its bare except swallows), and its check
    never runs. The test gives the logger one, so the check runs, as it
    will once that line is fixed (wave-7 backlog, "Found in wave 7")."""
    _saved_player_with_gear(logins, "Tardy")
    first = _at_the_motd(logins, "Tardy")
    old = first.character
    pc_id = old.instance_id
    first.active = False
    comm.process_input()  # the free runs in full
    assert first not in merc.descriptor_list
    assert first.character is None
    assert pc_id not in instance.global_instances
    assert old.instance_id == pc_id  # instance_destructor keeps the id

    d = _log_in(logins, "Tardy")
    new = d.character
    assert new.instance_id == pc_id
    assert _registered(new)

    monkeypatch.setattr(handler_pc.logger, "trace", handler_pc.logger.debug, raising=False)
    old.__del__()  # the garbage collector, late

    assert _registered(new)
    assert discord.drain() == []
    _quit(d)


# --- Robustness 8: one failed extract does not stop the free ----------------


def _saved_player_carrying(logins, name, count):
    """A finished character with a pfile, logged out, that carries only
    `count` small swords."""
    d = logins()
    ch = _enter_game(d, name)
    for item_id in list(ch.inventory):
        instance.items[item_id].extract()
    for _ in range(count):
        spawn_item(SWORD, ch)
    _quit(d)


def test_one_failed_extract_does_not_stop_the_nanny_free(logins, monkeypatch, discord):
    """A login dropped at the MOTD carries two objects, and the first
    one's extract raises. Stock free_char (recycle.c 353-357) frees every
    carried object, so the second one is still extracted, and the free
    goes on to unregister the Pc. The one failure is reported once, and
    the report names the object and the character."""
    _saved_player_carrying(logins, "Slippy", 2)
    first = _at_the_motd(logins, "Slippy")
    ch = first.character
    pc_id = ch.instance_id
    bad, good = ch.inventory  # the free walks the list in this order

    real_extract = handler_item.Items.extract

    def extract_raises_for_bad(self):
        if self.instance_id == bad:
            raise RuntimeError("extract failed in the nanny free")
        return real_extract(self)

    monkeypatch.setattr(handler_item.Items, "extract", extract_raises_for_bad)
    first.active = False  # the client's read failed (miniboa marks it)
    comm.process_input()  # the input pass closes it (close_lost_socket)

    assert first not in merc.descriptor_list
    assert good not in instance.items, "the second object was not freed"
    assert bad in instance.items  # its extract raised: it is still live
    assert pc_id not in instance.global_instances  # the free went on to the end
    assert first.character is None  # and so did close_socket
    (post,) = discord.drain()
    assert "RuntimeError: extract failed in the nanny free" in post
    assert "player=Slippy" in post
    assert "entity=a small sword (vnum %d)" % SWORD in post
    monkeypatch.setattr(handler_item.Items, "extract", real_extract)
    instance.items[bad].extract()
