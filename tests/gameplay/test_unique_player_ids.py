"""Wave 2 Task 21: unique player ids.

Stock gives every player character an id. load_char_obj (save.c) sets
`ch->id = get_pc_id()` for a new and a returning character alike, and
fread_char then reads the pfile's `Id` key over it, so a saved character
keeps its id. fwrite_char writes `Id` on every save. get_pc_id (recycle.c)
hands out `current_time`, or one more than the last id when the clock has
not moved on, so no two characters share one.

do_quit (act_comm.c) uses the id once. After the quitter is saved and
extracted, its "toast evil cheating bastards" loop extracts and closes every
descriptor whose character has the quitter's id: a second copy of the same
character, never anyone else.

The port never gave a Pc an id. Every Pc had Living's `id = 0`, and every
pfile saved `id: 0`. So one player's quit (or autoquit) extracted and closed
every other connection without a save, logins still in creation included. A
connection at the password prompt holds a nanny.CharDummy, which has no id
at all, so the loop raised AttributeError there.
"""
import json
import os

import pytest

from rom24 import comm, game_utils, instance, merc, nanny, settings, update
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
def logins(booted_world, monkeypatch):
    """Opens connections at the "Name:" prompt, wired the way the game loop
    wires them. Each one is closed (its character extracted) afterwards."""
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


def _saved(name):
    """The saved player.json for `name`."""
    path = os.path.join(settings.PLAYER_DIR, name[0].lower(), name, "player.json")
    with open(path) as fp:
        return json.load(fp)["__class__/rom24.handler_pc.Pc"]


def _write_saved(name, data):
    path = os.path.join(settings.PLAYER_DIR, name[0].lower(), name, "player.json")
    with open(path, "w") as fp:
        json.dump({"__class__/rom24.handler_pc.Pc": data}, fp)


def _make_saved_player(logins, name):
    """A finished character with a pfile, logged out."""
    d = logins()
    _enter_game(d, name)
    _play(d, "quit")
    assert not d.active
    _saved(name)  # the pfile is there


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


def _at_password_prompt(logins, name):
    """A connection that typed a saved character's name and waits at the
    password prompt."""
    d = logins()
    _type(d, name)
    assert d.is_connected(nanny.con_get_old_password)
    assert isinstance(d.character, nanny.CharDummy)
    return d


def _still_playing(d, ch):
    assert d.active and d in merc.descriptor_list
    assert d.is_connected(nanny.con_playing)
    assert d.character is ch and ch.desc is d
    assert instance.characters[ch.instance_id] is ch
    assert instance.players[ch.instance_id] is ch
    assert ch.instance_id in ch.in_room.inventory


def _untouched(d, state, ch):
    assert d.active and d in merc.descriptor_list
    assert d.is_connected(state)
    assert d.character is ch


def _crowd(logins, prefix):
    """Two players in the game, one connection in character creation (at
    the race prompt) and one at the password prompt of a saved character.
    Returns (quitter's d, the other three (d, state, character))."""
    _make_saved_player(logins, prefix + "pwd")
    d1 = logins()
    _enter_game(d1, prefix + "one")
    d2 = logins()
    _enter_game(d2, prefix + "two")
    d3 = logins()
    for line in _creation(prefix + "new")[:4]:
        _type(d3, line)
    assert d3.is_connected(nanny.con_get_new_race)
    d4 = _at_password_prompt(logins, prefix + "pwd")
    others = [
        (d2, nanny.con_playing, d2.character),
        (d3, nanny.con_get_new_race, d3.character),
        (d4, nanny.con_get_old_password, d4.character),
    ]
    return d1, others


def test_get_pc_id_is_stock(monkeypatch):
    """recycle.c get_pc_id: current_time, or last id + 1 when the clock has
    not passed the last id."""
    monkeypatch.setattr(game_utils, "last_pc_id", 0)
    monkeypatch.setattr(merc, "current_time", 5000)
    assert [game_utils.get_pc_id() for _ in range(3)] == [5000, 5001, 5002]
    merc.current_time = 9000
    assert game_utils.get_pc_id() == 9000
    merc.current_time = 100  # the clock went back
    assert game_utils.get_pc_id() == 9001


def test_get_mob_id_is_stock():
    """recycle.c get_mob_id: ++last_mob_id, an incrementing counter. The
    port returned time.time(), a float that two mobs made in one tick
    could share."""
    first = game_utils.get_mob_id()
    second = game_utils.get_mob_id()
    assert type(first) is int and first > 0
    assert second == first + 1


def test_one_quit_leaves_every_other_connection_alone(logins, discord):
    d1, others = _crowd(logins, "Uqq")
    quitter = d1.character
    assert discord.drain() == []

    out = _play(d1, "quit")

    assert "Alas, all good things must come to an end." in out
    assert not d1.active and d1 not in merc.descriptor_list
    assert quitter.instance_id not in instance.characters
    (d2, _, ch2), (d3, state3, ch3), (d4, state4, dummy) = others
    _still_playing(d2, ch2)
    _untouched(d3, state3, ch3)
    _untouched(d4, state4, dummy)
    assert discord.drain() == []


def test_autoquit_of_one_player_leaves_the_others_alone(logins, monkeypatch, discord):
    d1, others = _crowd(logins, "Uqa")
    quitter = d1.character
    quitter.timer = 31  # past char_update's autoquit limit (timer > 30)
    monkeypatch.setattr(update, "save_number", 0)  # no autosave this tick
    assert discord.drain() == []

    update.char_update()

    assert not d1.active and d1 not in merc.descriptor_list
    assert quitter.instance_id not in instance.characters
    assert _saved("Uqaone")["id"] == quitter.id  # saved on the way out
    (d2, _, ch2), (d3, state3, ch3), (d4, state4, dummy) = others
    _still_playing(d2, ch2)
    _untouched(d3, state3, ch3)
    _untouched(d4, state4, dummy)
    assert discord.drain() == []


def test_quit_still_toasts_a_connection_holding_the_same_id(logins, discord):
    """Stock's loop is for a second copy of the quitter: load_char_obj on
    another connection read the same pfile, so the copy has the same id.
    The port cannot reach that through the nanny (check_playing sends a
    second login of a character to CON_BREAK_CONNECT, and two loads of one
    pfile would share an instance id), so another player is given the
    quitter's id here instead. The loop matches on the id alone."""
    d1 = logins()
    original = _enter_game(d1, "Uqdorig")
    d2 = logins()
    copy = _enter_game(d2, "Uqdcopy")
    d3 = logins()
    bystander = _enter_game(d3, "Uqdother")
    copy.id = original.id
    assert len({original.id, bystander.id}) == 2

    _play(d1, "quit")

    assert not d1.active
    assert not d2.active and d2 not in merc.descriptor_list
    assert copy.instance_id not in instance.characters
    _still_playing(d3, bystander)
    assert discord.drain() == []


def test_two_new_characters_in_the_same_second_get_different_ids(
    logins, monkeypatch, discord
):
    monkeypatch.setattr(merc, "current_time", 1_800_000_000)
    # get_pc_id raises last_pc_id to the patched clock; restore it after.
    monkeypatch.setattr(game_utils, "last_pc_id", 0)
    d1 = logins()
    d2 = logins()
    _type(d1, "Uqsameone")  # load_char_obj makes the new character here
    _type(d2, "Uqsametwo")
    first, second = d1.character, d2.character
    assert d1.is_connected(nanny.con_confirm_new_name)
    assert d2.is_connected(nanny.con_confirm_new_name)

    assert first.id and second.id
    assert first.id != second.id

    for line in _creation("Uqsameone")[1:]:
        _type(d1, line)
    for line in _creation("Uqsametwo")[1:]:
        _type(d2, line)
    assert (d1.character, d2.character) == (first, second)
    assert first.id != second.id
    assert discord.drain() == []


def test_id_survives_save_and_load(logins, discord):
    d = logins()
    first = _enter_game(d, "Uqkeeper").id
    assert first

    _play(d, "quit")
    assert _saved("Uqkeeper")["id"] == first

    d = _log_in(logins, "Uqkeeper")
    assert d.character.id == first
    assert discord.drain() == []


@pytest.mark.parametrize("old_id", ["zero", "missing"])
def test_old_pfile_without_an_id_gets_one_that_sticks(logins, discord, old_id):
    """Every pfile saved before this fix holds `id: 0`. Stock's fread_char
    only overwrites the get_pc_id() value when the pfile has an `Id` key,
    so a pfile without one keeps the fresh id; the port treats 0 the same."""
    name = {"zero": "Uqoldzero", "missing": "Uqoldnone"}[old_id]
    _make_saved_player(logins, name)
    data = _saved(name)
    if old_id == "zero":
        data["id"] = 0
    else:
        del data["id"]
    _write_saved(name, data)

    d = _log_in(logins, name)
    fresh = d.character.id
    assert fresh != 0

    _play(d, "quit")
    assert _saved(name)["id"] == fresh

    d = _log_in(logins, name)
    assert d.character.id == fresh
    assert discord.drain() == []
