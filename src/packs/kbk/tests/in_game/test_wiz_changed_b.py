"""KBK's versions of stock's immortal commands (commands/wiz_changed_b.py):
purge, restore, transfer, peace, poofin, poofout, gecho, zecho, mwhere,
stat, vnum, string and wiznet."""

import os

import pytest
from helpers import run, spawn_item, spawn_mob

from rom24 import api, instance, interp, merc, nanny, settings
from rom24.flags import ActFlag, AffectFlag, WizFlag

CITYGUARD, SWORD = 3060, 3022


def kstate():
    return api.pack_module("kbk/lib/state.py")


@pytest.fixture
def imm(players):
    def make(name="Wizimm", level=58):
        ch = players(name, level=level)
        ch.trust = level
        return ch

    return make


@pytest.fixture
def mobs():
    made = []

    def make(room):
        mob = spawn_mob(CITYGUARD, room)
        made.append(mob)
        return mob

    yield make
    for mob in made:
        if mob.instance_id in instance.characters:
            mob.fighting = None
            mob.extract(True)


class _Playing:
    """A connection that is playing: its character, and what it was sent."""

    def __init__(self, ch):
        self.character = ch
        self.original = None
        self.sent = []

    def is_connected(self, state):
        return state is nanny.con_playing

    def send(self, text):
        self.sent.append(text)


def test_the_commands_are_kbks(booted_world):
    for name, level in (("purge", merc.L4), ("restore", merc.L5), ("transfer", merc.L5), ("peace", merc.L6),
                        ("poofin", merc.L8), ("poofout", merc.L8), ("gecho", merc.L8), ("zecho", merc.L4),
                        ("mwhere", merc.IM), ("stat", merc.IM), ("vnum", merc.L5), ("string", merc.L5),
                        ("wiznet", merc.IM)):
        assert interp.cmd_table[name].level == level, name
        assert interp.COMMANDS.source(name) == "kbk/commands/wiz_changed_b.py", name


def test_purge_spares_a_charmed_mob(imm, mobs, said):
    ch = imm()
    empty = next(room for room in instance.rooms.values() if not room.people and not room.items)
    ch.in_room.get(ch)
    empty.put(ch)
    plain, charmed = mobs(ch.in_room), mobs(ch.in_room)
    charmed.affected_by |= AffectFlag.CHARM
    run(ch, "purge")
    assert said(ch) == "Ok.\n"
    assert plain.instance_id not in instance.characters
    assert charmed.instance_id in instance.characters


def test_restore_all_needs_trust_58(imm, players, said):
    ch = imm(level=57)
    other = players("Wizhurt")
    other.hit = 1
    run(ch, "restore all")  # under 58, "all" is a name to find
    assert said(ch) != "All active players restored.\n" and other.hit == 1
    ch.trust = 58
    run(ch, "restore all")
    assert said(ch) == "All active players restored.\n"
    run(ch, "restore wizhurt")
    assert said(ch) == "Ok.\n" and other.hit == other.max_hit


def test_transfer_refuses_a_player_of_ones_level(imm, players, mobs, said):
    ch = imm(level=55)
    peer = players("Wizpeer", level=55)
    run(ch, "transfer wizpeer 3001")
    assert said(ch) == "They are too high for you to mess with.\n"
    low = players("Wizlow", level=20)
    run(ch, "transfer wizlow 3001")
    assert said(ch).endswith("Ok.\n") and low.in_room.vnum == 3001
    assert peer.in_room is ch.in_room


def test_peace_makes_a_mob_forget_its_foe(imm, mobs, said):
    ch = imm()
    mob = mobs(ch.in_room)
    mob.act |= ActFlag.AGGRESSIVE
    kstate().char(mob).last_fought = ch.instance_id
    run(ch, "peace")
    assert said(ch) == "Ok.\n"
    assert kstate().char(mob).last_fought == 0
    assert not mob.act & ActFlag.AGGRESSIVE


def test_poofin_and_poofout_need_no_name(imm, said):
    ch = imm()
    run(ch, "poofin A storm rolls in.")
    assert said(ch) == "Your poofin is now A storm rolls in.\n"
    assert ch.bamfin == "A storm rolls in."
    run(ch, "poofout The storm is gone.")
    assert said(ch) == "Your poofout is now The storm is gone.\n"


def test_zecho_prefix_only_when_a_player_echoes(imm, mobs, monkeypatch):
    ch = imm()
    god = imm("Wizgod", level=60)
    conn = _Playing(god)
    monkeypatch.setattr(merc, "descriptor_list", [conn])
    run(ch, "zecho The earth shakes.")
    assert "".join(conn.sent) == "zone> The earth shakes.\n"
    conn.sent.clear()
    mob = mobs(ch.in_room)
    mob.do_zecho("The earth rumbles.")
    assert "".join(conn.sent) == "The earth rumbles.\n"


def test_gecho_is_level_l8(imm, monkeypatch):
    ch = imm(level=52)
    conn = _Playing(ch)
    monkeypatch.setattr(merc, "descriptor_list", [conn])
    run(ch, "gecho Hello world.")
    assert "".join(conn.sent) == "global> Hello world.\n"


def test_mwhere_finds_a_player_by_own_name(imm, players, said):
    ch = imm()
    other = players("Wizseen")
    kstate().char(other).original_name = "Wizseen"
    other.name = "Masked"
    out = run(ch, "mwhere wizseen")
    assert out.startswith("  1) [[    0]] Masked")
    assert run(ch, "mwhere masked") == "You didn't find any masked.\n"


def test_stat_syntax(imm):
    ch = imm()
    assert "  stat mob/char <name>\n" in run(ch, "stat")


def test_vnum_syntax(imm):
    ch = imm()
    assert run(ch, "vnum") == "Syntax:\n  vnum obj <name>\n  vnum mob <name>\n  vnum skill <skill or spell>\n"


def test_string_a_players_name_and_an_owner(imm, players, said):
    ch = imm()
    other = players("Wizstrung")
    run(ch, "string char wizstrung name Renamed")
    assert other.name == "Renamed"
    item = spawn_item(SWORD, ch)
    try:
        run(ch, "string obj %s owner Wizimm" % item.name.split()[0])
        assert item.owner == "Wizimm"
    finally:
        item.extract()
    with open(os.path.join(settings.SYSTEM_DIR, "glog.txt"), encoding="utf-8") as fp:
        assert "STRING: Wizimm is stringing char wizstrung name Renamed.\n" in fp.read()
    assert run(ch, "string").endswith("    fields: name short long extended owner\n")


def test_wiznet_kbks_table(imm, said):
    ch = imm(level=55)
    ch.wiznet = WizFlag(0)
    run(ch, "wiznet show")
    text = said(ch)
    assert text.startswith("Wiznet options available to you are:\n\n[[52]] on         [[53]] cabal      ")
    assert "[[55]] looting" in text and "logins" not in text
    run(ch, "wiznet cab")
    assert said(ch) == "You will now see cabal on wiznet.\n"
    assert ch.wiznet & api.pack_module("kbk/lib/state.py").flag(WizFlag, "cabal")
    run(ch, "wiznet logins")
    assert said(ch) == "No such option.\n"
    run(ch, "wiznet status")
    assert said(ch) == "Wiznet status:\noff cabal \n"
