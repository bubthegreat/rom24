"""KBK's commands that look at the world (commands/cmds_info_look.py)."""
from helpers import _room, pin_range, run, spawn_item, spawn_mob

from rom24 import handler_game, instance, merc
from rom24.flags import AffectFlag, CommFlag, PlrFlag

SCHOOL, TEMPLE = 3700, 3001
SWORD, BAG, SCIMITAR, VIAL, WAND, PLATE = 3022, 3032, 3005, 3043, 3044, 3046
CITYGUARD = 3060


def kbk(thing):
    return thing.packs["kbk"]


def move(ch, vnum):
    ch.in_room.get(ch)
    _room(vnum).put(ch)


def gone(*things):
    for thing in things:
        thing.extract(True) if hasattr(thing, "is_pc") else thing.extract()


# --- look -------------------------------------------------------------------------------


def test_look_shows_the_room_its_people_and_kbks_marks(players):
    ch, other = players("Looker"), players("Lookee")
    kbk(other).newbie = True
    other.affected_by |= AffectFlag.SANCTUARY
    text = run(ch, "look")
    assert text.startswith("Entrance to Mud School\n  This is the entrance")
    assert "(NEWBIE) (White Aura) Lookee is here.\n" in text
    assert "[Room:" not in text


def test_an_immortal_sees_the_room_vnum_area_and_sector(players):
    imm = players("Lookimm", level=60)
    imm.act |= PlrFlag.HOLYLIGHT
    first = run(imm, "look").splitlines()[0]
    assert first == "Entrance to Mud School [[Room: 3700]] [[Area: %s]] [[Sector: inside]]" % imm.in_room.area


def test_one_with_infrared_sees_in_the_dark(players, monkeypatch):
    ch = players("Darklook")
    monkeypatch.setattr(type(ch.in_room), "is_dark", lambda room: True)
    assert run(ch, "look") == "It is pitch black ... \n"
    ch.affected_by |= AffectFlag.INFRARED
    assert run(ch, "look").startswith("Entrance to Mud School")


def test_l_lo_and_read_are_look(players):
    ch = players("Lname")
    for word in ("l", "lo", "read"):
        assert run(ch, word).startswith("Entrance to Mud School")


def test_look_at_one_shows_kbks_health_words(players, monkeypatch):
    ch, other = players("Lookat"), players("Hurtone")
    other.hit, other.max_hit = 10, 100  # 10%: "writhing in agony" is 15%, so the next
    pin_range(monkeypatch, lambda low, high: 100)  # no peek
    text = run(ch, "look hurtone")
    assert text.startswith("You see nothing special about it.\n")  # make_pc's sex is none
    assert "Hurtone is convulsing on the ground.\n" in text
    other.hit = 20
    assert "Hurtone is writhing in agony.\n" in run(ch, "look hurtone")


def test_look_at_a_mob_shows_its_long_description_and_an_immortal_its_vnum(players):
    imm = players("Mobseer", level=60)
    guard = spawn_mob(CITYGUARD, imm.in_room)
    guard.position = merc.POS_SLEEPING  # KBK shows the long description in any position
    text = run(imm, "look")
    assert "[[Mob: 3060]] " + guard.long_descr in text
    gone(guard)


def test_look_in_a_bag_and_at_a_direction(players):
    ch = players("Bagger")
    bag = spawn_item(BAG, ch)
    sword = spawn_item(SWORD, bag)
    text = run(ch, "look in bag")
    assert text == "A bag holds:\n     (Glowing) a polished steel longsword\n"
    assert run(ch, "look south").endswith("The door is closed.\n")
    assert run(ch, "look nowhere") == "You do not see that here.\n"
    gone(sword, bag)


def test_examine_looks_in_a_container(players):
    ch = players("Examiner")
    bag = spawn_item(BAG, ch)
    text = run(ch, "examine bag")
    assert text == "A small bag.\nA bag holds:\n     Nothing.\n"
    assert run(ch, "examine") == "Examine what?\n"
    gone(bag)


def test_holy_light_shows_the_vnum_of_each_thing(players):
    imm = players("Vnumseer", level=60)
    imm.act |= PlrFlag.HOLYLIGHT
    bag = spawn_item(BAG, imm)
    assert run(imm, "inventory") == "You are carrying:\n     a bag  [[ 3032]]\n"
    gone(bag)


# --- glance ------------------------------------------------------------------------------


def test_glance_shows_health_gear_and_evaluation(players, monkeypatch):
    ch, other = players("Glancer"), players("Glancee")
    plate = spawn_item(PLATE, other)
    other.equip(plate, True, False)
    other.hit, other.max_hit = 85, 100
    pin_range(monkeypatch, lambda low, high: 100)
    text = run(ch, "glance glancee")
    assert text.startswith("Glancee has some small wounds.\n")
    assert "Glancee is using:\n<worn on torso>     a bronze breast plate\n" in text
    ch.act |= PlrFlag(1 << 9)  # PLR_EVALUATION
    assert run(ch, "glance glancee").startswith("Glancee has some small wounds.\n")
    other.hit = 91
    assert run(ch, "glance glancee").startswith("Glancee has a few bruises.\n")
    assert run(ch, "glance") == "Glance at whom?\n"
    assert run(ch, "glance nobody") == "That person isn't here.\n"
    gone(plate)


# --- exits and scan ----------------------------------------------------------------------


def test_exits_for_a_mortal_and_an_immortal(players):
    ch, imm = players("Exiter", level=5), players("Exitimm", level=60)
    assert run(ch, "exits") == "Obvious exits:\nNorth - %s\nDown  - The Temple Of Mota\n" % _room(3757).name
    assert run(ch, "exits auto") == "[[Exits: north [[south]] down]]\n"
    text = run(imm, "exits")
    assert text.startswith("\nExit identifiers: [[closed]] *pickproof* (nopass) >nobash< :locked:\n\n")
    assert "\n[[South]] - %s (room 3744)\n" % _room(3744).name in text
    assert run(imm, "exits auto") == "[[Exits: north [[south]] down]]\n"


def test_a_nonobvious_exit_needs_acute_vision(players):
    ch = players("Acute", level=5)
    pexit = ch.in_room.exit[0]
    old = pexit.exit_info
    pexit.exit_info = old | (1 << 13)  # EX_NONOBVIOUS
    try:
        assert run(ch, "exits auto") == "[[Exits: [[south]] down]]\n"
        af = handler_game.AFFECT_DATA()
        af.type, af.duration, af.where = "acute vision", 5, merc.TO_AFFECTS
        ch.affect_add(af)
        assert run(ch, "exits auto") == "[[Exits: north [[south]] down]]\n"
        assert run(ch, "exits") == "Obvious exits:\nDown  - The Temple Of Mota\n"
    finally:
        pexit.exit_info = old


def test_scan_shows_each_room_and_who_is_there(players):
    ch = players("Scanner", level=5)
    move(ch, SCHOOL)
    guard = spawn_mob(CITYGUARD, _room(TEMPLE))
    text = run(ch, "scan down")
    assert text.startswith("You scan down.\n **** 1 down **** \n")
    assert guard.long_descr in text
    assert run(ch, "scan nowhere") == "Which way do you want to scan?\n"
    gone(guard)


# --- where, consider, compare, count ------------------------------------------------------


def test_where_marks_who_may_be_fought(players, monkeypatch):
    ch, other = players("Wherer"), players("Wheree")
    kbk(ch).newbie = kbk(other).newbie = False  # a new character is one (sections.py)
    monkeypatch.setattr(merc, "descriptor_list", [ch.desc, other.desc])
    for d in (ch.desc, other.desc):
        d.is_connected = lambda state: True
    text = run(ch, "where")
    assert text.startswith("Players near you:\n")
    assert "(PK) %-28s %s\n" % ("Wheree", ch.in_room.name) in text
    kbk(other).newbie = True
    assert "(PK) Wheree" not in run(ch, "where")
    assert run(ch, "where pk") == "(PK) %-28s %s\n" % ("Wherer", ch.in_room.name)
    assert run(ch, "where wheree") == "%-28s %s\n" % ("Wheree", ch.in_room.name)
    assert run(ch, "where nobody") == "You didn't find any nobody.\n"


def test_consider_names_the_mob(players):
    ch = players("Considerer", level=5)
    guard = spawn_mob(CITYGUARD, ch.in_room)
    guard.level, guard.alignment = 25, 1000
    assert run(ch, "consider cityguard") == (
        "You must have a fascination with suicide.\nThe cityguard smiles happily at you.\n"
    )
    guard.level = 3
    assert run(ch, "consider cityguard").startswith("the cityguard looks like an easy kill.\n")
    assert run(ch, "consider") == "Consider killing whom?\n"
    gone(guard)


def test_compare_two_weapons(players):
    ch = players("Comparer")
    sword, scimitar = spawn_item(SWORD, ch), spawn_item(SCIMITAR, ch)
    text = run(ch, "compare longsword scimitar")
    # (1 + 6) * 7 = 49 against (1 + 10) * 4 = 44, both of the new format
    assert text == "A polished steel longsword looks better than Hassan's scimitar.\n"
    assert run(ch, "compare longsword") == "You aren't wearing anything comparable.\n"
    gone(sword, scimitar)


def test_count_counts_those_on(players, monkeypatch):
    ch = players("Counter")
    monkeypatch.setattr(merc, "descriptor_list", [ch.desc])
    ch.desc.is_connected = lambda state: True
    monkeypatch.setattr(merc, "max_on", 0)
    assert run(ch, "count") == "There are 1 characters on, the most so far today.\n"
    monkeypatch.setattr(merc, "max_on", 5)
    assert run(ch, "count") == "There are 1 characters on, the most on today was 5.\n"


# --- inventory and equipment --------------------------------------------------------------


def test_inventory_and_its_short_words(players):
    ch = players("Carrier")
    bag = spawn_item(BAG, ch)
    for word in ("inventory", "i", "in"):
        assert run(ch, word) == "You are carrying:\n     a bag\n"
    ch.comm &= ~CommFlag.COMBINE
    assert run(ch, "i") == "You are carrying:\na bag\n"
    gone(bag)


def test_equipment_has_kbks_names_of_places(players):
    ch = players("Wearer")
    assert run(ch, "equipment") == "You are using:\nNothing.\n"
    plate = spawn_item(PLATE, ch)
    ch.equip(plate, True, False)
    assert run(ch, "equipment") == "You are using:\n<worn on torso>     a bronze breast plate\n"
    gone(plate)


# --- lore, eye, xlook ----------------------------------------------------------------------


def test_lore_tells_of_a_weapon(players, monkeypatch):
    ch = players("Lorer")
    ch.learned["lore"] = 100
    sword = spawn_item(SWORD, ch)
    pin_range(monkeypatch, lambda low, high: 1)
    text = run(ch, "lore longsword")
    assert text.startswith("You ponder a polished steel longsword.\n"
                           "a polished steel longsword is a weapon, and can be referred to as ")
    assert "Restrict flags none.\n" in text
    assert "Weapon type is sword.\nAverage damage is " in text
    assert ch.wait == merc.PULSE_VIOLENCE
    ch.wait = 0
    pin_range(monkeypatch, lambda low, high: 100)
    ch.learned["lore"] = 50
    assert run(ch, "lore longsword") == "You ponder a polished steel longsword, but fail to learn anything new.\n"
    del ch.learned["lore"]
    assert run(ch, "lore longsword") == "You don't know how to do that.\n"
    gone(sword)


def test_lore_names_kbks_own_locations(players, monkeypatch):
    """KBK handler.c affect_loc_name 3215-3223: KBK's names (tables.c
    apply_locations), its own locations among them."""
    ch = players("Lorering")
    ch.learned["lore"] = 100
    ring = spawn_item(244, ch)
    pin_range(monkeypatch, lambda low, high: 1)
    text = run(ch, "lore ring")
    assert "Affects % damage received by -50.\nAffects number of attacks by 4.\n" in text
    gone(ring)


def test_lore_names_a_potions_spells(players, monkeypatch):
    ch = players("Potionlorer")
    ch.learned["lore"] = 100
    vial = spawn_item(VIAL, ch)
    pin_range(monkeypatch, lambda low, high: 1)
    text = run(ch, "lore vial")
    assert text.endswith("It is made of glass.\nLevel 60 spells of: 'static charge' 'blindness' 'fly'.\n")
    gone(vial)


def test_eye_of_the_predator(players, monkeypatch):
    ch = players("Predator", guild="ranger")
    assert run(ch, "eye") == "Huh?\n"
    ch.learned["eye of the predator"] = 100
    pin_range(monkeypatch, lambda low, high: 1)
    ch.mana = 100
    assert run(ch, "eye") == (
        "You begin watching things through the eyes of a hunter.\nThe shadows are revealed to you.\n"
    )
    assert ch.is_affected(AffectFlag.DETECT_INVIS) and ch.is_affected(AffectFlag.DETECT_HIDDEN)
    assert ch.mana == 60
    assert [(af.packs["kbk"].aftype, af.packs["kbk"].affect_list_msg) for af in ch.affected] == [  # KBK act_info.c 4179-4192
        (2, "grants the ability to detect the hidden"),
        (2, "grants the ability to detect the invisible"),
    ]
    assert run(ch, "eye") == "You already watch things through predatory eyes.\n"


def test_eye_can_fail(players, monkeypatch):
    ch = players("Blinker", guild="ranger")
    ch.learned["eye of the predator"] = 50
    ch.mana = 100
    pin_range(monkeypatch, lambda low, high: 100)
    assert run(ch, "eye") == "Your vision sharpens but then fades.\n"
    assert ch.mana == 80


def test_xlook_for_an_immortal(players):
    imm, ch = players("Xlooker", level=60), players("Xlookee")
    bag = spawn_item(BAG, ch)
    text = run(imm, "xlook xlookee")
    assert text.startswith("Xlookee is at 'Entrance to Mud School' (3700) of area ")
    assert "In room: Xlooker \nFighting: none.\nDescription: \n" in text
    assert text.endswith("Description: \n\nEquipment:\n\nInventory:\n     a bag\n")
    assert run(imm, "xlook nobody") == "No such player found.\n"
    assert "Huh?" in run(ch, "xlook xlooker")
    gone(bag)


def test_look_auto_after_a_move_is_kbks(players):
    ch = players("Mover")
    kbk(ch).newbie = True
    other = players("Watcher")
    move(other, TEMPLE)
    text = run(ch, "down")
    assert "The Temple Of Mota" in text and "Watcher is here." in text
    assert instance.characters.get(ch.instance_id) is ch
