"""The login's hooks (rom24.hooks): name_denied, tell_login,
tell_reconnect, tell_link_lost, unread_before_room and entering. With no pack, a login is
stock's (comm.c nanny); a pack's answers change only what they say."""
import pytest
from test_diff_creation import PASSWORD, _to
from test_new_character_login import (  # noqa: F401 (new_login is a fixture)
    _connect,
    _creation,
    _gone,
    _type,
    new_login,
)

from rom24 import comm, handler_game, instance, merc, nanny, registry
from rom24.flags import WizFlag


@pytest.fixture
def pack(booted_world, tmp_path):
    """pack(text): load a pack file with `told`, a list."""
    sources = []

    def load(text, source="a/login.py"):
        path = tmp_path / source.replace("/", "_")
        path.write_text("from rom24 import api\ntold = []\n" + text)
        registry.load(str(path), source)
        sources.append(source)
        import sys

        return sys.modules[registry._module_name(source)].told

    yield load
    registry.change([], gone=sources)


def _enter(d, name):
    """Name, password, and a Return for each page until it plays."""
    out = _to(d, [name, PASSWORD])
    while not d.is_connected(nanny.con_playing):
        out += _type(d, "")
    return out


@pytest.fixture
def heard(monkeypatch):
    told = []
    real = handler_game.wiznet

    def spy(text, ch, obj, flag, flag_skip, min_level):
        told.append((text, flag, min_level))
        return real(text, ch, obj, flag, flag_skip, min_level)

    monkeypatch.setattr(handler_game, "wiznet", spy)
    return told


def test_stocks_words_at_a_reconnect(new_login, heard, discord):
    """Stock comm.c check_reconnect 2264-2269."""
    d = new_login
    _to(d, _creation("Relinker"))
    ch = d.character
    comm.close_socket(d)
    heard.clear()
    d = _connect()
    try:
        out = _to(d, ["Relinker", PASSWORD])
        assert "Reconnecting. Type replay to see missed tells.\n" in out
        assert heard == [("$N groks the fullness of $S link.", WizFlag.LINKS, 0)]
        assert discord.drain() == []
    finally:
        _gone(ch)


def test_a_pack_has_its_words_at_a_login_and_a_reconnect(new_login, heard, pack, discord):
    told = pack(
        "@api.hook(api.hooks.tell_login)\n"
        "def login(ch, d):\n"
        "    told.append(('login', ch.name, d.host))\n"
        "    return True\n"
        "@api.hook(api.hooks.tell_reconnect)\n"
        "def relink(ch, d):\n"
        "    told.append(('relink', ch.name, d.host))\n"
        "    return True\n"
    )
    d = new_login
    _to(d, _creation("Packwords"))
    _type(d, "quit")
    d = _connect()
    heard.clear()
    _enter(d, "Packwords")
    ch = d.character
    comm.close_socket(d)
    d = _connect()
    try:
        _to(d, ["Packwords", PASSWORD])
        assert told == [("login", "Packwords", "127.0.0.1"), ("relink", "Packwords", "127.0.0.1")]
        assert not [text for text, _flag, _level in heard if "groks" in text or "has connected" in text]
        assert discord.drain() == []
    finally:
        _gone(ch)


def test_stocks_words_at_a_lost_link(new_login, heard, monkeypatch, discord):
    """Stock comm.c close_socket 990-994: "$n has lost $s link." to the
    room, and "Net death has claimed $N." to wiznet's links, at any trust."""
    acted = []
    real = handler_game.act

    def spy(text, ch, *rest, **more):
        acted.append((text, ch))
        return real(text, ch, *rest, **more)

    monkeypatch.setattr(handler_game, "act", spy)
    d = new_login
    _to(d, _creation("Linkloser"))
    ch = d.character
    heard.clear()
    acted.clear()
    try:
        comm.close_socket(d)
        assert ch.desc is None
        assert acted == [("$n has lost $s link.", ch)]
        assert heard == [("Net death has claimed $N.", WizFlag.LINKS, 0)]
        assert discord.drain() == []
    finally:
        _gone(ch)


def test_a_pack_has_its_words_at_a_lost_link(new_login, heard, pack, discord):
    told = pack(
        "@api.hook(api.hooks.tell_link_lost)\n"
        "def lost(ch, d):\n"
        "    told.append((ch.name, ch.desc, d.host))\n"
        "    return True\n"
    )
    d = new_login
    _to(d, _creation("Packlinker"))
    ch = d.character
    heard.clear()
    try:
        comm.close_socket(d)
        assert told == [("Packlinker", None, "127.0.0.1")]
        assert not [text for text, _flag, _level in heard if "Net death" in text]
        assert discord.drain() == []
    finally:
        _gone(ch)


def test_a_pack_may_deny_a_name(new_login, pack, discord):
    pack(
        "@api.hook(api.hooks.name_denied)\n"
        "def denied(name):\n"
        "    return True if name == 'Denyme' else None\n"
    )
    d = new_login
    assert _type(d, "Denyme").endswith("You are denied access.\n")
    assert discord.drain() == []


def test_unread_notes_and_entering_may_come_before_the_room(new_login, pack, discord):
    """Stock tells the unread notes at the end (comm.c 2085); a pack may
    tell them before the room, and hear `entering` there."""
    told = pack(
        "@api.hook(api.hooks.unread_before_room)\n"
        "def first(ch):\n"
        "    return True\n"
        "@api.hook(api.hooks.entering)\n"
        "def entering(ch):\n"
        "    told.append(ch.in_room)\n"
        "    ch.send('ENTERING\\n')\n"
    )
    d = new_login
    try:
        out = _to(d, _creation("Notesfirst"))
        school = instance.rooms[instance.instances_by_room[merc.ROOM_VNUM_SCHOOL][0]].name
        assert told == [None]
        assert out.count("You have no unread notes.") == 1
        assert out.index("You have no unread notes.") < out.index("ENTERING") < out.index(school)
        assert discord.drain() == []
    finally:
        _gone(d.character)
