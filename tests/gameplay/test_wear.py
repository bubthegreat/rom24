"""Task 17: wear/wield follow-ups found during Task 4's two-hand/shield work.

Stock references: act_obj.c wear_obj, remove_obj, do_wear; handler.c
equip_char; act_info.c show_char_to_char_1.
"""
from helpers import make_pc, run, spawn_item
from rom24 import instance, merc

SWORD = merc.OBJ_VNUM_SCHOOL_SWORD
VEST = merc.OBJ_VNUM_SCHOOL_VEST
SHIELD = merc.OBJ_VNUM_SCHOOL_SHIELD
DAGGER = merc.OBJ_VNUM_SCHOOL_DAGGER


def _gone(ch):
    if ch.instance_id in instance.characters:
        ch.extract(True)


# --- 2. wear_obj's level gate ------------------------------------------------


def test_wear_refuses_an_item_above_the_wearers_level(booted_world, discord):
    pc = make_pc(name="Wearlowlevel", room_vnum=3001, level=5)
    sword = spawn_item(SWORD, pc)
    sword.name = "wllblade sword"
    sword.level = 10
    try:
        out = run(pc, "wear wllblade")

        assert out == "You must be level 10 to use this object.\n"
        assert pc.equipped["main_hand"] is None
        assert sword.instance_id in pc.inventory
        assert discord.drain() == []
    finally:
        _gone(pc)


def test_wear_all_skips_an_above_level_item_but_wears_the_rest(booted_world, discord):
    pc = make_pc(name="Wearallmix", room_vnum=3001, level=5)
    sword = spawn_item(SWORD, pc)
    sword.name = "wamblade sword"
    sword.level = 10
    vest = spawn_item(VEST, pc)
    vest.name = "wamvest vest"
    try:
        out = run(pc, "wear all")

        assert "You must be level 10 to use this object." in out
        assert pc.equipped["main_hand"] is None
        assert pc.equipped["body"] == vest.instance_id
        assert discord.drain() == []
    finally:
        _gone(pc)


# --- 4. wield's weight-message text ------------------------------------------


def test_wield_too_heavy_uses_stock_wording(booted_world, discord):
    pc = make_pc(name="Wieldheavy", room_vnum=3001, level=20)
    sword = spawn_item(SWORD, pc)
    sword.name = "heavyblade sword"
    sword.weight = 999999
    try:
        out = run(pc, "wield heavyblade")

        assert out == "It is too heavy for you to wield.\n"
        assert "That weapon is too heavy" not in out
        assert pc.equipped["main_hand"] is None
        assert discord.drain() == []
    finally:
        _gone(pc)


# --- 3. refusal messages when replacing a worn item --------------------------


def test_wear_replace_shows_the_refusal_when_the_new_item_cannot_go_on(
    booted_world, discord
):
    """A medium PC wearing a shield tries to wield a two-hander: the
    two-hand/shield conflict must be reported, not swallowed, because this
    wear goes through the replace branch of equip()."""
    pc = make_pc(name="Wearreplacerefuse", room_vnum=3001, level=20)
    pc.size = merc.SIZE_MEDIUM
    shield = spawn_item(SHIELD, pc)
    shield.name = "wrrguard shield"
    claymore = spawn_item(630, pc)  # two-handed claymore, as test_two_handed.py
    claymore.name = "wrrblade claymore"
    run(pc, "wear wrrguard")
    try:
        out = run(pc, "wield wrrblade")

        assert "You need two hands free for that weapon." in out
        assert pc.equipped["off_hand"] == shield.instance_id
        assert pc.equipped["main_hand"] is None
        assert discord.drain() == []
    finally:
        _gone(pc)


def test_wear_replace_shows_cannot_remove_on_a_no_remove_item(booted_world, discord):
    pc = make_pc(name="Wearnoremove", room_vnum=3001, level=20)
    old = spawn_item(VEST, pc)
    old.name = "wnrold vest"
    old.flags.no_remove = True
    new = spawn_item(VEST, pc)
    new.name = "wnrnew vest"
    run(pc, "wear wnrold")
    try:
        out = run(pc, "wear wnrnew")

        assert "You can't remove" in out
        assert pc.equipped["body"] == old.instance_id
        assert discord.drain() == []
    finally:
        _gone(pc)


# --- 6. zap is the last check: a refused wear never zaps ---------------------


def test_refused_wear_does_not_zap_an_anti_aligned_item(booted_world, discord):
    """Living.can_equip used to zap before the two-hand/shield check. Stock
    equip_char zaps only after every wear_obj check passes, so a wear that
    is refused for another reason must leave the item on the wearer."""
    pc = make_pc(name="Zaprefused", room_vnum=3001, level=20)
    pc.size = merc.SIZE_MEDIUM
    pc.alignment = 500  # good
    shield = spawn_item(SHIELD, pc)
    shield.name = "zrguard shield"
    claymore = spawn_item(630, pc)
    claymore.name = "zrblade claymore"
    claymore.flags.anti_good = True
    run(pc, "wear zrguard")
    try:
        out = run(pc, "wield zrblade")

        assert "zapped" not in out
        assert "You need two hands free for that weapon." in out
        assert claymore.instance_id in pc.inventory
        assert pc.equipped["main_hand"] is None
        assert discord.drain() == []
    finally:
        _gone(pc)


def test_successful_wear_still_zaps_an_anti_aligned_item(booted_world, discord):
    pc = make_pc(name="Zapsucceeds", room_vnum=3001, level=20)
    pc.alignment = 500  # good
    sword = spawn_item(SWORD, pc)
    sword.name = "zsblade sword"
    sword.flags.anti_good = True
    try:
        out = run(pc, "wield zsblade")

        assert "You are zapped by" in out
        assert pc.equipped["main_hand"] is None
        assert sword.instance_id in pc.in_room.items
        assert discord.drain() == []
    finally:
        _gone(pc)
        if sword.instance_id in instance.items:
            instance.items[sword.instance_id].extract()


# --- 7. show_char_to_char_1: header only when something is visibly worn -----


def test_look_omits_using_header_when_nothing_is_worn(booted_world, discord):
    pc = make_pc(name="Lookbare", room_vnum=3001, level=20)
    viewer = make_pc(name="Lookbareviewer", room_vnum=3001, level=20)
    try:
        out = run(viewer, "look lookbare")

        assert "is using:" not in out
        assert discord.drain() == []
    finally:
        _gone(viewer)
        _gone(pc)


def test_look_shows_using_header_once_something_is_worn(booted_world, discord):
    pc = make_pc(name="Lookworn", room_vnum=3001, level=20)
    viewer = make_pc(name="Lookwornviewer", room_vnum=3001, level=20)
    vest = spawn_item(VEST, pc)
    vest.name = "lwvest vest"
    run(pc, "wear lwvest")
    try:
        out = run(viewer, "look lookworn")

        assert out.count("is using:") == 1
        assert "\nLookworn is using:" in out
        assert vest.short_descr in out
        assert discord.drain() == []
    finally:
        _gone(viewer)
        _gone(pc)
