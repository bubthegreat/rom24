"""Parity wave 4 Task 3: one-time pfile repairs on load (backlog items 23,
35 and 36; wave-3 item 20; owner ruling 2026-10-12, "Saved data, repaired
once on load").

Each repair runs once, the first time an older pfile loads, keyed by a new
"repairs": ["wave4"] marker (the same pattern as "list_order", Task 2). A
pfile already carrying "wave4" in that list is left alone. See
Pc.__init__ (_repair_wave4) and pet_persist.repair_old_pet.

Round 1 review findings (I1-I5, M1-M4) folded in: the marker now keeps any
entry it does not recognize (I1); every repair has a negative case pinning
its exact, narrow condition, not just its positive one (I3); the fixture
round-trip checks what the FIRST load keeps, not only that two later saves
agree (I4); and the fixtures load with fresh instance ids, so their own
saved ids cannot collide with the booted test world's (I5).
"""
import json
import os

import pytest

from helpers import copy_pfile_with_fresh_ids, make_pc

from rom24 import bit, game_utils, handler_pc, instance, merc, settings, tables

PC_KEY = "__class__/rom24.handler_pc.Pc"
FIXTURES = {
    "master": os.path.join(os.path.dirname(__file__), "fixtures", "master_pfile"),
    "wave2": os.path.join(os.path.dirname(__file__), "fixtures", "wave2_pfile"),
}


def _player_path(name):
    return os.path.join(settings.PLAYER_DIR, name[0].lower(), name.capitalize(), "player.json")


def _read_pfile(name):
    with open(_player_path(name)) as fp:
        return json.load(fp)[PC_KEY]


def _edit_pfile(name, **fields):
    with open(_player_path(name)) as fp:
        data = json.load(fp)
    data[PC_KEY].update(fields)
    with open(_player_path(name), "w") as fp:
        json.dump(data, fp)


def _load(name):
    loaded = handler_pc.Pc.load(name)
    assert loaded is not None
    return loaded


def _gone(ch):
    """Extract a character that may never have been placed in a room by
    the nanny (a bare Pc.load, as these tests do)."""
    if ch is None or ch.instance_id not in instance.characters:
        return
    room = ch.in_room
    if room is not None and ch.instance_id not in room.people:
        ch._environment = None
        room.put(ch)
    ch.extract(True)


def _scrub_timestamps(data):
    """Drop every timestamp key from a decoded pfile dict (recursively),
    so two saves made moments apart compare equal."""
    if isinstance(data, dict):
        for key in ("logoff", "_last_login", "last_login"):
            data.pop(key, None)
        for value in data.values():
            _scrub_timestamps(value)
    elif isinstance(data, list):
        for value in data:
            _scrub_timestamps(value)


# --- item 23: a saved trust of 1 above level 1 -------------------------------


def test_trust_1_above_level_1_becomes_0(booted_world, discord):
    pc = make_pc("Reptrust", level=10)
    pc.save(force=True)
    pc.extract(True)
    _edit_pfile("Reptrust", **{"_trust": 1, "repairs": []})

    loaded = _load("Reptrust")
    try:
        assert loaded._trust == 0
        assert loaded.trust == 10

        # A second load changes nothing further.
        loaded.save(force=True)
        reloaded = _load("Reptrust")
        try:
            assert reloaded._trust == 0
            assert reloaded.trust == 10
        finally:
            _gone(reloaded)
    finally:
        _gone(loaded)

    # A level-1 trust-1 pfile keeps trust 1: it may be the level the port
    # once meant that grant for.
    pc1 = make_pc("Reptrustone", level=1)
    pc1.save(force=True)
    pc1.extract(True)
    _edit_pfile("Reptrustone", **{"_trust": 1, "repairs": []})

    loaded1 = _load("Reptrustone")
    try:
        assert loaded1._trust == 1
        assert loaded1.trust == 1
    finally:
        _gone(loaded1)

    assert discord.drain() == []


def test_trust_other_than_1_is_untouched(booted_world, discord):
    """Finding I3: the repair's condition is narrow -- exactly trust 1, not
    "any nonzero trust". An over-broad repair that wiped any trust above
    level 1 would erase a live immortal's trust grant (2, or a demigod's
    60) on their very next login."""
    for trust in (2, 60):
        name = "Reptrust%d" % trust
        pc = make_pc(name, level=10)
        pc.save(force=True)
        pc.extract(True)
        _edit_pfile(name, **{"_trust": trust, "repairs": []})

        loaded = _load(name)
        try:
            assert loaded._trust == trust
        finally:
            _gone(loaded)

    assert discord.drain() == []


# --- item 36: the old [48, 48, 48, 0] condition order ------------------------


def test_old_condition_order_is_repaired(booted_world, discord):
    pc = make_pc("Repcond", level=10)
    pc.save(force=True)
    pc.extract(True)
    _edit_pfile("Repcond", condition=[48, 48, 48, 0], repairs=[])

    loaded = _load("Repcond")
    try:
        assert loaded.condition == [0, 48, 48, 48]

        # A second load changes nothing further.
        loaded.save(force=True)
        reloaded = _load("Repcond")
        try:
            assert reloaded.condition == [0, 48, 48, 48]
        finally:
            _gone(reloaded)
    finally:
        _gone(loaded)

    # Any other condition loads as written.
    pc2 = make_pc("Repcondother", level=10)
    pc2.save(force=True)
    pc2.extract(True)
    _edit_pfile("Repcondother", condition=[10, 20, 30, 40], repairs=[])

    loaded2 = _load("Repcondother")
    try:
        assert loaded2.condition == [10, 20, 30, 40]
    finally:
        _gone(loaded2)

    assert discord.drain() == []


# --- wave-3 item 20: played 0 above level 1 ----------------------------------


def test_played_zero_gets_three_hours_per_level(booted_world, discord):
    pc = make_pc("Repplayed", level=25)
    pc.save(force=True)
    pc.extract(True)
    _edit_pfile("Repplayed", played=0, repairs=[])

    loaded = _load("Repplayed")
    try:
        assert loaded.played == 270000  # 25 * 3 * 3600

        # fight.xp_compute (fight.py:1476-1482) turns played/level into
        # "quarter-hours per level", clamped to [2, 12]: at 270000 played
        # and no time since logon, that clamp sits at its top, 12, so a
        # repaired character is never taxed as a brand-new one.
        time_per_level = game_utils.c_div(
            game_utils.c_div(4 * loaded.played, 3600), loaded.level
        )
        assert time_per_level == 12

        # A second load changes nothing further.
        loaded.save(force=True)
        reloaded = _load("Repplayed")
        try:
            assert reloaded.played == 270000
        finally:
            _gone(reloaded)
    finally:
        _gone(loaded)

    # A level-1 character stays at 0: it has no level to migrate time for.
    pc1 = make_pc("Repplayedone", level=1)
    pc1.save(force=True)
    pc1.extract(True)
    _edit_pfile("Repplayedone", played=0, repairs=[])

    loaded1 = _load("Repplayedone")
    try:
        assert loaded1.played == 0
    finally:
        _gone(loaded1)

    assert discord.drain() == []


def test_played_above_zero_is_untouched(booted_world, discord):
    """Finding I3: the repair's condition is narrow -- exactly played 0,
    not "any played time below 3 hours per level". An over-broad repair
    that raised any low played time would overwrite real session time."""
    pc = make_pc("Repplayedsome", level=25)
    pc.save(force=True)
    pc.extract(True)
    _edit_pfile("Repplayedsome", played=100, repairs=[])

    loaded = _load("Repplayedsome")
    try:
        assert loaded.played == 100
    finally:
        _gone(loaded)

    assert discord.drain() == []


# --- items 23 and 36: the repair never runs twice ----------------------------


def test_pfile_with_wave4_marker_is_left_alone(booted_world, discord):
    """Finding I3: the gate itself is pinned, separately from each
    repair's own condition. A pfile that already carries "wave4" keeps
    trust 1, the old condition order and played 0 exactly, even though
    each value alone would otherwise trigger its repair."""
    pc = make_pc("Repmarked", level=10)
    pc.save(force=True)
    pc.extract(True)
    _edit_pfile(
        "Repmarked",
        **{
            "_trust": 1,
            "condition": [48, 48, 48, 0],
            "played": 0,
            "repairs": ["wave4"],
        },
    )

    loaded = _load("Repmarked")
    try:
        assert loaded._trust == 1
        assert loaded.condition == [48, 48, 48, 0]
        assert loaded.played == 0
    finally:
        _gone(loaded)

    assert discord.drain() == []


# --- finding I1: an unrecognized "repairs" entry is kept, not dropped -------


def test_unknown_repair_marker_survives_a_load_and_save(booted_world, discord):
    """Finding I1: a pfile saved with ["wave4", "wave5"] must come back
    with both, not just ["wave4"]. Dropping an entry this code does not
    know about would make a rollback and redeploy re-run a later wave's
    one-time repairs on every player who logged in during the gap --
    Task 5 is about to reuse this exact marker list."""
    pc = make_pc("Repfuture", level=10)
    pc.save(force=True)
    pc.extract(True)
    _edit_pfile("Repfuture", repairs=["wave4", "wave5"])

    loaded = _load("Repfuture")
    try:
        # Already marked "wave4": no repair runs, even though nothing
        # here would trigger one anyway.
        loaded.save(force=True)
        saved = _read_pfile("Repfuture")
        assert saved["repairs"] == ["wave4", "wave5"]
    finally:
        _gone(loaded)

    assert discord.drain() == []


# --- item 35: an old pet's leaked armor and ACT_CLERIC -----------------------


def _old_pet_block(vnum, armor, act_bits):
    template = instance.npc_templates[vnum]
    return {
        "vnum": vnum,
        "name": template.name,
        "logoff": merc.current_time,
        "sex": template.sex if template.sex != 3 else 1,
        "hit": 10,
        "max_hit": 10,
        "mana": 10,
        "max_mana": 10,
        "move": 10,
        "max_move": 10,
        "act": bit.Bit(act_bits, [tables.act_flags, tables.plr_flags]),
        "position": merc.POS_STANDING,
        "armor": armor,
        "perm_stat": [11, 11, 11, 11, 11],
        "mod_stat": [0, 0, 0, 0, 0],
        "affected": [],
    }


def _template_with_act_cleric():
    """A real mob index whose own act already has ACT_CLERIC, so a pet
    from it must keep the bit (the leak the repair clears is the exact
    opposite case: a saved act with it that the index lacks)."""
    for template in instance.npc_templates.values():
        if template.act.is_set(merc.ACT_CLERIC):
            return template
    return None


def test_old_pet_gets_stock_armor_and_loses_leaked_act_cleric(booted_world, discord):
    vnum = merc.MOB_VNUM_FIDO  # the Midgaard kitten
    template = instance.npc_templates[vnum]
    weak_armor = [game_utils.c_div(a, 10) for a in template.armor]
    leaked_act = template.act.bits | merc.ACT_CLERIC

    pc = make_pc("Reppet", level=10)
    pc._pet_save = _old_pet_block(vnum, list(weak_armor), leaked_act)
    pc.save(force=True)
    pc.extract(True)
    _edit_pfile("Reppet", repairs=[])

    loaded = _load("Reppet")
    try:
        block = loaded._pet_save
        assert block["armor"] == list(template.armor)
        assert not block["act"].is_set(merc.ACT_CLERIC)

        # A second load changes nothing further.
        loaded.save(force=True)
        reloaded = _load("Reppet")
        try:
            block2 = reloaded._pet_save
            assert block2["armor"] == list(template.armor)
            assert not block2["act"].is_set(merc.ACT_CLERIC)
        finally:
            _gone(reloaded)
    finally:
        _gone(loaded)

    # A pet whose AC differs for a real reason (an armor spell on top of
    # the old bug, here) keeps its own AC; only the exact stale-index-bug
    # value is replaced. c_div(a, 10) - 20 is a realistic near miss: it is
    # NOT the bugged value, so the repair must leave it alone (finding
    # I3 / minor M2 -- a plain "a - 20" was too far from the bugged value
    # to catch a repair that checks "roughly a tenth" instead of exactly).
    spelled_armor = [game_utils.c_div(a, 10) - 20 for a in template.armor]
    pc2 = make_pc("Reppetspell", level=10)
    pc2._pet_save = _old_pet_block(vnum, list(spelled_armor), template.act.bits)
    pc2.save(force=True)
    pc2.extract(True)
    _edit_pfile("Reppetspell", repairs=[])

    loaded2 = _load("Reppetspell")
    try:
        assert loaded2._pet_save["armor"] == spelled_armor
    finally:
        _gone(loaded2)

    assert discord.drain() == []


def test_old_pet_act_cleric_from_the_index_itself_is_kept(booted_world, discord):
    """Finding I3: the repair's act condition is narrow -- it clears
    ACT_CLERIC only when the INDEX lacks it. An over-broad repair that
    stripped the bit unconditionally would also strip it from a mob whose
    index genuinely has it."""
    template = _template_with_act_cleric()
    assert template is not None, "no mob index carries ACT_CLERIC; pick another fixture mob"

    pc = make_pc("Reppetcleric", level=10)
    pc._pet_save = _old_pet_block(template.vnum, list(template.armor), template.act.bits)
    pc.save(force=True)
    pc.extract(True)
    _edit_pfile("Reppetcleric", repairs=[])

    loaded = _load("Reppetcleric")
    try:
        assert loaded._pet_save["act"].is_set(merc.ACT_CLERIC)
    finally:
        _gone(loaded)

    assert discord.drain() == []


# --- Review Focus 1: a fixture pfile round-trips stably ----------------------

BAG_VNUM = 3032
DAGGER_VNUM = 3020
SMALL_SWORD_VNUM = 3021
SCHOOL_SWORD_VNUM = merc.OBJ_VNUM_SCHOOL_SWORD
SCHOOL_VEST_VNUM = merc.OBJ_VNUM_SCHOOL_VEST
PET_VNUM = merc.MOB_VNUM_FIDO


def _find_by_vnum(item_ids, vnum):
    for item_id in item_ids:
        item = instance.items.get(item_id)
        if item is not None and item.vnum == vnum:
            return item
    return None


def _assert_fixture_data_survived(loaded):
    """Finding I4: what the FIRST load must keep -- the pet, the bag and
    its two items, both worn slots, the affect, both aliases and the
    title -- checked directly, not only inferred from two later saves
    agreeing with each other."""
    assert loaded._pet_save is not None
    assert loaded._pet_save["vnum"] == PET_VNUM

    bag = _find_by_vnum(loaded.inventory, BAG_VNUM)
    assert bag is not None, "the fixture's bag did not survive the load"
    assert {instance.items[i].vnum for i in bag.inventory} == {
        DAGGER_VNUM,
        SMALL_SWORD_VNUM,
    }

    worn = {slot: item_id for slot, item_id in loaded.equipped.items() if item_id}
    assert instance.items[worn["main_hand"]].vnum == SCHOOL_SWORD_VNUM
    assert instance.items[worn["body"]].vnum == SCHOOL_VEST_VNUM

    armor_affects = [a for a in loaded.affected if a.type == "armor"]
    assert len(armor_affects) == 1
    assert armor_affects[0].modifier == -20
    assert armor_affects[0].location == merc.APPLY_AC

    assert loaded.alias == {"k": "kill", "l": "look"}
    assert loaded._title == " the Fixture Maker"


def _snapshot_tree(name):
    """{relative path: decoded JSON} for player.json and every
    inventory/*.json file this pfile currently has on disk (finding I4:
    compare the item files too, not only player.json)."""
    base = handler_pc.pfile_dir(name)
    snap = {}
    with open(os.path.join(base, "player.json")) as fp:
        snap["player.json"] = json.load(fp)
    inv_dir = os.path.join(base, "inventory")
    if os.path.isdir(inv_dir):
        for fname in sorted(os.listdir(inv_dir)):
            with open(os.path.join(inv_dir, fname)) as fp:
                snap[os.path.join("inventory", fname)] = json.load(fp)
    return snap


@pytest.mark.parametrize("fixture", sorted(FIXTURES))
def test_fixture_pfile_round_trips_twice_stably(booted_world, discord, fixture):
    """The fixture at tests/gameplay/fixtures/<fixture>_pfile/ is a real
    pfile tree, written by that era's own save code (see its README.md).
    Finding I5: it loads with fresh instance ids (copy_pfile_with_fresh_
    ids), since its own saved ids can collide with ones the booted test
    world has already handed out. Neither fixture has ever had the wave4
    repairs, so the first load runs them; that load must lose none of
    the pet, the container, the worn gear, the affect, the aliases or the
    title; the second load must find nothing left to do; and both saves
    must agree field for field, file for file, apart from timestamps."""
    name = "Wave4Fixture"
    copy_pfile_with_fresh_ids(FIXTURES[fixture], name)

    loaded = _load(name)
    try:
        _assert_fixture_data_survived(loaded)

        loaded.save(force=True)
        first = _snapshot_tree(name)
        _gone(loaded)

        reloaded = _load(name)
        try:
            _assert_fixture_data_survived(reloaded)
            reloaded.save(force=True)
            second = _snapshot_tree(name)
        finally:
            _gone(reloaded)

        _scrub_timestamps(first)
        _scrub_timestamps(second)
        assert first == second
        assert first["player.json"][PC_KEY]["repairs"] == ["wave4"]
    finally:
        _gone(loaded)

    assert discord.drain() == []


ITEM_KEY = "__class__/rom24.handler_item.Items"


@pytest.mark.parametrize("fixture", sorted(FIXTURES))
def test_fresh_ids_never_overwrite_a_fixture_object(booted_world, monkeypatch, fixture):
    """copy_pfile_with_fresh_ids gives each object file a fresh id. A fresh
    id can equal an old id whose file has not been renamed yet; that file
    must not be overwritten. Start the id counter just below the fixture's
    own ids, at several offsets, and every object must survive."""
    src = FIXTURES[fixture]
    inv = os.path.join(src, "inventory")
    want = []
    for fname in sorted(os.listdir(inv)):
        with open(os.path.join(inv, fname)) as fp:
            want.append(json.load(fp)[ITEM_KEY]["vnum"])
    with open(os.path.join(src, "player.json")) as fp:
        pc_id = json.load(fp)[PC_KEY]["instance_id"]
    lowest = min([pc_id] + [int(fname.split("-")[0]) for fname in os.listdir(inv)])
    for offset in range(1, 8):
        monkeypatch.setattr(instance, "max_instance_id", lowest - offset)
        name = "Idclash" + "abcdefg"[offset - 1]
        _, files = copy_pfile_with_fresh_ids(src, name)
        assert sorted(f["vnum"] for f in files.values()) == sorted(want), offset
        on_disk = []
        copied = os.path.join(handler_pc.pfile_dir(name), "inventory")
        for fname in os.listdir(copied):
            with open(os.path.join(copied, fname)) as fp:
                on_disk.append(json.load(fp)[ITEM_KEY]["vnum"])
        assert sorted(on_disk) == sorted(want), offset
