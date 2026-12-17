"""Part remainder: KBK's bodies of hit, wield, wizhelp, credits, teleport,
freset and info (commands/remainder_commands.py), its holy word
(spells/remainder_holy_word.py), its wielding (lib/remainder_helpers.py) and
the rules of its handler.c (hooks/remainder_handler.py)."""

import re

import pytest
from helpers import _room, pin_range, run, spawn_item, spawn_mob

from rom24 import api, fight, game_utils, handler_game, hooks, instance, merc, prog_triggers
from rom24.flags import AffectFlag, ExtraFlag

SWORD, STAFF, TORCH, BAG = 3022, 3028, 3030, 3032
CITYGUARD, VAGABOND = 3060, 3063
TEMPLE, ALTAR = 3001, 3054


def kstate():
    return api.pack_module("kbk/lib/state.py")


@pytest.fixture
def mob(booted_world):
    made = []

    def make(vnum=VAGABOND, room=None, level=None):
        one = spawn_mob(vnum, room or _room(TEMPLE), level=level)
        made.append(one)
        return one

    yield make
    for one in made:
        if one.instance_id in instance.characters:
            fight.stop_fighting(one, True)
            one.extract(True)


def affect(ch, name, bit=0, level=30):
    ch.affect_add(
        handler_game.AFFECT_DATA(
            where=merc.TO_AFFECTS,
            type=name,
            level=level,
            duration=10,
            location=merc.APPLY_NONE,
            modifier=0,
            bitvector=bit,
        )
    )


# --- hit -------------------------------------------------------------------------------------


def test_hit_switches_to_another_who_fights_one(players, mob):
    ch = players("Switcher")
    first, second = mob(room=ch.in_room), mob(room=ch.in_room)
    assert run(ch, "hit vagabond") == "You're not fighting anyone.\n"
    fight.set_fighting(ch, first)
    fight.set_fighting(first, ch)
    ch.position = merc.POS_FIGHTING
    assert run(ch, "hit") == "Switch targets to whom?\n"
    assert run(ch, "hit self") == "Are you crazy?\n"
    # The newest is first in the room: "vagabond" is the second one.
    assert run(ch, "hit vagabond") == "That person isn't fighting you.\n"
    fight.set_fighting(second, ch)
    assert run(ch, "hit vagabond") == ""
    assert ch.fighting is second


# --- wield -----------------------------------------------------------------------------------


def test_wield_says_kbks_words(players):
    ch = players("Wielder")
    assert run(ch, "wield") == "Wield what?\n"
    assert run(ch, "wield nothing") == "You do not have that item.\n"
    torch = spawn_item(TORCH, ch)
    assert run(ch, "wield torch") == "You can't wield that.\n"
    assert torch.equipped_to is None


def test_wield_a_sword_and_the_skill_line(players):
    ch = players("Swordsman")
    ch.learned["sword"] = 90
    sword = spawn_item(SWORD, ch)
    name = sword.short_descr
    assert run(ch, "wield sword") == "You wield %s.\nYou feel quite confident with %s.\n" % (name, name)
    assert ch.get_eq("main_hand") is sword


def test_a_staff_takes_both_hands(players):
    """KBK act_obj.c 4527: a staff frees the other hand; the staff skill
    (not the spear's) says how well."""
    ch = players("Staffer")
    ch.learned["staff"] = 10
    torch = spawn_item(TORCH, ch)
    ch.equip(torch, to_loc="light")
    staff = spawn_item(STAFF, ch)
    text = run(ch, "wield staff")
    assert text == ("You stop using a torch.\nYou wield a wooden staff.\nYou fumble and almost drop a wooden staff.\n")
    assert ch.get_eq("main_hand") is staff and ch.get_eq("light") is None


# --- wizhelp ---------------------------------------------------------------------------------


def test_wizhelp_lists_by_level_five_to_a_line(players):
    imm = players("Wizlister", level=60)
    lines = run(imm, "wizhelp").splitlines()
    assert lines[0].startswith("(52) ")
    assert all(line.count("(") <= 5 for line in lines)
    assert lines[0].count("(") == 5
    levels = [int(level) for level in re.findall(r"\((\d\d)\)", "".join(lines))]
    assert levels == sorted(levels)
    low = players("Wizlow", level=52)
    assert "(53)" not in run(low, "wizhelp")


# --- credits ---------------------------------------------------------------------------------


def test_credits_of_a_bounty_hunter(players):
    ch = players("Creditless")
    assert run(ch, "credits") == "You are not in that cabal.\n"
    kstate().char(ch).cabal = "bounty"
    kstate().char(ch).bounty_credits = 250
    assert run(ch, "credits") == (
        "Neophyte        - 0\nHunter          - 200\nMaster          - 500\nSensei          - 1000\n"
        "You have 250 bounty credits.\n"
    )


def test_an_immortal_reads_and_sets_credits(players):
    imm, hunter = players("Credimm", level=60), players("Credhunt")
    assert run(imm, "credits credhunt") == "Credhunt has 0 bounty credits.\n"
    assert run(imm, "credits credhunt 77") == "Credhunt now has 77 bounty credits.\n"
    assert kstate().char(hunter).bounty_credits == 77
    assert run(imm, "credits nobodyhere") == "They aren't here.\n"


# --- teleport --------------------------------------------------------------------------------


def test_teleport_sends_one_to_a_random_room(players, monkeypatch):
    imm, mortal = players("Porter", level=60), players("Ported")
    target = _room(ALTAR)
    monkeypatch.setattr(api.pack_module("kbk/lib/sys_world.py"), "random_room", lambda ch: target)
    assert run(imm, "teleport") == "Teleport who?\n"
    mortal.captured.clear()
    run(imm, "teleport ported")
    assert mortal.in_room is target
    assert "".join(mortal.captured).startswith("Whoosh, The world spins around you and you are somewhere else!\n")


# --- freset ----------------------------------------------------------------------------------


def test_freset_names_the_area_and_tells_the_implementors(players, monkeypatch):
    imm, imp = players("Resetter", level=55), players("Implor", level=60)
    pin_range(monkeypatch, lambda a, b: b)
    area = imm.in_area
    imp.captured.clear()
    assert run(imm, "freset") == "Area: %s reset.\n" % area.name
    assert area.age == 3
    assert "Area: %s reset by Resetter.\n" % area.name in imp.captured


# --- info ------------------------------------------------------------------------------------


def test_info_lists_the_areas_rooms(players):
    imm = players("Infoer", level=60)
    assert run(imm, "info").startswith("Syntax:                 Short Description:\n")
    text = run(imm, "info room")
    assert text.startswith("Vnum    Heal  Mana  Room Name\n")
    assert (
        "[%5d] [%3d] [%3d] %s\n" % (imm.in_room.vnum, imm.in_room.heal_rate, imm.in_room.mana_rate, imm.in_room.name)
        in text
    )
    assert run(imm, "info nonsense") == "Syntax: info room|rflag|obj|type|mob\n"
    assert run(imm, "info type").startswith("Possible object types are:\n\nlight         scroll")
    assert run(imm, "info type jukebox").endswith("No object of this type found in this area.\n")


# --- holy word -------------------------------------------------------------------------------


def test_holy_word_of_a_good_caster(players, mob):
    """KBK commune.c 678-738: the good get frenzy, bless and sanctuary at 60;
    the caster keeps nine tenths."""
    caster, friend = players("Holyone"), players("Holyfriend")
    caster.alignment = friend.alignment = 500
    caster.hit, caster.mana, caster.move = 1000, 1000, 1000
    friend.captured.clear()
    api.pack_module("kbk/lib/magic.py").cast_spell("holy word", 40, caster, None, merc.TARGET_NONE)
    assert "You utter a word of divine power.\n" in caster.captured
    assert "You feel more powerful.\n" in friend.captured
    for name in ("frenzy", "bless", "sanctuary"):
        assert any(paf.type == name and paf.level == 60 for paf in friend.affected), name
    assert "You feel drained.\n" in caster.captured
    assert (caster.hit, caster.mana, caster.move) == (900, 900, 900)


def test_holy_word_of_an_evil_caster_is_unholy(players):
    caster = players("Unholyone")
    caster.alignment = -500
    api.pack_module("kbk/lib/magic.py").cast_spell("holy word", 40, caster, None, merc.TARGET_NONE)
    assert "You utter a word of unholy power.\n" in caster.captured


# --- can_see and can_see_obj -----------------------------------------------------------------


def test_camouflage_hides_from_one_without_acute_vision(players):
    seer, hider = players("Seeker"), players("Camoed")
    hider.affected_by |= kstate().flag(AffectFlag, "camouflage")
    assert not seer.can_see(hider)
    affect(seer, "acute vision")
    assert seer.can_see(hider)


def test_hiding_works_in_a_fight_and_sneaking_is_no_roll(players, mob, monkeypatch):
    """KBK can_see: no sneak roll at all (stock rolls one), and hide hides
    a fighter too."""
    seer, hider = players("Seekertwo"), players("Hider")
    monkeypatch.setattr(game_utils, "number_percent", lambda: pytest.fail("a draw"))
    hider.affected_by |= AffectFlag.SNEAK
    assert seer.can_see(hider)
    hider.affected_by |= AffectFlag.HIDE
    hider.fighting = mob()
    assert not seer.can_see(hider)


def test_earthfade_and_duo_dimension_hide(players):
    seer, hider = players("Seekerthree"), players("Faded")
    affect(hider, "earthfade")
    affect(seer, "acute vision")
    assert not seer.can_see(hider)  # acute vision sees through only for an elementalist
    hider.affect_strip("earthfade")
    affect(hider, "duo dimension")
    assert not seer.can_see(hider)


def test_forest_blending_rolls(players, monkeypatch):
    seer, hider = players("Seekerfour", level=20), players("Blender", level=20)
    affect(hider, "forest blending")
    hider.learned["forest blending"] = 100
    monkeypatch.setattr(game_utils, "number_percent", lambda: 49)  # blend 50
    assert not seer.can_see(hider)
    monkeypatch.setattr(game_utils, "number_percent", lambda: 50)
    assert seer.can_see(hider)


def test_an_immortal_sees_what_only_the_dead_see(players):
    imm, mortal = players("Deadseer", level=60), players("Livingone")
    thing = spawn_item(TORCH, imm.in_room)
    thing.value[2] = 0
    thing.extra_flags |= ExtraFlag.VIS_DEATH
    assert imm.can_see_item(thing)
    assert not mortal.can_see_item(thing)


# --- is_name, get_trust, get_weapon_sn ----------------------------------------------------------


def test_a_name_matches_by_whole_words(booted_world):
    assert game_utils.is_name("long sword", "sword long")
    assert not game_utils.is_name("long sw", "long sword")  # stock: each word starts one
    assert game_utils.is_name("lo", "long sword")


def test_a_mob_above_hero_trusts_as_a_hero(mob):
    assert mob(level=55).trust == merc.LEVEL_HERO
    assert mob(level=51).trust == 51  # stock: 50


def test_a_staff_by_the_staff_skill(players):
    ch = players("Staffskill")
    staff = spawn_item(STAFF, ch)
    ch.equip(staff, to_loc="main_hand")
    assert ch.get_weapon_sn() == "staff"  # stock: spear
    staff.value[0] = "spear"
    assert ch.get_weapon_sn() == "spear"  # stock: exotic


# --- carrying --------------------------------------------------------------------------------


def test_a_container_counts_as_one_and_its_contents_weigh_in_full(players):
    ch = players("Carrier")
    bag = spawn_item(BAG, ch)
    bag.value[4] = 50  # stock: what it holds weighs half
    before_number, before_weight = ch.carry_number, ch.carry_weight
    for _ in range(3):
        spawn_item(SWORD, bag)
    sword = instance.item_templates[SWORD].weight
    assert bag.get_number() == 1
    assert ch.carry_number == before_number
    assert bag.get_weight() == bag.weight + 3 * sword
    assert ch.carry_weight == before_weight + 3 * sword


# --- a room's light --------------------------------------------------------------------------


def test_each_worn_light_gives_three(players):
    ch = players("Lighter")
    torch = spawn_item(TORCH, ch)
    ch.equip(torch, to_loc="light")
    here, there = ch.in_room, _room(ALTAR)
    light = there.available_light
    here.get(ch)
    there.put(ch)
    assert there.available_light == light + 3
    there.get(ch)
    assert there.available_light == light
    here.put(ch)


# --- entry progs at every arrival ------------------------------------------------------------


def test_a_rooms_entry_prog_runs_at_every_arrival(players, monkeypatch):
    ch = players("Arriver")
    seen = []
    monkeypatch.setattr(prog_triggers, "fire_entry", lambda room, actor: seen.append((room.vnum, actor)))
    here, there = ch.in_room, _room(ALTAR)
    here.get(ch)
    there.put(ch)  # a recall, a spell: no walk
    assert seen == [(ALTAR, ch)]
    assert hooks.walk_runs_entry_progs(ch, there) is False  # a walk runs it once, at the arrival
    there.get(ch)
    here.put(ch)


# --- extract_char ----------------------------------------------------------------------------


def test_charmed_followers_fade_when_one_quits(players, mob):
    ch = players("Quitter")
    pet = mob(room=ch.in_room)
    pet.master = pet.leader = ch.instance_id
    pet.affected_by |= AffectFlag.CHARM
    ch.pet = pet.instance_id
    watcher = players("Watcher")
    watcher.captured.clear()
    ch.extract(True)
    assert pet.instance_id not in instance.characters
    assert "The vagabond slowly fades away.\n" in watcher.captured


def test_one_keeps_its_own_things_at_death(players):
    ch = players("Owner")
    own, other = spawn_item(SWORD, ch), spawn_item(TORCH, ch)
    own.owner = "Owner"
    assert hooks.kept_at_extract(ch, own, False) is True
    assert not hooks.kept_at_extract(ch, other, False)
    assert not hooks.kept_at_extract(ch, own, True)
