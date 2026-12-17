"""KBK's immortal commands: act_wiz.c, db.c's areset, olc.c, olc_save.c and
sqlite.c (commands/wiz_*.py, lib/wiz_helpers.py)."""

import os

import pytest
from helpers import _room, run, spawn_item, spawn_mob

from rom24 import api, comm, const, handler_game, handler_pc, instance, interp, merc, nanny, settings
from rom24.flags import ActFlag, AffectFlag, CommFlag, OffFlag, PlrFlag, WizFlag

SWORD, CITYGUARD, TROPHY = 3022, 3060, 26010


def kstate():
    return api.pack_module("kbk/lib/state.py")


# --- KBK's own commands of act_wiz.c (commands/wiz_misc.py) ------------------------------------------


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
    monkeypatch.setattr(
        merc,
        "descriptor_list",
        [
            FakeDesc(one, "a.home.net", 7),
            FakeDesc(three, "x.other.org", 9),
            FakeDesc(two, "b.home.net", 8),
        ],
    )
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


# --- Commands that look at or change the world (commands/wiz_world.py) -------------------------------


def room(vnum):
    return instance.rooms[instance.instances_by_room[vnum][0]]


def test_the_world_commands_are_kbks(booted_world):
    for name in (
        "arealinks",
        "areset",
        "arena",
        "copyover",
        "raffects",
        "rastrip",
        "astrip",
        "qcrumble",
        "brands",
        "unbrands",
        "vmstat",
        "vostat",
        "otype",
        "gget",
    ):
        assert interp.cmd_table[name].do_fun.__module__ != "rom24", name
    assert "element" not in interp.cmd_table  # KBK has no do_element (interp.c 101 is commented out)
    assert interp.cmd_table["gget"].show == 0 and interp.cmd_table["arena"].level == 54


def test_astrip_leaves_what_may_not_be_stripped(players):
    god = players("Wwastrip", level=60)
    for name, strippable in (("bless", True), ("armor", False)):
        paf = handler_game.AFFECT_DATA()
        paf.type, paf.duration, paf.level = name, 5, 10
        kstate().affect(paf).strippable = strippable
        god.affect_add(paf)
    assert run(god, "astrip") == "All strippable affects removed from yourself.\n"
    assert [paf.type for paf in god.affected] == ["armor"]
    players("Wwastripped")
    assert run(god, "astrip wwastripped") == "All strippable affects removed from Wwastripped.\n"
    assert run(god, "astrip nobodyhere") == "They aren't here.\n"


def test_rooms_have_no_affects_to_show_or_strip(players):
    god = players("Wwraff", level=60)
    assert run(god, "raffects") == "The room is not affected by anything.\n"
    assert run(god, "rastrip") == "All affects stripped from '%s'.\n" % god.in_room.name
    assert run(god, "rastrip 3001") == "All affects stripped from '%s'.\n" % room(3001).name
    assert run(god, "rastrip 999999") == "No such room exists.\n"


def test_qcrumble_takes_a_carried_thing_quietly(players):
    god = players("Wwqcrumble", level=60)
    victim = players("Wwqvictim")
    sword = spawn_item(SWORD, victim)
    assert run(god, "qcrumble sword") == "Quietly crumble what from whom?\n"
    assert run(god, "qcrumble sword nobody") == "They aren't here.\n"
    assert run(god, "qcrumble shield wwqvictim") == "You can't find it.\n"
    assert run(god, "qcrumble sword wwqvictim") == "A polished steel longsword quietly crumbles into dust.\n"
    assert sword.instance_id not in instance.items and not victim.inventory
    assert victim.captured == []


def test_gget_brings_the_newest_of_a_vnum_and_destroys_its_contents(players):
    god = players("Wwgget", level=60)
    holder = players("Wwgholder")
    holder.in_room.get(holder)
    room(3001).put(holder)
    older = spawn_item(SWORD, holder)
    bag = spawn_item(SWORD, holder)
    inner = spawn_item(3021, bag)
    assert run(god, "gget") == "Get what globally?\n"
    assert run(god, "gget %d" % SWORD) == ""
    assert bag.instance_id in god.inventory and older.instance_id in holder.inventory
    assert inner.instance_id not in instance.items and not bag.inventory
    assert run(god, "gget 999999") == "Object not found.\n"


def test_brands_and_unbrands(players):
    god = players("Wwbrander", level=60)
    victim = players("Wwbranded")
    assert run(god, "brands") == "Syntax: brands <char>\n"
    assert run(god, "brands wwbrander") == "Trying to brand yourself?\n"
    assert run(god, "brands wwbranded") == "You don't have a brand yourself.\n"
    assert run(god, "unbrands wwbranded") == "That person doesn't have a brand.\n"
    # The engine has no brand slot yet: a test puts one on by hand.
    brand = spawn_item(SWORD, god)
    god.raw_equip(brand, "brand")
    try:
        victim.captured.clear()
        assert run(god, "brands wwbranded") == "That person now has your brand.\n"
        copy = victim.get_eq("brand")
        assert copy is not None and copy.vnum == SWORD and copy is not brand
        assert victim.captured == ["You wince in agony as the hot metal brands you!\n"]
        history = kstate().char(victim).history
        assert history.startswith("Added by AUTO (") and history.endswith("AUTO: Branded by Wwbrander.\n\n")
        assert run(god, "brands wwbranded") == "That person already has a brand.\n"
        victim.captured.clear()
        assert run(god, "unbrands wwbranded") == "You have unbranded that person.\n"
        assert victim.get_eq("brand") is None and copy.instance_id not in instance.items
        assert victim.captured == ["Your brand is painfully removed.\n"]
        assert kstate().char(victim).history.endswith("AUTO: Unbranded by Wwbrander.\n\n")
    finally:
        god.unequip(brand, silent=True)
        god.equipped.pop("brand", None)
        victim.equipped.pop("brand", None)
    mortal = players("Wwbrandmortal", level=50)
    assert run(mortal, "brands wwbranded") == "Huh?\n"


def test_vmstat_and_vostat_show_a_fresh_one_and_take_it_away(players):
    god = players("Wwvstat", level=60)
    mobs, items = len(god.in_room.people), len(god.in_room.items)
    shown = run(god, "vmstat %d" % CITYGUARD)
    assert "cityguard" in shown.lower() and "Vnum: %d" % CITYGUARD in shown
    assert len(god.in_room.people) == mobs
    assert run(god, "vmstat guard") == "VMSTAT Mobiles:\nSyntax: vmstat [vnum] or vmstat [name]\n"
    assert run(god, "vmstat 999999") == "No mob has that vnum.\n"
    shown = run(god, "vostat %d" % SWORD)
    assert "Vnum: %d" % SWORD in shown and len(god.in_room.items) == items
    assert "Vnum: %d" % SWORD in run(god, "vostat polished steel longsword")
    assert run(god, "vostat") == "VOSTAT Objects:\nSyntax: vostat [vnum] or vostat [name]\n"
    assert run(god, "vostat 999999") == "No object has that vnum.\n"
    assert run(god, "vostat zzqqnothing") == "No objects by that name were found.\n"


def test_otype_lists_objects_of_a_type(players):
    god = players("Wwotype", level=60)
    sword = instance.item_templates[SWORD]
    row = "Area [%-25s] %5d (%3d/%3d) %-12s L%2d - %s\n" % (
        sword.area,
        SWORD,
        api.pack_module("kbk/hooks/limits.py").real_copies(SWORD),
        sword.packs["kbk"].limit,
        sword.material,
        sword.level,
        sword.short_descr,
    )
    assert row in run(god, "otype weapon sword")
    assert row not in run(god, "otype weapon dagger")
    assert run(god, "otype weapon spoon") == "No such weapon type.\n"
    assert run(god, "otype armor") == "No such armor type.\n"
    assert "Area [" in run(god, "otype armor finger")
    assert run(god, "otype clothing") == "Unknown Type.\n"
    assert run(god, "otype") == "Type 'help otype' for usage.\n"


def test_areset_resets_an_area_by_file_or_number(players, monkeypatch):
    god = players("Wwareset", level=60)
    assert run(god, "areset") == (
        "Please choose an area to reset.\nSyntax: areset <filename>.\nSyntax: areset <vnum>.\n"
    )
    monkeypatch.setattr("rom24.game_utils.number_range", lambda low, high: 2)
    midgaard = god.in_room.in_area if god.in_room.in_area.name == "Midgaard" else room(3001).in_area
    assert run(god, "areset midgaard.are") == "Area: Midgaard has been reset.\n"
    assert midgaard.age == 2
    areas = sorted(instance.areas.values(), key=lambda area: area.index)
    assert run(god, "areset %d" % areas.index(midgaard)) == "Area: Midgaard has been reset.\n"
    assert run(god, "areset nosuch.are") == ""


def test_arealinks_lists_the_exits_into_other_areas(players, monkeypatch, tmp_path):
    god = players("Wwlinks", level=60)
    shown = run(god, "arealinks 3001")
    assert shown and all(line.startswith("Midgaard (") and " links " in line for line in shown.splitlines())
    assert " links down to " not in shown  # KBK looks north to up only
    assert run(god, "arealinks 0") == "The vnum must be between 1 and 65536.\n"
    assert run(god, "arealinks 999999") == "The vnum must be between 1 and 65536.\n"
    assert run(god, "arealinks zzqqnoarea") == "There is no such area.\n"
    everything = run(god, "arealinks all")
    assert "*** Midgaard (3000 to 3399) ***\n" in everything
    monkeypatch.setattr(settings, "SYSTEM_DIR", str(tmp_path))
    assert run(god, "arealinks midgaard ../links.txt") == ""
    assert (tmp_path / "links.txt").read_text() == shown


def test_arena_takes_players_in_and_out(players, monkeypatch):
    god = players("Wwarena", level=60)
    fighter = players("Wwfighter", level=30)
    newbie = players("Wwnewbie", level=10)
    kstate().char(fighter).newbie = False
    kstate().char(god).newbie = False
    for one in (god, fighter, newbie):
        monkeypatch.setattr(one.desc, "is_connected", lambda *args: True)
    monkeypatch.setattr(merc, "descriptor_list", [god.desc, fighter.desc, newbie.desc])
    monkeypatch.setattr(settings, "WIZLOCK", False)
    start = newbie.in_room
    out = run(god, "arena")
    assert out.startswith("ARENA> ARENA MODE STARTING UP...\n")
    assert "Game enters arena mode.\nARENA> WELCOME TO THE COLISEUM.\n" in out
    assert fighter.in_room.vnum == 26000 and god.in_room.vnum == 26060 and newbie.in_room is start
    assert kstate().char(fighter).ghost_timer == 2 and kstate().char(god).ghost_timer == 0  # KBK act_wiz.c 6142
    kstate().char(fighter).ghost_timer = 0
    assert settings.WIZLOCK
    spawn_item(TROPHY, fighter)
    spawn_item(TROPHY, fighter)
    fighter.captured.clear()
    out = run(god, "arena")
    assert out.startswith("ARENA> ARENA MODE SHUTTING DOWN...\nARENA> Results for Arena:\nARENA> ------------------\n")
    assert "ARENA> Wwfighter: 2 kill(s)\n" in out and "ARENA> Wwnewbie: 0 kill(s)\n" in out
    assert "Wwarena:" not in out and out.endswith("Game exits arena mode.\n")
    assert fighter.in_room.vnum == 3014 and newbie.in_room.vnum == 3014 and god.in_room.vnum == 1200
    assert kstate().char(fighter).ghost_timer == kstate().char(newbie).ghost_timer == 2  # KBK act_wiz.c 6180
    assert not any(instance.items[i].vnum == TROPHY for i in fighter.inventory)
    assert not settings.WIZLOCK


def test_copyover_says_how_this_game_does_it(players):
    god = players("Wwcopyover", level=60)
    out = run(god, "copyover")
    assert "reload <pack>" in out and "reboot" in out


@pytest.mark.parametrize("name", ["arealinks", "copyover", "brands", "qcrumble"])
def test_mortals_cannot(players, name):
    mortal = players("Wwmortal%s" % name[:3], level=50)
    assert run(mortal, name) == "Huh?\n"


def test_vmstat_takes_away_only_the_mob_it_made(players):
    god = players("Wwvmstatmob", level=60)
    guard = spawn_mob(CITYGUARD, god.in_room)
    assert "Vnum: %d" % CITYGUARD in run(god, "vmstat %d" % CITYGUARD)
    assert guard.instance_id in instance.characters
    guard.extract(True)


# --- KBK's versions of stock's commands, part one (commands/wiz_changed_a.py) ------------------------


class _Desc:
    """A playing connection for sockets and reboot."""

    def __init__(self, character):
        self.character = character
        self.original = None
        self.fileno = 7
        self.address = "10.0.0.9"
        self.host = "far.away"

    def is_connected(self, state):
        return state == nanny.con_playing

    def send(self, text):
        self.character.captured.append(text)


@pytest.fixture
def glog(monkeypatch, tmp_path):
    monkeypatch.setattr(settings, "SYSTEM_DIR", str(tmp_path))
    return tmp_path / "glog.txt"


def test_sockets_hides_the_address_below_60_and_is_for_59(players, said, monkeypatch):
    imm = players("Sockimm", level=60)
    bob = players("Sockbob", level=10)
    monkeypatch.setattr(merc, "descriptor_list", [_Desc(bob)])
    race = const.pc_race_table["human"].who_name
    guild = const.guild_table["warrior"].who_name
    imm.trust = imm.level = 59
    run(imm, "sockets")
    assert said(
        imm
    ) == "[  7            Playing    0 %5s %s] unknown         Sockbob@unknown\nTotal of 1 user online.\n" % (
        race,
        guild,
    )
    imm.trust = imm.level = 58
    assert run(imm, "sockets") == "Huh?\n"


def test_sockets_line_at_level_60(players, said, monkeypatch):
    imm = players("Sockimp", level=60)
    bob = players("Sockann", level=10)
    monkeypatch.setattr(merc, "descriptor_list", [_Desc(bob)])
    race = const.pc_race_table["human"].who_name
    guild = const.guild_table["warrior"].who_name
    assert run(
        imm, "sockets"
    ) == "[  7            Playing    0 %5s %s] 10.0.0.9        Sockann@far.away\nTotal of 1 user online.\n" % (
        race,
        guild,
    )
    assert run(imm, "sockets nobody") == "No one by that name is connected.\n"


def test_outfit_dresses_any_level_and_waits_80_hours(players, said):
    ch = players("Outfitter", level=45)  # the engine's wear asks for the newbie armor's level (see do_outfit)
    run(ch, "outfit")
    out = said(ch)
    assert out.startswith("You wear a rusted newbie breastplate on your torso.\n")
    assert out.endswith(
        "You have been equipped by the gods.\n"
        "You may buy weapons and instruments one south and one up from the recall pit in Midgaard.\n"
    )
    assert ch.get_eq("body").vnum == 1210
    assert ch.get_eq("collar").vnum == 1213
    assert ch.get_eq("off_hand").vnum == 1220
    carried = sorted(instance.items[i].vnum for i in ch.inventory if instance.items[i].equipped_to is None)
    assert carried == [1205, 1222]
    paf = next(paf for paf in ch.affected if paf.type == "outfit")
    assert paf.duration == 80 and paf.bitvector == AffectFlag.INFRARED
    assert kstate().affect(paf).affect_list_msg == "grants newbie gear"
    assert kstate().affect(paf).aftype == kstate().AFT_SKILL
    assert run(ch, "outfit") == "You cannot yet reequip yourself.\n"


def test_advance_down_starts_again_with_kbks_numbers(players, said):
    imm = players("Advimm", level=60)
    bob = players("Advbob", level=20)
    bob.practice = bob.train = 7
    bob.trust = 0
    run(imm, "advance Advbob 5")
    assert said(imm) == "You lower their level!\n"
    told = said(bob)
    assert told.startswith("**** OOOOHHHHHHHHHH  NNNNOOOO ****\n") and told.endswith("You are now level 5.\n")
    assert bob.level == 5 and bob.perm_hit >= 10
    assert kstate().char(bob).exp_total == 1
    per_level = api.pack_module("kbk/hooks/experience.py").per_level("human", "warrior", 5)
    assert bob.exp == per_level * 5
    run(imm, "advance Advbob 7")
    assert said(imm) == "You raise their level!\n"
    assert said(bob).startswith("**** OOOOHHHHHHHHHH  YYYYEEEESSS ****\n")
    assert run(imm, "advance Advbob 61") == "Level must be 1 to 60.\n"


def test_afk_is_for_immortals_and_tells_wiznet(players, said):
    imm = players("Afkimm", level=52)
    run(imm, "afk")
    assert said(imm) == "AFK set.\n" and imm.comm & CommFlag.AFK
    out = run(imm, "afk")
    assert out.startswith("AFK removed.\n") and not imm.comm & CommFlag.AFK
    mortal = players("Afkmortal", level=51)
    assert run(mortal, "afk") == "Huh?\n"


def test_deny_writes_history_and_keeps_the_file_among_the_dead(players, said):
    imm = players("Denyimm", level=60)
    bob = players("Denybob", level=10)
    bob.save(force=True)
    run(imm, "deny Denybob")
    assert said(imm).startswith("OK.\n")
    assert bob.instance_id not in instance.characters
    dead = os.path.join(settings.PLAYER_DIR, "dead", "Denybob")
    assert os.path.isdir(dead)
    with open(os.path.join(dead, "player.json"), encoding="utf-8") as fp:
        text = fp.read()
    assert "AUTO: Denied by Denyimm." in text and "Added by AUTO" in text


def test_flag_reads_a_fourth_word_and_tells_each_change(players, said):
    imm = players("Flagimm", level=60)
    bob = players("Flagbob", level=10)
    # "+" is the fourth word, which KBK drops: holylight toggles.
    run(imm, "flag char Flagbob plr + holylight")
    assert said(imm) == "You set that flag.\n" and bob.act & PlrFlag.HOLYLIGHT
    run(imm, "flag char Flagbob plr x - holylight")
    assert said(imm) == "You removed that flag.\n" and not bob.act & PlrFlag.HOLYLIGHT
    assert run(imm, "flag char Flagbob aff x sanctuary") == "That's not an acceptable flag.\n"
    assert run(imm, "flag char Flagbob off x bash") == "OFF can't be set on PCs.\n"
    said(imm)
    run(imm, "flag char Flagbob plr x = nosummon")
    assert said(imm) == "You set that flag.\n"
    assert bob.act & PlrFlag.NPC == 0 and bob.act & PlrFlag.NOSUMMON


def test_flag_sets_a_mobs_off_flags_and_an_objects_restricts(players, said):
    imm = players("Flagger", level=60)
    guard = spawn_mob(CITYGUARD, imm.in_room)
    try:
        guard.off_flags &= ~OffFlag.BASH
        run(imm, "flag mob cityguard off x + bash")
        assert said(imm) == "You set that flag.\n" and guard.off_flags & OffFlag.BASH
    finally:
        guard.extract(True)
    sword = spawn_item(SWORD, imm)
    sword.packs["kbk"].restrict = []
    run(imm, "flag obj sword restricts x + human_only AP_only")
    assert said(imm) == "You set that flag.\nYou set that flag.\n"
    assert sword.packs["kbk"].restrict == ["human", "anti_paladin"]
    assert run(imm, "flag obj sword weaponflags x + flaming") == "You set that flag.\n"
    assert run(imm, "flag obj sword extra x + glow") == "That's not an acceptable flag.\n"
    assert run(imm, "flag thing sword wear x take").startswith("Syntax:\n  flag mob")


def test_reboo_and_reboot(players, said, monkeypatch):
    imm = players("Rebootimm", level=60)
    assert run(imm, "reboo") == (
        "If you want to REBOOT, spell it out.\nUse: 'reboot nosave',if you don't want players saved at reboot.\n"
    )
    monkeypatch.setattr(comm, "done", False)
    monkeypatch.setattr(comm, "shutdown_reason", None)
    closed = []
    monkeypatch.setattr(comm, "close_socket", lambda d: closed.append(d))
    desc = _Desc(imm)
    monkeypatch.setattr(merc, "descriptor_list", [desc])
    imm.affected_by = AffectFlag(0)
    out = run(imm, "reboot nosave")
    assert "Rebooting now!" in out
    assert comm.done is True and comm.shutdown_reason == "reboot by Rebootimm"
    assert closed == [desc]


def test_shutdown_says_shutting_down(players, said, monkeypatch, tmp_path):
    imm = players("Shutimm", level=60)
    monkeypatch.setattr(comm, "done", False)
    monkeypatch.setattr(comm, "shutdown_reason", None)
    monkeypatch.setattr(comm, "close_socket", lambda d: None)
    monkeypatch.setattr(merc, "descriptor_list", [_Desc(imm)])
    monkeypatch.setattr(settings, "SHUTDOWN_FILE", str(tmp_path / "shutdown.txt"))
    assert "Shutting down now!" in run(imm, "shutdown")
    assert (tmp_path / "shutdown.txt").read_text().endswith("Shutimm: Shutting down now!\n")
    assert comm.done is True


def test_set_and_load_go_in_the_gods_log(players, said, glog):
    imm = players("Setimm", level=60)
    assert run(imm, "set").startswith("Syntax:\n  set mob/char   <name> <field> <value>\n")
    run(imm, "load obj 3022")
    assert glog.read_text() == "SET: Setimm is setting .\nLOAD: Setimm is loading obj 3022.\n"
    assert any(instance.items[i].vnum == SWORD for i in imm.inventory)


def test_force_refuses_a_mobs_command(players, said):
    imm = players("Forceimm", level=60)
    players("Forcebob", level=10)
    assert run(imm, "force Forcebob mob echo hi") == "That will NOT be done.\n"
    assert run(imm, "force Forcebob delete") == "That will NOT be done.\n"
    assert run(imm, "force Forcebob mobile") != "That will NOT be done.\n"


# --- KBK's versions of stock's commands, part two (commands/wiz_changed_b.py) ------------------------


@pytest.fixture
def make_imm(players):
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


def test_the_changed_b_commands_are_kbks(booted_world):
    for name, level in (
        ("purge", merc.L4),
        ("restore", merc.L5),
        ("transfer", merc.L5),
        ("peace", merc.L6),
        ("poofin", merc.L8),
        ("poofout", merc.L8),
        ("gecho", merc.L8),
        ("zecho", merc.L4),
        ("mwhere", merc.IM),
        ("stat", merc.IM),
        ("vnum", merc.L5),
        ("string", merc.L5),
        ("wiznet", merc.IM),
    ):
        assert interp.cmd_table[name].level == level, name
        # gecho and vnum are core's under KBK's row; transfer is core's, with hooks/commands.py's refusal
        here = {
            "gecho": "kbk/commands/stock_rows.py",
            "vnum": "kbk/commands/stock_rows.py",
            "transfer": "core/commands/do_transfer.py",
        }
        assert interp.COMMANDS.source(name) == here.get(name, "kbk/commands/wiz_changed_b.py"), name


def test_purge_spares_a_charmed_mob(make_imm, mobs, said):
    ch = make_imm()
    empty = next(room for room in instance.rooms.values() if not room.people and not room.items)
    ch.in_room.get(ch)
    empty.put(ch)
    plain, charmed = mobs(ch.in_room), mobs(ch.in_room)
    charmed.affected_by |= AffectFlag.CHARM
    run(ch, "purge")
    assert said(ch) == "Ok.\n"
    assert plain.instance_id not in instance.characters
    assert charmed.instance_id in instance.characters


def test_restore_all_needs_trust_58(make_imm, players, said):
    ch = make_imm(level=57)
    other = players("Wizhurt")
    other.hit = 1
    run(ch, "restore all")  # under 58, "all" is a name to find
    assert said(ch) != "All active players restored.\n" and other.hit == 1
    ch.trust = 58
    run(ch, "restore all")
    assert said(ch) == "All active players restored.\n"
    run(ch, "restore wizhurt")
    assert said(ch) == "Ok.\n" and other.hit == other.max_hit


def test_transfer_refuses_a_player_of_ones_level(make_imm, players, mobs, said):
    ch = make_imm(level=55)
    peer = players("Wizpeer", level=55)
    run(ch, "transfer wizpeer 3001")
    assert said(ch) == "They are too high for you to mess with.\n"
    low = players("Wizlow", level=20)
    run(ch, "transfer wizlow 3001")
    assert said(ch).endswith("Ok.\n") and low.in_room.vnum == 3001
    assert peer.in_room is ch.in_room


def test_peace_makes_a_mob_forget_its_foe(make_imm, mobs, said):
    ch = make_imm()
    mob = mobs(ch.in_room)
    mob.act |= ActFlag.AGGRESSIVE
    kstate().char(mob).last_fought = ch.instance_id
    run(ch, "peace")
    assert said(ch) == "Ok.\n"
    assert kstate().char(mob).last_fought == 0
    assert not mob.act & ActFlag.AGGRESSIVE


def test_poofin_and_poofout_need_no_name(make_imm, said):
    ch = make_imm()
    run(ch, "poofin A storm rolls in.")
    assert said(ch) == "Your poofin is now A storm rolls in.\n"
    assert ch.bamfin == "A storm rolls in."
    run(ch, "poofout The storm is gone.")
    assert said(ch) == "Your poofout is now The storm is gone.\n"


def test_zecho_prefix_only_when_a_player_echoes(make_imm, mobs, monkeypatch):
    ch = make_imm()
    god = make_imm("Wizgod", level=60)
    conn = _Playing(god)
    monkeypatch.setattr(merc, "descriptor_list", [conn])
    run(ch, "zecho The earth shakes.")
    assert "".join(conn.sent) == "zone> The earth shakes.\n"
    conn.sent.clear()
    mob = mobs(ch.in_room)
    mob.do_zecho("The earth rumbles.")
    assert "".join(conn.sent) == "The earth rumbles.\n"


def test_gecho_is_level_l8(make_imm, monkeypatch):
    ch = make_imm(level=52)
    conn = _Playing(ch)
    monkeypatch.setattr(merc, "descriptor_list", [conn])
    run(ch, "gecho Hello world.")
    assert "".join(conn.sent) == "global> Hello world.\n"


def test_mwhere_finds_a_player_by_own_name(make_imm, players, said):
    ch = make_imm()
    other = players("Wizseen")
    other.true_name = "Wizseen"
    other.name = "Masked"
    out = run(ch, "mwhere wizseen")
    assert out.startswith("  1) [[    0]] Masked")
    assert run(ch, "mwhere masked") == "You didn't find any masked.\n"


def test_stat_syntax(make_imm):
    ch = make_imm()
    assert "  stat mob/char <name>\n" in run(ch, "stat")


def test_vnum_syntax(make_imm):
    ch = make_imm()
    assert run(ch, "vnum") == "Syntax:\n  vnum obj <name>\n  vnum mob <name>\n  vnum skill <skill or spell>\n"


def test_string_a_players_name_and_an_owner(make_imm, players, said):
    ch = make_imm()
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


def test_wiznet_kbks_table(make_imm, said):
    ch = make_imm(level=55)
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


# --- OLC, asave and sqlite (commands/wiz_olc.py) -----------------------------------------------------


def move(ch, vnum):
    ch.in_room.get(ch)
    _room(vnum).put(ch)


def test_the_editors_say_how_an_area_is_edited_here(players):
    god = players("Olcgod", level=60)
    for command in ("edit room", "aedit", "redit 3001", "medit 3000", "oedit 3000", "asave changed"):
        out = run(god, command)
        assert "src/packs/kbk/areas" in out and "reload kbk/<area>" in out, command
    assert "progs.py" in run(god, "progset obj 3000 wear_prog none")


def test_alist_lists_each_area(players):
    god = players("Olcalist", level=60)
    out = run(god, "alist")
    assert out.startswith("[Num] [Area Name                  ] (lvnum-uvnum) [Filename  ] Sec [Builders  ]\n")
    midgaard = next(area for area in instance.areas.values() if area.name == "Midgaard")
    line = "[%3d] %-29.29s (%-5d-%5d) %-12.12s [9] [None      ]\n" % (
        midgaard.index,
        "Midgaard",
        3000,
        3399,
        "midgaard.are",
    )
    assert line in out
    assert out.count("\n") == len(instance.areas) + 1


def test_alist_free_lists_the_vnums_no_area_has(players):
    god = players("Olcfree", level=60)
    out = run(god, "alist free")
    assert out.startswith("[lvnum-uvnum] Total\n------------- -----\n")
    top = max(area.max_vnum for area in instance.areas.values())
    last = out.splitlines()[-1]
    assert last == "[%-5d-%5d] %5d" % (top + 1, 99999, (99999 - top + 1) + 1)


def test_resets_lists_the_rooms_resets(players):
    god = players("Olcresets", level=60)
    move(god, 3106)
    out = run(god, "resets")
    lines = out.splitlines()
    assert lines[0] == "Resets: M = mobile, R = room, O = object, P = pet, S = shopkeeper"
    assert lines[1].startswith(" No.  Loads    Description")
    baker = instance.npc_templates[3100]
    room = instance.room_templates[3106]
    assert lines[3] == "[ 1] M[ 3100] %-13.13s in room             R[ 3106]  1- 1 %-15.15s" % (
        baker.short_descr,
        room.name,
    )
    item = instance.item_templates[3100]
    assert lines[4] == "[ 2] O[ 3100] %-13.13s in the inventory of S[ 3100]       %-15.15s" % (
        item.short_descr,
        baker.short_descr,
    )
    # the 7th: the object on the floor of 3106
    floor = instance.item_templates[3200]
    assert lines[9] == "[ 7] O[ 3200] %-13.13s in room             R[ 3106]       %-15.15s" % (
        floor.short_descr,
        room.name,
    )
    assert "Edit it there" in run(god, "resets 1 delete")


def test_resets_of_a_room_with_none(players):
    god = players("Olcnone", level=60)
    olc = api.pack_module("kbk/commands/wiz_olc.py")
    move(god, next(v for v in sorted(instance.room_templates) if v >= 3000 and not olc.room_resets(v)))
    assert run(god, "resets") == "No resets in this room.\n"
    assert run(god, "resets nonsense") == ""  # KBK: a word that is no number does nothing


def test_cabalstat(players):
    god, leader, member = players("Olccgod", level=60), players("Olccleader"), players("Olccmember", level=40)
    kstate().char(leader).cabal = kstate().char(member).cabal = "knight"
    try:
        member.save(force=True)
        leader.save(force=True)
        assert run(god, "cabalstat") == "You must either specify a cabal or be a member of a cabal.\n"
        assert run(god, "cabalstat nosuch") == "No such cabal.\n"
        out = run(god, "cabalstat knight")
        assert out.startswith("Member Name     Last Login\n-----------     ----------\n")
        assert "Olccleader      " in out and "Olccmember      " in out
        assert out.endswith("\nTotal Members Found: 2.\n")
        assert run(leader, "cabalstat") == "You aren't the leader of your cabal.\n"
        kstate().char(leader).induct = 5
        out = run(leader, "cabalstat")
        assert "Olccmember" in out and out.endswith("Total Members Found: 2.\n")
        member.level = 51  # above the leader: not shown to it
        member.save(force=True)
        assert run(leader, "cabalstat").endswith("Total Members Found: 1.\n")
        assert run(players("Olccnone"), "cabalstat") == "You aren't in a cabal.\n"
    finally:
        handler_pc.retire_pfile("Olccleader")
        handler_pc.retire_pfile("Olccmember")


def test_charmed_lists_the_saved_pet(players):
    from helpers import spawn_mob

    god, owner = players("Olcchgod", level=60), players("Olccharm")
    assert run(god, "charmed") == "Syntax: charmed <player name>\n"
    owner.save(force=True)
    pet = None
    try:
        assert run(god, "charmed Olccharm") == "No charmed mobs have been recorded for Olccharm.\n"
        pet = spawn_mob(3062, owner.in_room)
        owner.pet = pet.instance_id
        owner.save(force=True)
        out = run(god, "charmed Olccharm")
        assert out == (
            "Num Vnum     Charmed Name\n--------------------------------------------------\n"
            "1 ) 3062   - %s\n" % pet.short_descr
        )
    finally:
        owner.pet = None
        handler_pc.retire_pfile("Olccharm")
        if pet is not None:
            pet.extract(True)


def test_ltrack_and_pktrack_say_what_is_kept(players):
    god = players("Olctrack", level=60)
    assert run(god, "ltrack someone nobody") == "No matching results were found.\n"  # the log: test_creation.py
    assert run(god, "pktrack wins someone") == "No results found.\n"  # the log: test_sys_fight.py
