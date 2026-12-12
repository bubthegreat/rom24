"""Wave 3, Task 10: stock act_obj.c audit. One test (or one parametrized
case) per divergence found. Each test states the stock behavior with its
act_obj.c line, and drives the real command through run().

The shop tests use a real area shopkeeper, the Midgaard grocer (room 3010,
profit_buy 150, profit_sell 40, open all day), with a controlled stock
added to the grocer's own. The last section pins the shop rules the audit
found matching (find_keeper, get_cost, haggle, unlimited stock).

Raw output keeps the port's colour escapes: "[[" prints as "[", and "]]"
prints as "]".
"""
import pytest

from helpers import _room, make_pc, run, spawn_item, spawn_mob
from rom24 import const, fight, game_utils, handler_game, instance, merc, shop_utils
from rom24.flags import AffectFlag, ExtraFlag, PlrFlag, WeaponFlag, WearFlag

ROOM = 3008  # The Defunct Reception: lit, not safe
SHOP = 3010  # The General Store: the grocer
PET_SHOP = 3031  # The Pet Shop
CAPTAIN_SHOP = 3049  # the captain's shop: open 6 to 22
SWORD = merc.OBJ_VNUM_SCHOOL_SWORD
VEST = merc.OBJ_VNUM_SCHOOL_VEST
DAGGER = merc.OBJ_VNUM_SCHOOL_DAGGER
BAG = 3032
SKIN = 3138  # a buffalo water skin
BREAD = 3011
TORCH = 3030
LANTERN = 3031
CANDLESTICK = 3400  # light; wear flags take, hold
HOLY_SYMBOL = 2220  # jewelry; wear flags take, neck, hold; level 10
ROBE = 9552  # clothing; wear flags take, body, about
BACKPACK = 1345  # a leather backpack: a container with value[4] (weight multiplier) 50
NECKLACE = 608  # a golden necklace (neck)
CITYGUARD = 3068


def _gone(*chars):
    for ch in chars:
        if ch is not None and ch.instance_id in instance.characters:
            fight.stop_fighting(ch, True)
            ch.extract(True)


def _junk(*items):
    for item in items:
        if item is not None and item.instance_id in instance.items:
            item.extract()


def _item(vnum, dest, name, short=None, **attrs):
    item = spawn_item(vnum, dest)
    item.name = name
    if short is not None:
        item.short_descr = short
    for key, value in attrs.items():
        setattr(item, key, value)
    return item


def _cap(text):
    return text[0].upper() + text[1:]


def _grocer():
    return next(
        instance.characters[c] for c in _room(SHOP).people
        if instance.characters[c].is_npc()
    )


# --- can_loot (act_obj.c 58-86) ---------------------------------------------


def test_can_loot_matches_the_owner_name_in_any_case(discord, booted_world):
    """act_obj.c 69-71: the owner is found with `!str_cmp(wch->name,
    obj->owner)`, which ignores case. The port compared with ==, so a
    corpse whose owner string differed in case had no owner, and anyone
    could loot it."""
    room = _room(ROOM)
    owner = make_pc(name="Aolootowner", room_vnum=ROOM)
    looter = make_pc(name="Aolooter", room_vnum=ROOM)
    corpse = _item(VEST, room, "aocorpse corpse", item_type=merc.ITEM_CORPSE_PC)
    corpse.value = [0, 0, 0, 0, 0]
    corpse.owner = "AOLOOTOWNER"
    loot = _item(DAGGER, corpse, "aoloot dagger")
    try:
        out = run(looter, "get all aocorpse")

        assert out == "You can't do that.\n"
        assert loot.instance_id in corpse.inventory
        assert discord.drain() == []
    finally:
        _gone(owner, looter)
        _junk(corpse)


# --- get_obj (act_obj.c 89-188) ---------------------------------------------


@pytest.mark.parametrize("owned", [False, True])
def test_get_from_the_floor_checks_carry_weight_before_can_loot(discord, booted_world, owned):
    """act_obj.c 109-115: `if ((!obj->in_obj || obj->in_obj->carried_by !=
    ch) && get_carry_weight(ch) + get_obj_weight(obj) > can_carry_w(ch))`.
    An object on the floor has no in_obj, so its weight is checked. The
    port checked weight only for an object inside something a character
    carried, so any weight could be picked up from the floor. The weight
    check also comes before can_loot (117-121)."""
    room = _room(ROOM)
    pc = make_pc(name="Aoweight%d" % owned, room_vnum=ROOM, level=10)
    owner = make_pc(name="Aoweightowner%d" % owned, room_vnum=ROOM) if owned else None
    heavy = _item(VEST, room, "aoheavy vest", weight=999999)
    if owned:
        heavy.owner = owner.name
    try:
        out = run(pc, "get aoheavy")

        assert out == "Aoheavy: you can't carry that much weight.\n"
        assert heavy.instance_id in room.inventory
        assert discord.drain() == []
    finally:
        _gone(pc, owner)
        _junk(heavy)


@pytest.mark.parametrize("had_timer, timer_after", [(False, 0), (True, 40)])
def test_get_from_the_pit_resets_a_timer_it_gave(discord, booted_world, had_timer, timer_after):
    """act_obj.c 144-150: from a pit that cannot be taken, `if
    (!IS_OBJ_STAT(obj, ITEM_HAD_TIMER)) obj->timer = 0;` (the pit gave it
    that timer), then HAD_TIMER is cleared. The port tested the object's
    own TAKE flag and HAD_TIMER set, the other way round."""
    room = _room(ROOM)
    pc = make_pc(name="Aopit%d" % had_timer, room_vnum=ROOM, level=10)
    pit = _item(merc.OBJ_VNUM_PIT, room, "aopit pit")
    pit.wear_flags &= ~WearFlag.TAKE
    obj = _item(DAGGER, pit, "aopitted dagger", timer=40, level=0)
    obj.extra_flags = obj.extra_flags | ExtraFlag.HAD_TIMER if had_timer else obj.extra_flags & ~ExtraFlag.HAD_TIMER
    try:
        out = run(pc, "get aopitted aopit")

        assert out.startswith("You get ")
        assert obj.instance_id in pc.inventory
        assert obj.timer == timer_after
        assert not obj.extra_flags & ExtraFlag.HAD_TIMER
        assert discord.drain() == []
    finally:
        _gone(pc)
        _junk(pit, obj)


# --- do_get (act_obj.c 192-340) ---------------------------------------------


@pytest.mark.parametrize(
    "line, expected",
    [
        ("get all.word", "I see no word here.\n"),
        ("get all.", "I see no  here.\n"),
        ("get all.word aobag", "I see nothing like that in the aobag.\n"),
        ("get all. aobag", "I see nothing like that in the aobag.\n"),
    ],
)
def test_get_all_dot_matches_names_by_word_prefix(discord, booted_world, line, expected):
    """act_obj.c 235 and 313: `is_name(&arg1[4], obj->name)`, a word-prefix
    match, and is_name("") is FALSE. The port tested `arg1[4:] in
    obj.name`, a substring test: "all.word" took a sword, and "all." took
    everything."""
    room = _room(ROOM)
    pc = make_pc(name="Aogetall", room_vnum=ROOM, level=10)
    bag = _item(BAG, pc, "aobag bag")
    inside = _item(SWORD, bag, "aolongsword sword")
    floor = _item(SWORD, room, "aofloorsword sword")
    try:
        out = run(pc, line)

        assert out == expected
        assert inside.instance_id in bag.inventory
        assert floor.instance_id in room.inventory
        assert discord.drain() == []
    finally:
        _gone(pc)
        _junk(floor)


# --- do_put (act_obj.c 344-485) ---------------------------------------------


def test_put_takes_a_container_whose_name_starts_with_all(discord, booted_world):
    """act_obj.c 364: only "all" or "all.<x>" as the container is refused
    (`!str_cmp(arg2,"all") || !str_prefix("all.",arg2)`). The port refused
    any word starting with "all", so a bag named "allsorts" could not be
    used."""
    pc = make_pc(name="Aoputallsorts", room_vnum=ROOM, level=10)
    bag = _item(BAG, pc, "allsorts bag")
    dagger = _item(DAGGER, pc, "aoputdagger dagger")
    try:
        out = run(pc, "put aoputdagger allsorts")

        assert out == "You put %s in %s.\n" % (dagger.short_descr, bag.short_descr)
        assert dagger.instance_id in bag.inventory
        assert discord.drain() == []
    finally:
        _gone(pc)


@pytest.mark.parametrize("arg", ["all.word", "all."])
def test_put_all_dot_matches_names_by_word_prefix(discord, booted_world, arg):
    """act_obj.c 451: `is_name(&arg1[4], obj->name)`. The port's substring
    test put a sword in for "all.word" and everything for "all."."""
    pc = make_pc(name="Aoputall", room_vnum=ROOM, level=10)
    bag = _item(BAG, pc, "aoputbag bag")
    sword = _item(SWORD, pc, "aoputsword sword")
    try:
        out = run(pc, "put %s aoputbag" % arg)

        assert out == ""
        assert sword.instance_id in pc.inventory
        assert bag.inventory == []
        assert discord.drain() == []
    finally:
        _gone(pc)


def test_put_refuses_a_container_with_a_weight_multiplier(discord, booted_world):
    """act_obj.c 409-413: `if (WEIGHT_MULT(obj) != 100)` "You have a
    feeling that would be a bad idea." (merc.h WEIGHT_MULT: value[4] of a
    container, else 100). The port's helper compared item_type with `is`,
    which a type string read from the area file never passes, so every
    container counted as 100. The backpack (value[4] 50) passed this test
    and reached the capacity test, which printed "It won't fit." (it is
    too big for the bag), not stock's refusal."""
    pc = make_pc(name="Aoputmult", room_vnum=ROOM, level=10)
    bag = _item(BAG, pc, "aomultbag bag")
    backpack = _item(BACKPACK, pc, "aobackpack backpack")
    assert backpack.value[4] == 50
    try:
        out = run(pc, "put aobackpack aomultbag")

        assert out == "You have a feeling that would be a bad idea.\n"
        assert backpack.instance_id in pc.inventory
        assert discord.drain() == []
    finally:
        _gone(pc)


# --- do_drop (act_obj.c 489-649) --------------------------------------------


@pytest.mark.parametrize(
    "line, expected, silver_after, coins",
    [
        ("drop 5 coins", "OK.\n", 95, 5),
        ("drop +5 coins", "OK.\n", 95, 5),
        ("drop -5 coins", "Sorry, you can't do that.\n", 100, 0),
    ],
)
def test_drop_coins(discord, booted_world, line, expected, silver_after, coins):
    """act_obj.c 504-582: `is_number(arg)` (an optional sign) and `atoi`;
    an amount below 1 is refused; the coins go to the room as one money
    object made by create_money. The port called a `to_room` method that
    Items does not have (AttributeError, after the silver was taken), and
    read only plain digits, so "+5" and "-5" were item names."""
    room = _room(ROOM)
    pc = make_pc(name="Aodropcoins", room_vnum=ROOM, level=10)
    pc.silver, pc.gold = 100, 0
    try:
        out = run(pc, line)

        assert out == expected
        assert pc.silver == silver_after
        money = [
            instance.items[i] for i in room.items
            if instance.items[i].item_type == merc.ITEM_MONEY
        ]
        assert sum(m.value[0] for m in money) == coins
        assert discord.drain() == []
    finally:
        _gone(pc)
        for item_id in list(room.items):
            if instance.items[item_id].item_type == merc.ITEM_MONEY:
                instance.items[item_id].extract()


@pytest.mark.parametrize(
    "line, expected, dropped",
    [
        ("drop allsorts", "You drop allsorts.\n", ["allsorts"]),
        ("drop all.word", "You are not carrying any word.\n", []),
        ("drop all.", "You are not carrying any .\n", []),
    ],
)
def test_drop_all_forms_match_stock(discord, booted_world, line, expected, dropped):
    """act_obj.c 584 and 618: "all" or "all.<x>" is the all form, and
    all.<x> matches with is_name. The port treated any word starting with
    "all" as the all form and matched by substring: "drop allsorts" also
    dropped "aosorts", "all.word" dropped a sword, and "all." dropped
    everything."""
    room = _room(ROOM)
    pc = make_pc(name="Aodropall", room_vnum=ROOM, level=10)
    # Torches: the school gear dissolves when dropped (ITEM_MELT_DROP).
    items = {
        "allsorts": _item(TORCH, pc, "allsorts candy", "allsorts"),
        "aosorts": _item(TORCH, pc, "aosorts candy", "aosorts"),
        "sword": _item(TORCH, pc, "aodropsword sword", "aodropsword"),
    }
    try:
        out = run(pc, line)

        assert out == expected
        assert sorted(k for k, i in items.items() if i.instance_id in room.inventory) == dropped
        assert discord.drain() == []
    finally:
        _gone(pc)
        _junk(*items.values())


# --- do_give (act_obj.c 653-822) --------------------------------------------


@pytest.mark.parametrize(
    "line, expected, given",
    [
        ("give +5 coins aotaker", "You give Aotaker 5 silver.\n", 5),
        ("give -5 coins aotaker", "Sorry, you can't do that.\n", 0),
    ],
)
def test_give_coins_reads_a_signed_number(discord, booted_world, line, expected, given):
    """act_obj.c 670-676: `is_number(arg1)` (an optional sign) and `atoi`.
    The port read plain digits only, so "+5" and "-5" were item names
    ("You do not have that item.")."""
    pc = make_pc(name="Aogiver", room_vnum=ROOM, level=10)
    taker = make_pc(name="Aotaker", room_vnum=ROOM, level=10)
    pc.silver, taker.silver = 100, 0
    try:
        out = run(pc, line)

        assert out == expected
        assert taker.silver == given
        assert discord.drain() == []
    finally:
        _gone(pc, taker)


# --- do_envenom (act_obj.c 826-938) -----------------------------------------


def test_envenom_failing_on_poisoned_food_still_lags(discord, booted_world):
    """act_obj.c 874-878: a failed food roll prints "You fail to poison
    $p.", improves only if value[3] is clear, and always sets WAIT_STATE
    and returns. The port waited and returned only inside the value[3]
    test, so failing on poisoned food fell through to "You can't poison
    $p." with no lag."""
    pc = make_pc(name="Aoenvfood", guild="thief", room_vnum=ROOM, level=20)
    pc.learned = {"envenom": 1}  # number_percent() < 1 never succeeds
    bread = _item(BREAD, pc, "aobread bread")
    bread.value[3] = 1
    try:
        out = run(pc, "envenom aobread")

        assert out == "You fail to poison %s.\n" % bread.short_descr
        assert pc.wait == const.skill_table["envenom"].beats
        assert discord.drain() == []
    finally:
        _gone(pc)


def test_envenom_refuses_a_weapon_poisoned_by_an_affect(discord, booted_world):
    """act_obj.c 902-906: IS_WEAPON_STAT(obj, WEAPON_POISON). A TO_WEAPON
    affect sets the weapon's poison flag (item.flags in the port); the port
    read the area file's value[4] bits, which an affect does not change,
    so a weapon could be envenomed twice."""
    pc = make_pc(name="Aoenvtwice", guild="thief", room_vnum=ROOM, level=20)
    pc.learned = {"envenom": 100}
    sword = _item(SWORD, pc, "aoenvsword sword")
    af = handler_game.AFFECT_DATA()
    af.where = merc.TO_WEAPON
    af.type = "poison"
    af.level = 10
    af.duration = 5
    af.location = 0
    af.modifier = 0
    af.bitvector = WeaponFlag.POISON
    sword.affect_add(af)
    assert sword.weapon_flags & WeaponFlag.POISON
    affects = len(sword.affected)
    try:
        out = run(pc, "envenom aoenvsword")

        assert out == "%s is already envenomed.\n" % _cap(sword.short_descr)
        assert len(sword.affected) == affects
        assert discord.drain() == []
    finally:
        _gone(pc)


# --- do_fill (act_obj.c 940-1006) -------------------------------------------


def test_fill_with_no_fountain_says_so(discord, booted_world):
    """act_obj.c 973-977: no fountain in the room prints "There is no
    fountain here!". The port read an unset `fountain` (UnboundLocalError)."""
    pc = make_pc(name="Aofill", room_vnum=ROOM, level=10)
    _item(SKIN, pc, "aoskin skin")
    try:
        out = run(pc, "fill aoskin")

        assert out == "There is no fountain here!\n"
        assert discord.drain() == []
    finally:
        _gone(pc)


# --- do_pour (act_obj.c 1008-1133) ------------------------------------------


def test_pour_for_someone_holding_nothing_stops(discord, booted_world):
    """act_obj.c 1068-1072: "They aren't holding anything." (no newline in
    stock) and return. The port did not return, and read item_type off
    None."""
    pc = make_pc(name="Aopour", room_vnum=ROOM, level=10)
    other = make_pc(name="Aopourtarget", room_vnum=ROOM, level=10)
    skin = _item(SKIN, pc, "aoskin skin")
    try:
        out = run(pc, "pour aoskin aopourtarget")

        assert out == "They aren't holding anything."
        assert skin.value[1] == skin.value[0]
        assert discord.drain() == []
    finally:
        _gone(pc, other)


def test_pour_reads_the_whole_rest_of_the_line(discord, booted_world):
    """act_obj.c 1036 and 1056: `!str_cmp(argument, "out")` and
    `get_obj_here(ch, argument)` take the whole rest of the line. The port
    read one word, so "pour skin out now" emptied the skin."""
    pc = make_pc(name="Aopourrest", room_vnum=ROOM, level=10)
    skin = _item(SKIN, pc, "aoskin skin")
    try:
        out = run(pc, "pour aoskin out now")

        assert out == "Pour into what?\n"
        assert skin.value[1] == skin.value[0]
        assert discord.drain() == []
    finally:
        _gone(pc)


# --- wear_obj (act_obj.c 1375-1668) -----------------------------------------


def test_wear_a_light_replaces_the_lit_light(discord, booted_world):
    """act_obj.c 1389-1397: an ITEM_LIGHT always goes to WEAR_LIGHT
    (remove_obj(WEAR_LIGHT, fReplace) first). The port filled the first
    empty slot the item could take, so a candlestick (take, hold) went
    into the hand when a torch was lit."""
    pc = make_pc(name="Aowearlight", room_vnum=ROOM, level=10)
    torch = _item(TORCH, pc, "aotorch torch")
    candle = _item(CANDLESTICK, pc, "aocandle candlestick")
    run(pc, "wear aotorch")
    assert pc.equipped["light"] == torch.instance_id
    try:
        out = run(pc, "wear aocandle")

        assert out == (
            "You stop using %s.\nYou light %s and hold it.\n"
            % (torch.short_descr, candle.short_descr)
        )
        assert pc.equipped["light"] == candle.instance_id
        assert pc.equipped["held"] is None
        assert discord.drain() == []
    finally:
        _gone(pc)


def test_wear_a_neck_item_replaces_a_neck_item_before_holding_it(discord, booted_world):
    """act_obj.c 1428-1454: CAN_WEAR(obj, ITEM_WEAR_NECK) is tested before
    ITEM_HOLD (1644). With both neck slots full, wear removes the first
    neck item and wears the new one there. The port held the holy symbol
    (neck, hold) in its hand instead."""
    pc = make_pc(name="Aowearneck", room_vnum=ROOM, level=20)
    first = _item(NECKLACE, pc, "aoneckone necklace")
    second = _item(NECKLACE, pc, "aonecktwo necklace")
    symbol = _item(HOLY_SYMBOL, pc, "aosymbol symbol")
    run(pc, "wear aoneckone")
    run(pc, "wear aonecktwo")
    try:
        out = run(pc, "wear aosymbol")

        assert out == (
            "You stop using %s.\nYou wear %s around your neck.\n"
            % (first.short_descr, symbol.short_descr)
        )
        assert pc.equipped["neck"] == symbol.instance_id
        assert pc.equipped["collar"] == second.instance_id
        assert pc.equipped["held"] is None
        assert discord.drain() == []
    finally:
        _gone(pc)


def test_wear_all_leaves_a_body_item_when_the_body_is_covered(discord, booted_world):
    """act_obj.c 1457-1465 then 1517: CAN_WEAR(obj, ITEM_WEAR_BODY) is
    tested before ITEM_WEAR_ABOUT. "wear all" passes fReplace FALSE, so
    remove_obj(WEAR_BODY) fails and the robe (body, about) stays in the
    pack, silently. The port wore it about the body."""
    pc = make_pc(name="Aowearrobe", room_vnum=ROOM, level=10)
    vest = _item(VEST, pc, "aowearvest vest")
    run(pc, "wear aowearvest")
    robe = _item(ROBE, pc, "aorobe robe")
    try:
        out = run(pc, "wear all")

        assert out == ""
        assert pc.equipped["body"] == vest.instance_id
        assert pc.equipped["about_body"] is None
        assert robe.instance_id in pc.inventory and not robe.equipped_to
        assert discord.drain() == []
    finally:
        _gone(pc)


@pytest.mark.parametrize("what", ["vest", "sword"])
def test_wear_shows_its_message_before_the_zap(discord, booted_world, what):
    """act_obj.c 1461-1463 (body) and 1614-1621 (wield): the wear message
    is sent, then equip_char (handler.c) zaps an anti-aligned item. After a
    zapped wield, get_weapon_sn finds no weapon (hand to hand), so no skill
    line follows. The port zapped before the wear message and never sent
    it."""
    pc = make_pc(name="Aowearzap%s" % what, room_vnum=ROOM, level=20)
    pc.alignment = 1000
    item = _item(VEST if what == "vest" else SWORD, pc, "aozap%s %s" % (what, what))
    item.extra_flags |= ExtraFlag.ANTI_GOOD
    first = (
        "You wear %s on your torso.\n" if what == "vest" else "You wield %s.\n"
    ) % item.short_descr
    try:
        out = run(pc, "wear aozap%s" % what)

        assert out == first + "You are zapped by %s and drop it.\n" % item.short_descr
        assert item.instance_id in pc.in_room.inventory
        assert not any(pc.equipped.values())
        assert discord.drain() == []
    finally:
        _gone(pc)
        _junk(item)


# --- do_remove (act_obj.c 1713-1734) ----------------------------------------


def test_remove_something_not_worn_says_you_do_not_have_it(discord, booted_world):
    """act_obj.c 1726-1730: "You do not have that item." The port printed
    "You are not wearing <arg>."."""
    pc = make_pc(name="Aoremove", room_vnum=ROOM, level=10)
    try:
        out = run(pc, "remove aonothing")

        assert out == "You do not have that item.\n"
        assert discord.drain() == []
    finally:
        _gone(pc)


# --- do_recite (act_obj.c 1883-1947) and do_zap (2040-2129) -----------------


@pytest.mark.parametrize("command", ["recite", "zap"])
def test_a_character_target_leaves_the_object_target_empty(
    discord, booted_world, monkeypatch, command
):
    """act_obj.c 1920-1925 and 2081-2086: `if ((victim = get_char_room(ch,
    arg)) == NULL && (obj = get_obj_here(ch, arg)) == NULL)`. When a
    character matches, get_obj_here never runs, so obj stays NULL. The
    port looked up both, so an object with the same name was passed too,
    and an object-only spell (detect poison) worked on it instead of
    saying "You can't do that."."""
    monkeypatch.setattr(game_utils, "number_range", lambda a, b: a)
    # roll 1: success (do_recite and do_zap roll number_percent(), act_obj.c 1931, 2106)
    monkeypatch.setattr(game_utils, "number_percent", lambda: 1)
    room = _room(ROOM)
    pc = make_pc(name="Aotarget%s" % command, guild="mage", room_vnum=ROOM, level=30)
    pc.learned = {"scrolls": 100, "wands": 100}
    mob = spawn_mob(CITYGUARD, room, level=5)
    mob.name = "aoguard"
    food = _item(BREAD, room, "aoguard bread")
    if command == "recite":
        _item(VEST, pc, "aoscroll scroll", item_type=merc.ITEM_SCROLL,
              value=[10, "detect poison", "", "", ""], level=0)
        line = "recite aoscroll aoguard"
    else:
        wand = _item(VEST, pc, "aowand wand", item_type=merc.ITEM_WAND,
                     value=[10, 5, 5, "detect poison", 0], level=0)
        pc.equip(wand, to_loc="held")
        line = "zap aoguard"
    try:
        out = run(pc, line)

        assert out.endswith("You can't do that.\n"), out
        assert "delicious" not in out and "poison" not in out
        assert discord.drain() == []
    finally:
        _gone(pc, mob)
        _junk(food)


# --- do_brandish (act_obj.c 1951-2036) --------------------------------------


def test_brandish_a_staff_holding_a_skill_invokes_it(discord, booted_world, monkeypatch):
    """act_obj.c 1970-1976: only sn < 0, sn >= MAX_SKILL or a spell_fun of
    0 ("reserved") is a bad sn. A skill's spell_fun is spell_null, so the
    staff works and obj_cast_spell says "That's not a spell!". The port
    refused any entry without a spell function, silently."""
    monkeypatch.setattr(game_utils, "number_range", lambda a, b: a)
    # roll 1: success (do_brandish rolls number_percent(), act_obj.c 1985)
    monkeypatch.setattr(game_utils, "number_percent", lambda: 1)
    pc = make_pc(name="Aobrandskill", guild="mage", room_vnum=ROOM, level=30)
    pc.learned = {"staves": 100}
    staff = _item(VEST, pc, "aostaff staff", item_type=merc.ITEM_STAFF,
                  value=[10, 5, 5, "hide", 0], level=0)
    pc.equip(staff, to_loc="held")
    try:
        out = run(pc, "brandish")

        assert out == "You brandish %s.\nThat's not a spell!\n" % staff.short_descr
        assert staff.value[2] == 4
        assert discord.drain() == []
    finally:
        _gone(pc)


@pytest.mark.parametrize("sn", ["nosuchspell", "", "reserved"])
def test_brandish_a_staff_with_a_bad_sn_does_nothing(discord, booted_world, sn):
    """act_obj.c 1970-1976: a bad sn is a bug() and a return, before the
    lag and before a charge is used. The port raised KeyError for a name
    that is no skill at all."""
    pc = make_pc(name="Aobrandbad", guild="mage", room_vnum=ROOM, level=30)
    staff = _item(VEST, pc, "aostaff staff", item_type=merc.ITEM_STAFF,
                  value=[10, 5, 5, sn, 0], level=0)
    pc.equip(staff, to_loc="held")
    try:
        out = run(pc, "brandish")

        assert out == ""
        assert staff.value[2] == 5
        assert pc.wait == 0
        assert discord.drain() == []
    finally:
        _gone(pc)


def test_zap_with_no_argument_while_fighting_lags(discord, booted_world, monkeypatch):
    """act_obj.c 2089: WAIT_STATE(ch, 2 * PULSE_VIOLENCE) after the target
    is found, also when the target is the opponent (no argument). The port
    lagged only when an argument was given."""
    # roll 100: smoke (do_zap rolls number_percent(), act_obj.c 2106; with no
    # wands skill the bar is 20, so a lower real roll would cast the spell)
    monkeypatch.setattr(game_utils, "number_percent", lambda: 100)
    room = _room(ROOM)
    pc = make_pc(name="Aozapfight", guild="mage", room_vnum=ROOM, level=30)
    mob = spawn_mob(CITYGUARD, room, level=5)
    wand = _item(VEST, pc, "aowand wand", item_type=merc.ITEM_WAND,
                 value=[10, 5, 5, "magic missile", 0], level=0)
    pc.equip(wand, to_loc="held")
    pc.fighting = mob
    mob.fighting = pc
    pc.position = mob.position = merc.POS_FIGHTING
    try:
        out = run(pc, "zap")

        assert "produce only smoke and sparks" in out
        assert pc.wait == 2 * merc.PULSE_VIOLENCE
        assert discord.drain() == []
    finally:
        _gone(pc, mob)


# --- the shop helpers (act_obj.c 2378-2498) ---------------------------------


def _bread(holder, name="aoxbread bread", short="a aox bread", **attrs):
    attrs.setdefault("cost", 100)
    attrs.setdefault("level", 0)
    return _item(BREAD, holder, name, short, **attrs)


@pytest.mark.parametrize("short", ["a aox bread", "A AOX BREAD"])
def test_obj_to_keeper_puts_a_sold_item_after_its_twin(discord, booted_world, short):
    """act_obj.c 2378-2417: obj_to_keeper finds the first carried object
    with the same index and short description (str_cmp: any case), takes
    its cost, and links the sold object in right after it, so a keeper's
    copies stay together. The port put it at the head of the list and
    compared the short description by case."""
    keeper = _grocer()
    pc = make_pc(name="Aokeeperorder", room_vnum=SHOP, level=10)
    twin = _bread(keeper, cost=80)
    other = _item(LANTERN, keeper, "aoxother lantern")  # newer: ahead of twin
    sold = _bread(pc, short=short)
    try:
        out = run(pc, "sell aoxbread")

        assert out.startswith("You sell "), out
        assert keeper.inventory.index(sold.instance_id) == keeper.inventory.index(twin.instance_id) + 1
        assert keeper.inventory.index(other.instance_id) < keeper.inventory.index(twin.instance_id)
        assert sold.cost == 80
        assert discord.drain() == []
    finally:
        _gone(pc)
        _junk(twin, other, sold)


def test_get_obj_keeper_counts_a_group_of_twins_once(discord, booted_world):
    """act_obj.c 2439-2443: after a match, get_obj_keeper skips the
    following objects with the same index and short description, so "2.x"
    is the next different x. The port counted every copy."""
    keeper = _grocer()
    pc = make_pc(name="Aokeepercount", room_vnum=SHOP, level=10)
    other = _bread(keeper, short="a aox loaf")
    twin2 = _bread(keeper)
    twin1 = _bread(keeper)
    try:
        assert shop_utils.get_obj_keeper(pc, keeper, "aoxbread") is twin1
        assert shop_utils.get_obj_keeper(pc, keeper, "2.aoxbread") is other
        assert discord.drain() == []
    finally:
        _gone(pc)
        _junk(other, twin2, twin1)


@pytest.mark.parametrize(
    "twin_cost, twin_short, expected",
    [
        (0, "a aox bread", 30),  # an ordinary twin: 40 * 3 / 4
        (100, "A AOX BREAD", 30),  # str_cmp ignores case
    ],
)
def test_get_cost_discount_for_a_twin(discord, booted_world, twin_cost, twin_short, expected):
    """act_obj.c 2477-2486: for each carried twin (same index, str_cmp
    short description), cost /= 2 if the twin is ITEM_INVENTORY, else cost
    = cost * 3 / 4. The port also halved for a twin whose cost was 0, and
    compared the short description by case."""
    keeper = _grocer()
    pc = make_pc(name="Aocosttwin", room_vnum=SHOP, level=10)
    twin = _bread(keeper, short=twin_short, cost=twin_cost)
    sold = _bread(pc)
    try:
        # profit_sell 40: 100 * 40 / 100 = 40 before the discount.
        assert shop_utils.get_cost(keeper, sold, False) == expected
        assert discord.drain() == []
    finally:
        _gone(pc)
        _junk(twin, sold)


# --- do_buy (act_obj.c 2502-2738) -------------------------------------------


def test_buy_counts_only_the_twins_that_follow(discord, booted_world):
    """act_obj.c 2640-2649: the stock count starts at obj and walks
    obj->next_content while each object is a twin; the first non-twin ends
    it. The port counted twins anywhere in the keeper's list."""
    keeper = _grocer()
    pc = make_pc(name="Aobuycount", room_vnum=SHOP, level=10)
    pc.gold = 100
    far = _bread(keeper)
    between = _item(LANTERN, keeper, "aoxbetween lantern")
    near = _bread(keeper)
    try:
        out = run(pc, "buy 2*aoxbread")

        assert out == "The grocer tells you 'I don't have that many in stock.\n"
        assert near.instance_id in keeper.inventory
        assert far.instance_id in keeper.inventory
        assert discord.drain() == []
    finally:
        _gone(pc)
        _junk(far, between, near)


def test_buy_hands_over_the_object_it_found(discord, booted_world):
    """act_obj.c 2719-2728: the hand-over starts at obj (t_obj = obj; obj =
    obj->next_content). The port handed over the first twin in the
    keeper's list, here one the buyer cannot see and so did not pick."""
    keeper = _grocer()
    pc = make_pc(name="Aobuyfound", room_vnum=SHOP, level=10)
    pc.gold = 100
    later = _bread(keeper)
    found = _bread(keeper)
    hidden = _bread(keeper)
    hidden.extra_flags |= ExtraFlag.INVIS
    try:
        out = run(pc, "buy aoxbread")

        assert out.startswith("You buy a aox bread for ")
        assert found.instance_id in pc.inventory
        assert hidden.instance_id in keeper.inventory
        assert later.instance_id in keeper.inventory
        assert discord.drain() == []
    finally:
        _gone(pc)
        _junk(later, found, hidden)


@pytest.mark.parametrize("had_timer, timer_after", [(False, 0), (True, 30)])
def test_buy_resets_a_timer_the_shop_gave(discord, booted_world, had_timer, timer_after):
    """act_obj.c 2730-2732: `if (t_obj->timer > 0 &&
    !IS_OBJ_STAT(t_obj, ITEM_HAD_TIMER)) t_obj->timer = 0;` then HAD_TIMER
    is cleared. The port read `t_obj.had_timer`, an attribute items do not
    have (AttributeError once the timer was set), and never cleared the
    flag."""
    keeper = _grocer()
    pc = make_pc(name="Aobuytimer%d" % had_timer, room_vnum=SHOP, level=10)
    pc.gold = 100
    bread = _bread(keeper, timer=30)
    bread.extra_flags = bread.extra_flags | ExtraFlag.HAD_TIMER if had_timer else bread.extra_flags & ~ExtraFlag.HAD_TIMER
    try:
        out = run(pc, "buy aoxbread")

        assert out.startswith("You buy a aox bread for ")
        assert bread.instance_id in pc.inventory
        assert bread.timer == timer_after
        assert not bread.extra_flags & ExtraFlag.HAD_TIMER
        assert discord.drain() == []
    finally:
        _gone(pc)
        _junk(bread)


def test_buy_pet_name_has_its_tildes_smashed(discord, booted_world):
    """act_obj.c 2521: smash_tilde(argument) before the pet's name is
    read, so "~" becomes "-". The port kept the tilde."""
    pc = make_pc(name="Aobuypet", room_vnum=PET_SHOP, level=5)
    pc.gold = 10
    pet = None
    try:
        out = run(pc, "buy kitten flu~ffy")

        assert "Enjoy your pet." in out
        pet = instance.characters[pc.pet]
        assert pet.name.endswith(" flu-ffy")
        assert discord.drain() == []
    finally:
        _gone(pet, pc)


# --- do_list (act_obj.c 2742-2839) ------------------------------------------


def test_list_filters_by_word_prefix(discord, booted_world):
    """act_obj.c 2804-2805: `arg[0] == '\\0' || is_name(arg, obj->name)`.
    The port tested a substring, so "list orch" listed the torch."""
    pc = make_pc(name="Aolistfilter", room_vnum=SHOP, level=10)
    try:
        out = run(pc, "list orch")

        assert out == "You can't buy anything here.\n"
        assert discord.drain() == []
    finally:
        _gone(pc)


def test_list_counts_only_twins_that_are_together(discord, booted_world):
    """act_obj.c 2816-2829: the quantity counts the twins that follow obj
    in the list; a twin further on starts its own line. The port merged
    every twin in the list into one line."""
    keeper = _grocer()
    pc = make_pc(name="Aolistapart", room_vnum=SHOP, level=10)
    far = _bread(keeper)
    between = _item(LANTERN, keeper, "aoxbetween lantern", "a aox between")
    near = _bread(keeper)
    try:
        out = run(pc, "list aoxbread")

        assert out == (
            "[[Lv Price Qty]] Item\n"
            "[[ 0   150  1 ]] a aox bread\n"
            "[[ 0   150  1 ]] a aox bread\n"
        )
        assert discord.drain() == []
    finally:
        _gone(pc)
        _junk(far, between, near)


def test_list_shows_the_level_of_the_last_twin(discord, booted_world):
    """act_obj.c 2820-2829: the twin loop advances obj to the last twin,
    and the line prints that obj->level (the cost was taken from the
    first). The port printed the first twin's level."""
    keeper = _grocer()
    pc = make_pc(name="Aolistlevel", room_vnum=SHOP, level=10)
    last = _bread(keeper, level=9)
    first = _bread(keeper, level=3)
    try:
        out = run(pc, "list aoxbread")

        assert out == "[[Lv Price Qty]] Item\n[[ 9   150  2 ]] a aox bread\n"
        assert discord.drain() == []
    finally:
        _gone(pc)
        _junk(last, first)


# --- shop rules the audit found matching (pinned) ---------------------------


@pytest.mark.parametrize(
    "hour, said",
    [(5, "Sorry, I am closed. Come back later."), (23, "Sorry, I am closed. Come back tomorrow.")],
)
def test_find_keeper_keeps_shop_hours(discord, booted_world, monkeypatch, hour, said):
    """act_obj.c 2353-2363: before open_hour "Come back later", after
    close_hour "Come back tomorrow". The captain (3006) opens at 6 and
    closes at 22."""
    monkeypatch.setattr(handler_game.time_info, "hour", hour)
    pc = make_pc(name="Aohours%d" % hour, room_vnum=CAPTAIN_SHOP, level=10)
    try:
        out = run(pc, "list")

        assert said in out
        assert "[[Lv Price Qty]]" not in out
        assert discord.drain() == []
    finally:
        _gone(pc)


def test_find_keeper_will_not_trade_with_the_unseen(discord, booted_world):
    """act_obj.c 2368-2372: `if (!can_see(keeper, ch))` the keeper says
    "I don't trade with folks I can't see."."""
    pc = make_pc(name="Aounseen", room_vnum=SHOP, level=10)
    pc.affected_by |= AffectFlag.INVISIBLE
    try:
        out = run(pc, "list")

        assert "I don't trade with folks I can't see." in out
        assert "[[Lv Price Qty]]" not in out
        assert discord.drain() == []
    finally:
        _gone(pc)


@pytest.mark.parametrize("flag", [PlrFlag.KILLER, PlrFlag.THIEF])
def test_find_keeper_serves_killers_and_thieves(discord, booted_world, flag):
    """act_obj.c 2331-2349: stock's KILLER and THIEF refusals are inside a
    comment, so a keeper serves them."""
    pc = make_pc(name="Aooutlaw%d" % flag, room_vnum=SHOP, level=10)
    pc.act |= flag
    try:
        out = run(pc, "list")

        assert out.startswith("[[Lv Price Qty]] Item\n")
        assert "not welcome" not in out
        assert discord.drain() == []
    finally:
        _gone(pc)


def test_get_cost_uses_profit_buy_profit_sell_and_the_inventory_discount(discord, booted_world):
    """act_obj.c 2450-2498: a buy costs cost * profit_buy / 100 (grocer:
    150); a sale pays cost * profit_sell / 100 (grocer: 40) for a type the
    shop buys, halved for each ITEM_INVENTORY twin the keeper holds; a
    type the shop does not buy is worth 0."""
    keeper = _grocer()
    pc = make_pc(name="Aocostrules", room_vnum=SHOP, level=10)
    bread = _bread(pc)
    sword = _item(SWORD, pc, "aocostsword sword", cost=100)
    twin = None
    try:
        assert shop_utils.get_cost(keeper, bread, True) == 150
        assert shop_utils.get_cost(keeper, bread, False) == 40
        assert shop_utils.get_cost(keeper, sword, False) == 0
        twin = _bread(keeper)
        twin.extra_flags |= ExtraFlag.INVENTORY
        assert shop_utils.get_cost(keeper, bread, False) == 20
        assert discord.drain() == []
    finally:
        _gone(pc)
        _junk(bread, sword, twin)


def test_buy_haggles_and_unlimited_stock_stays(discord, booted_world, monkeypatch):
    """act_obj.c 2692-2700: with roll < haggle skill, cost -= obj->cost /
    2 * roll / 100 and "You haggle with $N.". act_obj.c 2721-2722: an
    ITEM_INVENTORY object is never handed over; a new one is made. The
    grocer's lantern (cost 75, so 112 to buy) is unlimited stock."""
    monkeypatch.setattr(game_utils, "number_range", lambda a, b: (a + b) // 2)
    monkeypatch.setattr(game_utils, "number_percent", lambda: 50)  # roll 50
    keeper = _grocer()
    lantern = next(
        instance.items[i] for i in keeper.inventory
        if instance.items[i].vnum == LANTERN and instance.items[i].extra_flags & ExtraFlag.INVENTORY
    )
    pc = make_pc(name="Aohaggle", guild="thief", room_vnum=SHOP, level=50)
    pc.learned = {"haggle": 100}
    pc.gold, pc.silver = 10, 0
    try:
        out = run(pc, "buy lantern")

        # 112 - 75 / 2 * 50 / 100 = 112 - 18 = 94
        assert out == "You haggle with the grocer.\nYou buy %s for 94 silver.\n" % lantern.short_descr
        assert lantern.instance_id in keeper.inventory
        bought = [instance.items[i] for i in pc.inventory if instance.items[i].vnum == LANTERN]
        assert len(bought) == 1 and bought[0] is not lantern
        assert bought[0].cost == 75
        assert pc.gold * 100 + pc.silver == 1000 - 94
        assert discord.drain() == []
    finally:
        _gone(pc)
