"""KBK's own immortal commands of act_wiz.c (commands/wiz_misc.py)."""

import os

import pytest
from helpers import run, spawn_item, spawn_mob

from rom24 import api, merc, nanny, settings
from rom24.flags import CommFlag, PlrFlag

CITYGUARD, SWORD = 3060, 3022


def kstate():
    return api.pack_module("kbk/lib/state.py")


class FakeDesc:
    """What multicheck and clearreply read of a connection."""

    def __init__(self, character, host, fileno):
        self.character, self.host, self.fileno, self.original = character, host, fileno, None
        self.connected = nanny.con_playing

    def is_connected(self, state):
        return state is nanny.con_playing


@pytest.fixture
def imm(players):
    return players("Wizzy", level=60)


def test_leader_gives_and_takes_the_power_to_induct(imm, players):
    mortal = players("Leadme")
    assert run(imm, "leader leadme") == "You have given Leadme the power to induct.\n"
    assert "You have been given the power to INDUCT!\n" in mortal.captured
    assert kstate().char(mortal).induct == 5
    assert "AUTO: Made cabal leader by Wizzy.\n\n" in kstate().char(mortal).history
    assert kstate().char(mortal).history.startswith("Added by AUTO (")
    assert run(imm, "leader leadme") == "You have taken away Leadme's power to induct.\n"
    assert kstate().char(mortal).induct == 0
    assert "AUTO: Cabal leader status revoked by Wizzy." in kstate().char(mortal).history
    assert run(imm, "leader") == "Syntax: leader <char>\n"


def test_leaderpeek_shows_what_one_knows_best(players):
    leader, member = players("Peeker"), players("Peeked")
    kstate().char(leader).induct = 5
    kstate().char(leader).cabal = kstate().char(member).cabal = "knight"
    member.learned = {"dodge": 95, "parry": 40}
    kstate().char(member).kills[0], kstate().char(member).killed[0] = 3, 2
    member.alignment, kstate().char(member).ethos = 1000, -1000
    text = run(leader, "leaderpeek peeked")
    assert text.startswith("Peeked has the following abilities at 90 percent or higher:\n")
    assert "dodge                 95%  " in text and "parry" not in text
    assert "Peeked has a PK record of 3/2\n" in text
    assert "Peeked is good, and has a chaotic ethos.\n" in text
    assert "Peeked has 0 hours played.\n" in text
    kstate().char(member).cabal = "outlaw"
    assert run(leader, "leaderpeek peeked") == "You may not do that to people in another cabal.\n"
    kstate().char(leader).induct = 0
    assert run(leader, "leaderpeek peeked") == "Huh?\n"


def test_leaderpeek_on_an_immortal_halves_the_peeker(players):
    leader, god = players("Peeker"), players("Godly", level=60)
    kstate().char(leader).induct = 5
    leader.hit = 101
    assert run(leader, "leaderpeek godly") == "A bolt from the heavens comes down and smites your ass!\n"
    assert leader.hit == 50
    assert god.hit == 1000


def test_history_drafts_and_adds_lines(imm, players):
    mortal = players("Storied")
    run(imm, "history storied + Was rude.")
    assert run(imm, "history storied + Was very rude.") == (
        "Storied's temporary history buffer:\nWas rude.\nWas very rude.\n"
    )
    assert run(imm, "history storied -") == "Storied's temporary history buffer:\nWas rude.\n"
    text = run(imm, "history storied add")
    assert text.startswith("Storied's player history:\nAdded by Wizzy (")
    assert text.endswith(" at 0 hours)\nWas rude.\n\n")
    assert kstate().char(mortal).temp_history == ""
    assert run(imm, "history storied add") == "The temporary buffer for that character is empty.\n"
    assert run(imm, "history storied show") == "Storied's temporary history buffer:\nTemporary buffer is clear.\n"
    assert run(imm, "history storied -") == "No lines left to remove.\n"
    run(imm, "history storied clear")
    assert kstate().char(mortal).history == ""
    assert run(mortal, "history wizzy") == "Huh?\n"  # below level 56: no such command


def test_history_is_denied_on_one_as_high(players):
    low = players("Lowimm", level=56)
    players("Highimm", level=57)
    assert run(low, "history highimm") == "Access denied.\n"
    assert run(low, "history").startswith("Syntax: history <character>          = read")


def test_history_of_one_away_asks_finger(imm):
    assert run(imm, "history nobodyhere").startswith("They aren't here, attempting offline history...\n")


def test_multicheck_lists_the_shared_hosts(imm, players, monkeypatch):
    one, two, three = players("Multione"), players("Multitwo"), players("Multithree")
    monkeypatch.setattr(merc, "descriptor_list", [
        FakeDesc(one, "a.home.net", 7), FakeDesc(three, "x.other.org", 9), FakeDesc(two, "b.home.net", 8),
    ])
    assert run(imm, "multicheck") == "[  7  0] Multione@a.home.net\n[  8  0] Multitwo@b.home.net\n2 users\n"
    monkeypatch.setattr(merc, "descriptor_list", [FakeDesc(one, "a.home.net", 7), FakeDesc(two, "b.x.org", 8)])
    assert run(imm, "multicheck") == "No matches were found.\n"
    monkeypatch.setattr(merc, "descriptor_list", [FakeDesc(one, "a.home.net", 7)])
    assert run(imm, "multicheck") == "This command is not usable with only 1 player.\n"


def test_empower_sets_and_takes_the_flag(imm, players):
    mortal = players("Powered")
    assert run(imm, "empower powered yes") == "OK.\n"
    assert mortal.act & PlrFlag(1 << 14)
    assert "You have been empowered by the Immortals.\n" in mortal.captured
    assert "AUTO: Empowered by Wizzy.\n" in kstate().char(mortal).history
    assert run(imm, "empower powered yes") == "They are already empowered.\n"
    assert run(imm, "empower powered no") == "OK.\n"
    assert not mortal.act & PlrFlag(1 << 14)
    assert run(imm, "empower powered no") == "They are not empowered in the first place.\n"
    assert run(imm, "empower powered maybe") == "Syntax: empower <char> <yes/no>\n"


def test_lagout_makes_one_wait(imm, players):
    mortal = players("Spammer")
    mortal.wait = 0
    assert run(imm, "lagout spammer") == ""
    assert mortal.wait == 24


def test_damage_strikes_and_ends_the_fight(imm):
    guard = spawn_mob(CITYGUARD, imm.in_room)
    guard.hit = guard.max_hit = 10000
    try:
        assert run(imm, "damage guard many lightning") == "Damage must be numerical.\n"
        assert run(imm, "damage guard 100") == "Syntax: damage <char> <damage> <noun>\n"
        run(imm, "damage guard 100 lightning")
        assert guard.hit < 10000
        assert imm.fighting is None and guard.fighting is None
    finally:
        guard.extract(True)


def test_access_gives_and_takes_the_builder_channel(imm, players):
    mortal = players("Builder")
    builder = kstate().flag(CommFlag, "builder")
    assert run(imm, "access builder") == "Builder channel given to Builder.\n"
    assert mortal.comm & builder
    assert run(imm, "access builder") == "Builder channel removed from Builder.\n"
    assert not mortal.comm & builder


def test_undeny_brings_one_back_from_the_dead(imm, monkeypatch, tmp_path):
    monkeypatch.setattr(settings, "PLAYER_DIR", str(tmp_path))
    assert run(imm, "undeny Gonner") == "That player file does not exist.\n"
    kept = tmp_path / "dead" / "Gonner"
    kept.mkdir(parents=True)
    (kept / "player.json").write_text("{}")
    assert run(imm, "undeny gonner") == "Gonner has been allowed access.\n"
    assert os.path.isfile(tmp_path / "g" / "Gonner" / "player.json")
    assert not kept.exists()
    assert run(imm, "undeny") == "Load who?\n"


def test_clearreply_clears_the_replies(imm, players, monkeypatch):
    one, two = players("Replyone"), players("Replytwo")
    one.reply = two.reply = imm
    monkeypatch.setattr(merc, "descriptor_list", [FakeDesc(one, "a", 1), FakeDesc(two, "b", 2)])
    assert run(imm, "clearreply") == "Replies from Replyone cleared.\nReplies from Replytwo cleared.\n"
    assert one.reply is None and two.reply is None
    one.reply = imm
    assert run(imm, "clearreply replyone") == "Replies from Replyone cleared.\n"
    assert one.reply is None


def test_smite_takes_life_knocks_down_and_blows_away(imm, players):
    mortal = players("Smitten")
    sword = spawn_item(SWORD, mortal)
    mortal.raw_equip(sword, "main_hand")
    imm.alignment = 1000
    mortal.hit, mortal.mana, mortal.move = 1000, 1000, 1000
    assert run(imm, "smite smitten 80 50 0 sit wield") == (
        "Smitten's %s is blown away!\nSmitten is knocked onto its butt!\nYour will is done, your power felt.\n"
        % sword.short_descr
    )
    said = "".join(mortal.captured)
    assert "Your actions have brought the holy power of Wizzy upon you!\n" in said
    assert "That really did HURT!\n" in said
    assert "Your %s is blown away!\n" % sword.short_descr in said
    assert "You are knocked onto your butt!\n" in said
    assert mortal.hit == 200 and mortal.mana == 500 and mortal.move == 1000
    assert mortal.position == merc.POS_SITTING
    assert sword.instance_id in imm.in_room.items
    assert run(imm, "smite smitten 100") == "Hp percent must be between 0 and 95.\n"
    assert run(imm, "smite wizzy") == "Your reach exceeds your grasp.\n"


def test_classes_lists_each_race_and_its_classes(imm):
    text = run(imm, "classes")
    assert text.startswith("\nhuman:\nwarrior thief zealot paladin anti-paladin ranger channeler assassin ")
    assert "\ndwarf:\nwarrior zealot paladin healer " in text
    assert "\nbat:" not in text


def test_testcrash_raises(imm):
    with pytest.raises(RuntimeError, match="testcrash"):
        run(imm, "testcrash")
    assert imm.captured[0] == "Intentionally crashing the MUD for core dump testing...\n"
