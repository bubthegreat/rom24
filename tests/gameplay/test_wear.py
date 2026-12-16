"""Task 17: wear/wield follow-ups found during Task 4's two-hand/shield work.

Stock references: act_obj.c wear_obj, remove_obj, do_wear; handler.c
equip_char; act_info.c show_char_to_char_1.
"""
from helpers import make_pc, run, spawn_item

from rom24 import instance, merc
from rom24.flags import ExtraFlag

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
    """A medium PC already wielding a dagger (so main_hand is occupied,
    forcing equip()'s replace branch, which unequips the dagger and then
    calls can_equip) and wearing a shield tries to wield a two-hander
    instead: the two-hand/shield conflict must be reported, not swallowed.

    Stock wear_obj's wield branch removes the old weapon first
    (remove_obj with fReplace TRUE succeeds unconditionally before the
    weapon-specific checks run), so the dagger ends up unequipped even
    though the claymore is refused -- that is accurate stock parity, not
    a bug; see act_obj.c 1595-1612."""
    pc = make_pc(name="Wearreplacerefuse", room_vnum=3001, level=20)
    pc.size = merc.SIZE_MEDIUM
    shield = spawn_item(SHIELD, pc)
    shield.name = "wrrguard shield"
    dagger = spawn_item(DAGGER, pc)
    dagger.name = "wrrstick dagger"
    claymore = spawn_item(630, pc)  # two-handed claymore, as test_two_handed.py
    claymore.name = "wrrblade claymore"
    run(pc, "wear wrrguard")
    run(pc, "wield wrrstick")
    assert pc.equipped["main_hand"] == dagger.instance_id
    try:
        out = run(pc, "wield wrrblade")

        assert "You need two hands free for that weapon." in out
        assert pc.equipped["off_hand"] == shield.instance_id
        assert pc.equipped["main_hand"] is None
        assert dagger.instance_id in pc.inventory
        assert claymore.instance_id in pc.inventory
        assert discord.drain() == []
    finally:
        _gone(pc)


def test_wear_replace_shows_cannot_remove_on_a_no_remove_item(booted_world, discord):
    pc = make_pc(name="Wearnoremove", room_vnum=3001, level=20)
    old = spawn_item(VEST, pc)
    old.name = "wnrold vest"
    old.extra_flags |= ExtraFlag.NO_REMOVE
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


# --- 1 (fix round 1). wear_obj's always-vocal checks speak on "wear all" ----
#
# Stock act_obj.c sends these three with a plain, unconditional
# send_to_char - never gated by fReplace: "Your hands are tied up with
# your weapon!" (~1581), "It is too heavy for you to wield." (~1602), "You
# need two hands free for that weapon." (~1610). Only remove_obj's own
# refusal (plus its NOREMOVE message) and the final "You can't wear,
# wield, or hold that." are gated by fReplace, which "wear all" passes as
# FALSE.


def test_wear_all_shows_too_heavy_message(booted_world, discord):
    pc = make_pc(name="Wearalltooheavy", room_vnum=3001, level=20)
    sword = spawn_item(SWORD, pc)
    sword.name = "watooheavy sword"
    sword.weight = 999999
    try:
        out = run(pc, "wear all")

        assert "It is too heavy for you to wield." in out
        assert pc.equipped["main_hand"] is None
        assert discord.drain() == []
    finally:
        _gone(pc)


def test_wear_all_shows_need_two_hands_free_message(booted_world, discord):
    """A small PC holding a shield, with a two-hander in inventory."""
    pc = make_pc(name="Wearalltwohandsfree", room_vnum=3001, level=20)
    pc.size = merc.SIZE_MEDIUM
    shield = spawn_item(SHIELD, pc)
    shield.name = "watwohguard shield"
    claymore = spawn_item(630, pc)
    claymore.name = "watwohblade claymore"
    run(pc, "wear watwohguard")
    try:
        out = run(pc, "wear all")

        assert "You need two hands free for that weapon." in out
        assert pc.equipped["off_hand"] == shield.instance_id
        assert pc.equipped["main_hand"] is None
        assert claymore.instance_id in pc.inventory
        assert discord.drain() == []
    finally:
        _gone(pc)


def test_wear_all_shows_hands_tied_up_message(booted_world, discord):
    """A small PC wielding a two-hander, with a shield in inventory."""
    pc = make_pc(name="Wearalltiedup", room_vnum=3001, level=20)
    pc.size = merc.SIZE_MEDIUM
    claymore = spawn_item(630, pc)
    claymore.name = "watiedblade claymore"
    shield = spawn_item(SHIELD, pc)
    shield.name = "watiedguard shield"
    run(pc, "wield watiedblade")
    try:
        out = run(pc, "wear all")

        assert "Your hands are tied up with your weapon!" in out
        assert pc.equipped["main_hand"] == claymore.instance_id
        assert pc.equipped["off_hand"] is None
        assert shield.instance_id in pc.inventory
        assert discord.drain() == []
    finally:
        _gone(pc)


def test_wear_all_stays_silent_for_an_already_occupied_slot(booted_world, discord):
    """Stock: remove_obj(ch, iWear, FALSE) returns FALSE with no message at
    all when the slot is occupied and fReplace is FALSE."""
    pc = make_pc(name="Wearallsilentslot", room_vnum=3001, level=20)
    first = spawn_item(VEST, pc)
    first.name = "wassone vest"
    second = spawn_item(VEST, pc)
    second.name = "wasstwo vest"
    run(pc, "wear wassone")
    try:
        out = run(pc, "wear all")

        assert out == ""
        assert pc.equipped["body"] == first.instance_id
        assert second.instance_id in pc.inventory
        assert discord.drain() == []
    finally:
        _gone(pc)


def test_wear_all_stays_silent_for_an_unwearable_item(booted_world, discord):
    """Stock: the final "You can't wear, wield, or hold that." is only
    sent when fReplace is TRUE; "wear all" passes FALSE."""
    pc = make_pc(name="Wearallsilentcant", room_vnum=3001, level=20)
    mushroom = spawn_item(merc.OBJ_VNUM_MUSHROOM, pc)
    mushroom.name = "wasmushroom mushroom"
    try:
        out = run(pc, "wear all")

        assert out == ""
        assert mushroom.instance_id in pc.inventory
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
    claymore.extra_flags |= ExtraFlag.ANTI_GOOD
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
    sword.extra_flags |= ExtraFlag.ANTI_GOOD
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
    # "lookbare" also prefixes the viewer's own name. Stock get_char_room
    # takes the newest match, so the viewer arrives first.
    viewer = make_pc(name="Lookbareviewer", room_vnum=3001, level=20)
    pc = make_pc(name="Lookbare", room_vnum=3001, level=20)
    try:
        out = run(viewer, "look lookbare")

        assert "Lookbare is in" in out  # the viewer looked at Lookbare
        assert "is using:" not in out
        assert discord.drain() == []
    finally:
        _gone(viewer)
        _gone(pc)


def test_look_shows_using_header_once_something_is_worn(booted_world, discord):
    # "lookworn" also prefixes the viewer's own name. Stock get_char_room
    # takes the newest match, so the viewer arrives first.
    viewer = make_pc(name="Lookwornviewer", room_vnum=3001, level=20)
    pc = make_pc(name="Lookworn", room_vnum=3001, level=20)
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


# --- Final fix wave: can_equip has no replace branch. -------------------------


def test_can_equip_takes_no_should_replace_flag(booted_world):
    """equip() unequips the old item itself (stock wear_obj calls remove_obj
    with fReplace before the checks); no caller asks can_equip to do it."""
    import inspect

    from rom24 import living

    assert list(inspect.signature(living.Living.can_equip).parameters) == [
        "self",
        "item",
        "loc",
    ]
