"""Parity wave 5, Task 11 (the ``connections`` sweep).

``sockets`` and a connection at the password prompt. Stock act_wiz.c
do_sockets (4045-4080) lists a descriptor only when

    d->character != NULL && can_see( ch, d->character ) && <name filter>

Stock's d->character at the password prompt is the character
load_char_obj read from the pfile at CON_GET_NAME (comm.c 1581). So
can_see (handler.c 2440-2488) runs on the saved character: a dark room
hides it from an imp without holylight, a saved AFF_INVISIBLE hides it
without detect invis, and a saved AFF_SNEAK draws number_percent (2478).

The port loads the pfile only after the password: d.character is a
nanny.CharDummy there, and do_sockets skipped can_see for it. The sweep
showed it: the port listed such a connection in a dark room, and drew no
sneak roll (an RNG TRACE hunk).
"""
import gc
import json
import os

import pytest
from helpers import make_pc, run
from test_new_character_login import (  # noqa: F401 (new_login is a fixture)
    _connect,
    _creation,
    _pfile_dir,
    _play,
    _type,
    new_login,
)

from rom24 import comm, game_utils, instance, merc, nanny
from rom24.flags import ActFlag, AffectFlag, PlrFlag

DARK_ROOM = 3129  # midgaard.are "On the Concourse": ROOM_DARK, a city street
LIT_ROOM = merc.ROOM_VNUM_TEMPLE


def _saved_then_waiting(d, name, change=None):
    """Create ``name``, let ``change(ch)`` alter the playing character,
    quit (the pfile saves it), then wait at the password prompt on a new
    connection."""
    for line in _creation(name):
        _type(d, line)
    assert d.is_connected(nanny.con_playing)
    if change is not None:
        change(d.character)
    _play(d, "quit")
    waiting = _connect()
    _type(waiting, name)
    assert waiting.is_connected(nanny.con_get_old_password)
    assert isinstance(waiting.character, nanny.CharDummy)
    return waiting


def _imp(name, room):
    imp = make_pc(name=name, level=merc.MAX_LEVEL, room_vnum=room)
    imp.trust = merc.MAX_LEVEL
    return imp


class _Rolls:
    """number_percent, scripted, counting its calls."""

    def __init__(self, value):
        self.value = value
        self.calls = 0

    def __call__(self):
        self.calls += 1
        return self.value


def test_sockets_in_a_dark_room_hides_a_connection_at_the_password_prompt(new_login, discord):
    """handler.c can_see 2460-2461: in a dark room, an imp without
    holylight sees no one but itself. Holylight (2453-2455) sees all."""
    waiting = _saved_then_waiting(new_login, "Cxdark")
    imp = _imp("Cxdarkimp", DARK_ROOM)
    try:
        assert imp.in_room.is_dark()
        out = run(imp, "sockets")
        assert "Cxdark@" not in out, out
        assert "No one by that name is connected." in out

        imp.act |= PlrFlag.HOLYLIGHT
        out = run(imp, "sockets")
        assert "[  1  2] Cxdark@" in out, out
        assert discord.drain() == []
    finally:
        comm.close_socket(waiting)
        imp.extract(True)


def test_sockets_hides_a_character_saved_invisible_until_detect_invis(new_login, discord):
    """handler.c can_see 2463-2465: the saved AFF_INVISIBLE (save.c
    fwrite_char "AfBy") hides the waiting character from an imp without
    AFF_DETECT_INVIS."""

    def hide(ch):
        ch.affected_by |= AffectFlag.INVISIBLE

    waiting = _saved_then_waiting(new_login, "Cxinvis", hide)
    imp = _imp("Cxinvisimp", LIT_ROOM)
    try:
        out = run(imp, "sockets")
        assert "Cxinvis@" not in out, out

        imp.affected_by |= AffectFlag.DETECT_INVIS
        out = run(imp, "sockets cxinvis")
        assert "[  1  2] Cxinvis@" in out, out
        assert "1 user" in out
        assert discord.drain() == []
    finally:
        comm.close_socket(waiting)
        imp.extract(True)


def _sneaker(ch):
    """A level-30 warrior with sneak at 100, saved sneaking."""
    ch.level = 30
    ch.learned["sneak"] = 100
    ch.affected_by |= AffectFlag.SNEAK


def test_sockets_rolls_the_sneak_check_on_a_character_saved_sneaking(new_login, monkeypatch, discord):
    """handler.c can_see 2468-2480: one number_percent for the saved
    sneaker, before the name filter (do_sockets 4059-4061), on every
    sockets. chance = 100 + dex * 3/2 - int * 2 - (60 - 30 * 3/2) is well
    above 1 and below 99, so a roll of 1 hides it and 99 shows it."""
    waiting = _saved_then_waiting(new_login, "Cxsneak", _sneaker)
    imp = _imp("Cxsneakimp", LIT_ROOM)
    try:
        low = _Rolls(1)
        monkeypatch.setattr(game_utils, "number_percent", low)
        out = run(imp, "sockets nobody")
        assert low.calls == 1, "the roll comes before the name filter"
        out = run(imp, "sockets")
        assert low.calls == 2
        assert "Cxsneak@" not in out, out

        high = _Rolls(99)
        monkeypatch.setattr(game_utils, "number_percent", high)
        out = run(imp, "sockets")
        assert high.calls == 1
        assert "[  1  2] Cxsneak@" in out, out

        imp.affected_by |= AffectFlag.DETECT_HIDDEN
        out = run(imp, "sockets")
        assert high.calls == 1, "detect hidden: no roll"
        assert "[  1  2] Cxsneak@" in out, out
        assert discord.drain() == []
    finally:
        comm.close_socket(waiting)
        imp.extract(True)


def test_the_saved_character_sockets_reads_is_on_no_list_and_holds_nothing(new_login, discord):
    """The port's stand-in for stock's loaded character is read from the
    pfile for can_see alone: no character, player or object registry
    gains an entry, and the next sockets reads it again from the cache."""
    waiting = _saved_then_waiting(new_login, "Cxquiet")
    imp = _imp("Cxquietimp", LIT_ROOM)
    try:
        before = (set(instance.characters), set(instance.players), set(instance.items), set(instance.global_instances))
        out = run(imp, "sockets")
        assert "[  1  2] Cxquiet@" in out, out
        after = (set(instance.characters), set(instance.players), set(instance.items), set(instance.global_instances))
        assert after == before
        view = waiting.character.pfile_view()
        assert view is waiting.character.pfile_view()
        assert view.name == "Cxquiet" and view.level == 1
        assert discord.drain() == []
    finally:
        comm.close_socket(waiting)
        imp.extract(True)


def test_sockets_reads_the_saved_wizinvis_and_incog_levels(new_login, discord):
    """handler.c can_see 2446-2451: get_trust(ch) < victim->invis_level
    hides the waiting character; so does incog_level, unless the viewer
    stands in the room the pfile saved (fread_char "Room", save.c
    1036-1043, sets in_room though no room lists the character)."""

    def wizinvis(ch):
        ch.invis_level = 59

    def incog(ch):
        ch.incog_level = 59

    hidden = _saved_then_waiting(new_login, "Cxwizinvis", wizinvis)
    masked = _saved_then_waiting(_connect(), "Cxincog", incog)
    low = make_pc(name="Cxlowimm", level=58, room_vnum=LIT_ROOM)
    low.trust = 58
    high = _imp("Cxhighimm", LIT_ROOM)
    try:
        out = run(low, "sockets")
        assert "Cxwizinvis@" not in out and "Cxincog@" not in out, out
        out = run(high, "sockets")
        assert "Cxwizinvis@" in out and "Cxincog@" in out, out

        # The incognito one saved in the mud school's entrance, where it quit.
        low.in_room.get(low)
        school = instance.rooms[instance.instances_by_room[merc.ROOM_VNUM_SCHOOL][0]]
        school.put(low)
        out = run(low, "sockets")
        assert "Cxincog@" in out, out
        assert "Cxwizinvis@" not in out, out
        assert discord.drain() == []
    finally:
        comm.close_socket(hidden)
        comm.close_socket(masked)
        low.extract(True)
        high.extract(True)


def test_a_view_of_a_character_playing_elsewhere_leaves_it_registered(new_login, discord):
    """A second connection for a playing character waits at the password
    prompt with a CharDummy (check_reconnect hands the password over).
    Its view reads the same pfile; dropping it, view and all, must not
    unregister the playing character (Pc.__del__ unregisters by id)."""
    d = new_login
    for line in _creation("Cxtwice"):
        _type(d, line)
    _play(d, "save")
    playing = d.character
    second = _connect()
    _type(second, "Cxtwice")
    assert isinstance(second.character, nanny.CharDummy)
    imp = _imp("Cxtwiceimp", LIT_ROOM)
    try:
        out = run(imp, "sockets cxtwice")
        assert "2 users" in out, out
        comm.close_socket(second)
        del second
        gc.collect()
        assert instance.players.get(playing.instance_id) is playing
        assert instance.characters.get(playing.instance_id) is playing
        assert discord.drain() == []
    finally:
        _play(d, "quit")
        imp.extract(True)


def test_sockets_hides_a_character_saved_hidden_until_detect_hidden(new_login, discord):
    """handler.c can_see 2482-2485: the saved AFF_HIDE bit hides the
    waiting character from an imp without AFF_DETECT_HIDDEN (no roll).
    Typing `quit` would clear the bit first (interp.c interpret: "No
    hiding."), so the character quits the way autoquit makes it quit
    (update.c 833-834: do_function(ch, &do_quit, "")), which keeps it."""
    d = new_login
    for line in _creation("Cxhide"):
        _type(d, line)
    ch = d.character
    ch.affected_by |= AffectFlag.HIDE
    ch.do_quit("")
    waiting = _connect()
    _type(waiting, "Cxhide")
    assert isinstance(waiting.character, nanny.CharDummy)
    imp = _imp("Cxhideimp", LIT_ROOM)
    try:
        out = run(imp, "sockets")
        assert "Cxhide@" not in out, out
        imp.affected_by |= AffectFlag.DETECT_HIDDEN
        out = run(imp, "sockets")
        assert "[  1  2] Cxhide@" in out, out
        assert discord.drain() == []
    finally:
        comm.close_socket(waiting)
        imp.extract(True)


# --- fix round 1: a pfile sockets cannot read --------------------------------
#
# `sockets` runs on the live server. A pfile the view cannot read (or that
# names a race or class can_see cannot use) must not break the listing:
# the connection is listed as it was before the view existed, the other
# connections are listed as usual, and nothing reaches Discord.


def _player_json(name):
    return os.path.join(_pfile_dir(name), "player.json")


def _edit_pfile(name, change):
    path = _player_json(name)
    with open(path) as fp:
        raw = json.load(fp)
    (fields,) = raw.values()
    change(fields)
    with open(path, "w") as fp:
        json.dump(raw, fp)


def _sneaking(ch):
    ch.affected_by |= AffectFlag.SNEAK


def test_a_deeply_nested_pfile_leaves_sockets_listing(new_login, discord):
    """json.load raises RecursionError on a file nested this deep (the
    boot walk guards login.json the same way, db.py). sockets lists the
    waiting connection as before and the others as usual."""
    broken = _saved_then_waiting(new_login, "Cxdeep")
    with open(_player_json("Cxdeep"), "w") as fp:
        fp.write("[" * 100000 + "]" * 100000)
    fine = _saved_then_waiting(_connect(), "Cxshallow")
    imp = _imp("Cxdeepimp", LIT_ROOM)
    try:
        out = run(imp, "sockets")
        assert "[  1  2] Cxdeep@" in out, out
        assert "[  1  2] Cxshallow@" in out, out
        assert discord.drain() == []
    finally:
        comm.close_socket(broken)
        comm.close_socket(fine)
        imp.extract(True)


@pytest.mark.parametrize(
    "field, value",
    [("_guild", "bard"), ("_race", "dragon"), ("_race", "nosuchrace"), ("level", "ten"), ("perm_stat", [13])],
    ids=["unknown class", "an npc race", "unknown race", "level not a number", "too few stats"],
)
def test_a_pfile_with_a_field_can_see_cannot_use_leaves_sockets_listing(new_login, discord, field, value):
    """A view whose class is not in guild_table (guild None) or whose race
    has no pc_race_table entry would raise in get_skill or stat, inside
    can_see's sneak branch (handler.c 2468-2480), where no guard catches
    it. The view refuses such a pfile, and the connection is listed."""
    broken = _saved_then_waiting(new_login, "Cxbadfield", _sneaking)
    _edit_pfile("Cxbadfield", lambda fields: fields.__setitem__(field, value))
    fine = _saved_then_waiting(_connect(), "Cxgoodfield")
    imp = _imp("Cxbadfieldimp", LIT_ROOM)
    try:
        out = run(imp, "sockets")
        assert "[  1  2] Cxbadfield@" in out, out
        assert "[  1  2] Cxgoodfield@" in out, out
        assert broken.character.pfile_view() is None
        assert discord.drain() == []
    finally:
        comm.close_socket(broken)
        comm.close_socket(fine)
        imp.extract(True)


def test_a_pfile_whose_act_holds_the_npc_bit_has_no_view(new_login, discord, caplog):
    """Stock never writes an NPC to a pfile: save_char_obj returns at once
    for one (save.c 111-112). A hand-edited act with ACT_IS_NPC would make
    the view's is_npc() true, and get_skill would take its mobile branch
    (handler.c 367-377) inside can_see's sneak roll. The view refuses
    such a pfile (wave-6 backlog Robustness 5), and the connection is
    listed as for any pfile the view cannot read."""

    def npc_bit(fields):
        ((_key, act),) = fields["act"].items()
        act["bits"] |= ActFlag.NPC

    broken = _saved_then_waiting(new_login, "Cxnpcbit", _sneaking)
    _edit_pfile("Cxnpcbit", npc_bit)
    imp = _imp("Cxnpcbitimp", LIT_ROOM)
    try:
        caplog.clear()
        assert nanny.PfileView.read("Cxnpcbit") is None
        assert "Could not read the pfile of Cxnpcbit" in caplog.text
        out = run(imp, "sockets")
        assert "[  1  2] Cxnpcbit@" in out, out
        assert broken.character.pfile_view() is None
        assert discord.drain() == []
    finally:
        comm.close_socket(broken)
        imp.extract(True)


def test_a_bad_name_is_handled_like_an_unreadable_pfile(new_login, discord, caplog):
    """handler_pc.pfile_dir raises ValueError for a name that would leave
    the players folder. PfileView.read handles it as an unreadable pfile."""
    assert nanny.PfileView.read("../escape") is None
    assert "Could not read the pfile" in caplog.text
    assert discord.drain() == []


def test_a_failed_read_is_kept_and_logged_once(new_login, monkeypatch, discord, caplog):
    """A pfile that cannot be read is read once: every later sockets uses
    the kept failure, and the error is logged once."""
    broken = _saved_then_waiting(new_login, "Cxonce")
    with open(_player_json("Cxonce"), "w") as fp:
        fp.write("not json")
    reads = []
    real = nanny.PfileView.read.__func__

    def counted(cls, name):
        reads.append(name)
        return real(cls, name)

    monkeypatch.setattr(nanny.PfileView, "read", classmethod(counted))
    imp = _imp("Cxonceimp", LIT_ROOM)
    try:
        caplog.clear()
        for _ in range(2):
            out = run(imp, "sockets")
            assert "[  1  2] Cxonce@" in out, out
        assert reads == ["Cxonce"]
        assert caplog.text.count("Could not read the pfile of Cxonce") == 1
        assert discord.drain() == []
    finally:
        comm.close_socket(broken)
        imp.extract(True)


def test_the_view_reads_the_room_left_for_the_void(new_login, discord):
    """A pfile saved in Limbo by older port code holds _room_vnum 2 and the
    room it left inlined as was_in_room. Pc.load reads the room left
    (handler_pc._room_left_in_the_void; stock fwrite_char, save.c 197-201,
    writes was_in_room's vnum). The view reads the same room, so the
    incog check (handler.c can_see 2450-2451) compares the right one."""

    def incog(ch):
        ch.incog_level = 59

    def saved_in_limbo(fields):
        fields["_room_vnum"] = merc.ROOM_VNUM_LIMBO
        fields["was_in_room"] = {"__class__/rom24.handler_room.Room": {"vnum": LIT_ROOM}}

    waiting = _saved_then_waiting(new_login, "Cxvoid", incog)
    _edit_pfile("Cxvoid", saved_in_limbo)
    low = make_pc(name="Cxvoidimm", level=58, room_vnum=LIT_ROOM)
    low.trust = 58
    try:
        view = waiting.character.pfile_view()
        assert view.in_room is low.in_room
        out = run(low, "sockets")
        assert "Cxvoid@" in out, out  # the same room: incog does not hide it
        assert discord.drain() == []
    finally:
        comm.close_socket(waiting)
        low.extract(True)
