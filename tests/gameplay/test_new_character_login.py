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

Task 20: stock puts a character on char_list only in CON_READ_MOTD, so no
update loop, autosave or autoquit reaches it in any earlier nanny state. The
port registered it as soon as it was loaded, so an autosave tick wrote a
half-made level 0 pfile that kept the name taken. Creation picks lived in
one module-level dict (and the illegal-name count in one module-level
number), shared by every connection.
"""
import json
import os

import pytest

from rom24 import comm, const, instance, merc, nanny, settings, update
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


# --- Task 20: the creation flow, as stock runs it. ---------------------------
#
# Stock load_char_obj (CON_GET_NAME) makes the character but does not put it
# on char_list. CON_READ_MOTD does that (comm.c: ch->next = char_list;
# char_list = ch), right before CON_PLAYING. Every update loop (char_update
# with its autosave and autoquit, weather_update, ...) walks char_list, so
# stock never ticks or saves a character still in a nanny state.

# Each nanny state a new character passes through, in order, with the
# number of _creation() lines that reach it from the "Name:" prompt.
_CREATION_STEPS = {
    "con_confirm_new_name": 1,
    "con_get_new_password": 2,
    "con_confirm_new_password": 3,
    "con_get_new_race": 4,
    "con_get_new_sex": 5,
    "con_get_new_class": 6,
    "con_get_alignment": 7,
    "con_default_choice": 8,
    "con_pick_weapon": 9,
    "con_read_motd": 10,
}
_CREATION_STATES = list(_CREATION_STEPS) + ["con_gen_groups"]


def _connect():
    """Another descriptor at the "Name:" prompt (new_login set up the list)."""
    d = TelnetClient(_FakeSock(), ("127.0.0.1", 4000))
    comm.init_descriptor(d)
    d.send_buffer = ""  # drop the greeting
    return d


def _create_to(d, name, state):
    """Type the creation lines that leave d in nanny `state`."""
    if state == "con_gen_groups":
        lines = _creation(name)[:8] + ["y"]  # customize
    else:
        lines = _creation(name)[: _CREATION_STEPS[state]]
    for line in lines:
        _type(d, line)
    assert d.is_connected(getattr(nanny, state))


def _name(prefix, state):
    """A unique, legal (letters only) character name for this state."""
    return prefix + "abcdefghijk"[_CREATION_STATES.index(state)]


def _pfile_dir(name):
    return os.path.join(settings.PLAYER_DIR, name[0].lower(), name.capitalize())


def _pfiles(name):
    """{file name: bytes} for every file saved under `name`."""
    found = {}
    for root, _dirs, files in os.walk(_pfile_dir(name)):
        for fname in files:
            path = os.path.join(root, fname)
            with open(path, "rb") as fp:
                found[os.path.relpath(path, _pfile_dir(name))] = fp.read()
    return found


@pytest.mark.parametrize("state", _CREATION_STATES)
def test_autosave_tick_during_creation_writes_no_pfile(
    new_login, monkeypatch, discord, state
):
    d = new_login
    name = _name("Nlautosave", state)
    try:
        _create_to(d, name, state)
        ch = d.character
        ch.timer = 0

        monkeypatch.setattr(update, "save_number", 27)  # this tick autosaves
        update.char_update()

        assert _pfiles(name) == {}
        assert ch.timer == 0  # char_update never walked the character
        assert d.is_connected(getattr(nanny, state))
        assert discord.drain() == []
    finally:
        comm.close_socket(d)


@pytest.mark.parametrize("state", _CREATION_STATES)
def test_autoquit_tick_during_creation_leaves_the_login_alone(
    new_login, discord, state
):
    d = new_login
    name = _name("Nlautoquit", state)
    try:
        _create_to(d, name, state)
        ch = d.character
        ch.timer = 31  # past char_update's autoquit limit (timer > 30)

        update.char_update()

        assert d.active and d in merc.descriptor_list
        assert d.character is ch
        assert d.is_connected(getattr(nanny, state))
        assert ch.timer == 31
        assert _pfiles(name) == {}
        assert discord.drain() == []
    finally:
        comm.close_socket(d)


@pytest.mark.parametrize("state", _CREATION_STATES)
def test_drop_during_creation_leaves_no_pfile_and_no_character(
    new_login, monkeypatch, discord, state
):
    """The name must stay free: stock writes nothing for an abandoned
    creation, and close_socket frees the character (free_char)."""
    d = new_login
    name = _name("Nldropped", state)
    try:
        _create_to(d, name, state)
        ch = d.character
        monkeypatch.setattr(update, "save_number", 27)  # an autosave tick first
        update.char_update()

        comm.close_socket(d)  # the socket drops

        assert _pfiles(name) == {}
        assert _registered(name) == ([], [])
        assert ch.instance_id not in instance.global_instances
        assert d.character is None
        assert discord.drain() == []
    finally:
        comm.close_socket(d)


def test_two_concurrent_creations_keep_their_own_picks(new_login, discord):
    d1 = new_login
    d2 = _connect()
    lines1 = ["Nlalpha", "y", "secret1", "secret1", "elf", "f", "mage", "g", "n", "dagger", ""]
    lines2 = ["Nlbeta", "y", "secret2", "secret2", "dwarf", "m", "warrior", "e", "n", "axe", ""]
    try:
        for line1, line2 in zip(lines1, lines2):
            _type(d1, line1)
            _type(d2, line2)

        assert discord.drain() == []
        ch1, ch2 = d1.character, d2.character
        assert d1.is_connected(nanny.con_playing)
        assert d2.is_connected(nanny.con_playing)

        assert (ch1.race.name, ch1.guild.name) == ("elf", "mage")
        assert (ch1.sex, ch1.alignment) == (merc.SEX_FEMALE, 750)
        assert ch1.learned["dagger"] == 40
        assert ch1.slots.main_hand.vnum == const.weapon_table["dagger"].vnum

        assert (ch2.race.name, ch2.guild.name) == ("dwarf", "warrior")
        assert (ch2.sex, ch2.alignment) == (merc.SEX_MALE, -750)
        assert ch2.learned["axe"] == 40
        assert ch2.slots.main_hand.vnum == const.weapon_table["axe"].vnum
    finally:
        _gone(d1.character)
        _gone(d2.character)


def test_illegal_names_count_per_connection(new_login, discord):
    """The port closes a connection after its fourth illegal name. The
    count was one module-level number, so other connections' typos
    used up this connection's tries."""
    d1 = new_login
    d2 = _connect()
    try:
        for _ in range(3):
            assert "Illegal name, try another." in _type(d1, "x")
        assert d1.active

        assert "Illegal name, try another." in _type(d2, "x")
        assert d2.active and d2 in merc.descriptor_list

        out = _type(d1, "x")  # d1's fourth
        assert "Please come back when you think of a name." in out
        assert not d1.active
        assert discord.drain() == []
    finally:
        comm.close_socket(d1)
        comm.close_socket(d2)


def test_level_zero_pfile_finishes_creation_after_a_reboot(new_login, monkeypatch, discord):
    """Stock do_reboot / do_shutdown save every descriptor's character, one
    still in creation too, so a level 0 pfile can exist. Its next login
    runs CON_READ_MOTD's level 0 block. The port took the outfit weapon from
    the module-level nanny.ch_selections, which is empty after a reboot."""
    d = new_login
    try:
        _create_to(d, "Nlrebooted", "con_pick_weapon")
        d.character.save(logout=True, force=True)  # as do_reboot does
        comm.close_socket(d)
        # A fresh process: no creation has run since boot.
        monkeypatch.setattr(nanny, "ch_selections", {}, raising=False)

        d = _connect()
        _type(d, "Nlrebooted")
        _type(d, "secret1")
        assert d.is_connected(nanny.con_read_motd)
        _type(d, "")

        assert discord.drain() == []
        ch = d.character
        assert d.is_connected(nanny.con_playing)
        assert ch.level == 1
        assert ch.in_room is _school()
        assert ch.slots.main_hand is not None  # outfit ran
    finally:
        _gone(d.character)


def test_completed_creation_joins_the_char_list_at_the_motd(new_login, discord):
    d = new_login
    try:
        _create_to(d, "Nljoiner", "con_read_motd")
        ch = d.character
        assert _registered("Nljoiner") == ([], [])
        assert ch.instance_id not in instance.characters

        _type(d, "")

        assert discord.drain() == []
        assert d.is_connected(nanny.con_playing)
        assert _registered("Nljoiner") == ([ch], [ch.instance_id])
        assert instance.characters[ch.instance_id] is ch
    finally:
        _gone(d.character)


def _play(d, line):
    """Type a command once in the game. con_read_motd never reads its line,
    so the Return typed there is still queued; and paged text (the newbie
    help) takes every line until it ends. Clear both first."""
    while d.cmd_ready:
        comm.process_input()
    while d.showstr_point is not None:
        _type(d, "")
    return _type(d, line)


def _create_and_quit(d, name):
    """A finished character with a pfile, logged out (stock save_char_obj
    at quit)."""
    for line in _creation(name):
        _type(d, line)
    assert d.is_connected(nanny.con_playing)
    _play(d, "quit")
    assert _registered(name) == ([], [])
    assert "player.json" in _pfiles(name)


def _log_back_in(name):
    """A new connection that logs `name` back in and enters the game."""
    d = _connect()
    _type(d, name)
    _type(d, "secret1")
    assert d.is_connected(nanny.con_read_motd)
    _type(d, "")
    assert d.is_connected(nanny.con_playing)
    return d


def test_returning_player_is_off_the_char_list_until_the_motd(
    new_login, monkeypatch, discord
):
    d = new_login
    try:
        _create_and_quit(d, "Nlreturner")
        saved = _pfiles("Nlreturner")

        d = _connect()
        _type(d, "Nlreturner")
        _type(d, "secret1")
        assert d.is_connected(nanny.con_read_motd)
        ch = d.character
        assert _registered("Nlreturner") == ([], [])

        ch.timer = 31  # past the autoquit limit
        monkeypatch.setattr(update, "save_number", 27)  # and an autosave tick
        update.char_update()

        assert _pfiles("Nlreturner") == saved
        assert ch.timer == 31
        assert d.active and d.is_connected(nanny.con_read_motd)

        _type(d, "")

        assert discord.drain() == []
        assert d.is_connected(nanny.con_playing)
        assert _registered("Nlreturner") == ([ch], [ch.instance_id])
        assert ch.in_room is _school()
        assert _school().inventory.count(ch.instance_id) == 1
    finally:
        if d.is_connected(nanny.con_playing):
            _gone(d.character)
        else:
            comm.close_socket(d)  # frees a character still in the nanny


def test_returning_player_dropped_at_the_motd_leaves_nothing_behind(new_login, discord):
    d = new_login
    try:
        _create_and_quit(d, "Nlmotddrop")
        d = _connect()
        _type(d, "Nlmotddrop")
        _type(d, "secret1")
        assert d.is_connected(nanny.con_read_motd)
        ch = d.character
        carried = list(ch.inventory)
        assert carried  # the outfit and the map

        comm.close_socket(d)

        assert _registered("Nlmotddrop") == ([], [])
        assert ch.instance_id not in instance.global_instances
        assert not [i for i in carried if i in instance.items]
        assert discord.drain() == []
    finally:
        comm.close_socket(d)


def test_link_dead_player_reconnects_to_the_same_character(new_login, discord):
    d = new_login
    try:
        _create_and_quit(d, "Nllinkdead")
        d = _log_back_in("Nllinkdead")
        ch = d.character
        comm.close_socket(d)  # the link drops while playing
        assert ch.desc is None
        assert _registered("Nllinkdead") == ([ch], [ch.instance_id])

        d = _connect()
        _type(d, "Nllinkdead")
        out = _type(d, "secret1")

        assert "Reconnecting." in out
        assert d.character is ch and ch.desc is d
        assert d.is_connected(nanny.con_playing)
        assert _registered("Nllinkdead") == ([ch], [ch.instance_id])
        assert discord.drain() == []
    finally:
        _gone(d.character)


def test_second_login_while_playing_takes_the_character_over(new_login, discord):
    d1 = new_login
    ch = None
    try:
        _create_and_quit(d1, "Nltakeover")
        d1 = _log_back_in("Nltakeover")
        ch = d1.character

        d2 = _connect()
        _type(d2, "Nltakeover")
        out = _type(d2, "secret1")
        assert "That character is already playing." in out
        assert d2.is_connected(nanny.con_break_connect)

        out = _type(d2, "y")

        assert "Reconnecting." in out
        assert not d1.active
        assert d2.character is ch and ch.desc is d2
        assert d2.is_connected(nanny.con_playing)
        assert _registered("Nltakeover") == ([ch], [ch.instance_id])
        assert discord.drain() == []
    finally:
        _gone(ch)
