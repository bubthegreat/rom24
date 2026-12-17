"""KBK's creation of a character and its login (hooks/creation.py, KBK comm.c
nanny 1595-2680), through the engine's own login."""

import json
import os
import select
import socket
import time

import pytest
from helpers import run

from rom24 import (
    api,
    comm,
    const,
    handler_game,
    handler_pc,
    hooks,
    instance,
    merc,
    nanny,
    object_creator,
    pyom,
    settings,
    update,
)
from rom24.flags import CommFlag, PlrFlag
from rom24.miniboa.asyncio import TelnetServer


def _columns(names):
    """KBK comm.c 1883-1902: "     %-15s", two to a line."""
    out = ""
    for number, name in enumerate(names):
        out += "     %-15s" % name + ("\n" if number % 2 else "   ")
    return out + "\n"


RACE_LIST = (
    "\nChoose your race:\n"
    + _columns(
        [
            "human",
            "dwarf",
            "elf",
            "svirfnebli",
            "dark-elf",
            "centaur",
            "troll",
            "cloud",
            "gnome",
            "draconian",
            "ethereal",
            "arial",
            "fire",
            "duergar",
            "storm",
            "wood-elf",
            "illithid",
        ]
    )
    + "What is your race (type 'help' for more information)? "
)
CLASS_LIST = (
    "\nThe following classes are available:\n"
    + _columns(
        [
            "warrior",
            "thief",
            "zealot",
            "paladin",
            "anti-paladin",
            "ranger",
            "druid",
            "assassin",
            "necromancer",
            "elementalist",
            "healer",
        ]
    )[:-1]
    + "\nYour race may be one of these classes:\n"
)


def _out(text):
    return text.replace("\r", "")


@pytest.fixture
def typed(new_player):
    """typed(*lines): a new connection, each line typed in turn. Gives the
    connection, a function that types one more line, and what the last
    line gave back."""

    def start(*lines):
        d, type_in = new_player()

        def more(line):
            return _out(type_in(line))

        told = ""
        for line in lines:
            told = more(line)
        return d, more, told

    return start


def _to_ethos(name, race="human", guild="warrior", align="g"):
    return (name, "y", "secret", "secret", race, "m", guild, "", align)


# --- the name and the password ------------------------------------------------------


@pytest.mark.parametrize("name", ["Al", "Emp", "Builde", "Kbk1", "Abcdefghijklm", "Fido"])
def test_a_name_kbk_refuses(typed, name):
    """comm.c 2682-2725: a prefix of a reserved word, under 3 or over 12
    letters, not a letter, a mob's name."""
    _d, _more, told = typed(name)
    assert "Illegal name, try another.\nName: " in told


def test_a_name_is_made_small_after_its_first_letter(typed):
    """comm.c 2698-2704; stock refuses two capitals in a row."""
    d, _more, told = typed("kBKCASE")
    assert "Did I get that right, Kbkcase (Y/N)? " in told and d.character.name == "Kbkcase"


def test_a_double_newbie_closes_the_first(typed, monkeypatch):
    """comm.c 2727-2745."""
    heard = []
    monkeypatch.setattr(handler_game, "wiznet", lambda text, *rest: heard.append(text))
    first, _more, _told = typed("Kbktwice", "y")
    second, _more, told = typed("Kbktwice")
    assert "Illegal name, try another." in told and first not in merc.descriptor_list
    assert heard == ["Double newbie alert (Kbktwice)"] and second in merc.descriptor_list


def test_a_password_of_four_letters(typed):
    """comm.c 1853: under four is refused, with the message of five."""
    _d, more, told = typed("Kbkpass", "y", "abc")
    assert "Password must be at least five characters long.\nPassword: " in told
    assert "Please retype password: " in more("abcd")
    assert more("abcd").endswith(RACE_LIST)


# --- the race, the sex and the class -------------------------------------------------------


def test_the_race_step(typed, monkeypatch):
    """comm.c 1910-1977: help, a race no new character takes, and the race's
    skills at 100."""
    helped = []
    d, more, _told = typed("Kbkrace", "y", "secret", "secret")
    monkeypatch.setattr(type(d.character), "do_help", lambda ch, topic: helped.append(topic))
    assert more("help") == "\nWhat is your race (type 'help' for more information)?" and helped == ["race"]
    more("help troll")
    assert helped == ["race", "troll"]
    told = more("lich")
    assert told.startswith("\nThat is not a valid race. Choose one of the following:\n     human ")
    assert told.endswith("\nWhat is your race? (type 'help' for more information)")
    assert more("cent") == "\nWhat is your sex (M/F)? "
    ch = d.character
    assert ch.race.name == "centaur" and ch.size == const.pc_race_table["centaur"].size
    assert all(ch.learned[skill] == 100 for skill in ("rear kick", "enhanced damage", "kick", "bash"))


def test_the_sex_and_the_class(typed, monkeypatch):
    """comm.c 1980-2095."""
    d, more, told = typed("Kbkclass", "y", "secret", "secret", "dwarf")
    assert more("x") == "That's not a sex.\nWhat IS your sex? "
    told = more("f")
    assert told == CLASS_LIST + "warrior zealot paladin healer \nChoose your class (type 'help' for more infomation): "
    assert d.character.true_sex == merc.SEX_FEMALE
    helped = []
    monkeypatch.setattr(type(d.character), "do_help", lambda ch, topic: helped.append(topic))
    assert more("help paladin") == "\nChoose your class (type 'help' for more information): " and helped == ["paladin"]
    assert more("wizard") == "That's not a class.\nChoose your class (type 'help' for more information): "
    assert more("thief") == (
        "Your race may only be one of these classes:\nwarrior zealot paladin healer \n"
        "What is your class ? (type 'help' for more infomation): "
    )
    assert more("war") == "[Hit Return to Continue]\n"
    ch = d.character
    assert ch.guild.name == "warrior" and ch.learned["recall"] == 100 and ch.learned["sword"] == 40
    assert ch.learned["bash"] == 1 and ch.comm & CommFlag.SHOW_AFFECTS
    assert ch.group_known.get("class basics")


# --- the stats, the alignment and the ethos -------------------------------------------------


def test_the_stats_are_the_races_most(typed):
    """comm.c 2098-2148."""
    d, more, told = typed("Kbkstats", "y", "secret", "secret", "gnome", "m", "warrior")
    told = more("")
    assert told == "Your stats are Str: 18 Int: 23 Wis: 25 Dex: 20 Con: 19\n[Hit Return to Continue]"
    assert d.character.perm_stat == [18, 23, 25, 20, 19]


def test_the_alignment_and_the_ethos(typed):
    """comm.c 2151-2307: asked, refused, then the cabals."""
    d, more, told = typed("Kbkalign", "y", "secret", "secret", "human", "m", "warrior")
    told = more("")
    assert told.endswith("\nYou may be good, neutral, or evil.\nWhich alignment (G/N/E)? ")
    assert more("x") == "That's not a valid alignment.\nWhich alignment (G/N/E)? "
    assert more("e") == "\nYou may be lawful, neutral, or chaotic.\nWhich ethos (L/N/C)? "
    assert more("x") == "That's not a valid ethos.\nWhich ethos (L/N/C)? "
    told = more("c")
    assert told.startswith(
        "The following cabals are available to you based on your race, class, alignment, and ethos.\n\n"
        "Cabal                           Name       Align  Ethos  Active Chars  Limit\n"
    )
    assert "Masters of Intrigue             ancient    E      Any    0             50\n" in told
    assert "knight" not in told and "empire" not in told  # good only; lawful only
    assert told.endswith("Type 'none' to be uncaballed.\nWhich cabal do you wish to join? ")
    assert (d.character.alignment, d.character.packs["kbk"].ethos) == (-1000, -1000)


def test_a_paladin_is_told_its_alignment_and_ethos(typed):
    d, more, _told = typed("Kbkpaladin", "y", "secret", "secret", "human", "m", "paladin")
    assert more("").endswith("[Hit Return to Continue]")
    assert more("") == "\nYou must be of good alignment.\n\n[Hit Return to Continue]"
    assert more("").startswith("\nYou must be lawful.\nThe following cabals")
    assert (d.character.alignment, d.character.packs["kbk"].ethos) == (1000, 1000)


def test_an_anti_paladin_is_asked_its_ethos_after_a_return(typed):
    """comm.c 2259 and 2262-2287: not asked, yet the Return is no ethos."""
    d, more, _told = typed("Kbkantipal", "y", "secret", "secret", "human", "m", "anti-paladin", "")
    assert more("") == "\nYou must be of evil alignment.\n\n[Hit Return to Continue]"
    assert more("") == "That's not a valid ethos.\nWhich ethos (L/N/C)? "
    assert "The following cabals" in more("n")


# --- the cabal and the hometown --------------------------------------------------------------


def test_a_knight(typed):
    """comm.c 2310-2372: the knights' skills at 70, its title and history."""
    d, more, _told = typed(*_to_ethos("Kbkknight", race="elf", guild="paladin"), "")
    assert "Which cabal do you wish to join? " == more("")
    assert "That cabal is either closed" in more("outlaw")
    told = more("kni")
    assert told == (
        "You have been inducted into the Knights of Thera.\n"
        "\nYour hometown can be: Midgaard, New Thalos, Naiadia.\nWhich hometown will you begin in? "
    )
    held = d.character.packs["kbk"]
    assert held.cabal == "knight" and held.extitle == ", Knight of Thera"
    assert "AUTO: Inducted into Knight by Nanny.\n\n" in held.history and held.history.startswith("Added by AUTO (")
    assert d.character.group_known.get("knight")
    assert any(d.character.learned.get(skill) == 70 for skill in const.group_table["knight"].spells)


def test_no_cabal_and_a_hometown(typed):
    """comm.c 2375-2403: Arkham for the evil only; then the motd."""
    d, more, _told = typed(*_to_ethos("Kbknone", align="n"), "n")
    assert more("none") == (
        "You have been inducted into the .\n"
        "\nYour hometown can be: Midgaard, New Thalos, Naiadia.\nWhich hometown will you begin in? "
    )
    assert (
        more("ark") == "Invalid selection. Your hometown can be: Midgaard, New Thalos, Naiadia.\nChoose your hometown? "
    )
    assert more("asgard").startswith("Invalid selection.")
    told = more("new")
    assert told.startswith("\n") and "Welcome to KBK!" in told
    assert d.character.packs["kbk"].hometown == 2 and d.character.packs["kbk"].cabal == ""
    assert d.is_connected(nanny.con_read_motd)


def test_an_evil_one_may_live_in_arkham(typed):
    d, more, _told = typed(*_to_ethos("Kbkarkham", align="e"), "l", "none")
    told = more("arkham")
    assert "Welcome to KBK!" in told and d.character.packs["kbk"].hometown == 3


# --- the first login ---------------------------------------------------------------------------


def test_a_new_character_starts_at_level_1_in_the_mud_school(typed):
    """Owner's order, 2026-12-17: one starts as in stock (nanny.stock_first_login),
    not at KBK's level 51 (comm.c 2526) with its 2750 hit points. KBK's own
    words, flags and newbie days stay."""
    d, more, _told = typed(*_to_ethos("Kbkenter", race="dwarf"), "l", "none", "midgaard")
    told = more("")  # the rest of the motd
    told = more("")
    assert told.startswith("\nWelcome to Kill or be Killed. Let the bloodshed begin!\n\n")
    assert (
        "Autoassist, autoexit and autogold have been set.\nType 'newbie off' to remove your NEWBIE PROTECTION.\n"
        in told
    )
    assert "ROM 2.4" not in told and "No help on that word" not in told
    assert "You start at level 1" in told  # the help "newbie info"
    ch = d.character
    held = ch.packs["kbk"]
    assert ch.level == 1 and ch.in_room.vnum == merc.ROOM_VNUM_SCHOOL and d.is_connected(nanny.con_playing)
    assert ch.perm_stat == [22, 18, 22, 16, 25]  # the dwarf's most: no 3 more in the class's attribute
    assert (ch.hit, ch.perm_hit, ch.perm_mana, ch.perm_move) == (20, 20, 100, 100)
    assert (ch.train, ch.practice, ch.exp, ch.gold) == (3, 5, 1000, 0)
    assert held.newbie and ch.true_name == "Kbkenter" and held.special == 2 and held.shifted == -1
    assert held.ghost_timer == 24  # KBK comm.c 2539: ch->ghost = 24, a new character's short ghost
    assert ch.title == " the %s" % ch.guild.titles[1][0]
    assert ch.get_eq("main_hand").vnum == merc.OBJ_VNUM_SCHOOL_SWORD and ch.get_eq("body").level <= 1
    assert ch.act & PlrFlag.AUTOASSIST and ch.act & PlrFlag.AUTOGOLD and ch.comm & CommFlag.TELNET_GA
    assert ch.learned["berserk"] == 100


@pytest.mark.parametrize("guild", ["bard", "healer"])
def test_a_class_with_no_prime_attribute_keeps_its_stats(players, guild):
    """guild_table.json: attr_prime -1. Stock's 3 more would go to the last
    attribute, constitution."""
    ch = players("Kbknoprime", guild=guild, level=0)
    before = list(ch.perm_stat)
    ch.in_room.get(ch)  # a new character is in no room yet
    hooks.first_login(ch)
    assert ch.level == 1 and ch.perm_stat == before


# --- a login ------------------------------------------------------------------------------------


def test_a_login_sees_to_skills_and_takes_cabal_items(players, monkeypatch):
    """comm.c 2610-2662."""
    ch = players("Kbklogin", guild="thief", race="dark-elf", level=5)
    ch.learned = {"globe of darkness": 0}
    banner = object_creator.create_item(instance.item_templates[3801], 0)  # the ancients' item
    ch.put(banner)
    hooks.logged_in(ch)
    assert banner.instance_id not in instance.items and ch.inventory == []
    assert ch.learned["globe of darkness"] == 75 and ch.learned["infravision"] == 100
    assert ch.learned["staves"] == 1 and ch.learned["wands"] == 1 and ch.group_known.get("class basics")


def test_a_login_owns_its_rot(players):
    """comm.c 2427-2455."""
    handler = api.pack_module("kbk/lib/sys_handler.py")
    ch = players("Kbkrotten")
    ch.affect_add(handler.init_affect("rot", 30, 5, location=merc.APPLY_CON, modifier=-2, owner="Someoneelse"))
    hooks.logged_in(ch)
    [rot] = [af for af in ch.affected if af.type == "rot"]
    assert (rot.level, rot.duration, rot.modifier, rot.packs["kbk"].owner_name, rot.packs["kbk"].aftype) == (
        30,
        5,
        -2,
        "Kbkrotten",
        3,
    )


def test_a_wrong_password_tells_the_immortals(typed, monkeypatch):
    """comm.c 1722-1726."""
    heard = []
    monkeypatch.setattr(handler_game, "wiznet", lambda text, *rest: heard.append(text))
    hooks.wrong_password("Kbkwrong", type("Link", (), {"host": "10.0.0.1"})())
    assert heard == ["BAD PASSWORD ATTEMPT ON PLAYER Kbkwrong BY SITE 10.0.0.1."]


# --- a real telnet session ------------------------------------------------------------------------


def _read(peer, until, server, seconds=5.0):
    """What the server sends, until `until` is in it."""
    got = b""
    deadline = time.monotonic() + seconds
    while until.encode("latin-1") not in got.replace(b"\r", b""):
        if time.monotonic() > deadline:
            pytest.fail("never got %r; got %r" % (until, got))
        server.timeout = 0.01
        server.poll()
        comm.game_pulse()
        ready, _, _ = select.select([peer], [], [], 0.01)
        if ready:
            data = peer.recv(65536)
            if not data:
                break
            got += data
    return got.replace(b"\r", b"").decode("cp1252", "replace")


def test_a_whole_creation_over_telnet(booted_world, monkeypatch):
    """A real TelnetServer and socket, as pyom wires them: every KBK step, the
    game, and quit."""
    for counter in ("pulse_area", "pulse_npc", "pulse_violence", "pulse_point", "pulse_music"):
        monkeypatch.setattr(update, counter, 10**6)  # no update runs meanwhile
    monkeypatch.setattr(update, "aggr_update", lambda: None)
    monkeypatch.setattr(merc, "descriptor_list", [])
    monkeypatch.setattr(settings, "PROXY_PROTOCOL", False, raising=False)
    open(os.path.join(settings.PLAYER_DIR, "someone"), "w").close()  # not the first player ever
    server = TelnetServer(port=0, address="127.0.0.1", timeout=0)
    server.on_connect = comm.init_descriptor
    server.on_disconnect = pyom.on_disconnect
    server.keep_inactive = pyom.keep_inactive
    peer = socket.create_connection(("127.0.0.1", server.server_socket.getsockname()[1]), timeout=2)
    script = [
        (None, "\xff\xfd\x18"),  # KBK's greeting is "." (helps.json): the telnet options come
        ("Kbktelnet", "Did I get that right, Kbktelnet (Y/N)? "),
        ("y", "Give me a password for Kbktelnet: "),
        ("secret", "Please retype password: "),
        ("secret", "What is your race (type 'help' for more information)? "),
        ("elf", "What is your sex (M/F)? "),
        ("f", "Choose your class (type 'help' for more infomation): "),
        ("ranger", "[Hit Return to Continue]"),
        ("", "Your stats are Str: 18 Int: 25 Wis: 20 Dex: 23 Con: 17\n[Hit Return to Continue]"),
        ("", "You must be of good alignment.\n\nYou may be lawful, neutral, or chaotic.\nWhich ethos (L/N/C)? "),
        ("n", "Which cabal do you wish to join? "),
        ("sylvan", "You have been inducted into the Sylvan Warders of the Glades."),
        ("naiadia", "Welcome to KBK!\n\nKBK now runs in Python, ported from the original C code.\n"),
        ("", "Remember to use the BUG and TYPO commands!"),  # the motd's second page
        ("", "Let the bloodshed begin!"),
        ("score", "Kbktelnet"),
        ("down", "The Temple Of Mota"),  # one quits only in a town (do_quit): the school is none
        ("quit", "Alas, all good things must come to an end."),
    ]
    try:
        for line, expect in script:
            if line is not None:
                peer.sendall(line.encode() + b"\r\n")
            _read(peer, expect, server)
        [ch] = [one for one in instance.players.values() if one.name == "Kbktelnet"] or [None]
        assert ch is None  # quit: out of the game
        with open(os.path.join(handler_pc.pfile_dir("Kbktelnet"), "player.json")) as fp:
            held = json.load(fp)
        assert (held["level"], held["race"], held["guild"]) == (1, "elf", "ranger")
        assert held["packs"]["kbk"]["cabal"] == "sylvan" and held["packs"]["kbk"]["hometown"] == 4
    finally:
        for d in list(merc.descriptor_list):
            comm.close_socket(d)
        peer.close()
        server.stop()
        for one in [one for one in instance.players.values() if one.name == "Kbktelnet"]:
            one.extract(True)


# --- the log of logins and the sites ----------------------------------------------------------


class _Desc:
    """A connection's two addresses (KBK desc->ip and desc->host)."""

    address, host = "10.0.0.7", "home.example.org"
    original = snoop_by = None


def _traffic(tmp_path):
    import sqlite3

    with sqlite3.connect(tmp_path / "traffic.sqlite3") as db:
        return db.execute("SELECT name, ip, hostname, type, vnum FROM traffic").fetchall()


def test_a_login_is_logged_and_its_site_tracked(players, monkeypatch, tmp_path):
    """KBK comm.c 1759-1763: at a login, update_sitetrack (extra.c 726-790)
    keeps one's last five sites, and login_log (sqlite.c 520-541) writes
    the name, the addresses, the time, LTYPE_IN (0) and the room."""
    monkeypatch.setattr(settings, "SYSTEM_DIR", str(tmp_path))
    ch = players("Kbklogged")
    ch.desc = _Desc()
    held = ch.packs["kbk"]
    held.sitetrack = "One two three four five"
    hooks.logged_in(ch)
    assert held.sitetrack == "two three four five home.example.org"
    assert _traffic(tmp_path) == [("Kbklogged", "10.0.0.7", "home.example.org", 0, ch.in_room.vnum)]
    held.sitetrack = ""
    hooks.logged_in(ch)
    assert held.sitetrack == "home.example.org"
    ch.desc = None


def test_a_new_character_is_logged_once(typed, monkeypatch, tmp_path):
    """KBK comm.c 2090: a new character is LTYPE_NEW (2), in no room (0);
    its first login is no LTYPE_IN, and it tracks no site."""
    monkeypatch.setattr(settings, "SYSTEM_DIR", str(tmp_path))
    d, more, _told = typed(*_to_ethos("Kbknewlog"), "l", "none", "midgaard")
    more("")
    more("")
    rows = _traffic(tmp_path)
    assert rows == [("Kbknewlog", d.address, d.host, 2, 0)]
    assert d.character.packs["kbk"].sitetrack == ""


def test_a_quit_is_logged_and_an_automatic_one_too(players, monkeypatch, tmp_path):
    """KBK act_comm.c 1868-1871: a quit by hand is LTYPE_OUT (1), the game's
    own (an idle one, a delete) LTYPE_AUTO (3)."""
    monkeypatch.setattr(settings, "SYSTEM_DIR", str(tmp_path))
    monkeypatch.setattr(handler_pc.Pc, "save", lambda self, logout=False, force=False: None)
    ch, other = players("Kbkquitter"), players("Kbkidler")
    for one in (ch, other):
        one.desc = _Desc()
        temple = instance.rooms[instance.instances_by_room[3001][0]]
        one.in_room.get(one)
        temple.put(one)
    monkeypatch.setattr(comm, "close_socket", lambda d: None)
    ch.do_quit_new("")
    hooks.logged_out(other)
    assert sorted(row[3] for row in _traffic(tmp_path)) == [1, 3]
    assert [row[0] for row in _traffic(tmp_path) if row[3] == 1] == ["Kbkquitter"]
    other.desc = None


def test_ltrack_searches_the_log(players, monkeypatch, tmp_path):
    """KBK sqlite.c do_ltrack 954-1041."""
    monkeypatch.setattr(settings, "SYSTEM_DIR", str(tmp_path))
    god = players("Kbkltrack", level=60)
    god.trust = 60
    assert run(god, "ltrack") == (
        "Syntax: ltrack <name/date/hostname/ip/vnum> [type]\n"
        "        ltrack % [type]\n"
        "Type can be: new, in, or out\n"
        "Use '%' to show all recent login records (limit 100)\n"
    )
    assert run(god, "ltrack nobody") == "No matching results were found.\n"
    ch = players("Kbktracked")
    ch.desc = _Desc()
    hooks.logged_in(ch)
    told = run(god, "ltrack kbktracked")
    assert told.endswith(" : LOGIN    [[%-5d]] Kbktracked@home.example.org (10.0.0.7)\n" % ch.in_room.vnum)
    assert run(god, "ltrack % new") == "No matching results were found.\n"
    assert "LOGIN" in run(god, "ltrack example in")
    ch.desc = None
