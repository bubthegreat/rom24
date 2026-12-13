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
import time

import pytest

from rom24 import auth, ban, comm, const, handler_pc, instance, merc, nanny, settings, update
from rom24.miniboa.telnet import TelnetClient
from rom24.flags import PlrFlag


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


def _held(name):
    """Every Pc named `name` that still holds an instance id, on the char
    list or not. A character still in the nanny is off the char list but
    holds its id until it is freed."""
    return [
        o for o in instance.global_instances.values()
        if isinstance(o, handler_pc.Pc) and o.name == name
    ]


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
        first = d.character
        assert _held("Nlfirst") == [first]
        assert "Ok, what IS it, then?" in _type(d, "n")
        assert _registered("Nlfirst") == ([], [])  # stock free_char
        assert first.instance_id not in instance.global_instances
        assert _held("Nlfirst") == []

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
        assert _held("Nldrop") == []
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

        # update.c 832: this tick is d's autosave turn (descriptor % 30).
        monkeypatch.setattr(update, "save_number", d.fileno % 30 - 1)
        update.char_update()

        path = os.path.join(settings.PLAYER_DIR, "n", "Nlsaved", "player.json")
        with open(path) as fp:
            saved = json.load(fp)
        assert saved["race"] == "elf"
        assert saved["guild"] == "mage"
        assert saved["level"] == 1
        assert saved["id"] == ch.instance_id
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

        # update.c 832: this tick is d's autosave turn (descriptor % 30).
        monkeypatch.setattr(update, "save_number", d.fileno % 30 - 1)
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
        # update.c 832: an autosave tick for d first (descriptor % 30).
        monkeypatch.setattr(update, "save_number", d.fileno % 30 - 1)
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


def test_level_zero_pfile_finishes_creation_after_a_reboot(new_login, discord):
    """Stock do_reboot / do_shutdown save every descriptor's character, one
    still in creation too, so a level 0 pfile can exist. Its next login
    runs CON_READ_MOTD's level 0 block. The port took the outfit weapon from
    the module-level nanny.ch_selections, which is empty after a reboot."""
    d = new_login
    try:
        _create_to(d, "Nlrebooted", "con_pick_weapon")
        d.character.save(logout=True, force=True)  # as do_reboot does
        comm.close_socket(d)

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


def test_packs_are_told_of_a_login(new_login, discord):
    from rom24 import hooks

    told = []

    @hooks.hook(hooks.logged_in)
    def hear(ch):
        told.append((ch, ch.in_room))

    d = new_login
    try:
        _create_to(d, "Nlheard", "con_read_motd")
        assert told == []
        _type(d, "")
        assert told == [(d.character, _school())]
        assert discord.drain() == []
    finally:
        hooks.HOOKS._put(("logged_in", "the engine", "hear"), [])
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
    """Type a command once in the game. Paged text (the newbie help) takes
    every line until it ends, so page through it first."""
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
        # update.c 832: and d's autosave turn (descriptor % 30).
        monkeypatch.setattr(update, "save_number", d.fileno % 30 - 1)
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


# --- Task 20 fix round 1: the rest of stock nanny. ---------------------------


def _enter_game(d, name, **picks):
    """Create `name` on d and enter the game (no pfile is written)."""
    for line in _creation(name, **picks):
        _type(d, line)
    assert d.is_connected(nanny.con_playing)
    while d.showstr_point is not None:  # page through the newbie help
        _type(d, "")
    return d.character


def _closed(d):
    return not d.active and d not in merc.descriptor_list


# Item 1. Stock CON_GET_NAME runs check_reconnect(d, name, FALSE) for every
# name. It walks char_list, so a character already in the game (playing or
# link-dead) is an old player even before it has a pfile, and its password
# is the one to check. The port asked only when a pfile stub existed, so a
# brand-new character could be made a second time under the same name.


def test_unsaved_playing_character_asks_for_the_password(new_login, discord):
    d1 = new_login
    ch = None
    try:
        ch = _enter_game(d1, "Nlunsaved")
        assert _pfiles("Nlunsaved") == {}

        d2 = _connect()
        out = _type(d2, "Nlunsaved")
        assert "Password:" in out
        assert "Did I get that right" not in out
        out = _type(d2, "secret1")
        assert "That character is already playing." in out
        out = _type(d2, "y")

        assert "Reconnecting." in out
        assert _closed(d1)
        assert d2.character is ch and ch.desc is d2
        assert d2.is_connected(nanny.con_playing)
        assert _held("Nlunsaved") == [ch]
        assert _registered("Nlunsaved") == ([ch], [ch.instance_id])
        assert discord.drain() == []
    finally:
        _gone(ch)


def test_link_dead_unsaved_character_reconnects(new_login, discord):
    d = new_login
    ch = None
    try:
        ch = _enter_game(d, "Nlunsavedld")
        comm.close_socket(d)  # the link drops before any save
        assert ch.desc is None and _pfiles("Nlunsavedld") == {}

        d = _connect()
        assert "Password:" in _type(d, "Nlunsavedld")
        out = _type(d, "secret1")

        assert "Reconnecting." in out
        assert d.character is ch and ch.desc is d
        assert d.is_connected(nanny.con_playing)
        assert _held("Nlunsavedld") == [ch]
        assert discord.drain() == []
    finally:
        _gone(ch)


def test_wrong_password_for_an_unsaved_character_frees_the_blank_one(new_login, discord):
    d1 = new_login
    ch = None
    try:
        ch = _enter_game(d1, "Nlunsavedpw")
        d2 = _connect()
        _type(d2, "Nlunsavedpw")
        assert len(_held("Nlunsavedpw")) == 2  # stock load_char_obj's blank one

        assert "Wrong password." in _type(d2, "nottheone")

        assert _closed(d2)
        assert _held("Nlunsavedpw") == [ch]
        assert discord.drain() == []
    finally:
        _gone(ch)


def test_link_dead_mortal_reconnects_during_wizlock(new_login, monkeypatch, discord):
    """Stock checks wizlock only when check_reconnect finds nobody."""
    d = new_login
    ch = None
    try:
        _create_and_quit(d, "Nlwizlocked")
        d = _log_back_in("Nlwizlocked")
        ch = d.character
        comm.close_socket(d)
        monkeypatch.setattr(settings, "WIZLOCK", True)

        d = _connect()
        assert "Password:" in _type(d, "Nlwizlocked")
        out = _type(d, "secret1")

        assert "Reconnecting." in out
        assert d.character is ch and d.is_connected(nanny.con_playing)
        assert discord.drain() == []
    finally:
        _gone(ch)


def test_new_name_is_refused_during_wizlock(new_login, monkeypatch, discord):
    """Stock: wizlock && !IS_IMMORTAL(ch) for the character load_char_obj
    made, a new one included."""
    monkeypatch.setattr(settings, "WIZLOCK", True)
    d = new_login

    out = _type(d, "Nlnewwizlock")

    assert "The game is wizlocked." in out  # stock comm.c 1601-1610
    assert _closed(d)
    assert _held("Nlnewwizlock") == []
    assert discord.drain() == []


def test_new_name_is_refused_at_a_permit_banned_site(new_login, discord):
    """Stock: check_ban(d->host, BAN_PERMIT) && !IS_SET(ch->act, PLR_PERMIT)
    for the character load_char_obj made. A new one never has PLR_PERMIT."""
    ban.ban_list.append(ban.Ban("127.0.0.1", 10, {ban.BAN_PERMIT}))
    d = new_login

    out = _type(d, "Nlpermitban")

    assert "Your site has been banned from this mud." in out
    assert _closed(d)
    assert _held("Nlpermitban") == []
    assert discord.drain() == []


# Item 2. Stock nanny gets each input line once; CON_READ_IMOTD and
# CON_READ_MOTD just ignore it. The port's two states never read the line,
# so it stayed queued and ran again in the next state.


def test_text_typed_at_the_motd_is_not_run_as_a_command(new_login, discord):
    d = new_login
    try:
        _create_to(d, "Nlmotdsay", "con_read_motd")
        start = len(d.sock.sent)
        _type(d, "say hello from the motd")
        assert d.is_connected(nanny.con_playing)

        for _ in range(3):  # later passes of the game loop, no new input
            comm.process_input()
            d.socket_send()  # the output pass: what a line printed goes out

        out = b"".join(d.sock.sent[start:]).decode("cp1252")
        assert not d.cmd_ready
        assert "hello from the motd" not in out
        assert "You say" not in out
        assert discord.drain() == []
    finally:
        _gone(d.character)


def test_immortal_return_at_the_imotd_waits_at_the_motd(new_login, discord):
    d = new_login
    try:
        ch = _enter_game(d, "Nlimmortal")
        ch.level = merc.LEVEL_IMMORTAL
        ch.trust = merc.LEVEL_IMMORTAL
        _play(d, "quit")

        d = _connect()
        _type(d, "Nlimmortal")
        _type(d, "secret1")
        assert d.is_connected(nanny.con_read_imotd)

        _type(d, "")
        comm.process_input()  # the next pass of the game loop, no new input

        assert d.is_connected(nanny.con_read_motd)
        assert not d.cmd_ready
        assert discord.drain() == []
    finally:
        if d.is_connected(nanny.con_playing):
            _gone(d.character)
        else:
            comm.close_socket(d)


# Item 3. Stock check_playing skips a connection still at CON_GET_NAME or
# CON_GET_OLD_PASSWORD: it has typed a name, but has not proved it.


def test_a_connection_at_the_password_prompt_is_not_already_playing(new_login, discord):
    d1 = new_login
    d2 = None
    try:
        _create_and_quit(d1, "Nlpwdwait")
        d1 = _connect()
        _type(d1, "Nlpwdwait")
        assert d1.is_connected(nanny.con_get_old_password)

        d2 = _connect()
        _type(d2, "Nlpwdwait")
        out = _type(d2, "secret1")

        assert "already playing" not in out
        assert d2.is_connected(nanny.con_read_motd)
        assert d1.active and d1.is_connected(nanny.con_get_old_password)
        assert discord.drain() == []
    finally:
        comm.close_socket(d1)
        if d2 is not None:
            comm.close_socket(d2)


# Item 10 (and item 3 for the port's authenticator step, which belongs to
# the password check).


_FROZEN_TIME = 1234567890.0  # any fixed instant; just needs to hold still


def _with_authenticator(d, name, monkeypatch):
    """A saved, logged-out character with the authenticator on, using a real
    secret. Time is frozen (for both this helper and con_get_timecode's own
    time.time() calls) so a caller can compute the TOTP code that will
    verify. Returns ch.auth. (TwoFactorAuth.time_code used to raise
    struct.error on a float time; see the Task 22 brief -- this no longer
    pins verify() to dodge that bug.)"""
    monkeypatch.setattr(time, "time", lambda: _FROZEN_TIME)
    ch = _enter_game(d, name)
    ch.auth = auth.TwoFactorAuth(auth.random_base32_token())
    _play(d, "quit")
    return ch.auth


def test_authenticator_login_is_off_the_char_list_until_the_motd(
    new_login, monkeypatch, discord
):
    d = new_login
    try:
        char_auth = _with_authenticator(d, "Nltwofactor", monkeypatch)
        timecode = char_auth.time_code(_FROZEN_TIME)
        d = _connect()
        _type(d, "Nltwofactor")
        assert "Authenticator code:" in _type(d, "secret1")
        assert d.is_connected(nanny.con_get_timecode)

        # A code from a different 30-second step than any of verify()'s
        # three trials (frozen time -30/0/+30), so it is reliably wrong.
        wrong = char_auth.time_code(_FROZEN_TIME + 60)
        out = _type(d, wrong)
        assert "Wrong timecode." in out
        assert d.is_connected(nanny.con_get_timecode)

        _type(d, timecode)

        assert d.is_connected(nanny.con_read_motd)
        ch = d.character
        assert isinstance(ch, handler_pc.Pc)
        assert _registered("Nltwofactor") == ([], [])
        assert _held("Nltwofactor") == [ch]

        _type(d, "")

        assert d.is_connected(nanny.con_playing)
        assert _registered("Nltwofactor") == ([ch], [ch.instance_id])
        assert discord.drain() == []
    finally:
        if d.is_connected(nanny.con_playing):
            _gone(d.character)
        else:
            comm.close_socket(d)


def test_a_connection_at_the_authenticator_prompt_is_not_already_playing(
    new_login, monkeypatch, discord
):
    d1 = new_login
    d2 = None
    try:
        char_auth = _with_authenticator(d1, "Nltfawait", monkeypatch)
        timecode = char_auth.time_code(_FROZEN_TIME)
        d1 = _connect()
        _type(d1, "Nltfawait")
        _type(d1, "secret1")
        assert d1.is_connected(nanny.con_get_timecode)

        d2 = _connect()
        _type(d2, "Nltfawait")
        _type(d2, "secret1")
        out = _type(d2, timecode)

        assert "already playing" not in out
        assert d2.is_connected(nanny.con_read_motd)
        assert d1.active and d1.is_connected(nanny.con_get_timecode)
        assert discord.drain() == []
    finally:
        comm.close_socket(d1)
        if d2 is not None:
            comm.close_socket(d2)


# Item 4. Stock CON_PICK_WEAPON reads learned[] (0 for a skill never
# learned), lists the weapons learned above 0, and prompts once.


def _creation_mage(name):
    """The lines that reach con_default_choice as an elf mage."""
    return [name, "y", "secret1", "secret1", "elf", "f", "mage", "g"]


def test_picking_an_unlearned_weapon_is_refused_with_one_prompt(new_login, discord):
    d = new_login
    try:
        for line in _creation_mage("Nlmagepick") + ["n"]:  # the default groups
            _type(d, line)
        assert d.is_connected(nanny.con_pick_weapon)
        ch = d.character
        assert ch.learned.get("polearm", 0) == 0  # a mage never learns it

        out = _type(d, "polearm")

        assert "That's not a valid selection. Choices are:" in out
        assert out.count("Your choice?") == 1
        assert d.is_connected(nanny.con_pick_weapon)
        assert discord.drain() == []
    finally:
        comm.close_socket(d)


def test_weapon_choices_list_only_weapons_learned_above_zero(new_login, discord):
    d = new_login
    try:
        _create_to(d, "Nlpickzero", "con_pick_weapon")
        ch = d.character
        assert ch.learned["axe"] > 0  # warrior default
        ch.learned["axe"] = 0

        out = _type(d, "nosuchweapon")

        choices = out.split("Choices are:")[1]
        assert "sword" in choices
        assert "axe" not in choices
        assert out.count("Your choice?") == 1
        assert d.is_connected(nanny.con_pick_weapon)
        assert discord.drain() == []
    finally:
        comm.close_socket(d)


# Item 5. Stock CON_GEN_GROUPS "done" refuses points <= 40 + race points,
# and every other command ends with the "menu choice" help.


def test_customize_done_needs_more_than_forty_points(new_login, discord):
    d = new_login
    try:
        _create_to(d, "Nlfortypts", "con_gen_groups")
        ch = d.character
        race_points = const.pc_race_table[ch.race.name].points
        ch.points = 40 + race_points

        out = _type(d, "done")

        assert "You must take at least %d points" % (40 + race_points) in out
        assert "Choice (add,drop,list,help)?" not in out  # stock breaks out
        assert d.is_connected(nanny.con_gen_groups)

        ch.points = 41 + race_points
        out = _type(d, "done")

        assert "Please pick a weapon" in out
        assert d.is_connected(nanny.con_pick_weapon)
        assert discord.drain() == []
    finally:
        comm.close_socket(d)


def test_customize_shows_the_menu_choice_after_every_command(new_login, discord):
    d = new_login
    try:
        _create_to(d, "Nlmenuhelp", "con_gen_groups")

        out = _type(d, "list")

        assert "Choice (add,drop,list,help)?" in out
        assert d.is_connected(nanny.con_gen_groups)
        assert discord.drain() == []
    finally:
        comm.close_socket(d)


# Item 6. Stock CON_GET_NEW_RACE assigns form and parts and sets no act bit.


def test_race_pick_sets_no_autoexit(new_login, discord):
    d = new_login
    try:
        _create_to(d, "Nlnoautoexit", "con_get_new_sex")

        assert not d.character.act & PlrFlag.AUTOEXIT
        assert discord.drain() == []
    finally:
        comm.close_socket(d)


def test_race_pick_assigns_form_and_parts(new_login, discord):
    d = new_login
    try:
        _create_to(d, "Nlformparts", "con_get_new_race")
        ch = d.character
        elf = const.race_table["elf"]
        ch.form |= 2  # bits the race does not have
        ch.parts |= 2048
        assert ch.form & ~elf.form and ch.parts & ~elf.parts

        _type(d, "elf")

        assert ch.form == elf.form
        assert ch.parts == elf.parts
        assert discord.drain() == []
    finally:
        comm.close_socket(d)


# Item 7. Stock do_reboot / do_shutdown: for every descriptor, save its
# character (save_char_obj skips nothing but NPCs), then close the socket.
# A connection at the port's password prompt holds a nanny.CharDummy, which
# has no pfile loaded yet and no save().


@pytest.mark.parametrize("command", ["reboot", "shutdown"])
def test_reboot_saves_real_characters_and_closes_every_socket(
    new_login, monkeypatch, discord, command
):
    from helpers import make_pc, run

    monkeypatch.setattr(comm, "done", comm.done)
    monkeypatch.setattr(comm, "shutdown_reason", comm.shutdown_reason)
    prefix = "Nl" + command[:4]
    d_name = new_login
    _create_and_quit(d_name, prefix + "pwd")
    d_name = _connect()  # at the "Name:" prompt: no character
    d_pwd = _connect()
    _type(d_pwd, prefix + "pwd")
    assert isinstance(d_pwd.character, nanny.CharDummy)
    d_new = _connect()
    _create_to(d_new, prefix + "new", "con_get_new_sex")
    d_play = _connect()
    player = _enter_game(d_play, prefix + "play")
    imm = make_pc(name=prefix + "imm", level=merc.MAX_LEVEL)
    imm.trust = merc.MAX_LEVEL
    try:
        run(imm, command)

        for d in (d_name, d_pwd, d_new, d_play):
            assert _closed(d)
        assert "player.json" in _pfiles(prefix + "play")
        assert "player.json" in _pfiles(prefix + "new")  # stock saves it too
        assert comm.done
        assert discord.drain() == []
    finally:
        _gone(player)
        _gone(imm)


# Item 8. Stock CON_GET_NAME closes on an empty line and has no limit on
# illegal names; CON_GET_OLD_PASSWORD closes on the first wrong password.


def test_an_empty_name_closes_the_connection(new_login, discord):
    d = new_login

    _type(d, "")

    assert _closed(d)
    assert discord.drain() == []


def test_illegal_names_never_close_the_connection(new_login, discord):
    d = new_login
    try:
        for _ in range(6):
            assert "Illegal name, try another." in _type(d, "x")

        assert d.active and d.is_connected(nanny.con_get_name)
        assert discord.drain() == []
    finally:
        comm.close_socket(d)


def test_one_wrong_password_closes_the_connection(new_login, discord):
    d = new_login
    _create_and_quit(d, "Nlwrongpw")
    d = _connect()
    _type(d, "Nlwrongpw")

    out = _type(d, "nottheone")

    assert "Wrong password." in out
    assert _closed(d)
    assert _held("Nlwrongpw") == []
    assert discord.drain() == []


# --- Task 20 fix round 2. -----------------------------------------------------
#
# Stock CON_GET_OLD_PASSWORD, once check_playing and check_reconnect find
# nobody, enters the game with d->character: the character load_char_obj
# made at CON_GET_NAME. For a name with no pfile that is a blank new one
# (check_reconnect(FALSE) gave it the password). The port loads the pfile
# only after the password, so a name whose character left the game unsaved
# between the name and the password has no pfile to load.


def _purge(name):
    """An immortal purges `name` from the game. Stock do_purge saves a
    player only above level 1, so a new character leaves no pfile."""
    from helpers import make_pc, run

    imm = make_pc(name="Nlpurger", level=merc.MAX_LEVEL)
    imm.trust = merc.MAX_LEVEL
    try:
        run(imm, "purge %s" % name)
    finally:
        _gone(imm)


def test_password_after_an_unsaved_character_left_enters_with_the_blank_one(
    new_login, discord
):
    d1 = new_login
    d2 = None
    try:
        gone = _enter_game(d1, "Nlpurged")
        d2 = _connect()
        _type(d2, "Nlpurged")
        assert d2.is_connected(nanny.con_get_old_password)
        blank = d2.character
        assert isinstance(blank, handler_pc.Pc) and blank is not gone

        _purge("Nlpurged")
        assert _closed(d1) and _pfiles("Nlpurged") == {}

        _type(d2, "secret1")
        assert d2.is_connected(nanny.con_read_motd)
        assert d2.character is blank
        _type(d2, "")

        assert d2.is_connected(nanny.con_playing)
        assert d2.character is blank
        assert blank.level == 1  # CON_READ_MOTD's level 0 block ran
        assert blank.guild.name == "mage"  # stock class 0 (new_char)
        assert _registered("Nlpurged") == ([blank], [blank.instance_id])
        assert _held("Nlpurged") == [blank]
        assert discord.drain() == []
    finally:
        if d2 is not None:
            _gone(d2.character)
            comm.close_socket(d2)


def test_password_after_the_pfile_vanished_goes_back_to_the_name_prompt(
    new_login, discord
):
    d = new_login
    try:
        _create_and_quit(d, "Nlvanished")
        d = _connect()
        _type(d, "Nlvanished")
        assert isinstance(d.character, nanny.CharDummy)
        os.remove(os.path.join(_pfile_dir("Nlvanished"), "player.json"))

        out = _type(d, "secret1")

        assert "Reconnect attempt failed." in out
        assert out.rstrip().endswith("Name:")
        assert d.active and d.is_connected(nanny.con_get_name)
        assert d.character is None
        assert _held("Nlvanished") == []
        assert discord.drain() == []
    finally:
        comm.close_socket(d)


# Final fix wave: a half-made pfile from the pre-Task-20 autosave bug saved
# "_guild": null. Stock fread_char leaves ch->class at new_char's 0 (mage)
# when the pfile has no class, so the port defaults a null guild to mage on
# load. Before, CON_READ_MOTD crashed on ch.guild.name.


# Stock new_descriptor puts each new connection at the FRONT of
# descriptor_list (comm.c: dnew->next = descriptor_list; descriptor_list =
# dnew), so every walk of it - input, output, reboot's saves, who, ... -
# goes newest first.


def test_a_new_connection_goes_to_the_front_of_the_descriptor_list(new_login):
    d1 = new_login
    d2 = _connect()
    d3 = _connect()
    try:
        assert merc.descriptor_list == [d3, d2, d1]
    finally:
        for d in (d1, d2, d3):
            comm.close_socket(d)


def test_reboot_keeps_the_real_character_over_a_blank_one_at_its_password(
    new_login, monkeypatch, discord
):
    """A blank character waits at the password prompt for an unsaved name.
    Reboot saves both under that one name; the real one, on the older
    connection, is saved last, so its pfile is the one that stays."""
    from helpers import make_pc, run

    monkeypatch.setattr(comm, "done", comm.done)
    monkeypatch.setattr(comm, "shutdown_reason", comm.shutdown_reason)
    d1 = new_login
    real = _enter_game(d1, "Nlkeeper", race="dwarf", guild="warrior", weapon="axe")
    d2 = _connect()
    _type(d2, "Nlkeeper")
    assert d2.is_connected(nanny.con_get_old_password)
    assert d2.character is not real
    imm = make_pc(name="Nlrebooter", level=merc.MAX_LEVEL)
    imm.trust = merc.MAX_LEVEL
    try:
        run(imm, "reboot")

        path = os.path.join(_pfile_dir("Nlkeeper"), "player.json")
        with open(path) as fp:
            saved = json.load(fp)
        assert saved["id"] == real.instance_id
        assert saved["level"] == 1
        assert (saved["race"], saved["guild"]) == ("dwarf", "warrior")
        assert discord.drain() == []
    finally:
        _gone(real)
        _gone(imm)


def test_who_lists_the_newest_connection_first(new_login, discord):
    """Stock do_who walks descriptor_list, so it lists newest first."""
    d1 = new_login
    d2 = _connect()
    first = second = None
    try:
        first = _enter_game(d1, "Nlwhoolder")
        second = _enter_game(d2, "Nlwhonewer")

        out = _play(d1, "who")

        listed = [line.split("] ")[1].split()[0] for line in out.splitlines()
                  if line.startswith("[")]
        assert listed == ["Nlwhonewer", "Nlwhoolder"]
        assert discord.drain() == []
    finally:
        _gone(first)
        _gone(second)


# --- Wave 3 Task 4 item 5: legacy_load_char_obj no longer touches disk. -----
# save.legacy_load_char_obj used to build an unchecked path under
# settings.LEGACY_PLAYER_DIR (name + ".json") and open it if it existed --
# the port's last caller of stock save.c's fread_char/fwrite_char ascii pfile
# format. nanny.con_get_name only calls it once handler_pc.Pc.load_stub has
# already found no modern pfile for the name, so that on-disk branch, and
# fread_char/fwrite_char/fread_item/fread_items/fwrite_obj/
# legacy_save_char_obj underneath it, were all dead weight: nothing in this
# port ever writes a LEGACY_PLAYER_DIR/<name>.json file for it to find. They
# are removed; legacy_load_char_obj keeps only the new-character branch.
#
# With no path built from `name` left in the function at all, there is
# nothing left for a `name` to escape a base folder with -- stronger than
# handler_pc.pfile_dir's own escape check, which still has a path to guard.
# Pin that directly: legacy_load_char_obj must return a plain new character
# without ever calling open() or os.path.isfile(), for any name.


def test_legacy_load_char_obj_touches_no_file_for_any_name(booted_world):
    import builtins

    from rom24 import save

    class _FakeDesc:
        character = None

        def send(self, text):
            pass

    calls = []
    real_isfile = os.path.isfile
    real_open = builtins.open

    def _tracking_isfile(path):
        calls.append(("isfile", path))
        return real_isfile(path)

    def _tracking_open(path, *args, **kwargs):
        calls.append(("open", path))
        return real_open(path, *args, **kwargs)

    made = []
    try:
        with pytest.MonkeyPatch.context() as mp:
            mp.setattr(os.path, "isfile", _tracking_isfile)
            mp.setattr("builtins.open", _tracking_open)

            for name in ("Nlescaper", "../../etc/passwd", "../Nlescaper"):
                d = _FakeDesc()
                found, ch = save.legacy_load_char_obj(d, name)
                made.append(ch)

                assert found is False
                assert ch.name == name
                assert ch._guild == "mage"
                assert d.character is ch

        assert calls == [], "legacy_load_char_obj must not touch the filesystem: %r" % calls
    finally:
        from rom24 import comm

        for ch in made:
            comm._free_unplaced_character(ch)


def test_stock_offers_every_class_and_three_alignments(new_login, discord):
    d = new_login
    try:
        out = "".join(_type(d, line) for line in ["Nlstock", "y", "secret1", "secret1", "human", "m"])
        assert "Select a class [mage cleric thief warrior]: " in out
        assert "You may be good, neutral, or evil.\nWhich alignment (G/N/E)? " in _type(d, "warrior")
        assert "That's not a valid alignment.\nWhich alignment (G/N/E)? " in _type(d, "x")
        _type(d, "e")
        assert d.character.alignment == -750
    finally:
        _gone(d.character)


@pytest.mark.parametrize(
    "guild, told, alignment",
    [("warrior", "You may be good or evil.\nWhich alignment (G/E)? ", None), ("thief", "You must be of evil alignment.", -1000)],
)
def test_a_pack_says_which_classes_and_alignments_a_race_has(new_login, discord, guild, told, alignment):
    from rom24 import hooks

    @hooks.hook(hooks.may_choose_class)
    def classes(race, guild):
        return guild.name != "mage"

    @hooks.hook(hooks.alignment_choices)
    def alignments(race, guild):
        return {"g": 1000, "e": -1000} if guild.name == "warrior" else {"e": -1000}

    d = new_login
    try:
        out = "".join(_type(d, line) for line in ["Nlpicky", "y", "secret1", "secret1", "human", "m"])
        assert "Select a class [cleric thief warrior]: " in out
        assert "That's not a class." in _type(d, "mage")
        out = _type(d, guild)
        assert told in out
        if alignment is None:
            assert "That's not a valid alignment.\nWhich alignment (G/E)? " in _type(d, "n")
            out = _type(d, "g")
            alignment = 1000
        assert "Customize (Y/N)?" in out and d.character.alignment == alignment
    finally:
        for name in ("may_choose_class", "alignment_choices"):
            hooks.HOOKS._put((name,), [])
        _gone(d.character)
