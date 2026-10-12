"""Wave 3, Task 16: function-by-function audit of stock db.c and db2.c.

Each test pins one divergence the audit found against the stock C in
.superpowers/ref/rom24b6/src/db.c and db2.c, or against the stock area
files in .superpowers/ref/rom24b6/area (read with db2.c's loader rules by
tools/stock_audit/audit_areas.py). The audit table is
docs/superpowers/audits/2026-10-09-db-audit.md.

db.c owns three commands (areas, memory, dump); their tests drive them
through run(). The rest are unit tests of the boot, reset and creation
code, and of the area data the JSON loader reads.

RNG is pinned by monkeypatching game_utils.number_range (stock
number_range) where a test needs a roll.
"""
import pytest

from helpers import _room, make_pc, run, spawn_item, spawn_mob
from rom24 import (
    fight,
    game_utils,
    instance,
    item_flags,
    merc,
    object_creator,
)

pytestmark = pytest.mark.usefixtures("booted_world")

ROOM = 3008  # The Defunct Reception: empty, lit, not safe
MISTY_POTION = 2384  # Mahn-Tor "a misty potion": its index has ITEM_INVENTORY
SWAMP_WRAITH = 2306  # carries the misty potion (mahntor.are 'G 1 2384')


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


# --- ITEM_INVENTORY has one name (db.c reset_area 1419, db2.c 387) ----------


def test_an_index_inventory_flag_is_the_flag_every_reader_checks():
    """Stock db2.c load_objects reads extra_flags into the index, and
    create_object (db.c 1853) copies them, so object 2384's ITEM_INVENTORY
    is on every copy. The area loader named it "inventory" while the
    readers checked "shop_inventory", so 2384 never counted as unlimited
    stock."""
    potion = object_creator.create_item(instance.item_templates[MISTY_POTION], 0)
    try:
        assert potion.flags.inventory
    finally:
        _gone(potion)


def test_a_dead_mobs_inventory_flagged_object_is_destroyed(monkeypatch):
    """Stock fight.c make_corpse: an ITEM_INVENTORY object the victim
    carries is extracted, not left in the corpse. The Swamp Wraith's misty
    potion (2384) dropped into its corpse."""
    monkeypatch.setattr(game_utils, "number_range", lambda a, b: a)
    room = _room(ROOM)
    wraith = spawn_mob(SWAMP_WRAITH, room)
    potion = spawn_item(MISTY_POTION, wraith)
    corpse = None
    try:
        fight.make_corpse(wraith)
        corpse = next(
            instance.items[i]
            for i in room.inventory
            if i in instance.items and instance.items[i].item_type == merc.ITEM_CORPSE_NPC
        )
        assert potion.instance_id not in corpse.inventory
        assert potion.instance_id not in instance.items
    finally:
        _gone(potion, corpse, wraith)


def test_an_object_saved_with_the_old_shop_name_reads_as_inventory():
    """The reset stored ITEM_INVENTORY as "shop_inventory" before the names
    were unified; an object saved then still loads with the flag."""
    flags = item_flags.ItemFlags(iaf_data={"shop_inventory", "glow"})
    assert flags.inventory
    assert flags._item_attributes == {"inventory", "glow"}


# --- The area data: what db2.c load_mobiles / load_objects and db.c
# load_rooms leave in memory. The JSON areas came from an old .are loader
# that broke these rules; tools/stock_audit/fix_area_data.py rewrote the
# fields from the stock files (tools/stock_audit/audit_areas.py lists
# every mismatch class). Each expected value cites its stock area line.

WIZARD = 3000  # midgaard.are: "ABV D 900 0", AC "-15 -15 -15 -15", level 23
CITYGUARD = 3068
RABBIT = 309  # plains.are: sex "none"
THIEF = 3005  # midgaard.are: sex "either"
DRUID = 300  # plains.are: name "oldstyle druid Aruncus~"
RECEPTIONIST = 9504  # newthalos.are: "F par GHIJK"
HATCHLING = 2200  # draconia.are: "F res H", "F vul I"
DUNGEON = 919  # olympus.are: three exits with locks 2
FOOTHILLS = 324  # plains.are: extra descriptions "pine tree..." then "mountains"
SMURF_ENTRANCE = 104  # smurf.are
LIGHT_BALL = 21  # limbo.are: "a bright ball of light", value[2] -1
ICE_RING = 6601  # daycare.are: level 3, "A 13 4" then "A 1 1"
ONE_RING = 1105  # shire.are: level 20, "F A 0 0 B" then "A 1 -1"
SANDALS = 904  # olympus.are: "F A 0 0 T" (fly)
LANTERN = 3031  # midgaard.are: extra descriptions "letters" then "lantern"


def test_mob_armor_is_ten_times_the_area_number():
    """db2.c load_mobiles 263-266: ac[i] = fread_number(fp) * 10, and
    create_mobile (db.c 1586-1587) copies it. The old loader kept the area
    number, so every mob's armor was a tenth of stock's."""
    assert instance.npc_templates[WIZARD].armor == [-150, -150, -150, -150]
    assert instance.npc_templates[CITYGUARD].armor == [0, 0, 0, 80]
    wizard = object_creator.create_mobile(instance.npc_templates[WIZARD])
    try:
        assert wizard.armor == [-150, -150, -150, -150]
    finally:
        _gone(wizard)


def test_only_a_cleric_mob_has_act_cleric():
    """db2.c 229-230: act = the area flags | ACT_IS_NPC | the race's act.
    The old loader's mobs also kept Living's default PLR_NOSUMMON, which
    is ACT_CLERIC (Q) on a mob, so 893 mobs were clerics: create_mobile
    (db.c 1622-1627) gave them WIS +3, DEX -1, STR +1, and one_hit used
    the cleric thac0 (fight.c 452)."""
    template = instance.npc_templates[WIZARD]
    assert not template.act.is_set(merc.ACT_CLERIC)
    assert template.act.bits == merc.ACT_IS_NPC | merc.ACT_SENTINEL | merc.ACT_NOPURGE
    clerics = [v for v, m in instance.npc_templates.items() if m.act.is_set(merc.ACT_CLERIC)]
    assert len(clerics) == 93
    wizard = object_creator.create_mobile(template)
    try:
        # UMIN(25, 11 + 23 / 4) for every stat, medium size, no class.
        assert wizard.perm_stat == [16, 16, 16, 16, 16]
    finally:
        _gone(wizard)


def test_a_none_sex_mob_stays_neuter_and_an_either_mob_is_male_or_female(monkeypatch):
    """db2.c 281: sex_lookup over "none", "male", "female", "either".
    create_mobile (db.c 1594-1596) turns only "either" (3) into a random
    1 or 2. The old loader read "none" as no sex at all and "either" as 0,
    so a neuter mob got a random sex and an "either" mob was neuter."""
    assert instance.npc_templates[RABBIT].sex == 0
    assert instance.npc_templates[THIEF].sex == 3
    rolls = []

    def roll(a, b):
        rolls.append((a, b))
        return b

    monkeypatch.setattr(game_utils, "number_range", roll)
    rabbit = object_creator.create_mobile(instance.npc_templates[RABBIT])
    thief = object_creator.create_mobile(instance.npc_templates[THIEF])
    try:
        assert rabbit.sex == 0
        assert thief.sex == 2
        assert rolls.count((1, 2)) == 1
    finally:
        _gone(rabbit, thief)


def test_f_lines_remove_flags_from_a_mob():
    """db2.c load_mobiles 293-331: "F <field> <flags>" removes the flags.
    The old loader read and dropped those lines."""
    assert instance.npc_templates[RECEPTIONIST].parts.bits == 63
    hatchling = instance.npc_templates[HATCHLING]
    assert hatchling.res_flags.bits == 18
    assert hatchling.vuln_flags.bits == 32


def test_mob_names_keep_their_case():
    """db2.c 220: player_name = fread_string, as written."""
    assert instance.npc_templates[DRUID].name == "oldstyle druid Aruncus"


def test_a_locks_2_exit_is_a_pickproof_door():
    """db.c load_rooms 963-969: locks 2 is EX_ISDOOR | EX_PICKPROOF. The
    old loader kept the raw 2 (EX_CLOSED) for 134 exits, so each was a
    closed wall no one could open."""
    pexit = _room(DUNGEON).exit[0]
    assert pexit.exit_info.bits & merc.EX_ISDOOR
    assert pexit.exit_info.bits & merc.EX_PICKPROOF
    assert not pexit.exit_info.bits & ~(merc.EX_ISDOOR | merc.EX_PICKPROOF | merc.EX_CLOSED | merc.EX_LOCKED)


def test_an_endless_light_keeps_its_minus_one():
    """db2.c 431-435: fread_flag reads "-1". The old read_flags read it as
    0, a light that has burned out."""
    assert instance.item_templates[LIGHT_BALL].value[2] == -1
    ball = object_creator.create_item(instance.item_templates[LIGHT_BALL], 0)
    try:
        assert ball.value[2] == -1
    finally:
        _gone(ball)


def _affects(template):
    return [(a.where, a.location, a.modifier, a.bitvector, a.level, a.type, a.duration) for a in template.affected]


def test_index_affects_have_the_object_level_in_stock_list_order():
    """db2.c load_objects 462-477: an 'A' affect has the object's level and
    goes at the head of pObjIndex->affected. The old loader gave every one
    level 20 and kept file order."""
    assert _affects(instance.item_templates[ICE_RING]) == [
        (merc.TO_OBJECT, merc.APPLY_STR, 1, 0, 3, -1, -1),
        (merc.TO_OBJECT, merc.APPLY_HIT, 4, 0, 3, -1, -1),
    ]


def test_f_affects_are_index_affects():
    """db2.c load_objects 479-512: an 'F' line is an index affect with a
    bitvector. The old loader dropped all three: the One Ring's
    invisibility and the winged sandals' flight."""
    assert _affects(instance.item_templates[ONE_RING]) == [
        (merc.TO_OBJECT, merc.APPLY_STR, -1, 0, 20, -1, -1),
        (merc.TO_AFFECTS, merc.APPLY_NONE, 0, merc.AFF_INVISIBLE, 20, -1, -1),
    ]
    assert _affects(instance.item_templates[SANDALS]) == [
        (merc.TO_AFFECTS, merc.APPLY_NONE, 0, merc.AFF_FLYING, 25, -1, -1),
    ]


def test_wearing_the_one_ring_makes_its_wearer_invisible():
    """handler.c equip_char applies each index affect (affect_modify sets
    the bitvector), so the One Ring's 'F A 0 0 B' turns its wearer
    invisible."""
    pc = make_pc(name="Ringbearer", room_vnum=ROOM, level=30)
    ring = spawn_item(ONE_RING, pc)
    try:
        run(pc, "wear ring")
        assert ring.equipped_to in ("left_finger", "right_finger")
        assert pc.is_affected(merc.AFF_INVISIBLE)
        run(pc, "remove ring")
        assert not ring.equipped_to
        assert not pc.is_affected(merc.AFF_INVISIBLE)
    finally:
        _gone(ring, pc)


def test_extra_descriptions_are_in_stock_list_order():
    """db.c load_rooms 983-984 and db2.c 521-522 put each extra description
    at the head of the list (wave-4 backlog item 16)."""
    assert [ed.keyword for ed in instance.room_templates[FOOTHILLS].extra_descr] == [
        "mountains",
        "pine tree trees pines",
    ]
    assert [ed.keyword for ed in instance.item_templates[LANTERN].extra_descr] == ["lantern", "letters"]


SMURF_ENTRANCE_TEXT = (
    "You stand at the entrance to a tiny village.  You can see across the whole\n"
    "village easily.  Little blue creatures with white hats and boots and little \n"
    "fluffy tails scamper about.  They sing continuously.  The singing is getting\n"
    "on your nerves and you have the urge to squash them.\n"
)


def test_area_text_is_as_fread_string_reads_it():
    """db.c fread_string (2293-2395) keeps each line's trailing blanks and
    the newline before '~' (wave-4 backlog item 8). The old loader
    stripped both."""
    assert instance.room_templates[SMURF_ENTRANCE].description == SMURF_ENTRANCE_TEXT
    assert instance.npc_templates[WIZARD].long_descr == (
        "A wizard walks around behind the counter, talking to himself.\n"
    )


def test_look_shows_the_room_description_as_stock_does():
    """act_info.c do_look 1038-1043: "  " and then the description, which
    ends in its own newline. No blank line follows it."""
    pc = make_pc(name="Smurfwatcher", room_vnum=SMURF_ENTRANCE)
    pc.act.set_bit(merc.PLR_HOLYLIGHT)  # see in an outdoor room at night
    try:
        out = run(pc, "look")
        head = "Entrance to Smurf Village\n  " + SMURF_ENTRANCE_TEXT
        assert out.startswith(head)
        assert not out[len(head):].startswith("\n")
    finally:
        _gone(pc)


def test_helps_are_in_stock_order_and_two_may_share_a_keyword():
    """db.c load_helps (428-455) links each help at the end of help_first's
    list in file order; do_help walks that list. The JSON kept a dict
    sorted by keyword, which lost the order and the second STEAL help."""
    keywords = [h.keyword for h in merc.help_list]
    assert keywords[:4] == ["DIKU", "GOLD SILVER MONEY", "BRIEF COMPACT", "DEAF"]
    steals = [h for h in merc.help_list if h.keyword == "STEAL"]
    assert [h.level for h in steals] == [0, -1]
    at_help = [h for h in merc.help_list if h.keyword.lower() == "at"]
    assert [(h.keyword, h.level) for h in at_help] == [("AT", 54)]


def test_social_strings_are_as_the_owner_ruled():
    """db2.c load_socials (50-177): a "#" line ends the social, but the
    stroke social's last line is "# " (with a blank), so stock reads it as
    others_auto. Owner ruling 2026-10-12 (wave-4 backlog item 19)
    overrides that stock data: stroke's others_auto is blank (no message),
    and conspire's self-target lines move to the fields check_social
    (interp.c 595-596) actually reads. This inverts Task 16's pin of the
    literal stock strings (commit 73d9397)."""
    stroke = next(s for s in merc.social_list if s.name == "stroke")
    assert stroke.others_auto == ""
    assert stroke.char_no_arg == "You stroke the air vaguely. "


# --- boot_db / fix_exits (db.c 233-389, 1100-1165) ---------------------------

PET_BACK_ROOM = 9706  # newthalos.are "Nabil's Back Room": no exits


def test_fix_exits_marks_a_room_with_no_way_out_no_mob():
    """db.c fix_exits 1116-1136: a room with no exit that leads to a real
    room gets ROOM_NO_MOB. The port never ran fix_exits; the old converter
    had baked the flag into every such room but this one."""
    assert instance.room_templates[PET_BACK_ROOM].room_flags & merc.ROOM_NO_MOB
    assert _room(PET_BACK_ROOM).room_flags & merc.ROOM_NO_MOB


def test_fix_exits_logs_each_one_way_exit(caplog):
    """db.c fix_exits 1139-1162: an exit whose far room does not lead back
    is a bug() line, except from Valhalla (1200-1299). The stock areas
    have four."""
    from rom24 import db

    with caplog.at_level("WARNING", logger="rom24.db"):
        db.fix_exits()
    lines = sorted(r.getMessage() for r in caplog.records if r.getMessage().startswith("Fix_exits: "))
    assert lines == [
        "Fix_exits: 10525:1 -> 10535:3 -> 10534.",
        "Fix_exits: 3458:2 -> 3472:0 -> 10401.",
        "Fix_exits: 8705:4 -> 8706:5 -> 8708.",
        "Fix_exits: 8717:2 -> 8719:0 -> 8718.",
    ]


# --- The whole area data set against the stock area files --------------------


def test_the_json_areas_hold_what_the_stock_loader_holds():
    """tools/stock_audit/audit_areas.py reads every stock area file with
    the db.c / db2.c loader rules and compares each field with the booted
    world. Only the port's own helps (for its own commands) differ. The
    stock area files are git-ignored; without them this test skips."""
    import os
    import sys

    root = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    if not os.path.isdir(os.path.join(root, ".superpowers", "ref", "rom24b6", "area")):
        pytest.skip("the stock area files are not here")
    sys.path.insert(0, os.path.join(root, "tools", "stock_audit"))
    try:
        import audit_areas
    finally:
        sys.path.pop(0)
    stock = audit_areas.StockWorld(audit_areas.Tables())
    stock.load_all()
    report = audit_areas.Report()
    audit_areas.compare(stock, report)
    # Owner ruling 2026-10-12 (wave-4 backlog item 19) deliberately moves
    # four social fields away from the literal stock strings: stroke's and
    # conspire's others_auto (blanked, 2 fields) and conspire's char_auto
    # and char_not_found (its self-target lines moved to the fields
    # check_social actually reads). See test_social_strings_are_as_the_owner_ruled.
    assert {cls: len(rows) for cls, rows in report.classes.items()} == {
        "help-port-only": 4,
        "social-others_auto": 2,
        "social-char_not_found": 1,
        "social-char_auto": 1,
    }


# --- create_mobile (db.c 1516-1741) -------------------------------------------


def test_a_new_mob_has_its_damage_bonus_as_damroll():
    """db.c create_mobile 1567: damroll = pMobIndex->damage[DICE_BONUS].
    The port left every mob's damroll at 0, so no mob added its bonus
    (the wizard's "1d8+32") to a hit (fight.c one_hit adds GET_DAMROLL)."""
    wizard = object_creator.create_mobile(instance.npc_templates[WIZARD])
    guard = object_creator.create_mobile(instance.npc_templates[CITYGUARD])
    try:
        assert wizard.damroll == 32
        assert guard.damroll == 4  # midgaard.are #3068 "2d4+4"
        assert wizard.damage == [1, 8, 0]
    finally:
        _gone(wizard, guard)


def test_a_new_mobs_comm_is_exactly_no_channels_no_shout_no_tell():
    """db.c create_mobile 1562: comm = COMM_NOCHANNELS|COMM_NOSHOUT|
    COMM_NOTELL, an assignment. The port added them to the template's
    comm, which held Living's default COMM_PROMPT and COMM_COMBINE."""
    wizard = object_creator.create_mobile(instance.npc_templates[WIZARD])
    try:
        assert wizard.comm.bits == merc.COMM_NOCHANNELS | merc.COMM_NOSHOUT | merc.COMM_NOTELL
    finally:
        _gone(wizard)


def test_a_saved_pet_keeps_damroll_only_when_it_changed():
    """save.c fwrite_pet 374-375 writes "Dam" only when the pet's damroll
    is not pIndexData->damage[DICE_BONUS], the value create_mobile gave
    it."""
    from rom24 import pet_persist

    owner = make_pc(name="Petdamowner", room_vnum=ROOM)
    pet = spawn_mob(CITYGUARD, owner.in_room)
    owner.pet = pet.instance_id
    try:
        assert "damroll" not in pet_persist.pet_block(owner)
        pet.damroll += 1
        assert pet_persist.pet_block(owner)["damroll"] == 5
    finally:
        owner.pet = None
        _gone(pet, owner)


def test_the_sex_table_has_stock_names():
    """tables.c 64-71: 0 "none", 1 "male", 2 "female", 3 "either"
    (lookup.c sex_lookup reads a mob's sex word through it). The port's
    table named 0 "either" and had no "none" or 3."""
    from rom24 import tables

    assert dict(tables.sex_table) == {0: "none", 1: "male", 2: "female", 3: "either"}


# --- create_object, clone_object, clone_mobile (db.c 1744-2011) --------------

SCHOOL_SWORD = merc.OBJ_VNUM_SCHOOL_SWORD


def test_create_object_at_level_minus_one_keeps_the_index_cost(monkeypatch):
    """db.c create_object 1862-1866: the index's cost when level is -1 or
    the index is new format; a fuzzed cost only for an old-format index.
    The port had the test the other way round for -1: it fuzzed the cost
    of every object made at level -1."""
    draws = []
    monkeypatch.setattr(game_utils, "number_fuzzy", lambda n: draws.append(n) or n)
    template = instance.item_templates[LANTERN]
    lantern = object_creator.create_item(template, -1)
    try:
        assert lantern.cost == template.cost
        assert draws == []
    finally:
        _gone(lantern)


def test_create_object_leaves_the_condition_at_zero():
    """db.c create_object never sets obj->condition, and new_obj (recycle.c
    *obj = obj_zero) leaves it 0, so ostat shows "Condition: 0" for a new
    object. The port copied the index's condition (100)."""
    imm = make_pc(name="Condwatcher", level=merc.MAX_LEVEL, room_vnum=ROOM)
    sword = spawn_item(SCHOOL_SWORD, imm)
    sword.name = "condwatchsword"
    try:
        assert sword.condition == 0
        assert "Condition: 0  " in run(imm, "ostat condwatchsword")
    finally:
        _gone(sword, imm)


def test_clone_object_reverses_the_parents_own_extra_descriptions():
    """db.c clone_object 2003-2010 walks the parent's own extra
    descriptions and puts each at the head of the clone's list, so the
    clone holds them in reverse. The index's own list (the port's copied
    tail) stays as it is."""
    parent = object_creator.create_item(instance.item_templates[LANTERN], 0)
    clone = object_creator.create_item(instance.item_templates[LANTERN], 0)
    try:
        from rom24 import world_classes

        parent.extra_descr.insert(0, world_classes.ExtraDescrData(keyword="first", description="1\n"))
        parent.extra_descr.insert(0, world_classes.ExtraDescrData(keyword="second", description="2\n"))
        assert [ed.keyword for ed in parent.extra_descr] == ["second", "first", "lantern", "letters"]
        object_creator.clone_item(parent, clone)
        assert [ed.keyword for ed in clone.extra_descr] == ["first", "second", "lantern", "letters"]
        assert clone.extra_descr[0] is not parent.extra_descr[1]
    finally:
        _gone(parent, clone)


def test_a_cloned_mobs_flags_are_its_own():
    """db.c clone_mobile 1775-1797 copies each flag word by value. The port
    assigned the parent's Bit objects, so the clone and the parent shared
    them: charming the clone charmed the parent too."""
    room = _room(ROOM)
    parent = spawn_mob(CITYGUARD, room)
    clone = object_creator.create_mobile(instance.npc_templates[CITYGUARD])
    room.put(clone)
    try:
        object_creator.clone_mobile(parent, clone)
        for field in ("act", "comm", "imm_flags", "res_flags", "vuln_flags",
                      "affected_by", "form", "parts", "off_flags"):
            assert getattr(clone, field) is not getattr(parent, field), field
            assert getattr(clone, field).bits == getattr(parent, field).bits, field
        clone.affected_by.set_bit(merc.AFF_CHARM)
        assert not parent.is_affected(merc.AFF_CHARM)
    finally:
        _gone(parent, clone)


# --- reset_area (db.c 1213-1509) ----------------------------------------------


def _reset(command, arg1=0, arg2=0, arg3=0, arg4=0):
    import types

    return types.SimpleNamespace(command=command, arg1=arg1, arg2=arg2, arg3=arg3, arg4=arg4)


def test_a_reset_after_a_full_room_gives_to_the_mob_already_there(monkeypatch):
    """db.c reset_area 1259-1270: the room count loop walks the room's
    people with the `mob` variable itself. When the room already holds
    arg4 of the mob, the loop stops on the last one counted, and that mob
    is the one a later 'G' or 'E' gives to once something sets last again
    (here an 'O'). The port kept the mob of an earlier 'M'."""
    import types

    from rom24 import db

    monkeypatch.setattr(game_utils, "number_range", lambda a, b: a)
    room = _room(ROOM)
    guard = spawn_mob(CITYGUARD, room)
    area = types.SimpleNamespace(
        player_count=0,
        reset_list=[
            _reset("M", CITYGUARD, 99, ROOM, 1),
            _reset("O", LANTERN, 0, ROOM),
            _reset("G", SCHOOL_SWORD, -1),
        ],
    )
    before = set(instance.items)
    try:
        db.reset_area(area)
        given = [instance.items[i] for i in guard.inventory if i not in before]
        assert [item.vnum for item in given] == [SCHOOL_SWORD]
    finally:
        made = [instance.items[i] for i in set(instance.items) - before]
        _gone(*made)
        _gone(guard)


def test_a_reset_object_far_above_its_mob_is_logged(monkeypatch, caplog):
    """db.c reset_area 1432-1444: a 'G' or 'E' object more than 3 levels
    above its mob (or a low weapon wielded by a strong mob) is reported
    on stderr."""
    from rom24 import db

    monkeypatch.setattr(game_utils, "number_fuzzy", lambda n: n)
    room = _room(ROOM)
    rabbit = spawn_mob(RABBIT, room)  # level 1
    try:
        with caplog.at_level("WARNING", logger="rom24.db"):
            db.g_e_reset(_reset("G", ONE_RING, -1), True, 0, rabbit)
        ring = instance.items[rabbit.inventory[0]]
        assert "Err: obj the One Ring (1105) -- 20, mob the cute rabbit (309) -- %d" % rabbit.level in [
            r.getMessage() for r in caplog.records
        ]
    finally:
        for item_id in list(rabbit.inventory):
            _gone(instance.items[item_id])
        _gone(rabbit)


def test_an_exit_to_no_room_is_quiet_at_boot(caplog):
    """db.c fix_exits 1124-1126: an exit whose vnum is 0 or less leads
    nowhere (to_room NULL) with no bug() line. The port logged an error
    for each of the area files' "-1" exits at every boot."""
    from rom24 import world_classes

    template = world_classes.Exit(to_room_vnum=-1)
    with caplog.at_level("ERROR", logger="rom24.world_classes"):
        pexit = world_classes.Exit(template)
    assert pexit.to_room is None
    assert [r.getMessage() for r in caplog.records] == []


# --- load_resets' reset_num (db.c 792-808) -----------------------------------


def test_an_objects_resets_are_counted_at_load():
    """db.c load_resets 792-808: each 'O', 'P', 'G' and 'E' reset adds one
    to its object's reset_num, which ostat shows as "Resets: %d". The port
    left every reset_num at 0."""
    assert instance.item_templates[3022].reset_num == 26  # the long sword
    assert instance.item_templates[LANTERN].reset_num == 3
    assert instance.item_templates[MISTY_POTION].reset_num == 1
    imm = make_pc(name="Resetcounter", level=merc.MAX_LEVEL, room_vnum=ROOM)
    lantern = spawn_item(LANTERN, imm)
    lantern.name = "resetcountlantern"
    try:
        assert "Type: light  Resets: 3\n" in run(imm, "ostat resetcountlantern")
    finally:
        _gone(lantern, imm)


# --- do_areas, do_memory, do_dump (db.c 2725-2931) ---------------------------


def test_areas_lists_the_two_halves_side_by_side():
    """db.c do_areas 2739-2752: the first half of the area list in the left
    column and the second half in the right, "%-39s%-39s\\n\\r" a line.
    The port paired neighbours (1 and 2, 3 and 4, ...)."""
    areas = list(instance.areas.values())
    half = (len(areas) + 1) // 2
    pc = make_pc(name="Arealister", room_vnum=ROOM)
    try:
        out = run(pc, "areas")
        lines = out.split("\n")
        assert len(lines) == half + 1 and lines[-1] == ""
        for i in range(half):
            right = areas[i + half].credits if i + half < len(areas) else ""
            assert lines[i] == "%-39s%-39s" % (areas[i].credits, right)
        assert run(pc, "areas x") == "No argument is used with this command.\n"
    finally:
        _gone(pc)


def test_memory_prints_stock_counters():
    """db.c do_memory 2760-2788: the boot counters in stock's order and
    format. The port printed a shorter list in another order. (Stock's
    last two lines report its string space and permanent blocks, which
    the port has not.)"""
    imm = make_pc(name="Memorywatcher", level=merc.MAX_LEVEL, room_vnum=ROOM)
    try:
        out = run(imm, "memory")
        assert out == (
            "Affects   743\n"
            "Areas      48\n"
            "ExDes    1115\n"
            "Exits    7320\n"
            "Helps   %5d\n"
            "Socials   244\n"
            "Mobs      986(986 new format)\n"
            "(in use)%5d\n"
            "Objs     1265(1265 new format)\n"
            "Resets   5096\n"
            "Rooms    3126\n"
            "Shops      62\n"
        ) % (len(merc.help_list), len(instance.npcs))
    finally:
        _gone(imm)


def test_dump_writes_the_mob_and_object_analyses(tmp_path, monkeypatch):
    """db.c do_dump 2790-2931 writes mem.dmp, then mob.dmp ("#%-4d %3d
    active %3d killed     %s") and obj.dmp ("#%-4d %3d active %3d reset
    %s") in vnum order, and says nothing. The port wrote only mem.dmp and
    said "Dumped."."""
    monkeypatch.chdir(tmp_path)
    imm = make_pc(name="Dumpwatcher", level=merc.MAX_LEVEL, room_vnum=ROOM)
    try:
        assert run(imm, "dump") == ""
        mob_lines = (tmp_path / "mob.dmp").read_text().split("\n")
        assert mob_lines[:3] == ["", "Mobile Analysis", "---------------"]
        first = min(instance.npc_templates)
        assert mob_lines[3] == "#%-4d %3d active %3d killed     %s" % (
            first,
            len(instance.instances_by_npc.get(first, ())),
            instance.npc_templates[first].killed,
            instance.npc_templates[first].short_descr,
        )
        assert len(mob_lines) == 3 + len(instance.npc_templates) + 1
        obj_lines = (tmp_path / "obj.dmp").read_text().split("\n")
        assert obj_lines[:3] == ["", "Object Analysis", "---------------"]
        lantern = [line for line in obj_lines if line.startswith("#%-4d " % LANTERN)]
        assert lantern == [
            "#%-4d %3d active %3d reset      %s" % (
                LANTERN, len(instance.instances_by_item.get(LANTERN, ())), 3, "a hooded brass lantern"
            )
        ]
        mem = (tmp_path / "mem.dmp").read_text().split("\n")
        assert mem[0] == "MobProt\t%4d" % len(instance.npc_templates)
        assert mem[4] == "ObjProt\t%4d" % len(instance.item_templates)
    finally:
        _gone(imm)


# --- append_file (db.c 3257-3279) ---------------------------------------------


def test_append_file_says_so_when_the_file_will_not_open(tmp_path, monkeypatch):
    """db.c append_file 3265-3269: when fopen fails, perror and "Could not
    open the file!" to the character; the command goes on. The port raised
    the OSError out of the command."""
    from rom24 import settings

    monkeypatch.setattr(settings, "BUG_FILE", str(tmp_path))  # a directory
    pc = make_pc(name="Bugreporter", room_vnum=ROOM)
    try:
        assert run(pc, "bug the sky is green") == "Could not open the file!\nBug logged.\n"
    finally:
        _gone(pc)


# --- A saved room's contents (port-only; stock saves no rooms) ---------------


class _SavedThing:
    """Stands in for a saved object class: records each load."""

    loaded = []

    @classmethod
    def load(cls, instance_id=None):
        cls.loaded.append(instance_id)


def test_a_saved_rooms_contents_reload_in_their_saved_order():
    """Room.to_json saves the room's contents as (id, class) pairs in room
    order (newest first, as stock obj_to_room keeps a room's list). The
    reload added an int to the list (TypeError) and returned out of
    __init__ after the first object. It restores the order and loads each
    one."""
    from rom24 import handler_room

    _SavedThing.loaded = []
    path = "test_audit_db._SavedThing"
    room = handler_room.Room(vnum=99999, special_inventory=[[9000001, path], [9000002, path]])
    try:
        assert room.inventory == [9000001, 9000002]
        assert _SavedThing.loaded == [9000001, 9000002]
        assert room.special_inventory == []
    finally:
        room.inventory = []


# --- clear_char (db.c 2018-2047) ----------------------------------------------


def test_clear_char_sets_stock_defaults(monkeypatch):
    """db.c clear_char 2018-2047 (stock calls it nowhere either). The port's
    copy looped `for i in merc.MAX_STATS` (an int: TypeError) and set
    fields stock has not (on_instance, in_room_instance) instead of on."""
    from rom24 import db

    monkeypatch.setattr(merc, "current_time", 123456)
    pc = make_pc(name="Clearme", room_vnum=ROOM)
    try:
        pc.on = 4242
        db.clear_char(pc)
        assert (pc.name, pc.short_descr, pc.long_descr, pc.description, pc.prompt) == ("", "", "", "", "")
        assert pc.logon == 123456
        assert pc.lines == merc.PAGELEN
        assert pc.armor == [100, 100, 100, 100]
        assert pc.position == merc.POS_STANDING
        assert (pc.hit, pc.max_hit, pc.mana, pc.max_mana, pc.move, pc.max_move) == (20, 20, 100, 100, 100, 100)
        assert pc.on is None
        assert pc.perm_stat == [13] * merc.MAX_STATS
        assert pc.mod_stat == [0] * merc.MAX_STATS
    finally:
        pc.name = "Clearme"
        _gone(pc)
