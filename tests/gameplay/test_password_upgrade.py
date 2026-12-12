"""An old SHA-512 password becomes a scrypt hash at the next good login
(cleanup wave Task 1). Every login here runs the real nanny states."""
import hashlib
import json
import os
import time

import pytest
from helpers import make_pc, run

from rom24 import auth, comm, handler_pc, instance, merc, nanny, passwords
from rom24.miniboa.telnet import TelnetClient


def _sha512(text):
    return hashlib.sha512(text.encode("utf8")).hexdigest()


class _FakeSock:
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
def connect(booted_world, monkeypatch):
    """Opens connections at the "Name:" prompt, and closes them after."""
    monkeypatch.setattr(merc, "descriptor_list", [])
    made = []

    def _connect():
        d = TelnetClient(_FakeSock(), ("127.0.0.1", 4000))
        comm.init_descriptor(d)
        d.send_buffer = ""  # drop the greeting
        made.append(d)
        return d

    yield _connect
    for d in made:
        ch = d.character
        if d.is_connected(nanny.con_playing) and ch is not None and ch.instance_id in instance.characters:
            ch.extract(True)
        comm.close_socket(d)


def _type(d, *lines):
    for line in lines:
        d.command_list = [line]
        d.cmd_ready = True
        d.connected()


def _saved(name, pwd, room_vnum=3001, **attrs):
    """A saved character who has left the game, with this stored password."""
    pc = make_pc(name=name, room_vnum=room_vnum)
    pc.pwd = pwd
    for key, value in attrs.items():
        setattr(pc, key, value)
    pc.save(force=True)
    run(pc, "quit")
    assert pc.instance_id not in instance.characters


def _stored(name):
    with open(os.path.join(handler_pc.pfile_dir(name), "login.json")) as fp:
        return json.load(fp)["pwd"]


def test_a_good_login_replaces_an_old_hash_and_the_save_keeps_it(connect):
    _saved("Oldhash", _sha512("secret1"))
    d = connect()
    _type(d, "Oldhash", "secret1")
    assert d.is_connected(nanny.con_read_motd)
    new = d.character.pwd
    assert not passwords.needs_upgrade(new)
    assert passwords.verify("secret1", new)

    d.character.save(force=True)
    assert _stored("Oldhash") == new
    comm.close_socket(d)
    again = connect()
    _type(again, "Oldhash", "secret1")
    assert again.is_connected(nanny.con_read_motd)
    assert again.character.pwd == new, "a scrypt hash was replaced again"


def test_a_reconnect_upgrades_the_character_in_the_game(connect):
    pc = make_pc(name="Linkdead", room_vnum=3001)
    pc.pwd = _sha512("secret1")
    pc.save(force=True)
    pc.desc = None
    d = connect()
    _type(d, "Linkdead", "secret1")
    assert d.character is pc
    assert not passwords.needs_upgrade(pc.pwd)
    assert passwords.verify("secret1", pc.pwd)


def test_an_old_password_stored_without_its_end_spaces_is_upgraded(connect):
    """Before wave 4 each typed line lost its end spaces, so the hash did too."""
    _saved("Spacey", _sha512("secret1"))
    d = connect()
    _type(d, "Spacey", " secret1 ")
    assert d.is_connected(nanny.con_read_motd)
    assert not passwords.needs_upgrade(d.character.pwd)
    assert passwords.verify("secret1", d.character.pwd)


def test_a_password_changed_during_the_authenticator_step_is_kept(connect):
    pc = make_pc(name="Twostep", room_vnum=3001)
    pc.pwd = _sha512("secret1")
    pc.auth = auth.TwoFactorAuth(auth.random_base32_token())
    pc.save(force=True)
    pc.desc = None
    d = connect()
    _type(d, "Twostep", "secret1")
    assert d.is_connected(nanny.con_get_timecode)
    changed = passwords.hash_password("another1")
    pc.pwd = changed
    _type(d, str(pc.auth.time_code(time.time())))
    assert d.character is pc
    assert pc.pwd == changed


def test_a_password_saved_during_the_authenticator_step_is_kept(connect):
    """As above, but the character left the game, so the pfile has the change."""
    factor = auth.TwoFactorAuth(auth.random_base32_token())
    _saved("Twogone", _sha512("secret1"), auth=factor)
    d = connect()
    _type(d, "Twogone", "secret1")
    assert d.is_connected(nanny.con_get_timecode)
    changed = passwords.hash_password("another1")
    _saved("Twogone", changed, auth=factor)
    _type(d, str(factor.time_code(time.time())))
    assert d.is_connected(nanny.con_read_motd)
    assert d.character.pwd == changed


@pytest.mark.parametrize("old", [True, False])
def test_authenticator_on_and_off_check_the_password(booted_world, old):
    pc = make_pc(name="Factored", room_vnum=3001)
    pc.pwd = _sha512("secret1") if old else passwords.hash_password("secret1")
    assert "Wrong password." in run(pc, "authenticator on secret2")
    assert not pc.auth
    assert "Authentication is now active!" in run(pc, "authenticator on secret1")
    code = pc.auth.time_code(time.time())
    assert "Wrong password." in run(pc, "authenticator off secret2 %s" % code)
    assert pc.auth
    assert "Authentication is now disabled." in run(pc, "authenticator off secret1 %s" % code)
    assert not pc.auth


@pytest.mark.parametrize("stored", ["", "scrypt$16384$8$1$!!$!!", "plain", 123])
def test_a_damaged_stored_password_is_a_wrong_password(connect, stored):
    _saved("Damaged", stored)
    d = connect()
    _type(d, "Damaged", "plain")
    assert b"Wrong password." in b"".join(d.sock.sent)
    assert d not in merc.descriptor_list


def test_a_wrong_password_leaves_the_old_hash(connect):
    _saved("Wrongpw", _sha512("secret1"))
    d = connect()
    _type(d, "Wrongpw", "secret2")
    assert b"Wrong password." in b"".join(d.sock.sent)
    assert _stored("Wrongpw") == _sha512("secret1")


def test_a_new_character_and_the_password_command_store_scrypt(connect):
    d = connect()
    _type(d, "Brandnew", "y", "secret1", "secret2")
    assert d.is_connected(nanny.con_get_new_password), "a wrong retype was taken"
    _type(d, "secret1", "secret1")
    assert d.is_connected(nanny.con_get_new_race)
    assert passwords.verify("secret1", d.character.pwd)
    assert not passwords.needs_upgrade(d.character.pwd)

    pc = make_pc(name="Changer", room_vnum=3001)
    pc.pwd = _sha512("secret1")
    run(pc, "password secret1 secret2")
    assert passwords.verify("secret2", pc.pwd)
    assert not passwords.needs_upgrade(pc.pwd)


def test_authenticator_status_does_not_print_the_secret(booted_world):
    """It printed a DEBUG line with the 2FA secret and three live codes."""
    pc = make_pc(name="Twofactor", room_vnum=3001)
    pc.auth = auth.TwoFactorAuth("ABCDEFGHIJKLMNOP")
    out = run(pc, "authenticator")
    assert out == "Authenticator active.\nUsage:  authenticator <on|off> <password> [token]\n"
