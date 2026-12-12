"""Wave 3, Task 14: function-by-function audit of stock handler.c.

Each test pins one divergence the audit found, or one edge case a stock
helper handles, against the stock C in
.superpowers/ref/rom24b6/src/handler.c. The audit table is
docs/superpowers/audits/2026-10-09-handler-audit.md.

handler.c has no commands, so there is no odd-input fuzz. These are unit
tests of the helpers, plus a few that drive a real command through run()
where a helper's output reaches a player.

RNG is pinned by monkeypatching game_utils.number_range,
number_percent and number_bits (the stock functions of the same names).
"""
import pytest

from helpers import _room, make_pc, pin_bits, run, spawn_item, spawn_mob
from rom24 import (
    const,
    fight,
    game_utils,
    handler_game,
    instance,
    merc,
)
from rom24.flags import (
    ActFlag,
    AffectFlag,
    CommFlag,
    ExtraFlag,
    FormFlag,
    ImmFlag,
    OffFlag,
    PartFlag,
    PlrFlag,
    RoomFlag,
    WeaponFlag,
    WearFlag,
)

ROOM = 3008  # The Defunct Reception: empty, lit, not safe
FAR_ROOM = 3005  # The Temple Square
CITYGUARD = 3068
SWORD = merc.OBJ_VNUM_SCHOOL_SWORD  # 3702, value[0] "sword", weight 30
SPEAR = 3717  # "a sub issue spear": value[0] "staff" (stock WEAPON_SPEAR)
BROOM = 666  # "a broom": value[0] "exotic", level 1, weight 80
ICE_RING = 6601  # "a pink ice ring": index affects hp +4, strength +1
CAPE = 3427  # "a dark black cape": index affects armor class +10, hp +10


def _gone(*things):
    for thing in things:
        if thing is None:
            continue
        if getattr(thing, "is_item", False):
            if thing.instance_id in instance.items:
                thing.extract()
        elif thing.instance_id in instance.characters:
            thing.fighting = None
            thing.extract(True)


def _af(**fields):
    paf = handler_game.AFFECT_DATA()
    paf.where = merc.TO_AFFECTS
    paf.level = 10
    paf.duration = 5
    paf.bitvector = 0
    for k, v in fields.items():
        setattr(paf, k, v)
    return paf


# --- check_immune (handler.c 255-324) ----------------------------------------


@pytest.mark.parametrize(
    "flags, expected",
    [
        ({}, merc.IS_NORMAL),
        ({"vuln_flags": ImmFlag.SLASH}, merc.IS_VULNERABLE),
        ({"res_flags": ImmFlag.SLASH}, merc.IS_RESISTANT),
        ({"imm_flags": ImmFlag.SLASH}, merc.IS_IMMUNE),
        ({"imm_flags": ImmFlag.WEAPON}, merc.IS_IMMUNE),
        ({"vuln_flags": ImmFlag.WEAPON}, merc.IS_VULNERABLE),
        # The weapon default is overridden by the specific bit (308-325).
        ({"imm_flags": ImmFlag.WEAPON, "vuln_flags": ImmFlag.SLASH}, merc.IS_VULNERABLE),
        ({"res_flags": ImmFlag.SLASH, "vuln_flags": ImmFlag.SLASH}, merc.IS_RESISTANT),
    ],
)
def test_check_immune_follows_stock_chain(discord, booted_world, flags, expected):
    """handler.c check_immune 308-325: imm, else res, else vuln (and the
    vuln branch alone turns -1 into IS_VULNERABLE); with no bit for the
    damage type, the weapon/magic default. The port's last `else` belonged
    to the outer chain, so a character with no flag at all was
    IS_VULNERABLE to every damage type, and a vuln flag made it normal."""
    pc = make_pc(name="Immcheck", room_vnum=ROOM)
    try:
        for name, bits in flags.items():
            setattr(pc, name, getattr(pc, name) | bits)
        assert pc.check_immune(merc.DAM_SLASH) == expected
        assert discord.drain() == []
    finally:
        _gone(pc)


def test_check_immune_dam_none_is_minus_one(discord, booted_world):
    """handler.c check_immune 263-264: DAM_NONE returns immune (-1)."""
    pc = make_pc(name="Immnone", room_vnum=ROOM)
    try:
        assert pc.check_immune(merc.DAM_NONE) == -1
    finally:
        _gone(pc)


def test_damage_is_not_raised_for_a_victim_with_no_flags(monkeypatch, discord, booted_world):
    """fight.c damage reads check_immune; with no imm/res/vuln flag the
    damage is not changed (handler.c 322-325 returns the default,
    IS_NORMAL). The port's check_immune said IS_VULNERABLE, so every hit on
    every character did half again as much (dam += dam/2)."""
    pc = make_pc(name="Immdamage", room_vnum=ROOM, level=30)
    mob = spawn_mob(CITYGUARD, _room(ROOM))
    try:
        pc.hit = pc.max_hit = 500
        fight.damage(mob, pc, 10, merc.TYPE_UNDEFINED, merc.DAM_SLASH, False)
        assert pc.hit == 490
        assert discord.drain() == []
    finally:
        _gone(pc, mob)


# --- get_weapon_sn / get_weapon_skill (handler.c 458-505) ----------------------


@pytest.mark.parametrize(
    "vnum, expected",
    [
        (SWORD, "sword"),
        (SPEAR, "spear"),  # value[0] "staff": weapon_table's WEAPON_SPEAR
        (BROOM, -1),  # exotic: stock `default: sn = -1`
        (None, "hand to hand"),
    ],
)
def test_get_weapon_sn_follows_stock_switch(discord, booted_world, vnum, expected):
    """handler.c get_weapon_sn 458-479: no wield (or not a weapon) is
    gsn_hand_to_hand; the eight weapon classes give their skill; anything
    else, exotic included, is -1. The port returned value[0] itself, so an
    exotic weapon gave "exotic" and a spear gave "staff", neither a skill."""
    pc = make_pc(name="Weaponsn", room_vnum=ROOM, level=20)
    weapon = None
    try:
        if vnum is not None:
            weapon = spawn_item(vnum, pc)
            pc.equip(weapon, to_loc="main_hand")
        assert pc.get_weapon_sn() == expected
    finally:
        _gone(weapon, pc)


@pytest.mark.parametrize("vnum, improves", [(BROOM, []), (SPEAR, ["spear"])])
def test_one_hit_with_an_exotic_or_spear_class_weapon(monkeypatch, discord, booted_world, vnum, improves):
    """fight.c one_hit 438-445: `if (sn != -1) check_improve(...)`. With the
    port's get_weapon_sn, a PC wielding an exotic weapon called
    check_improve("exotic") and a spear-class one check_improve("staff"):
    a KeyError on every hit (handler.c 458-479 returns -1 and gsn_spear)."""
    pc = make_pc(name="Exoticfoe", room_vnum=ROOM, level=20)
    mob = spawn_mob(CITYGUARD, _room(ROOM), level=5)
    weapon = spawn_item(vnum, pc)
    pc.equip(weapon, to_loc="main_hand")
    pc.fighting = mob
    mob.fighting = pc
    improved = []
    monkeypatch.setattr(type(pc), "check_improve", lambda self, sn, ok, mult: improved.append(sn))
    monkeypatch.setattr(fight, "damage", lambda *a, **k: False)
    monkeypatch.setattr(game_utils, "number_range", lambda low, high: low)
    monkeypatch.setattr(game_utils, "number_percent", lambda: 1)
    monkeypatch.setattr(game_utils, "number_bits", lambda width: 19)  # the d20 (fight.c 499): a hit
    try:
        fight.one_hit(pc, mob, merc.TYPE_UNDEFINED)
        assert improved == improves
        assert discord.drain() == []
    finally:
        _gone(weapon, pc, mob)


@pytest.mark.parametrize("npc", [False, True])
def test_get_weapon_skill_exotic_is_three_per_level(discord, booted_world, npc):
    """handler.c get_weapon_skill 485-501: sn -1 (exotic) is 3 * level for
    a PC and for an NPC. The port gave a PC 0, since -1 is never learned."""
    if npc:
        ch = spawn_mob(CITYGUARD, _room(ROOM), level=12)
    else:
        ch = make_pc(name="Exoticskill", room_vnum=ROOM, level=12)
    try:
        assert ch.get_weapon_skill(-1) == 36
    finally:
        _gone(ch)


def test_get_weapon_skill_pc_reads_learned(discord, booted_world):
    """handler.c get_weapon_skill 497-500: a PC's skill is learned[sn]
    (0 when not learned), clamped to 0..100."""
    pc = make_pc(name="Swordskill", room_vnum=ROOM, level=12)
    try:
        assert pc.get_weapon_skill("sword") == 0
        pc.learned["sword"] = 75
        assert pc.get_weapon_skill("sword") == 75
        assert pc.get_weapon_skill("hand to hand") == 0
    finally:
        _gone(pc)


def test_wielding_an_exotic_weapon_reports_three_per_level(discord, booted_world):
    """act_obj.c wear_obj 1618-1639 reads get_weapon_skill(ch, -1) for an
    exotic weapon: 3 * 10 = 30 is "a little clumsy" (skill > 25). The port
    said "You don't even know which end is up on a broom.\""""
    pc = make_pc(name="Broomer", room_vnum=ROOM, level=10)
    broom = spawn_item(BROOM, pc)
    try:
        out = run(pc, "wield broom")
        assert "A broom feels a little clumsy in your hands.\n" in out
        assert discord.drain() == []
    finally:
        _gone(broom, pc)


# --- get_skill (handler.c 352-455) ---------------------------------------------


def test_get_skill_dazed_level_shorthand_does_not_crash(discord, booted_world):
    """handler.c get_skill 356-359 and 443-449: sn -1 is level * 5 / 2, and
    a dazed character's skill is cut by the daze rule. Stock indexes
    skill_table[-1] there (out of bounds); the port raised KeyError. The
    port now treats -1 (and a bad sn) as a skill, not a spell: 2/3."""
    pc = make_pc(name="Dazedsn", room_vnum=ROOM, level=12)
    try:
        assert pc.get_skill(-1) == 30
        pc.daze = 3
        assert pc.get_skill(-1) == 20
        assert pc.get_skill("no such skill") == 0
        assert discord.drain() == []
    finally:
        _gone(pc)


def test_get_skill_mob_rules(discord, booted_world):
    """handler.c get_skill 375-435: a mob's skill comes from its level and
    flags. A spell is 40 + 2 * level; kick is 10 + 3 * level; dodge needs
    OFF_DODGE; a weapon skill is 40 + 5 * level / 2; daze halves a spell."""
    mob = spawn_mob(CITYGUARD, _room(ROOM), level=10)
    try:
        mob.off_flags = OffFlag(0)
        assert mob.get_skill("fireball") == 60
        assert mob.get_skill("kick") == 40
        assert mob.get_skill("dodge") == 0
        mob.off_flags |= OffFlag.DODGE
        assert mob.get_skill("dodge") == 20
        assert mob.get_skill("sword") == 65
        mob.daze = 2
        assert mob.get_skill("fireball") == 30
        assert mob.get_skill("kick") == 26
    finally:
        _gone(mob)


# --- get_max_train (handler.c 753-768) ------------------------------------------


def test_get_max_train_above_immortal_is_25(discord, booted_world):
    """handler.c get_max_train 757-758: IS_NPC or level > LEVEL_IMMORTAL
    returns 25. The port always used the race table."""
    pc = make_pc(name="Maxtrain", room_vnum=ROOM, level=merc.LEVEL_IMMORTAL)
    try:
        race_max = const.pc_race_table["human"].max_stats[merc.STAT_INT]
        assert pc.get_max_train(merc.STAT_INT) == min(race_max, 25)
        # warrior's prime is strength: +3 for a human (760-764).
        assert pc.get_max_train(merc.STAT_STR) == min(
            const.pc_race_table["human"].max_stats[merc.STAT_STR] + 3, 25
        )
        pc.level = merc.LEVEL_IMMORTAL + 1
        assert pc.get_max_train(merc.STAT_INT) == 25
    finally:
        _gone(pc)


# --- affect_modify (handler.c 895-999) -------------------------------------------


def test_affect_modify_drops_a_wield_grown_too_heavy(discord, booted_world):
    """handler.c affect_modify 980-996: when a PC's wielded weapon now
    weighs more than str_app[STR].wield * 10, "You drop $p." and
    "$n drops $p.", and it goes to the room, once (the static depth guard).
    The port read an undefined global `depth`: NameError."""
    pc = make_pc(name="Heavywield", room_vnum=ROOM, level=10)
    watcher = make_pc(name="Heavywatch", room_vnum=ROOM, level=10)
    sword = spawn_item(SWORD, pc)
    pc.equip(sword, to_loc="main_hand")
    try:
        sword.weight = 10 * const.str_app[pc.stat(merc.STAT_STR)].wield
        pc.affect_add(_af(type="weaken", location=merc.APPLY_STR, modifier=-5))
        assert "You drop a sub issue sword.\n" in pc.captured
        assert "Heavywield drops a sub issue sword.\n" in watcher.captured
        assert pc.get_eq("main_hand") is None
        assert sword.instance_id in _room(ROOM).items
        assert discord.drain() == []
    finally:
        _gone(sword, pc, watcher)


# --- index affects: create_object, equip_char, unequip_char, reset_char -------
#
# Stock create_object (db.c 1810-1940) never copies pIndexData->affected
# into obj->affected. An object that is not enchanted reads its index's
# affects live: equip_char (handler.c 1604-1607), unequip_char (1644-1666),
# reset_char (530-547, 600-627), affect_check (1071-1094), do_ostat,
# spell_identify and the enchant spells. affect_enchant (864-890) copies
# them into the object's own list once, when it is enchanted. The port
# copied them into every new object AND some readers also read the index,
# so they counted twice.


def _cast(spell, level, ch, vo, target):
    const.skill_table[spell].spell_fun(spell, level, ch, vo, target)


def test_a_new_object_holds_no_copy_of_its_index_affects(discord, booted_world):
    """db.c create_object: obj->affected starts empty; the index's affects
    stay on the index (handler.c reads them while !obj->enchanted)."""
    pc = make_pc(name="Freshring", room_vnum=ROOM)
    ring = spawn_item(ICE_RING, pc)
    try:
        assert instance.item_templates[ICE_RING].affected
        assert ring.affected == []
        assert ring.enchanted is False
    finally:
        _gone(ring, pc)


def test_wearing_applies_index_affects_once_and_removing_takes_them_off(discord, booted_world):
    """handler.c equip_char 1604-1612 and unequip_char 1644-1688: hp +4
    and strength +1 from the ring's index, once each."""
    pc = make_pc(name="Ringwearer", room_vnum=ROOM, level=10)
    ring = spawn_item(ICE_RING, pc)
    try:
        hit, strength = pc.max_hit, pc.mod_stat[merc.STAT_STR]
        run(pc, "wear ring")
        assert pc.get_eq("left_finger") is ring
        assert pc.max_hit == hit + 4
        assert pc.mod_stat[merc.STAT_STR] == strength + 1
        run(pc, "remove ring")
        assert pc.max_hit == hit
        assert pc.mod_stat[merc.STAT_STR] == strength
        assert discord.drain() == []
    finally:
        _gone(ring, pc)


def test_reset_char_counts_index_affects_once(discord, booted_world):
    """handler.c reset_char 509-699: a full reset takes the worn items'
    index affects off max_hit before saving perm_hit, then puts them back,
    so a worn ring's hp +4 is counted once."""
    pc = make_pc(name="Resetring", room_vnum=ROOM, level=10)
    ring = spawn_item(ICE_RING, pc)
    try:
        pc.perm_hit = 0  # force the FULL reset branch (519-522)
        base = pc.max_hit
        run(pc, "wear ring")
        pc.reset()
        assert pc.perm_hit == base
        assert pc.max_hit == base + 4
        assert pc.mod_stat[merc.STAT_STR] == 1
        pc.reset()
        assert pc.max_hit == base + 4
    finally:
        _gone(ring, pc)


def test_identify_prints_each_index_affect_once(discord, booted_world):
    """magic.c spell_identify 3359-3372: the index's affects when the
    object is not enchanted, then the object's own. The port also had a
    copy of each index affect in the object's own list: "Affects hp by 4."
    came out twice."""
    pc = make_pc(name="Identifier", room_vnum=ROOM, level=30)
    ring = spawn_item(ICE_RING, pc)
    try:
        pc.captured.clear()
        _cast("identify", 30, pc, ring, merc.TARGET_ITEM)
        out = "".join(pc.captured)
        assert out.count("Affects hp by 4") == 1
        assert out.count("Affects strength by 1") == 1
        assert discord.drain() == []
    finally:
        _gone(ring, pc)


def test_ostat_prints_index_affects_once_in_the_index_format(discord, booted_world):
    """act_wiz.c do_ostat 1480-1518: the index's affects, "level %d." with
    no duration, when the object is not enchanted."""
    imm = make_pc(name="Ostatring", level=merc.MAX_LEVEL, room_vnum=ROOM)
    ring = spawn_item(ICE_RING, imm)
    try:
        out = run(imm, "ostat ring")
        index_hp = next(
            paf for paf in instance.item_templates[ICE_RING].affected
            if paf.location == merc.APPLY_HIT
        )
        assert out.count("Affects hp by 4") == 1
        assert "Affects hp by 4, level %d.\n" % index_hp.level in out
        assert discord.drain() == []
    finally:
        _gone(ring, imm)


def test_an_enchanted_weapon_applies_its_bonuses_once(monkeypatch, discord, booted_world):
    """magic.c spell_enchant_weapon 2423-2530 with handler.c affect_enchant:
    the broom's index affects (hit roll +3, damage roll -3) are copied into
    its own list once, then raised by `added`. Worn, it gives hit roll +4.
    The port's broom already held copies, the spell added a second set,
    and the "modify every match" loop raised both: hit roll +8."""
    pc = make_pc(name="Enchanter", guild="mage", room_vnum=ROOM, level=30)
    pc.learned["enchant weapon"] = 100
    broom = spawn_item(BROOM, pc)
    monkeypatch.setattr(game_utils, "number_range", lambda low, high: 90)
    monkeypatch.setattr(game_utils, "number_percent", lambda: 90)
    try:
        _cast("enchant weapon", 30, pc, broom, merc.TARGET_ITEM)
        assert broom.enchanted is True
        monkeypatch.undo()
        hitroll, damroll = pc.hitroll, pc.damroll
        pc.equip(broom, to_loc="main_hand")
        assert pc.hitroll == hitroll + 4
        assert pc.damroll == damroll - 2
        assert discord.drain() == []
    finally:
        _gone(broom, pc)


def test_a_legacy_saved_object_drops_its_copied_index_affects(monkeypatch, tmp_path, discord, booted_world):
    """A pfile or world save written before this fix holds each index
    affect as a type -1 copy in an unenchanted object's own list. Stock
    reads the index live, so the copies would count twice; loading drops
    them. An enchanted object keeps its list: stock's affect_enchant made
    those copies its own (type 0), and acid etching sets type -1 on one."""
    import json
    from rom24 import handler_item, settings

    monkeypatch.setattr(settings, "INSTANCE_DIR", str(tmp_path))
    pc = make_pc(name="Legacyring", room_vnum=ROOM, level=10)
    room = _room(ROOM)
    ring = spawn_item(ICE_RING, room)
    etched = spawn_item(ICE_RING, room)
    try:
        for item in (ring, etched):
            for paf in instance.item_templates[ICE_RING].affected:
                item.affected.append(handler_game.AFFECT_DATA(**paf.__dict__))
        etched.enchanted = True
        own = handler_game.AFFECT_DATA(**_af(type="bless", location=merc.APPLY_HITROLL, modifier=1).__dict__)
        ring.affected.append(own)
        ids = []
        for item in (ring, etched):
            ids.append(item.instance_id)
            (tmp_path / ("%d-item.json" % item.instance_id)).write_text(
                json.dumps(item, default=instance.to_json, indent=4, sort_keys=True)
            )
            item.extract()
        ring = handler_item.Items.load(instance_id=ids[0])
        etched = handler_item.Items.load(instance_id=ids[1])
        assert [paf.type for paf in ring.affected] == ["bless"]
        assert [paf.type for paf in etched.affected] == [-1, -1]
        room.get(ring)
        pc.put(ring)
        hit = pc.max_hit
        pc.equip(ring, to_loc="left_finger")
        assert pc.max_hit == hit + 4
        assert discord.drain() == []
    finally:
        _gone(ring, etched, pc)


def test_wearing_a_spell_affect_object_gives_and_takes_the_spell(discord, booted_world):
    """handler.c equip_char 1608-1612: an object affect at
    APPLY_SPELL_AFFECT goes on the wearer through affect_to_char; and
    unequip_char 1667-1681 removes the wearer's matching affect (type,
    level, APPLY_SPELL_AFFECT). The port called affect_add with an extra
    argument (TypeError), and logged the type with %d (TypeError)."""
    pc = make_pc(name="Sanctring", room_vnum=ROOM, level=10)
    ring = spawn_item(ICE_RING, pc)
    try:
        ring.affect_add(
            _af(type="sanctuary", duration=-1, location=merc.APPLY_SPELL_AFFECT,
                modifier=0, bitvector=AffectFlag.SANCTUARY)
        )
        pc.equip(ring, to_loc="left_finger")
        assert [paf.type for paf in pc.affected] == ["sanctuary"]
        assert pc.is_affected(AffectFlag.SANCTUARY)
        pc.unequip(ring, silent=True)
        assert pc.affected == []
        assert not pc.is_affected(AffectFlag.SANCTUARY)
        assert discord.drain() == []
    finally:
        _gone(ring, pc)


def test_equip_char_refuses_a_full_slot(discord, booted_world):
    """handler.c equip_char 1580-1584: `if (get_eq_char(ch, iWear) !=
    NULL) { bug(...); return; }`. The port overwrote the slot: the first
    ring stayed in the inventory with its affects still applied."""
    pc = make_pc(name="Fullslot", room_vnum=ROOM, level=10)
    first = spawn_item(ICE_RING, pc)
    second = spawn_item(ICE_RING, pc)
    try:
        pc.equip(first, to_loc="left_finger")
        hit = pc.max_hit
        pc.raw_equip(second, "left_finger")
        assert pc.get_eq("left_finger") is first
        assert second.equipped_to is None
        assert pc.max_hit == hit
    finally:
        _gone(first, second, pc)


def test_unequip_char_refuses_an_object_not_worn(discord, booted_world):
    """handler.c unequip_char 1634-1638: `if (obj->wear_loc == WEAR_NONE)
    { bug(...); return; }`. The port took the object's affects off anyway
    and set a None slot in ch.equipped."""
    pc = make_pc(name="Notworn", room_vnum=ROOM, level=10)
    ring = spawn_item(ICE_RING, pc)
    try:
        hit, armor = pc.max_hit, list(pc.armor)
        pc.raw_unequip(ring)
        assert pc.max_hit == hit
        assert pc.armor == armor
        assert None not in pc.equipped
    finally:
        _gone(ring, pc)


# --- obj_to_obj / obj_from_obj, get_obj_number, get_obj_weight ----------------

BACKPACK = 1345  # "a leather backpack": weight 90, value[4] (WEIGHT_MULT) 50
POUCH = 1364  # "a leather pouch": weight 20, value[4] 20
GEM = 607  # "a glass trinket": a gem, counts as 0 objects
LANTERN = 3031  # "a hooded brass lantern": a light, value[2] 250
PIT = merc.OBJ_VNUM_PIT


def _word(item):
    return item.name.split()[0]


def test_putting_into_a_carried_container_keeps_the_carriers_totals(discord, booted_world):
    """handler.c obj_to_obj 1788-1809 and obj_from_obj 1816-1864: the
    carrier of the container gains get_obj_number(obj) and
    get_obj_weight(obj) * WEIGHT_MULT(container) / 100, and loses them when
    it comes out. The port changed only the container's own counters, so
    a sword put in a carried bag left the carrier 30 light, and dropping
    the bag then took the carrier below zero."""
    pc = make_pc(name="Bagcarrier", room_vnum=ROOM, level=10)
    bag = spawn_item(BACKPACK, pc)
    sword = spawn_item(SWORD, pc)
    try:
        assert (pc.carry_number, pc.carry_weight) == (1, 120)
        run(pc, "put %s %s" % (_word(sword), _word(bag)))
        assert sword.instance_id in bag.inventory
        assert (pc.carry_number, pc.carry_weight) == (1, 90 + 15)
        run(pc, "get %s %s" % (_word(sword), _word(bag)))
        assert (pc.carry_number, pc.carry_weight) == (1, 120)
        run(pc, "put %s %s" % (_word(sword), _word(bag)))
        run(pc, "drop %s" % _word(bag))
        assert (pc.carry_number, pc.carry_weight) == (0, 0)
        assert discord.drain() == []
    finally:
        _gone(sword, bag, pc)


def test_a_nested_put_charges_the_outer_containers_multiplier(discord, booted_world):
    """handler.c obj_to_obj 1798-1806: the walk goes up in_obj and charges
    the carrier with the multiplier of the container it carries (the
    backpack, 50), not the inner one (the pouch, 20)."""
    pc = make_pc(name="Nestcarrier", room_vnum=ROOM, level=10)
    bag = spawn_item(BACKPACK, pc)
    pouch = spawn_item(POUCH, pc)
    sword = spawn_item(SWORD, pc)
    try:
        pc.get(pouch)
        bag.put(pouch)
        number, weight = pc.carry_number, pc.carry_weight
        pc.get(sword)
        pouch.put(sword)
        assert (pc.carry_number, pc.carry_weight) == (number, weight - 30 + 15)
        pouch.get(sword)
        assert (pc.carry_number, pc.carry_weight) == (number - 1, weight - 30)
    finally:
        _gone(sword, pouch, bag, pc)


def test_putting_into_the_pit_zeroes_the_cost(discord, booted_world):
    """handler.c obj_to_obj 1795-1796: `if (obj_to->pIndexData->vnum ==
    OBJ_VNUM_PIT) obj->cost = 0;`."""
    room = _room(ROOM)
    pit = spawn_item(PIT, room)
    sword = spawn_item(SWORD, room)
    try:
        room.get(sword)
        assert sword.cost > 0
        pit.put(sword)
        assert sword.cost == 0
    finally:
        _gone(sword, pit)


def test_get_obj_number_counts_containers_and_gems_as_none(discord, booted_world):
    """handler.c get_obj_number 2308-2322: a container, money, a gem or
    jewelry counts 0, anything else 1, plus each content's own
    get_obj_number. The port counted every content as 1."""
    room = _room(ROOM)
    bag = spawn_item(BACKPACK, room)
    pouch = spawn_item(POUCH, room)
    sword = spawn_item(SWORD, room)
    gem = spawn_item(GEM, room)
    try:
        for item in (pouch, sword, gem):
            room.get(item)
        pouch.put(sword)
        bag.put(pouch)
        bag.put(gem)
        assert gem.get_number() == 0
        assert pouch.get_number() == 1
        assert bag.get_number() == 1
        assert sword.get_number() == 1
    finally:
        _gone(sword, gem, pouch, bag)


def test_get_obj_weight_uses_each_containers_own_multiplier(discord, booted_world):
    """handler.c get_obj_weight 2328-2338: weight plus each content's
    get_obj_weight * WEIGHT_MULT(this container) / 100. The pouch weighs
    20 + 30 * 20 / 100 = 26; the backpack 90 + 26 * 50 / 100 = 103. The
    port applied the outer multiplier to every level (115).
    get_true_weight 2340-2349: the backpack's own weight plus its
    contents' get_obj_weight, with no multiplier: 90 + 26 = 116."""
    room = _room(ROOM)
    bag = spawn_item(BACKPACK, room)
    pouch = spawn_item(POUCH, room)
    sword = spawn_item(SWORD, room)
    try:
        for item in (pouch, sword):
            room.get(item)
        pouch.put(sword)
        bag.put(pouch)
        assert pouch.get_weight() == 26
        assert bag.get_weight() == 103
        assert bag.true_weight() == 116
    finally:
        _gone(sword, pouch, bag)


def test_count_obj_list_matches_the_index_not_the_name(discord, booted_world):
    """handler.c count_obj_list 1704-1717: `obj->pIndexData ==
    pObjIndex`. The port compared names, so a restrung object counted as
    another index (area resets read this)."""
    from rom24 import handler_item

    room = _room(ROOM)
    sword = spawn_item(SWORD, room)
    try:
        sword.name = instance.item_templates[ICE_RING].name
        assert handler_item.count_obj_list(instance.item_templates[ICE_RING], [sword.instance_id]) == 0
        assert handler_item.count_obj_list(instance.item_templates[SWORD], [sword.instance_id]) == 1
    finally:
        _gone(sword)


@pytest.mark.parametrize(
    "gold, silver, vnum, short, values, weight",
    [
        (0, 1, merc.OBJ_VNUM_SILVER_ONE, "a silver coin", None, None),
        (1, 0, merc.OBJ_VNUM_GOLD_ONE, "a gold coin", None, None),
        (7, 0, merc.OBJ_VNUM_GOLD_SOME, "7 gold coins", (None, 7), 1),
        (0, 45, merc.OBJ_VNUM_SILVER_SOME, "45 silver coins", (45, None), 2),
        (3, 50, merc.OBJ_VNUM_COINS, "50 silver coins and 3 gold coins", (50, 3), 2),
        (-2, 0, merc.OBJ_VNUM_COINS, "1 silver coins and 1 gold coins", (1, 1), 0),
    ],
)
def test_create_money(discord, booted_world, gold, silver, vnum, short, values, weight):
    """handler.c create_money 2246-2300. The coins line is
    sprintf(short_descr, silver, gold) on "%d silver coins and %d gold
    coins"; the port passed (gold, silver). Zero or negative money is a bug
    and becomes at least 1 of each (2251-2256)."""
    from rom24 import object_creator

    item = object_creator.create_money(gold, silver)
    try:
        assert item.vnum == vnum
        assert item.short_descr == short
        if values is not None:
            for index, value in enumerate(values):
                if value is not None:
                    assert item.value[index] == value
            assert item.weight == weight
    finally:
        _gone(item)


def test_a_light_on_the_floor_does_not_light_the_room(discord, booted_world):
    """handler.c obj_to_room 1773-1781 and obj_from_room 1724-1766 never
    touch room->light; only a worn light does (equip_char, unequip_char,
    char_to_room, char_from_room). The port lit the room for a lit light
    lying on the floor."""
    room = _room(ROOM)
    pc = make_pc(name="Lanterner", room_vnum=ROOM, level=10)
    lantern = spawn_item(LANTERN, pc)
    try:
        light = room.available_light
        run(pc, "hold lantern")
        assert pc.get_eq("light") is lantern
        assert room.available_light == light + 1
        run(pc, "remove lantern")
        assert room.available_light == light
        run(pc, "drop lantern")
        assert lantern.instance_id in room.items
        assert room.available_light == light
        run(pc, "get lantern")
        assert room.available_light == light
        assert discord.drain() == []
    finally:
        _gone(lantern, pc)


# --- get_char_world / get_obj_world (handler.c 2040-2062, 2191-2213) ----------


def test_get_char_world_walks_char_list_newest_first(discord, booted_world):
    """handler.c get_char_world 2052-2059 walks char_list, which is newest
    first (create_mobile and the nanny prepend). The port walked sorted
    ids, oldest first, so "x" found the oldest match and "2.x" the next."""
    pc = make_pc(name="Worldseeker", room_vnum=ROOM, level=10)
    older = spawn_mob(CITYGUARD, _room(FAR_ROOM))
    newer = spawn_mob(CITYGUARD, _room(FAR_ROOM))
    try:
        older.name = newer.name = "zzworldmob"
        assert pc.get_char_world("zzworldmob") is newer
        assert pc.get_char_world("2.zzworldmob") is older
        assert pc.get_char_world("3.zzworldmob") is None
    finally:
        _gone(older, newer, pc)


def test_get_obj_world_walks_object_list_newest_first(discord, booted_world):
    """handler.c get_obj_world 2203-2210 walks object_list, which is
    newest first (create_object prepends). The port walked sorted ids."""
    pc = make_pc(name="Itemseeker", room_vnum=ROOM, level=10)
    older = spawn_item(SWORD, _room(FAR_ROOM))
    newer = spawn_item(SWORD, _room(FAR_ROOM))
    try:
        older.name = newer.name = "zzworlditem"
        assert pc.get_item_world("zzworlditem") is newer
        assert pc.get_item_world("2.zzworlditem") is older
    finally:
        _gone(older, newer, pc)


# --- extract_char (handler.c 1923-2006) ---------------------------------------


def test_extract_char_clears_every_characters_reply(discord, booted_world):
    """handler.c extract_char 1971-1975 clears `reply` on every character
    in char_list. The port cleared it only on players, so a mob kept a
    stale reply to an extracted player."""
    pc = make_pc(name="Replygone", room_vnum=ROOM, level=10)
    other = make_pc(name="Replykeep", room_vnum=ROOM, level=10)
    mob = spawn_mob(CITYGUARD, _room(ROOM))
    try:
        mob.reply = pc
        other.reply = pc
        pc.extract(True)
        assert mob.reply is None
        assert other.reply is None
    finally:
        _gone(mob, other, pc)


# --- can_see_room (handler.c 2411-2433) ----------------------------------------


@pytest.mark.parametrize(
    "flag, level, seen",
    [
        (RoomFlag.IMP_ONLY, merc.MAX_LEVEL - 1, False),
        (RoomFlag.IMP_ONLY, merc.MAX_LEVEL, True),
        (RoomFlag.GODS_ONLY, merc.LEVEL_IMMORTAL - 1, False),
        (RoomFlag.GODS_ONLY, merc.LEVEL_IMMORTAL, True),
        (RoomFlag.HEROES_ONLY, merc.LEVEL_HERO, False),
        (RoomFlag.NEWBIES_ONLY, 5, True),
        (RoomFlag.NEWBIES_ONLY, 6, False),
        (RoomFlag.NEWBIES_ONLY, merc.LEVEL_IMMORTAL, True),
    ],
)
def test_can_see_room_follows_stock_order(monkeypatch, discord, booted_world, flag, level, seen):
    """handler.c can_see_room 2413-2415: IMP_ONLY needs get_trust ==
    MAX_LEVEL, even for an immortal. The port returned True for any
    immortal before the IMP_ONLY test, so a level-59 god could gate,
    portal or nexus into an implementor's room."""
    pc = make_pc(name="Roomseer", room_vnum=ROOM, level=level)
    room = _room(FAR_ROOM)
    monkeypatch.setattr(room, "room_flags", room.room_flags | flag)
    try:
        assert pc.can_see_room(room.instance_id) is seen
    finally:
        _gone(pc)


# --- the name helpers (handler.c 2542-2910) -------------------------------------


@pytest.mark.parametrize(
    "func, bits, expected",
    [
        ("act_bit_name", ActFlag.NPC | ActFlag.SENTINEL, "npc sentinel"),
        ("act_bit_name", PlrFlag.HOLYLIGHT, "player holy_light"),
        ("comm_bit_name", CommFlag.QUIET | CommFlag.BRIEF, "quiet brief"),
        ("wear_bit_name", WearFlag.TAKE | WearFlag.HOLD, "take hold"),
        ("form_bit_name", FormFlag.EDIBLE | FormFlag.BIPED, "edible biped"),
        ("part_bit_name", PartFlag.HEAD | PartFlag.ARMS, "head arms"),
        ("off_bit_name", OffFlag.BASH | OffFlag.ASSIST_VNUM, "bash assist_vnum"),
        ("comm_bit_name", 0, "none"),
        ("off_bit_name", 0, "none"),
    ],
)
def test_bit_names_have_no_leading_space(discord, booted_world, func, bits, expected):
    """handler.c act/comm/wear/form/part/off_bit_name: `return (buf[0] !=
    '\\0') ? buf+1 : "none";`. These six still kept the leading space, so
    mstat printed "Act:  npc ...". (The other five were fixed in Task 7.)"""
    assert getattr(merc, func)(bits) == expected


def test_mstat_act_line_has_one_space(discord, booted_world):
    """act_wiz.c do_mstat: "Act: %s\\n\\r" with act_bit_name."""
    imm = make_pc(name="Mstatter", level=merc.MAX_LEVEL, room_vnum=ROOM)
    mob = spawn_mob(CITYGUARD, _room(ROOM))
    try:
        mob.name = "zzmstatmob"
        out = run(imm, "mstat zzmstatmob")
        assert "\nAct: npc " in out
        assert discord.drain() == []
    finally:
        _gone(mob, imm)


def test_affect_loc_name_unknown_location(caplog, discord, booted_world):
    """handler.c affect_loc_name 2572-2573: an unknown location is a bug
    naming the location, and "(unknown)". The port logged None."""
    with caplog.at_level("ERROR"):
        assert merc.affect_loc_name(9999) == "(unknown)"
    assert "unknown location 9999" in caplog.text
    assert merc.affect_loc_name(merc.APPLY_SPELL_AFFECT) == "none"

# --- affect lists are newest first (affect_to_char, affect_to_obj, -------------
# --- affect_enchant; wave-4 backlog item 2) ------------------------------------


def test_affect_to_char_puts_the_newest_first(discord, booted_world):
    """handler.c affect_to_char 1100-1114: `paf_new->next = ch->affected;
    ch->affected = paf_new;`. The port appended."""
    pc = make_pc(name="Affectorder", room_vnum=ROOM, level=10)
    try:
        pc.affect_add(_af(type="bless", location=merc.APPLY_HITROLL, modifier=1))
        pc.affect_add(_af(type="armor", location=merc.APPLY_AC, modifier=-20))
        assert [paf.type for paf in pc.affected] == ["armor", "bless"]
        # affect_join finds the first (newest) match and re-adds at the head.
        pc.affect_join(_af(type="bless", location=merc.APPLY_HITROLL, modifier=1))
        assert [paf.type for paf in pc.affected] == ["bless", "armor"]
        assert pc.hitroll == 2
    finally:
        _gone(pc)


def test_affect_to_obj_puts_the_newest_first(discord, booted_world):
    """handler.c affect_to_obj 1117-1144 prepends too."""
    room = _room(ROOM)
    sword = spawn_item(SWORD, room)
    try:
        sword.affect_add(_af(type="bless", location=merc.APPLY_SAVES, modifier=-1))
        sword.affect_add(_af(type="poison", where=merc.TO_WEAPON, location=merc.APPLY_NONE,
                             modifier=0, bitvector=WeaponFlag.POISON))
        assert [paf.type for paf in sword.affected] == ["poison", "bless"]
        assert sword.weapon_flags & WeaponFlag.POISON
    finally:
        _gone(sword)


def test_affect_enchant_copies_the_index_affects_ahead_of_the_objects_own(discord, booted_world):
    """handler.c affect_enchant 864-889: each index affect is prepended in
    index order (so they end up reversed, ahead of the object's own), with
    type UMAX(0, type)."""
    room = _room(ROOM)
    ring = spawn_item(ICE_RING, room)
    try:
        ring.affect_add(_af(type="bless", location=merc.APPLY_SAVES, modifier=-1))
        index = instance.item_templates[ICE_RING].affected
        ring.affect_enchant()
        assert ring.enchanted is True
        assert [(paf.type, paf.location) for paf in ring.affected] == (
            [(0, paf.location) for paf in reversed(index)] + [("bless", merc.APPLY_SAVES)]
        )
        ring.affect_enchant()  # once only
        assert len(ring.affected) == len(index) + 1
    finally:
        _gone(ring)


def test_enchant_weapon_prepends_its_new_affect(monkeypatch, discord, booted_world):
    """magic.c spell_enchant_weapon 2513-2530 (affect_enchant's copy) and
    2561-2562 (the new damage-roll affect: `paf->next = obj->affected;
    obj->affected = paf;`). The school sword's index has hit roll +1 and no
    damage roll, so the list is [damroll (new), hitroll (raised)]."""
    pc = make_pc(name="Enchantorder", guild="mage", room_vnum=ROOM, level=30)
    sword = spawn_item(SWORD, pc)
    monkeypatch.setattr(game_utils, "number_range", lambda low, high: 90)
    monkeypatch.setattr(game_utils, "number_percent", lambda: 90)
    try:
        assert [paf.location for paf in instance.item_templates[SWORD].affected] == [merc.APPLY_HITROLL]
        _cast("enchant weapon", 30, pc, sword, merc.TARGET_ITEM)
        assert [paf.location for paf in sword.affected] == [merc.APPLY_DAMROLL, merc.APPLY_HITROLL]
        assert [paf.modifier for paf in sword.affected] == [1, 2]
    finally:
        _gone(sword, pc)


def test_acid_etch_prepends_its_new_armor_affect(monkeypatch, discord, booted_world):
    """effects.c acid_effect 128-163: the etched armor's new AC affect goes
    at the head (`paf->next = obj->affected; obj->affected = paf;`)."""
    from rom24 import effects

    room = _room(ROOM)
    vest = spawn_item(merc.OBJ_VNUM_SCHOOL_VEST, room)
    monkeypatch.setattr(instance.item_templates[merc.OBJ_VNUM_SCHOOL_VEST], "affected", [])
    monkeypatch.setattr(game_utils, "number_range", lambda low, high: 4 if (low, high) == (0, 4) else low)
    monkeypatch.setattr(game_utils, "number_percent", lambda: 1)
    try:
        vest.affect_add(_af(type="bless", location=merc.APPLY_SAVES, modifier=-1))
        effects.acid_effect(vest, 30, 50, merc.TARGET_ITEM)
        assert [(paf.type, paf.location) for paf in vest.affected] == [
            (-1, merc.APPLY_AC), ("bless", merc.APPLY_SAVES)
        ]
    finally:
        _gone(vest)


def test_a_reload_reverses_both_affect_lists_and_copies_no_index_affects(monkeypatch, tmp_path, discord, booted_world):
    """A carried object comes back with only its own affects (no index
    copies). Stock save.c fread_char (831-853) prepends each Affc as it
    reads it, and fread_obj (1432-1455) does the same, so a reload
    reverses both lists (the Task 17 save.c audit)."""
    from rom24 import handler_pc, settings

    monkeypatch.setattr(settings, "PLAYER_DIR", str(tmp_path))
    pc = make_pc(name="Orderkeeper", room_vnum=ROOM, level=10)
    ring = spawn_item(ICE_RING, pc)
    loaded = None
    try:
        pc.affect_add(_af(type="armor", location=merc.APPLY_AC, modifier=-20))
        pc.affect_add(_af(type="sneak", location=merc.APPLY_NONE, modifier=0, bitvector=AffectFlag.SNEAK))
        ring.affect_add(_af(type="bless", location=merc.APPLY_SAVES, modifier=-1))
        ring.affect_add(_af(type="curse", location=merc.APPLY_HITROLL, modifier=-1))
        pc.save(force=True)
        ring_id = ring.instance_id
        _gone(pc)  # extract_char extracts the ring too
        assert ring_id not in instance.items
        loaded = handler_pc.Pc.load("Orderkeeper")
        assert [paf.type for paf in loaded.affected] == ["armor", "sneak"]
        assert loaded.inventory == [ring_id]
        assert [paf.type for paf in instance.items[ring_id].affected] == ["bless", "curse"]
        assert discord.drain() == []
    finally:
        _gone(ring, pc, loaded)


# --- is_friend, is_old_mob, material_lookup (handler.c 50-112, 342-349) --------
# Stock defines these and never calls them; the port lacked them.


def _friend_pair(room):
    a = spawn_mob(CITYGUARD, room)
    b = spawn_mob(CITYGUARD, room)
    for mob in (a, b):
        mob.off_flags = OffFlag(0)
        mob.act &= ~ActFlag.NOALIGN
        mob.group = 0
        mob.alignment = 0
    return a, b


@pytest.mark.parametrize(
    "setup, expected",
    [
        ("nothing", False),
        ("assist_all", True),
        ("assist_all_charmed", False),
        ("same_group_number", True),
        ("assist_vnum", True),
        ("assist_race", True),
        ("assist_align", True),
        ("assist_align_noalign", False),
        ("assist_align_other_side", False),
        ("same_leader", True),
    ],
)
def test_is_friend_npc_rules(discord, booted_world, setup, expected):
    """handler.c is_friend 50-91 for two mobs."""
    a, b = _friend_pair(_room(ROOM))
    try:
        if setup.startswith("assist_all"):
            a.off_flags |= OffFlag.ASSIST_ALL
            if setup.endswith("charmed"):
                a.affected_by |= AffectFlag.CHARM
        elif setup == "same_group_number":
            a.group = b.group = 7
        elif setup == "assist_vnum":
            a.off_flags |= OffFlag.ASSIST_VNUM
        elif setup == "assist_race":
            a.off_flags |= OffFlag.ASSIST_RACE
        elif setup.startswith("assist_align"):
            a.off_flags |= OffFlag.ASSIST_ALIGN
            a.alignment = b.alignment = 500
            if setup.endswith("noalign"):
                b.act |= ActFlag.NOALIGN
            if setup.endswith("other_side"):
                b.alignment = -500
        elif setup == "same_leader":
            b.leader = a.instance_id
        assert a.is_friend(b) is expected
    finally:
        _gone(a, b)


def test_is_friend_with_players(discord, booted_world):
    """handler.c is_friend 52-63: a PC's only friends are its group; a mob
    befriends a PC only with ASSIST_PLAYERS."""
    room = _room(ROOM)
    pc = make_pc(name="Friendpc", room_vnum=ROOM)
    mob = spawn_mob(CITYGUARD, room)
    try:
        mob.off_flags = OffFlag(0)
        assert pc.is_friend(mob) is False
        assert mob.is_friend(pc) is False
        mob.off_flags |= OffFlag.ASSIST_PLAYERS
        assert mob.is_friend(pc) is True
        mob.off_flags = OffFlag(0)
        mob.leader = pc.instance_id
        assert pc.is_friend(mob) is True
    finally:
        _gone(mob, pc)


def test_is_old_mob(monkeypatch, discord, booted_world):
    """handler.c is_old_mob 342-349: FALSE without pIndexData (a PC) or
    for a new-format index; TRUE for an old-format one."""
    pc = make_pc(name="Oldmobpc", room_vnum=ROOM)
    mob = spawn_mob(CITYGUARD, _room(ROOM))
    try:
        assert pc.is_old_mob() is False
        assert mob.is_old_mob() is False
        monkeypatch.setattr(instance.npc_templates[CITYGUARD], "new_format", False)
        assert mob.is_old_mob() is True
    finally:
        _gone(mob, pc)


def test_material_lookup_is_zero(discord, booted_world):
    """handler.c material_lookup 110-113 returns 0 for any name."""
    from rom24 import state_checks

    assert state_checks.material_lookup("iron") == 0
    assert state_checks.material_lookup("") == 0


# --- edge cases of the helpers found matching -----------------------------------
# handler.c has no commands, so instead of a fuzz these pin the edge cases
# each matching helper's stock code handles.


def test_count_users_counts_people_on_the_object(discord, booted_world):
    """handler.c count_users 94-107: 0 outside a room; else the people in
    the room whose `on` is the object."""
    room = _room(ROOM)
    a = make_pc(name="Sittera", room_vnum=ROOM)
    b = make_pc(name="Sitterb", room_vnum=ROOM)
    bench = spawn_item(SWORD, room)
    carried = spawn_item(SWORD, a)
    try:
        assert bench.count_users() == 0
        a.on = b.on = bench.instance_id
        assert bench.count_users() == 2
        assert carried.count_users() == 0
        room.get(bench)  # obj_from_room clears `on` (1735-1737)
        assert (a.on, b.on) == (None, None)
        assert bench.count_users() == 0
    finally:
        _gone(bench, carried, a, b)


def test_get_trust_rules(discord, booted_world):
    """handler.c get_trust 705-717: a switched body uses its original's
    trust; set trust wins; an NPC at or above LEVEL_HERO is LEVEL_HERO - 1;
    otherwise the level."""
    pc = make_pc(name="Truster", room_vnum=ROOM, level=20)
    mob = spawn_mob(CITYGUARD, _room(ROOM), level=merc.LEVEL_HERO + 3)
    try:
        pc.trust = 0
        assert pc.trust == 20
        pc.trust = 55
        assert pc.trust == 55
        assert mob.trust == merc.LEVEL_HERO - 1
        mob.level = 10
        assert mob.trust == 10
    finally:
        _gone(mob, pc)


def test_get_curr_stat_bounds(discord, booted_world):
    """handler.c get_curr_stat 729-750: URANGE(3, perm + mod, max); a PC's
    max is race max + 4, +2 for the class's prime stat, +1 for a human,
    at most 25; an NPC or a level above LEVEL_IMMORTAL has 25."""
    pc = make_pc(name="Statter", room_vnum=ROOM, level=10)
    try:
        pc.perm_stat[merc.STAT_INT] = 1
        assert pc.stat(merc.STAT_INT) == 3
        pc.perm_stat[merc.STAT_INT] = 30
        race_max = const.pc_race_table["human"].max_stats[merc.STAT_INT]
        assert pc.stat(merc.STAT_INT) == min(race_max + 4 + 1, 25)
        pc.level = merc.LEVEL_IMMORTAL + 1
        assert pc.stat(merc.STAT_INT) == 25
    finally:
        _gone(pc)


def test_can_carry_limits(discord, booted_world):
    """handler.c can_carry_n 774-783 and can_carry_w 790-799: an immortal
    PC carries 1000 objects and 10000000 weight, a pet nothing, anyone else
    MAX_WEAR + 2 * dex + level and str_app carry * 10 + level * 25."""
    pc = make_pc(name="Carrier", room_vnum=ROOM, level=10)
    mob = spawn_mob(CITYGUARD, _room(ROOM), level=10)
    try:
        dex = pc.stat(merc.STAT_DEX)
        assert pc.can_carry_n() == merc.MAX_WEAR + 2 * dex + 10
        assert pc.can_carry_w() == const.str_app[pc.stat(merc.STAT_STR)].carry * 10 + 250
        pc.level = merc.LEVEL_IMMORTAL
        assert (pc.can_carry_n(), pc.can_carry_w()) == (1000, 10000000)
        mob.act |= ActFlag.PET
        assert (mob.can_carry_n(), mob.can_carry_w()) == (0, 0)
    finally:
        _gone(mob, pc)


@pytest.mark.parametrize(
    "string, namelist, expected",
    [
        ("sw", "long sword", True),
        ("long sw", "long sword", True),  # the whole string prefixes a name
        ("lo sw", "long sword", True),  # every word prefixes some name
        ("lo ax", "long sword", False),
        ("", "long sword", False),
        ("sword", "", False),
        ("'long sw'", "long sword", False),  # one quoted word: "long sw"
        ("SWORD", "long sword", True),
    ],
)
def test_is_name_edges(discord, booted_world, string, namelist, expected):
    """handler.c is_name 807-844."""
    assert game_utils.is_name(string, namelist) is expected


@pytest.mark.parametrize(
    "string, namelist, expected",
    [("all", "Bob all imm", True), ("ALL", "bob all", True), ("al", "all", False), ("", "all", False)],
)
def test_is_exact_name_edges(discord, booted_world, string, namelist, expected):
    """handler.c is_exact_name 846-861: whole words, any case."""
    assert game_utils.is_exact_name(string, namelist) is expected


def test_affect_join_strip_find_and_check(discord, booted_world):
    """handler.c affect_join 1298-1318 (level averaged, duration and
    modifier summed, the old one removed), affect_strip 1260-1273,
    affect_find 1002-1013, is_affected 1280-1291, and affect_check
    1016-1095 (removing one source of a bit keeps it while another
    source remains)."""
    from rom24 import state_checks

    pc = make_pc(name="Affectjoiner", room_vnum=ROOM, level=10)
    try:
        pc.affect_add(_af(type="bless", level=10, duration=4, location=merc.APPLY_HITROLL, modifier=1))
        pc.affect_join(_af(type="bless", level=21, duration=6, location=merc.APPLY_HITROLL, modifier=2))
        assert len(pc.affected) == 1
        joined = pc.affected[0]
        assert (joined.level, joined.duration, joined.modifier) == (15, 10, 3)
        assert pc.hitroll == 3
        assert state_checks.affect_find(pc.affected, "bless") is joined
        assert state_checks.affect_find(pc.affected, "armor") is None
        assert pc.is_affected("bless") and not pc.is_affected("armor")
        pc.affect_add(_af(type="sneak", location=merc.APPLY_NONE, modifier=0, bitvector=AffectFlag.SNEAK))
        pc.affect_add(_af(type="hide", location=merc.APPLY_NONE, modifier=0, bitvector=AffectFlag.SNEAK))
        pc.affect_strip("sneak")
        assert pc.is_affected(AffectFlag.SNEAK)  # "hide" still gives the bit
        pc.affect_strip("hide")
        assert not pc.is_affected(AffectFlag.SNEAK)
        pc.affect_strip("bless")
        assert pc.affected == [] and pc.hitroll == 0
    finally:
        _gone(pc)


def test_affect_remove_obj_on_a_worn_object(discord, booted_world):
    """handler.c affect_remove_obj 1196-1253: a worn object's affect comes
    off the wearer too, and its object flag is cleared."""
    pc = make_pc(name="Objaffect", room_vnum=ROOM, level=10)
    ring = spawn_item(ICE_RING, pc)
    try:
        pc.equip(ring, to_loc="left_finger")
        paf = _af(type="bless", where=merc.TO_OBJECT, location=merc.APPLY_HITROLL,
                  modifier=2, bitvector=ExtraFlag.HUM)
        ring.affect_add(paf)
        assert ring.extra_flags & ExtraFlag.HUM
        hitroll = pc.hitroll
        ring.affect_remove(ring.affected[0])
        assert pc.hitroll == hitroll - 2
        assert not ring.extra_flags & ExtraFlag.HUM
        assert ring.affected == []
    finally:
        _gone(ring, pc)


@pytest.mark.parametrize(
    "slot, factor",
    [("body", 3), ("head", 2), ("legs", 2), ("about_body", 2), ("feet", 1), ("off_hand", 1),
     ("held", 1), ("light", 0), ("left_finger", 0), ("main_hand", 0), ("float", 0)],
)
def test_apply_ac_per_wear_location(discord, booted_world, slot, factor):
    """handler.c apply_ac 1523-1547: body 3x; head, legs, about 2x; the
    other armor slots 1x; anything else 0; and 0 for a non-armor object."""
    pc = make_pc(name="Acapplier", room_vnum=ROOM, level=10)
    vest = spawn_item(merc.OBJ_VNUM_SCHOOL_VEST, pc)
    try:
        assert vest.item_type == merc.ITEM_ARMOR
        vest.value[0] = 4
        pc.equipped[slot] = vest.instance_id
        assert vest.apply_ac(0) == 4 * factor
        vest.item_type = merc.ITEM_TRASH
        assert vest.apply_ac(0) == 0
    finally:
        pc.equipped[slot] = None
        _gone(vest, pc)


def test_extract_obj_takes_the_contents_too(discord, booted_world):
    """handler.c extract_obj 1871-1916: out of its holder, then every
    content extracted, then gone."""
    pc = make_pc(name="Extractor", room_vnum=ROOM, level=10)
    bag = spawn_item(BACKPACK, pc)
    sword = spawn_item(SWORD, pc)
    try:
        pc.get(sword)
        bag.put(sword)
        bag.extract()
        assert bag.instance_id not in instance.items
        assert sword.instance_id not in instance.items
        assert (pc.carry_number, pc.carry_weight) == (0, 0)
        assert pc.inventory == []
    finally:
        _gone(sword, bag, pc)


def test_get_char_room_self_number_and_visibility(discord, booted_world):
    """handler.c get_char_room 2012-2032: "self" is ch; only visible name
    matches are counted; "0.x" finds nothing."""
    pc = make_pc(name="Roomlooker", room_vnum=ROOM, level=10)
    seen = spawn_mob(CITYGUARD, _room(ROOM))
    hidden = spawn_mob(CITYGUARD, _room(ROOM))  # newest: first in the room
    try:
        seen.name = hidden.name = "zzroommob"
        hidden.affected_by |= AffectFlag.INVISIBLE
        assert pc.get_char_room("self") is pc
        assert pc.get_char_room("zzroommob") is seen
        assert pc.get_char_room("2.zzroommob") is None
        assert pc.get_char_room("0.zzroommob") is None
    finally:
        _gone(seen, hidden, pc)


def test_get_obj_carry_wear_and_here(discord, booted_world):
    """handler.c get_obj_carry 2113-2134 (not worn), get_obj_wear
    2141-2162 (worn), get_obj_here 2169-2184 (room, then carried, then
    worn)."""
    pc = make_pc(name="Objfinder", room_vnum=ROOM, level=10)
    worn = spawn_item(ICE_RING, pc)
    carried = spawn_item(ICE_RING, pc)
    floor = spawn_item(ICE_RING, _room(ROOM))
    try:
        pc.equip(worn, to_loc="left_finger")
        assert pc.get_item_carry("ring", pc) is carried
        assert pc.get_item_carry("2.ring", pc) is None
        assert pc.get_item_wear("ring") is worn
        assert pc.get_item_here("ring") is floor
        assert pc.get_item_here("2.ring") is None  # each list counts alone
    finally:
        _gone(worn, carried, floor, pc)


def test_deduct_cost(discord, booted_world):
    """handler.c deduct_cost 2217-2242: silver first; the rest in gold,
    rounded up, with change in silver."""
    pc = make_pc(name="Payer", room_vnum=ROOM, level=10)
    try:
        pc.gold, pc.silver = 2, 50
        pc.deduct_cost(120)
        assert (pc.gold, pc.silver) == (1, 30)
        pc.deduct_cost(30)
        assert (pc.gold, pc.silver) == (1, 0)
    finally:
        _gone(pc)


@pytest.mark.parametrize(
    "light, flags, sector, sun, dark",
    [
        (1, RoomFlag.DARK, merc.SECT_FIELD, merc.SUN_DARK, False),
        (0, RoomFlag.DARK, merc.SECT_INSIDE, merc.SUN_LIGHT, True),
        (0, 0, merc.SECT_INSIDE, merc.SUN_DARK, False),
        (0, 0, merc.SECT_CITY, merc.SUN_DARK, False),
        (0, 0, merc.SECT_FIELD, merc.SUN_DARK, True),
        (0, 0, merc.SECT_FIELD, merc.SUN_LIGHT, False),
    ],
)
def test_room_is_dark(monkeypatch, discord, booted_world, light, flags, sector, sun, dark):
    """handler.c room_is_dark 2354-2371."""
    room = _room(FAR_ROOM)
    monkeypatch.setattr(room, "available_light", light)
    monkeypatch.setattr(room, "room_flags", flags)
    monkeypatch.setattr(room, "sector_type", sector)
    monkeypatch.setattr(handler_game.weather_info, "sunlight", sun)
    assert room.is_dark() is dark


def test_room_is_private_and_owner(monkeypatch, discord, booted_world):
    """handler.c is_room_owner 2374-2380 and room_is_private 2385-2408."""
    room = _room(FAR_ROOM)
    pc = make_pc(name="Privateer", room_vnum=FAR_ROOM)
    try:
        monkeypatch.setattr(room, "room_flags", 0)
        monkeypatch.setattr(room, "owner", "")
        assert room.is_private() is False
        assert pc.is_room_owner(room) is False
        monkeypatch.setattr(room, "owner", "Someone Privateer")
        assert room.is_private() is True
        assert pc.is_room_owner(room) is True
        monkeypatch.setattr(room, "owner", "")
        monkeypatch.setattr(room, "room_flags", RoomFlag.SOLITARY)
        assert room.is_private() is (len(room.people) >= 1)
        monkeypatch.setattr(room, "room_flags", RoomFlag.PRIVATE)
        assert room.is_private() is (len(room.people) >= 2)
        monkeypatch.setattr(room, "room_flags", RoomFlag.IMP_ONLY)
        assert room.is_private() is True
    finally:
        _gone(pc)


def test_can_see_rules(monkeypatch, discord, booted_world):
    """handler.c can_see 2440-2488: self; invis_level and incog_level
    against trust; holylight; blind; a dark room without infrared;
    invisible without detect; hidden without detect_hidden."""
    pc = make_pc(name="Seer", room_vnum=ROOM, level=10)
    other = make_pc(name="Seen", room_vnum=ROOM, level=10)
    try:
        assert pc.can_see(pc) and pc.can_see(other)
        other.invis_level = 20
        assert not pc.can_see(other)
        other.invis_level = 0
        other.incog_level = 20
        assert pc.can_see(other)  # same room
        other.incog_level = 0
        other.affected_by |= AffectFlag.HIDE
        assert not pc.can_see(other)
        pc.affected_by |= AffectFlag.DETECT_HIDDEN
        assert pc.can_see(other)
        other.affected_by |= AffectFlag.INVISIBLE
        assert not pc.can_see(other)
        pc.act |= PlrFlag.HOLYLIGHT
        assert pc.can_see(other)
        pc.act &= ~PlrFlag.HOLYLIGHT
        other.affected_by &= ~AffectFlag.INVISIBLE
        pc.affected_by |= AffectFlag.BLIND
        assert not pc.can_see(other)
        pc.affected_by &= ~AffectFlag.BLIND
        monkeypatch.setattr(_room(ROOM), "room_flags", RoomFlag.DARK)
        monkeypatch.setattr(_room(ROOM), "available_light", 0)
        assert not pc.can_see(other)
        pc.affected_by |= AffectFlag.INFRARED
        assert pc.can_see(other)
    finally:
        _gone(pc, other)


def test_can_see_obj_rules(monkeypatch, discord, booted_world):
    """handler.c can_see_obj 2495-2520: holylight sees all; vis_death never;
    blind sees only a potion; a lit light is seen; invis needs
    detect_invis; glow is seen in the dark; a dark room needs
    dark_vision."""
    pc = make_pc(name="Objseer", room_vnum=ROOM, level=10)
    sword = spawn_item(SWORD, pc)
    lantern = spawn_item(LANTERN, pc)
    try:
        sword.extra_flags &= ~ExtraFlag.GLOW
        assert pc.can_see_item(sword)
        sword.extra_flags |= ExtraFlag.VIS_DEATH
        assert not pc.can_see_item(sword)
        sword.extra_flags &= ~ExtraFlag.VIS_DEATH
        sword.extra_flags |= ExtraFlag.INVIS
        assert not pc.can_see_item(sword)
        pc.affected_by |= AffectFlag.DETECT_INVIS
        assert pc.can_see_item(sword)
        sword.extra_flags &= ~ExtraFlag.INVIS
        pc.affected_by |= AffectFlag.BLIND
        assert not pc.can_see_item(sword)
        sword.item_type = merc.ITEM_POTION
        assert pc.can_see_item(sword)
        sword.item_type = merc.ITEM_WEAPON
        pc.affected_by &= ~AffectFlag.BLIND
        monkeypatch.setattr(_room(ROOM), "room_flags", RoomFlag.DARK)
        monkeypatch.setattr(_room(ROOM), "available_light", 0)
        assert not pc.can_see_item(sword)
        assert pc.can_see_item(lantern)  # a lit light
        sword.extra_flags |= ExtraFlag.GLOW
        assert pc.can_see_item(sword)
        sword.extra_flags &= ~ExtraFlag.GLOW
        pc.affected_by |= AffectFlag.DARK_VISION
        assert pc.can_see_item(sword)
        pc.act |= PlrFlag.HOLYLIGHT
        sword.extra_flags |= ExtraFlag.VIS_DEATH
        assert pc.can_see_item(sword)
    finally:
        _gone(sword, lantern, pc)


def test_can_drop_obj(discord, booted_world):
    """handler.c can_drop_obj 2527-2536: no NODROP, or an immortal PC."""
    pc = make_pc(name="Dropper", room_vnum=ROOM, level=10)
    sword = spawn_item(SWORD, pc)
    try:
        assert pc.can_drop_item(sword)
        sword.extra_flags |= ExtraFlag.NO_DROP
        assert not pc.can_drop_item(sword)
        pc.level = merc.LEVEL_IMMORTAL
        assert pc.can_drop_item(sword)
    finally:
        _gone(sword, pc)


def test_char_to_room_spreads_plague_only_above_level_one(monkeypatch, discord, booted_world):
    """handler.c char_to_room 1411-1451: a plague carrier with no plague
    affect loses AFF_PLAGUE; level 1 spreads nothing; otherwise each
    bystander may catch it at level - 1 (saves_spell, not immortal, not
    already plagued, number_bits(6) == 0)."""
    from rom24 import handler_magic

    room = _room(FAR_ROOM)
    carrier = make_pc(name="Carrierplague", room_vnum=ROOM, level=10)
    bystander = make_pc(name="Bystander", room_vnum=FAR_ROOM, level=10)
    monkeypatch.setattr(handler_magic, "saves_spell", lambda *a, **k: False)
    pin_bits(monkeypatch, lambda bits: 0)
    try:
        carrier.affected_by |= AffectFlag.PLAGUE
        _room(ROOM).get(carrier)
        room.put(carrier)
        assert not carrier.is_affected(AffectFlag.PLAGUE)
        assert bystander.affected == []
        room.get(carrier)
        carrier.affect_add(_af(type="plague", level=1, location=merc.APPLY_STR,
                               modifier=-5, bitvector=AffectFlag.PLAGUE))
        room.put(carrier)
        assert bystander.affected == []
        room.get(carrier)
        carrier.affected[0].level = 8
        room.put(carrier)
        assert [(paf.type, paf.level) for paf in bystander.affected] == [("plague", 7)]
        # (The port's send keeps stock's "\n\r"; miniboa sends it as "\n".)
        assert "You feel hot and feverish.\n" in "".join(bystander.captured).replace("\r", "")
    finally:
        _gone(carrier, bystander)


def test_can_loot_owner_search_walks_char_list_newest_first(discord, booted_world):
    """act_obj.c can_loot 69-71 walks char_list (newest first) and keeps
    the LAST name match, so of two characters named like the owner it takes
    the oldest. The port walked oldest first and took the newest. (The
    act_obj.c audit, Task 10, left this world-order question to Task 14.)
    Here the owner PC (older, PLR_CANLOOT) lets anyone loot; a newer mob
    with the same name would not."""
    owner = make_pc(name="Lootowner", room_vnum=ROOM, level=10)
    namesake = spawn_mob(CITYGUARD, _room(ROOM))
    looter = make_pc(name="Looter", room_vnum=ROOM, level=10)
    corpse = spawn_item(SWORD, _room(ROOM))
    try:
        namesake.name = "Lootowner"
        owner.act |= PlrFlag.CAN_LOOT
        corpse.owner = "Lootowner"
        assert looter.can_loot(corpse) is True
    finally:
        _gone(corpse, looter, namesake, owner)


def test_a_weapon_affect_sets_and_clears_value_4(discord, booted_world):
    """handler.c affect_to_obj 1137-1140 and affect_remove_obj 1218-1221:
    a TO_WEAPON affect on a weapon sets, then clears, its bits in
    value[4]. The port changed only item.flags, so value[4] went stale
    (wave-4 backlog item 5)."""
    room = _room(ROOM)
    sword = spawn_item(SWORD, room)
    try:
        before = sword.value[4]
        sword.affect_add(_af(type="poison", where=merc.TO_WEAPON, location=merc.APPLY_NONE,
                             modifier=0, bitvector=WeaponFlag.POISON))
        assert sword.weapon_flags & WeaponFlag.POISON
        assert sword.value[4] == before | WeaponFlag.POISON
        sword.affect_remove(sword.affected[0])
        assert not sword.weapon_flags & WeaponFlag.POISON
        assert sword.value[4] == before & ~WeaponFlag.POISON
    finally:
        _gone(sword)


# --- fix round 1 ---------------------------------------------------------------


def test_full_reset_repairs_sex_only_in_the_index_loop(discord, booted_world):
    """handler.c reset_char 530-547 repairs an out-of-range sex only inside
    the full reset's index-affect loop; the object's own loop (549-558)
    just subtracts. The sex left after the loops matters when true_sex is
    out of range (562-566): stock takes it as the new true_sex when it is
    1 or 2. Here the ring's own affects are sex -1 then +1: subtracting
    them takes sex 2 to 3 and back to 2, so stock keeps 2. Repairing
    after the first would set sex to the bad true_sex (5), and the full
    reset would end with true_sex 0."""
    pc = make_pc(name="Sexreset", room_vnum=ROOM, level=10)
    ring = spawn_item(ICE_RING, pc)
    try:
        ring.affect_add(_af(type="change sex", duration=-1, location=merc.APPLY_SEX, modifier=1))
        ring.affect_add(_af(type="change sex", duration=-1, location=merc.APPLY_SEX, modifier=-1))
        assert [paf.modifier for paf in ring.affected] == [-1, 1]
        pc.sex = 2
        pc.equip(ring, to_loc="left_finger")
        assert pc.sex == 2
        pc.true_sex = 5  # corrupt, so the full reset re-derives it
        pc.perm_hit = 0  # force the full reset (519-522)
        pc.reset()
        assert pc.true_sex == 2
        assert pc.sex == 2
    finally:
        _gone(ring, pc)


def _spell_index_affect():
    paf = handler_game.AFFECT_DATA()
    paf.where = merc.TO_AFFECTS
    paf.type = -1  # an index affect's type (db2.c load_objects)
    paf.level = 10
    paf.duration = -1
    paf.location = merc.APPLY_SPELL_AFFECT
    paf.modifier = 0
    paf.bitvector = AffectFlag.SANCTUARY
    return paf


def test_create_object_copies_spell_affect_index_affects(monkeypatch, discord, booted_world):
    """db.c create_object 1956-1958: `if (paf->location ==
    APPLY_SPELL_AFFECT) affect_to_obj(obj, paf)` for each index affect;
    the others stay on the index. equip_char gives the spell through that
    copy only (handler.c 1604-1612: the index loop skips
    APPLY_SPELL_AFFECT), and unequip_char takes it off (1644-1661)."""
    hit = handler_game.AFFECT_DATA(
        where=merc.TO_AFFECTS, type=-1, level=10, duration=-1,
        location=merc.APPLY_HIT, modifier=4, bitvector=0,
    )
    monkeypatch.setattr(instance.item_templates[ICE_RING], "affected", [_spell_index_affect(), hit])
    pc = make_pc(name="Spellring", room_vnum=ROOM, level=10)
    ring = spawn_item(ICE_RING, pc)
    try:
        assert [(paf.type, paf.location) for paf in ring.affected] == [(-1, merc.APPLY_SPELL_AFFECT)]
        max_hit = pc.max_hit
        pc.equip(ring, to_loc="left_finger")
        assert [(paf.type, paf.location) for paf in pc.affected] == [(-1, merc.APPLY_SPELL_AFFECT)]
        assert pc.is_affected(AffectFlag.SANCTUARY)
        assert pc.max_hit == max_hit + 4
        pc.unequip(ring, silent=True)
        assert pc.affected == []
        assert not pc.is_affected(AffectFlag.SANCTUARY)
        assert pc.max_hit == max_hit
        assert discord.drain() == []
    finally:
        _gone(ring, pc)


def test_a_legacy_saved_object_keeps_its_spell_affect_copy(monkeypatch, tmp_path, discord, booted_world):
    """The legacy load filter drops an unenchanted object's type -1 index
    copies, but an APPLY_SPELL_AFFECT one is stock's own copy (db.c
    create_object 1956-1958), so it stays."""
    import json
    from rom24 import handler_item, settings

    monkeypatch.setattr(settings, "INSTANCE_DIR", str(tmp_path))
    hit = handler_game.AFFECT_DATA(
        where=merc.TO_AFFECTS, type=-1, level=10, duration=-1,
        location=merc.APPLY_HIT, modifier=4, bitvector=0,
    )
    monkeypatch.setattr(instance.item_templates[ICE_RING], "affected", [_spell_index_affect(), hit])
    room = _room(ROOM)
    ring = spawn_item(ICE_RING, room)
    try:
        ring.affected[:] = [_spell_index_affect(), handler_game.AFFECT_DATA(**hit.__dict__)]
        ring_id = ring.instance_id
        (tmp_path / ("%d-item.json" % ring_id)).write_text(
            json.dumps(ring, default=instance.to_json, indent=4, sort_keys=True)
        )
        ring.extract()
        ring = handler_item.Items.load(instance_id=ring_id)
        assert [(paf.type, paf.location) for paf in ring.affected] == [(-1, merc.APPLY_SPELL_AFFECT)]
    finally:
        _gone(ring)


def test_clone_object_adds_the_parents_affects_to_the_new_objects(monkeypatch, discord, booted_world):
    """db.c clone_object 1998-1999: affect_to_obj(clone, paf) for each of
    the parent's affects, onto a clone made by create_object. An ordinary
    clone holds just the parent's own affects (no index copies), newest
    first; one whose index has an APPLY_SPELL_AFFECT affect keeps
    create_object's copy too (1956-1958), so it has two."""
    from rom24 import object_creator

    room = _room(ROOM)
    parent = spawn_item(ICE_RING, room)
    clone = None
    try:
        parent.affect_add(_af(type="bless", location=merc.APPLY_SAVES, modifier=-1))
        parent.affect_add(_af(type="curse", location=merc.APPLY_HITROLL, modifier=-1))
        clone = spawn_item(ICE_RING, room)
        object_creator.clone_item(parent, clone)
        assert [paf.type for paf in clone.affected] == ["bless", "curse"]
        _gone(clone, parent)
        monkeypatch.setattr(instance.item_templates[ICE_RING], "affected", [_spell_index_affect()])
        parent = spawn_item(ICE_RING, room)
        clone = spawn_item(ICE_RING, room)
        object_creator.clone_item(parent, clone)
        assert [paf.location for paf in clone.affected] == [merc.APPLY_SPELL_AFFECT] * 2
    finally:
        _gone(clone, parent)


def test_affect_modify_depth_guard_resets_after_an_error(monkeypatch, discord, booted_world):
    """handler.c affect_modify 984-995: the static depth guard is set only
    around the drop. If the drop raises, the port's guard must still go
    back to 0 (try/finally), or no later too-heavy wield would ever drop."""
    from rom24 import affects

    pc = make_pc(name="Depthguard", room_vnum=ROOM, level=10)
    sword = spawn_item(SWORD, pc)
    pc.equip(sword, to_loc="main_hand")
    try:
        sword.weight = 10 * const.str_app[pc.stat(merc.STAT_STR)].wield
        monkeypatch.setattr(type(pc), "get", lambda self, obj: (_ for _ in ()).throw(RuntimeError("boom")))
        with pytest.raises(RuntimeError):
            pc.affect_add(_af(type="weaken", location=merc.APPLY_STR, modifier=-5))
        assert affects.depth == 0
        monkeypatch.undo()
        pc.affect_strip("weaken")
        sword.weight = 10 * const.str_app[pc.stat(merc.STAT_STR)].wield
        pc.affect_add(_af(type="weaken", location=merc.APPLY_STR, modifier=-5))
        assert pc.get_eq("main_hand") is None
        assert sword.instance_id in _room(ROOM).items
    finally:
        monkeypatch.undo()
        affects.depth = 0
        _gone(sword, pc)
