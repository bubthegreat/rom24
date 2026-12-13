"""KBK's immortal commands of act_wiz.c and db.c that look at or change the
world (commands/wiz_world.py)."""

import pytest
from helpers import run, spawn_item, spawn_mob

from rom24 import api, handler_game, instance, interp, merc, settings

SWORD, CITYGUARD, TROPHY = 3022, 3060, 26010


def kstate():
    return api.pack_module("kbk/lib/state.py")


def room(vnum):
    return instance.rooms[instance.instances_by_room[vnum][0]]


def test_the_commands_are_kbks(booted_world):
    for name in ("arealinks", "areset", "arena", "copyover", "raffects", "rastrip", "astrip", "qcrumble",
                 "brands", "unbrands", "vmstat", "vostat", "otype", "gget"):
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
        sword.area, SWORD, api.pack_module("kbk/hooks/limits.py").real_copies(SWORD), sword.packs["kbk"].limit, sword.material, sword.level, sword.short_descr)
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
    assert settings.WIZLOCK
    spawn_item(TROPHY, fighter)
    spawn_item(TROPHY, fighter)
    fighter.captured.clear()
    out = run(god, "arena")
    assert out.startswith("ARENA> ARENA MODE SHUTTING DOWN...\nARENA> Results for Arena:\nARENA> ------------------\n")
    assert "ARENA> Wwfighter: 2 kill(s)\n" in out and "ARENA> Wwnewbie: 0 kill(s)\n" in out
    assert "Wwarena:" not in out and out.endswith("Game exits arena mode.\n")
    assert fighter.in_room.vnum == 3014 and newbie.in_room.vnum == 3014 and god.in_room.vnum == 1200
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
