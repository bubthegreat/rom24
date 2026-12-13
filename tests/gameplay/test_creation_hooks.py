"""The decisions of a character's creation and login (rom24.hooks): what a
pack may change there, and that stock's steps stay as they were without one.

legal_name, password_too_short, creation_begins, welcome and first_login
are decisions; wrong_password is an event."""
import os

import pytest
from test_new_character_login import _creation, _FakeSock, _gone, _type

from rom24 import comm, hooks, instance, merc, nanny, settings
from rom24.miniboa.telnet import TelnetClient

_DECISIONS = ("legal_name", "password_too_short", "creation_begins", "welcome", "first_login")


@pytest.fixture
def new_login(booted_world, monkeypatch):
    """A new connection at the name (test_new_character_login's)."""
    monkeypatch.setattr(merc, "descriptor_list", [])
    open(os.path.join(settings.PLAYER_DIR, "someone"), "w").close()  # not the first player ever
    d = TelnetClient(_FakeSock(), ("127.0.0.1", 4000))
    comm.init_descriptor(d)
    return d


@pytest.fixture
def unhooked():
    """Each decision and event above is stock's again after the test."""
    yield
    for name in _DECISIONS:
        hooks.HOOKS._put((name,), [])
    for key in [key for key in hooks.HOOKS.table if key[0] == "wrong_password"]:
        hooks.HOOKS._put(key, [])


def test_stock_answers_as_before(booted_world):
    assert hooks.legal_name("Bob") == "Bob" and hooks.legal_name("Al1") == ""
    assert hooks.password_too_short("abcd") and not hooks.password_too_short("abcde")
    assert hooks.welcome(None) == "\nWelcome to ROM 2.4.  Please do not feed the mobiles.\n"


def test_a_pack_takes_the_name_in_its_own_case(new_login, unhooked, discord):
    @hooks.hook(hooks.legal_name)
    def lower_rest(name):
        return name[:1] + name[1:].lower() if name.isalpha() else ""

    d = new_login
    assert "Did I get that right, Hookcase (Y/N)? " in _type(d, "hOOKCASE")
    _gone(d.character)


def test_a_pack_allows_a_shorter_password(new_login, unhooked, discord):
    @hooks.hook(hooks.password_too_short)
    def four(password):
        return len(password) < 4

    d = new_login
    for line in ("Hookpass", "y"):
        _type(d, line)
    assert "Password must be at least five characters long." in _type(d, "abc")
    assert "Please retype password: " in _type(d, "abcd")
    _gone(d.character)


def test_a_pack_asks_its_own_questions_and_hands_back_at_the_motd(new_login, unhooked, discord):
    asked = []

    def own_step(self):
        line = self.get_command()
        asked.append(line)
        self.character.send("\n")
        self.character.do_help("motd")
        self.set_connected(nanny.con_read_motd)

    @hooks.hook(hooks.creation_begins)
    def begin(ch):
        ch.send("Your favourite colour? ")
        ch.desc.set_connected(own_step)
        return True

    @hooks.hook(hooks.welcome)
    def welcome(ch):
        return "\nWelcome, %s.\n" % ch.name

    @hooks.hook(hooks.first_login)
    def first(ch):
        ch.level = 7
        instance.rooms[instance.instances_by_room[merc.ROOM_VNUM_TEMPLE][0]].put(ch)
        return True

    d = new_login
    for line in ("Hookstep", "y", "secret1"):
        _type(d, line)
    told = _type(d, "secret1")
    assert "Your favourite colour? " in told and "races" not in told
    _type(d, "blue")
    told = _type(d, "")
    ch = d.character
    assert asked == ["blue"] and "\nWelcome, Hookstep.\n" in told and "ROM 2.4" not in told
    assert ch.level == 7 and ch.in_room.vnum == merc.ROOM_VNUM_TEMPLE and not ch.title
    assert d.is_connected(nanny.con_playing)
    _gone(ch)


def test_a_pack_hears_a_wrong_password(new_login, unhooked, discord):
    heard = []

    @hooks.hook(hooks.wrong_password)
    def wrong(name, host):
        heard.append((name, host))

    d = new_login
    for line in _creation("Hookwrong"):
        _type(d, line)
    ch = d.character
    ch.save(force=True)
    comm.close_socket(d)
    _gone(ch)
    again = TelnetClient(_FakeSock(), ("127.0.0.1", 4000))
    comm.init_descriptor(again)
    _type(again, "Hookwrong")
    assert "Wrong password." in _type(again, "nope")
    assert heard == [("Hookwrong", "127.0.0.1")]
