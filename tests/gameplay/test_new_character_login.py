"""Wave 2 Task 9 fix round 2: a brand-new character's first login.

Stock comm.c CON_READ_MOTD places the character with ONE chain:
`if (ch->level == 0) {... school ...} else if (ch->in_room != NULL) {...}
else if (IS_IMMORTAL(ch)) {... chat ...} else {... temple ...}`.

The port's level-0 block raised the level to 1 and put the character in the
school, and then a separate `if ... not ch.level == 0` put it in that same
room a second time. Room.put raised ValueError, so every new player's login
stopped right after the newbie help: no look, no wiznet, no unread.

Fix round 3: stock CON_GET_NAME makes the new character once (load_char_obj
puts it on d->character), and every creation state keeps using that one.
The port built a second Pc in con_confirm_new_password and never
unregistered the first, which kept the live descriptor as its desc.
CON_CONFIRM_NEW_NAME "N" frees the character (free_char) before asking
again; a drop mid-creation must not leave one registered either.
"""
import json
import os

import pytest

from rom24 import comm, instance, merc, nanny, settings, update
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
def new_login(booted_world, monkeypatch):
    """A fresh descriptor at the "Name:" prompt, wired the way the game
    loop wires it."""
    monkeypatch.setattr(merc, "descriptor_list", [])
    # Not the first player ever, so no promotion to implementor.
    open(os.path.join(settings.PLAYER_DIR, "someone"), "w").close()
    d = TelnetClient(_FakeSock(), ("127.0.0.1", 4000))
    comm.init_descriptor(d)
    d.send_buffer = ""  # drop the greeting
    return d


# con_get_name, con_confirm_new_name, con_get_new_password,
# con_confirm_new_password, con_get_new_race, con_get_new_sex,
# con_get_new_class, con_get_alignment, con_default_choice,
# con_pick_weapon, and a Return for con_read_motd.
def _creation(name, race="human", guild="warrior", weapon="sword"):
    return [name, "y", "secret1", "secret1", race, "m", guild, "n", "n", weapon, ""]


def _registered(name):
    """Every Pc registered under `name`, by either index."""
    pcs = [p for p in instance.players.values() if p.name == name]
    ids = list(instance.instances_by_player.get(name, []))
    return pcs, ids


def _school():
    return instance.rooms[instance.instances_by_room[merc.ROOM_VNUM_SCHOOL][0]]


def _gone(ch):
    if ch is not None and getattr(ch, "instance_id", None) in instance.characters:
        ch.extract(True)


def test_brand_new_character_enters_the_school_room_once(new_login, discord):
    d = new_login
    school = _school()
    try:
        out = ""
        for line in _creation("Nlfresh"):
            out += _type(d, line)

        assert discord.drain() == []
        ch = d.character
        assert d.is_connected(nanny.con_playing)
        assert ch.level == 1
        assert _registered("Nlfresh") == ([ch], [ch.instance_id])
        assert ch.in_room is school
        assert school.inventory.count(ch.instance_id) == 1
        assert "Ah! Another mortal, seeking adventure." in out  # newbie info
        assert school.name in out  # the auto look after placement
    finally:
        _gone(d.character)


def test_password_mismatch_keeps_the_one_character(new_login, discord):
    d = new_login
    try:
        for line in ["Nlmismatch", "y", "secret1", "wrong12"] + _creation("Nlmismatch")[2:]:
            _type(d, line)

        assert discord.drain() == []
        ch = d.character
        assert d.is_connected(nanny.con_playing)
        assert _registered("Nlmismatch") == ([ch], [ch.instance_id])
    finally:
        _gone(d.character)


def test_no_at_the_name_confirm_frees_the_first_character(new_login, discord):
    d = new_login
    try:
        assert "Did I get that right, Nlfirst" in _type(d, "Nlfirst")
        assert "Ok, what IS it, then?" in _type(d, "n")
        assert _registered("Nlfirst") == ([], [])  # stock free_char

        for line in _creation("Nlsecond"):
            _type(d, line)

        assert discord.drain() == []
        ch = d.character
        assert d.is_connected(nanny.con_playing)
        assert _registered("Nlfirst") == ([], [])
        assert _registered("Nlsecond") == ([ch], [ch.instance_id])
    finally:
        _gone(d.character)


def test_drop_mid_creation_leaves_no_character(new_login, discord):
    d = new_login
    ch = None
    try:
        for line in ["Nldrop", "y", "secret1", "secret1", "human"]:
            _type(d, line)
            ch = d.character
        assert d.is_connected(nanny.con_get_new_sex)

        comm.close_socket(d)  # the socket drops while choosing a sex

        assert _registered("Nldrop") == ([], [])
        assert discord.drain() == []
    finally:
        comm.close_socket(d)  # safe to call twice
        _gone(ch)


def test_autosave_after_login_writes_the_chosen_race_and_class(
    new_login, monkeypatch, discord
):
    d = new_login
    try:
        for line in _creation("Nlsaved", race="elf", guild="mage", weapon="dagger"):
            _type(d, line)
        ch = d.character
        assert d.is_connected(nanny.con_playing)

        monkeypatch.setattr(update, "save_number", 27)  # the next tick autosaves
        update.char_update()

        path = os.path.join(settings.PLAYER_DIR, "n", "Nlsaved", "player.json")
        with open(path) as fp:
            saved = json.load(fp)["__class__/rom24.handler_pc.Pc"]
        assert saved["_race"] == "elf"
        assert saved["_guild"] == "mage"
        assert saved["level"] == 1
        assert saved["instance_id"] == ch.instance_id
        assert discord.drain() == []
    finally:
        _gone(d.character)


def test_autosave_mid_creation_writes_only_the_one_character(new_login, monkeypatch, discord):
    """The port registers the new Pc in con_get_name, so an autosave tick
    during creation reaches it. Whatever it writes must come from the one
    character bound to the descriptor."""
    d = new_login
    try:
        for line in ["Nlmidsave", "y", "secret1", "secret1", "elf", "m", "mage"]:
            _type(d, line)
        assert d.is_connected(nanny.con_get_alignment)
        ch = d.character

        monkeypatch.setattr(update, "save_number", 27)  # the next tick autosaves
        update.char_update()

        assert _registered("Nlmidsave") == ([ch], [ch.instance_id])
        path = os.path.join(settings.PLAYER_DIR, "n", "Nlmidsave", "player.json")
        # Today the port writes this file (stock autosave walks char_list,
        # which a character joins only at CON_READ_MOTD, so stock would
        # not). Either way, nothing else may be written under this name.
        if os.path.exists(path):
            with open(path) as fp:
                saved = json.load(fp)["__class__/rom24.handler_pc.Pc"]
            assert saved["instance_id"] == ch.instance_id
            assert saved["_race"] == "elf"
            assert saved["_guild"] == "mage"
        assert discord.drain() == []
    finally:
        comm.close_socket(d)  # abandon creation: frees the unplaced Pc
    assert _registered("Nlmidsave") == ([], [])
