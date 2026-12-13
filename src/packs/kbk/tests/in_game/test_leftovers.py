"""The last leftovers of the port: KBK's lines for the flags of a worn
thing (handler.c equip_char, unequip_char), a reset's zap by KBK's rule,
KBK's words to the immortals at a login and a reconnect, and the order of a
login (comm.c nanny)."""

import re

import pytest
from helpers import _room, run, spawn_item, spawn_mob

from rom24 import api, comm, handler_game, handler_pc, instance, merc, nanny
from rom24.flags import AffectFlag, ImmFlag

SWORD, VAGABOND, TEMPLE = 3022, 3063, 3001


def _paf(where, bit, location=merc.APPLY_NONE, modifier=0):
    return handler_game.AFFECT_DATA(
        where=where, type=-1, level=20, duration=-1, location=location, modifier=modifier, bitvector=bit,
    )


def remainder():
    return api.pack_module("kbk/lib/remainder_helpers.py")


# --- equip_char's lines (handler.c 2219-2272, 2320-2391) ----------------------------------


def test_kbks_flag_names(booted_world):
    """KBK handler.c affect_bit_name and imm_bit_name: KBK's own names, its
    order, and "none" for a flag it leaves out."""
    names = remainder()
    assert names.affect_bit_name(AffectFlag.SANCTUARY | AffectFlag.DETECT_EVIL) == "detect_evil sanctuary"
    assert names.affect_bit_name(AffectFlag.PROTECT_EVIL | AffectFlag.DARK_VISION) == "prot_evil dark_vision"
    assert names.affect_bit_name(1 << 30) == "camouflage"
    assert names.affect_bit_name(AffectFlag.WEAKEN | AffectFlag.REGENERATION) == "none"
    assert names.imm_bit_name(ImmFlag.BASH | ImmFlag.PIERCE | ImmFlag.SLASH) == "blunt piercing slashing"
    assert names.imm_bit_name(ImmFlag.WOOD | ImmFlag.SILVER | ImmFlag.IRON) == "iron wood silver"
    assert names.imm_bit_name(ImmFlag.SOUND) == "none"


def test_wield_tells_the_flags_of_the_index_affects(players, monkeypatch):
    ch = players("Sanctified")
    ch.learned["sword"] = 90
    sword = spawn_item(SWORD, ch)
    template = instance.item_templates[SWORD]
    monkeypatch.setattr(template, "affected", [
        _paf(merc.TO_AFFECTS, AffectFlag.SANCTUARY), _paf(merc.TO_RESIST, ImmFlag.FIRE | ImmFlag.COLD),
    ])
    text = run(ch, "wield sword")
    name = sword.short_descr
    assert text == (
        "You wield %s.\nYou are now affected by sanctuary.\nYour body feels resistant to fire cold.\n"
        "You feel quite confident with %s.\n" % (name, name)
    )
    text = run(ch, "remove sword")
    assert "You are no longer affected by sanctuary.\nYou feel less resistant to fire cold.\n" in text


def test_own_affects_tell_only_with_a_location_and_a_modifier(players):
    """KBK handler.c 2249-2272: an object's own affect tells its flag only
    when it changes a location by something."""
    ch = players("Immunized")
    ch.learned["sword"] = 90
    sword = spawn_item(SWORD, ch)
    sword.affected.append(_paf(merc.TO_IMMUNE, ImmFlag.POISON, merc.APPLY_STR, 1))
    sword.affected.append(_paf(merc.TO_VULN, ImmFlag.HOLY))
    text = run(ch, "wield sword")
    assert "Your body builds an immunity to poison.\n" in text
    assert "vulnerable" not in text
    # KBK unequip_char 2358-2396 tells an own affect's end only when it is a
    # spell's (APPLY_SPELL_AFFECT): this one goes in silence.
    assert "immunity" not in run(ch, "remove sword")


def test_an_own_spell_affect_ends_once_for_each_affect_it_passes(players):
    """KBK handler.c unequip_char 2358-2386: the line of an object's own
    APPLY_SPELL_AFFECT is inside the loop over the wearer's affects; it is
    told for each one up to the one it takes off."""
    ch = players("Repeated")
    ch.learned["sword"] = 90
    sword = spawn_item(SWORD, ch)
    sword.affected.append(_paf(merc.TO_AFFECTS, AffectFlag.HASTE, merc.APPLY_SPELL_AFFECT, 1))
    assert "You are now affected by haste.\n" in run(ch, "wield sword")
    ch.affect_add(_paf(merc.TO_AFFECTS, 0, merc.APPLY_STR, 1))  # newer: it is passed first
    text = run(ch, "remove sword")
    assert text.count("You are no longer affected by haste.\n") == 2


# --- an E reset zaps by KBK's rule (handler.c equip_char 2170) -------------------------------


def test_a_reset_zaps_by_kbks_alignment(booted_world):
    """KBK's IS_GOOD is an alignment past 0: a mob of alignment 100 is good,
    and an anti-good thing a reset gives it zaps (stock: good from 350)."""
    from rom24 import db
    from rom24.flags import ExtraFlag
    from rom24.world_classes import Reset

    mob = spawn_mob(VAGABOND, _room(TEMPLE))
    try:
        mob.alignment = 100
        template = instance.item_templates[SWORD]
        reset = Reset()
        reset.command, reset.arg1, reset.arg2, reset.arg3 = "E", SWORD, -1, 16
        reset.slot = "main_hand"
        old = template.extra_flags
        template.extra_flags = old | ExtraFlag.ANTI_GOOD
        try:
            db.g_e_reset(reset, True, 10, mob)
        finally:
            template.extra_flags = old
        assert mob.get_eq("main_hand") is None
    finally:
        mob.extract(True)


# --- a login: KBK's words to the immortals, and its order (comm.c nanny) --------------------

TIME = r"\([ 1]\d:\d\d[ap]m\)"
CREATION = ("y", "secret", "secret", "human", "m", "warrior", "", "g", "l", "none", "midgaard", "", "")


@pytest.fixture
def heard(monkeypatch):
    """What wiznet is given: (text, its ch, flag, flag_skip, min_level)."""
    told = []
    real = handler_game.wiznet

    def spy(text, ch, obj, flag, flag_skip, min_level):
        told.append((text, ch, flag, flag_skip, min_level))
        return real(text, ch, obj, flag, flag_skip, min_level)

    monkeypatch.setattr(handler_game, "wiznet", spy)
    return told


@pytest.fixture
def made(new_player):
    """made(name): a new KBK character in the game, on its connection; its
    file is gone after the test."""
    names = []

    def make(name):
        d, type_in = new_player()
        for line in (name, *CREATION):
            type_in(line)
        assert d.is_connected(nanny.con_playing)
        names.append(name)
        return d, type_in

    yield make
    for name in names:
        handler_pc.retire_pfile(name)


def _leave(d):
    """Saved and out of the game, its connection closed."""
    ch = d.character
    ch.save()
    d.character = None
    ch.desc = None
    ch.extract(True)
    comm.close_socket(d)


def _login(new_player, name):
    """Its name and password, then a Return for each page of the message of
    the day, into the game: what it was told."""
    d, type_in = new_player()
    told = type_in(name) + type_in("secret")
    while not d.is_connected(nanny.con_playing):
        told += type_in("")
    return d, type_in, told.replace("\r", "")


def test_a_login_tells_the_immortals_kbks_words(made, new_player, heard):
    """KBK comm.c 1749-1765: "(time) name@host has connected. Room: vnum ",
    for those of the trust of the one who logs in."""
    d, _type = made("Kbkwords")
    _leave(d)
    heard.clear()
    d, _type, _told = _login(new_player, "Kbkwords")
    sites = [line for line in heard if line[2] == api.WizFlag.SITES]
    assert len(sites) == 1
    text, who, _flag, skip, level = sites[0]
    assert re.fullmatch(TIME + r" Kbkwords@127\.0\.0\.1 has connected\. Room: 3058 ", text), text
    assert (who, skip, level) == (None, 0, d.character.trust)


def test_a_second_character_of_a_site_is_a_multi_character(made, new_player, heard):
    """KBK extra.c auto_check_multi 491-503: another connection of the same
    site that has a character. comm.c 1755 and 2088 add " (MULTI-CHAR?)"."""
    first, _type = made("Kbkmultia")
    d, _type = made("Kbkmultib")
    news = [line[0] for line in heard if line[2] == api.WizFlag.SITES]
    assert news[0] == "Kbkmultia@127.0.0.1 new player."
    assert news[1] == "Kbkmultib@127.0.0.1 new player. (MULTI-CHAR?)"
    _leave(d)
    heard.clear()
    _login(new_player, "Kbkmultib")
    text = [line[0] for line in heard if line[2] == api.WizFlag.SITES][0]
    assert re.fullmatch(TIME + r" Kbkmultib@127\.0\.0\.1 has connected\. Room: 3058  \(MULTI-CHAR\?\)", text), text


def test_a_reconnect_tells_the_immortals_kbks_words(made, new_player, heard):
    """KBK comm.c check_reconnect 2765-2790: "(time) $N recovers from link
    death." for those of its trust, and four rounds of wait."""
    d, _type = made("Kbkrelink")
    ch = d.character
    comm.close_socket(d)
    assert ch.desc is None
    heard.clear()
    d, _type, told = _login(new_player, "Kbkrelink")
    assert d.character is ch and "Reconnecting. Type replay to see missed tells.\n" in told
    links = [line for line in heard if line[2] == api.WizFlag.LINKS]
    assert len(links) == 1
    text, who, _flag, skip, level = links[0]
    assert re.fullmatch(TIME + r" \$N recovers from link death\.", text), text
    assert (who, skip, level) == (ch, 0, ch.trust)
    assert ch.wait == merc.PULSE_VIOLENCE * 4


def test_a_login_is_told_its_notes_and_its_cloak_before_the_room(made, new_player, monkeypatch):
    """KBK comm.c 2466-2537: do_unread, then the cloak ("You cloak your
    presence."), before the room is shown (2662)."""
    d, _type = made("Kbkcloaked")
    d.character.packs["kbk"].cloaked = 1
    _leave(d)
    d, _type, told = _login(new_player, "Kbkcloaked")
    room = instance.rooms[instance.instances_by_room[3058][0]].name
    assert "You have no unread notes.\n" in told and "You cloak your presence.\n" in told
    assert told.index("You have no unread notes.\n") < told.index("You cloak your presence.\n") < told.index(room)
    assert told.count("You have no unread notes.\n") == 1
    assert d.character.name == "cloaked figure"


def test_a_dead_ones_name_is_denied(new_player, monkeypatch):
    """KBK comm.c 1633-1640: a name with a file among the dead is told "You
    are denied access." and the connection closes (not "Illegal name")."""
    import os

    from rom24 import settings

    folder = os.path.join(settings.PLAYER_DIR, "dead", "Kbkdeadname")
    os.makedirs(folder)
    try:
        d, type_in = new_player()
        told = type_in("Kbkdeadname").replace("\r", "")
        assert told.endswith("You are denied access.\n") and "Illegal" not in told
        assert d not in merc.descriptor_list
    finally:
        os.rmdir(folder)


@pytest.mark.parametrize("guild, stat", [("bard", merc.STAT_DEX), ("healer", merc.STAT_WIS)])
def test_a_human_bard_or_healer_has_no_class_attribute(players, guild, stat):
    """KBK handler.c get_curr_stat 1007-1021 and get_max_train 1043-1057: a
    human goes to 23 in its class's attribute for eleven classes only; a
    bard and a healer stay at the human's 20 in all."""
    ch = players("Kbk" + guild, guild=guild)
    for one in range(merc.MAX_STATS):
        ch.perm_stat[one] = 22
    assert ch.stat(stat) == 20 and ch.get_max_train(stat) == 20
    warrior = players("Kbkhumanwar", guild="warrior")
    warrior.perm_stat[merc.STAT_STR] = 22
    assert warrior.stat(merc.STAT_STR) == 22 and warrior.get_max_train(merc.STAT_STR) == 23


# --- a death throws a cloak aside first (fight.c raw_kill_new 3991-3992) ---------------------


def test_a_cloaked_immortal_who_rises_is_uncloaked(players, monkeypatch):
    """KBK fight.c raw_kill_new 3991-3992: do_cloak "auto" comes before
    anything may stop the death, so an immortal who rises from its ashes
    (4006-4019) is no longer cloaked."""
    imm = players("Kbkcloakimm", level=55)
    killer = players("Kbkcloakkiller")
    api.pack_module("kbk/lib/state.py").cloak(imm)
    assert imm.name == "cloaked figure"
    api.pack_module("kbk/lib/fight.py").raw_kill(killer, imm)
    assert imm.instance_id in instance.characters
    assert not imm.is_affected("cloak") and imm.name == "Kbkcloakimm"


# --- core's commands under KBK's rows (interp.c cmd_table) ----------------------------------


@pytest.mark.parametrize(
    "name, pos, level, show",
    [
        ("changes", merc.POS_DEAD, 0, 0),
        ("clone", merc.POS_DEAD, 58, 1),
        ("disconnect", merc.POS_DEAD, 58, 1),
        ("newlock", merc.POS_DEAD, 60, 1),
        ("switch", merc.POS_DEAD, 56, 1),
        ("wizlock", merc.POS_DEAD, 60, 1),
    ],
)
def test_a_stock_command_has_kbks_row(booted_world, name, pos, level, show):
    """KBK interp.c cmd_table: core's command answers, at KBK's position,
    level and showing."""
    from rom24 import interp

    row = interp.COMMANDS.table[name]
    assert (row.position, row.level, row.show) == (pos, level, show)
    assert row.log == (merc.LOG_NORMAL if name == "changes" else merc.LOG_ALWAYS)
