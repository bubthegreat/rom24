"""Equipment and extract integrity match stock ROM 2.4b6.

Stock keeps a worn object in ch->carrying with wear_loc != WEAR_NONE: one
list, no duplicates. The port's matching model: a worn item is in
``ch.inventory`` exactly once, and its worn state lives in the slot mapping
(``ch.equipped``) and ``item.equipped_to``. Unequipping only clears the slot.

Stock references: handler.c equip_char, unequip_char, obj_from_char,
extract_char, extract_obj, get_obj_carry, get_obj_type; act_info.c
show_list_to_char; act_obj.c do_wear; act_comm.c nuke_pets; act_wiz.c
do_mstat; db.c number_fuzzy.
"""
import json
import os
from types import SimpleNamespace

import pytest

from helpers import _room, make_pc, pin_bits, pin_range, run, spawn_item, spawn_mob
from rom24 import (
    db,
    fight,
    game_utils,
    handler_ch,
    handler_pc,
    instance,
    merc,
    object_creator,
    settings,
    update,
)
from rom24.flags import ActFlag, AffectFlag, ExtraFlag, RoomFlag

SWORD = merc.OBJ_VNUM_SCHOOL_SWORD
VEST = merc.OBJ_VNUM_SCHOOL_VEST
SHIELD = merc.OBJ_VNUM_SCHOOL_SHIELD
RING = 3043  # a ring fits either finger


@pytest.fixture
def player_dir(tmp_path, monkeypatch):
    """Save/quit tests write pfiles to tmp_path, never src/data/players."""
    monkeypatch.setattr(settings, "PLAYER_DIR", str(tmp_path))
    return tmp_path


def _geared_pc(name, room_vnum=3001):
    pc = make_pc(name=name, room_vnum=room_vnum, level=20)
    items = [spawn_item(vnum, pc) for vnum in (SWORD, VEST, SHIELD)]
    for item in items:
        run(pc, "wear %s" % item.name.split()[0])
    return pc, items


def _gone(pc):
    if pc.instance_id in instance.characters:
        pc.extract(True)


# --- extract / quit -------------------------------------------------------------


def test_extracting_a_geared_pc_extracts_each_item_once(booted_world, discord):
    pc, items = _geared_pc("Eqextracter")
    assert {i.instance_id for i in items} <= set(pc.equipped.values())

    pc.extract(True)

    for item in items:
        assert item.instance_id not in instance.items
        assert item.instance_id not in instance.instances_by_item.get(item.vnum, [])
    assert pc.instance_id not in instance.characters
    assert discord.drain() == []


def test_quit_with_gear_succeeds_and_saves_the_gear(booted_world, player_dir, discord):
    pc, items = _geared_pc("Eqquitter")
    worn = {slot: i for slot, i in pc.equipped.items() if i}

    out = run(pc, "quit")

    assert "Alas, all good things must come to an end." in out
    assert pc.instance_id not in instance.characters
    for item in items:
        assert item.instance_id not in instance.items
    pdir = player_dir / "e" / "Eqquitter"
    with open(pdir / "player.json") as fp:
        saved = json.load(fp)["__class__/rom24.handler_pc.Pc"]
    inventory = saved["inventory"]
    assert sorted(inventory) == sorted(i.instance_id for i in items)
    slots = dict(saved["slots"]["__class__/rom24.equipment.Equipped"]["equipped"]["__type__/OrderedDict"])
    assert {s: i for s, i in slots.items() if i} == worn
    for item in items:
        assert (pdir / "inventory" / ("%d-item.json" % item.instance_id)).is_file()
    assert discord.drain() == []


def test_quitting_player_with_a_pet_extracts_the_pet(booted_world, player_dir, discord):
    pc = make_pc(name="Eqpetowner", room_vnum=3001, level=20)
    pet = spawn_mob(3062, pc.in_room)  # a fido
    pet.act |= ActFlag.PET
    pet.affected_by |= AffectFlag.CHARM
    handler_ch.add_follower(pet, pc)
    pet.leader = pc.instance_id
    pc.pet = pet.instance_id

    run(pc, "quit")

    assert pet.instance_id not in instance.characters
    assert pet.instance_id not in _room(3001).people
    assert discord.drain() == []


def test_nuke_pets_resolves_the_pet_id(booted_world, discord):
    pc = make_pc(name="Eqnuker", room_vnum=3001, level=20)
    pet = spawn_mob(3062, pc.in_room)
    pet.act |= ActFlag.PET
    handler_ch.add_follower(pet, pc)
    pc.pet = pet.instance_id
    try:
        handler_ch.nuke_pets(pc)

        assert pc.pet is None
        assert pet.instance_id not in instance.characters
        assert discord.drain() == []
    finally:
        _gone(pet)
        _gone(pc)


def _give_pet(pc, pet=None):
    """Stock char_to_room prepends, so a new pet sorts before everyone already
    in the room. Pass a ``pet`` spawned before its owner arrived to have it
    sort after the owner instead."""
    if pet is None:
        pet = spawn_mob(3062, pc.in_room)  # a fido
    pet.act |= ActFlag.PET
    pet.affected_by |= AffectFlag.CHARM
    handler_ch.add_follower(pet, pc)
    pet.leader = pc.instance_id
    pc.pet = pet.instance_id
    return pet


def _death_room(pc):
    """Stock extract_char(ch, FALSE): get_room_index(clan_table[ch->clan].hall)."""
    return instance.rooms[instance.instances_by_room[pc.clan.hall][0]]


def test_pet_owner_killed_respawns_in_the_death_room_without_the_pet(
    booted_world, player_dir, discord
):
    """Stock raw_kill leaves the victim in its room for extract_char, which
    nukes the pet before char_from_room."""
    pc = make_pc(name="Eqpetdier", room_vnum=3001, level=20)
    pet = _give_pet(pc)
    try:
        fight.raw_kill(pc)

        assert pc.clan.hall == merc.ROOM_VNUM_ALTAR
        assert pc.in_room is _death_room(pc)
        assert pc.instance_id in pc.in_room.people
        assert pc.instance_id not in _room(3001).people
        assert pc.instance_id in instance.characters
        assert pet.instance_id not in instance.characters
        assert pc.pet is None
        assert discord.drain() == []
    finally:
        _gone(pet)
        _gone(pc)


def test_purging_a_player_with_a_pet(booted_world, player_dir, discord):
    imm = make_pc(name="Eqpurger", room_vnum=3001, level=merc.MAX_LEVEL)
    victim = make_pc(name="Eqpurgee", room_vnum=3001, level=10)
    pet = _give_pet(victim)
    try:
        run(imm, "purge eqpurgee")

        assert victim.instance_id not in instance.characters
        assert pet.instance_id not in instance.characters
        assert victim.instance_id not in _room(3001).people
        assert pet.instance_id not in _room(3001).people
        assert discord.drain() == []
    finally:
        for ch in (pet, victim, imm):
            _gone(ch)


def _restore_characters(monkeypatch, *chars):
    """Undo a stand-in character list, then drop anything extracted under it."""
    monkeypatch.undo()
    for ch in chars:
        if ch.instance_id in instance.global_instances:
            _gone(ch)
        else:
            instance.characters.pop(ch.instance_id, None)


def test_char_update_survives_a_pet_owner_dying_mid_tick(
    booted_world, player_dir, monkeypatch, discord
):
    pc = make_pc(name="Eqtickdier", room_vnum=3001, level=20)
    pet = _give_pet(pc)
    pc.position, pc.hit = merc.POS_MORTAL, -10  # the tick's damage(ch, ch, 1) kills
    monkeypatch.setattr(update, "hit_gain", lambda ch: 0)
    monkeypatch.setattr(update, "save_number", 0)
    monkeypatch.setattr(
        instance, "characters", {pc.instance_id: pc, pet.instance_id: pet}
    )
    try:
        update.char_update()

        assert pc.in_room is _death_room(pc)
        assert pet.instance_id not in instance.characters
        assert discord.drain() == []
    finally:
        _restore_characters(monkeypatch, pet, pc)


def test_aggr_update_survives_a_pet_owner_killed_mid_loop(
    booted_world, player_dir, monkeypatch, discord
):
    empty = next(
        room.vnum for room in instance.rooms.values()
        if 3000 <= room.vnum < 3100
        and not room.people
        and not room.room_flags & RoomFlag.SAFE
    )
    # Newest-first people list: arrive in the reverse of the wanted order,
    # so the pet sorts after the brute.
    pet = spawn_mob(3062, _room(empty))
    brute = spawn_mob(3062, _room(empty), level=30)
    brute.act |= ActFlag.AGGRESSIVE
    brute.act &= ~ActFlag.WIMPY
    brute.affected_by |= AffectFlag.INFRARED  # sees in the dark too
    pc = make_pc(name="Eqaggrvictim", room_vnum=empty, level=20)
    _give_pet(pc, pet)
    assert list(pc.in_room.people) == [pc.instance_id, brute.instance_id, pet.instance_id]
    monkeypatch.setattr(pc.in_area, "empty", False)
    pin_range(monkeypatch, lambda a, b: b)
    pin_bits(monkeypatch, lambda width: (1 << width) - 1)  # always attack: number_bits(1) != 0 (update.c 1037)
    monkeypatch.setattr(fight, "multi_hit", lambda ch, victim, dt: fight.raw_kill(victim))
    monkeypatch.setattr(
        instance, "characters", {c.instance_id: c for c in (pc, brute, pet)}
    )
    try:
        update.aggr_update()

        assert pc.in_room is _death_room(pc)
        assert pet.instance_id not in instance.characters
        assert discord.drain() == []
    finally:
        _restore_characters(monkeypatch, pet, brute, pc)


# --- one inventory entry per worn item -------------------------------------------


def test_remove_leaves_exactly_one_inventory_entry(booted_world, discord):
    pc = make_pc(name="Eqremover", room_vnum=3001, level=20)
    sword = spawn_item(SWORD, pc)
    try:
        run(pc, "wield sword")
        assert pc.equipped["main_hand"] == sword.instance_id

        run(pc, "remove sword")

        assert pc.equipped["main_hand"] is None
        assert pc.inventory.count(sword.instance_id) == 1
        assert discord.drain() == []
    finally:
        _gone(pc)


def test_wear_remove_cycles_leave_no_duplicates(booted_world, discord):
    pc = make_pc(name="Eqcycler", room_vnum=3001, level=20)
    vest = spawn_item(VEST, pc)
    try:
        for _ in range(3):
            run(pc, "wear vest")
            assert pc.equipped["body"] == vest.instance_id
            run(pc, "remove vest")
            assert pc.equipped["body"] is None
        assert pc.inventory == [vest.instance_id]
        assert discord.drain() == []
    finally:
        _gone(pc)


def test_wearing_a_third_ring_replaces_the_left_finger_first(booted_world, discord):
    """Task 10 carry-in 1: stock act_obj.c wear_obj tries WEAR_FINGER_L
    before WEAR_FINGER_R (remove_obj(L, fReplace) is attempted first, and
    with fReplace it always frees L). Living.equip's replace branch built
    its candidate slot from a plain Python `set` intersection, whose
    iteration order is not L-then-R, so which ring got bumped was
    arbitrary. A third ring must replace the LEFT ring, leaving the right
    one untouched."""
    pc = make_pc(name="Eqthirdring", room_vnum=3001, level=20)
    ring1 = spawn_item(RING, pc)
    ring2 = spawn_item(RING, pc)
    ring3 = spawn_item(RING, pc)
    try:
        # Set up the starting state directly (a known slot each), since the
        # *first* ring's slot pick (both fingers free) is a separate,
        # already-unordered-set codepath this carry-in does not cover.
        pc.equip(ring1, to_loc="left_finger")
        pc.equip(ring2, to_loc="right_finger")
        assert pc.equipped["left_finger"] == ring1.instance_id
        assert pc.equipped["right_finger"] == ring2.instance_id

        run(pc, "wear ring")

        assert pc.equipped["left_finger"] == ring3.instance_id, (
            "the third ring should have replaced the LEFT ring"
        )
        assert pc.equipped["right_finger"] == ring2.instance_id, (
            "the right ring should not have been touched"
        )
        assert discord.drain() == []
    finally:
        _gone(pc)


# Fix round 1, item 1: the integration test above now passes every time
# (the fix routes the pick through an ordered list), but proving the OLD
# code was wrong needs a hash seed sweep: Python randomizes `str` hashing
# per process by default, so a `set`'s iteration order for
# {"left_finger", "right_finger"} varies run to run, and a single
# in-process assertion cannot show that. Each seed below is its own
# subprocess (PYTHONHASHSEED can only be set before the interpreter
# starts).
_SEED_PICK_SNIPPET = """
from rom24 import equipment
e = equipment.Equipped()
equips_to = {"left_finger", "right_finger"}
# OLD (pre-fix, in-memory reverted) pick: a plain Python `set`.
old_overlap = equips_to & {k for k in e._equipped.keys()}
old_pick = [k for k in old_overlap][0]
# NEW (fixed) pick: an ordered list comprehension over the OrderedDict.
new_overlap = [slot for slot in e._equipped.keys() if slot in equips_to]
new_pick = new_overlap[0]
print("%s %s" % (old_pick, new_pick))
"""


def test_old_unordered_pick_is_hash_seed_dependent_new_pick_is_not(booted_world):
    """Fix round 1, item 1: sweep >= 10 distinct PYTHONHASHSEED values.
    The OLD (set-based) slot pick must disagree with itself across seeds
    (sometimes left_finger, sometimes right_finger -- the "passes about
    50% of the time" the review found), while the FIXED (ordered-list)
    pick must return left_finger on every single one, regardless of
    seed."""
    import os
    import subprocess
    import sys

    old_picks = set()
    new_picks = set()
    for seed in range(10):
        env = dict(os.environ, PYTHONHASHSEED=str(seed))
        result = subprocess.run(
            [sys.executable, "-c", _SEED_PICK_SNIPPET],
            env=env,
            capture_output=True,
            text=True,
            cwd=os.path.dirname(os.path.dirname(os.path.dirname(__file__))) or ".",
            check=True,
        )
        old_pick, new_pick = result.stdout.strip().split()
        old_picks.add(old_pick)
        new_picks.add(new_pick)

    assert old_picks == {"left_finger", "right_finger"}, (
        "expected the old unordered pick to disagree with itself across "
        "hash seeds (proving it was never reliable), got %r" % old_picks
    )
    assert new_picks == {"left_finger"}, (
        "the fixed, ordered pick must return left_finger on every seed, got %r"
        % new_picks
    )


# Fix round 1, item 2: Living.equip's NON-replace (free-slot) branch has
# the same unordered-`set` problem as the replace branch (item 1), via
# `item.equips_to & self.slots.available` (Equipped.available is itself
# a `set` comprehension).
_FREE_SLOT_SNIPPET = """
from rom24 import equipment
e = equipment.Equipped()
equips_to = {"left_finger", "right_finger"}
# OLD (pre-fix, in-memory reverted) pick.
old_overlap = equips_to & e.available
old_pick = [k for k in old_overlap][0]
# NEW (fixed) pick: ordered, filtered by availability.
new_overlap = [
    slot for slot in e._equipped.keys()
    if slot in equips_to and not e._equipped[slot]
]
new_pick = new_overlap[0]
print("%s %s" % (old_pick, new_pick))
"""


def test_old_unordered_free_slot_pick_is_hash_seed_dependent_new_pick_is_not(
    booted_world,
):
    """Fix round 1, item 2: same hash-seed sweep as item 1, for the
    non-replace (free-slot) branch's candidate pick."""
    import os
    import subprocess
    import sys

    old_picks = set()
    new_picks = set()
    for seed in range(10):
        env = dict(os.environ, PYTHONHASHSEED=str(seed))
        result = subprocess.run(
            [sys.executable, "-c", _FREE_SLOT_SNIPPET],
            env=env,
            capture_output=True,
            text=True,
            cwd=os.path.dirname(os.path.dirname(os.path.dirname(__file__))) or ".",
            check=True,
        )
        old_pick, new_pick = result.stdout.strip().split()
        old_picks.add(old_pick)
        new_picks.add(new_pick)

    assert old_picks == {"left_finger", "right_finger"}, (
        "expected the old unordered free-slot pick to disagree with "
        "itself across hash seeds, got %r" % old_picks
    )
    assert new_picks == {"left_finger"}, (
        "the fixed, ordered free-slot pick must return left_finger on "
        "every seed, got %r" % new_picks
    )


def test_wearing_first_ring_with_both_fingers_free_uses_left_finger(
    booted_world, discord
):
    """Fix round 1, item 2: stock wear_obj's CAN_WEAR(ITEM_WEAR_FINGER)
    branch checks WEAR_FINGER_L before WEAR_FINGER_R; with both empty,
    the ring must land in the LEFT finger, not whichever the unordered
    set iteration happened to yield."""
    pc = make_pc(name="Eqfirstring", room_vnum=3001, level=20)
    ring = spawn_item(RING, pc)
    try:
        run(pc, "wear ring")

        assert pc.equipped["left_finger"] == ring.instance_id, (
            "the first ring (both fingers free) should land in left_finger"
        )
        assert pc.equipped["right_finger"] is None
        assert discord.drain() == []
    finally:
        _gone(pc)


def test_replace_tries_the_right_finger_when_the_left_is_noremove(
    booted_world, discord
):
    """Fix round 1, item 3: stock wear_obj's full condition is
    `get_eq_char(L) != NULL && get_eq_char(R) != NULL &&
    !remove_obj(ch, L, fReplace) && !remove_obj(ch, R, fReplace)` -- if
    removing L fails (eg. NOREMOVE), it falls through and tries R next,
    only aborting if BOTH fail. The port's replace branch aborted after
    the first (left) slot's removal failed, never trying the right."""
    pc = make_pc(name="Eqnoremoveleft", room_vnum=3001, level=20)
    ring_left = spawn_item(RING, pc)
    ring_left.extra_flags |= ExtraFlag.NO_REMOVE
    ring_right = spawn_item(RING, pc)
    ring3 = spawn_item(RING, pc)
    try:
        pc.equip(ring_left, to_loc="left_finger")
        pc.equip(ring_right, to_loc="right_finger")
        assert pc.equipped["left_finger"] == ring_left.instance_id
        assert pc.equipped["right_finger"] == ring_right.instance_id

        out = run(pc, "wear ring")

        assert "can't remove" in out.lower(), (
            "expected the stock NOREMOVE message for the left ring: %r" % out
        )
        assert pc.equipped["left_finger"] == ring_left.instance_id, (
            "the NOREMOVE left ring must stay put"
        )
        assert pc.equipped["right_finger"] == ring3.instance_id, (
            "the third ring should have replaced the (removable) right ring"
        )
        assert discord.drain() == []
    finally:
        ring_left.extra_flags &= ~ExtraFlag.NO_REMOVE
        _gone(pc)


def test_replace_aborts_when_both_slots_are_noremove(booted_world, discord):
    """Fix round 1, item 3: when BOTH slots refuse removal, stock
    aborts (no wear at all) after trying both, each with its own
    message."""
    pc = make_pc(name="Eqnoremoveboth", room_vnum=3001, level=20)
    ring_left = spawn_item(RING, pc)
    ring_left.extra_flags |= ExtraFlag.NO_REMOVE
    ring_right = spawn_item(RING, pc)
    ring_right.extra_flags |= ExtraFlag.NO_REMOVE
    ring3 = spawn_item(RING, pc)
    try:
        pc.equip(ring_left, to_loc="left_finger")
        pc.equip(ring_right, to_loc="right_finger")

        out = run(pc, "wear ring")

        assert out.lower().count("can't remove") == 2, (
            "expected a NOREMOVE message for each of the two tried slots: %r" % out
        )
        assert pc.equipped["left_finger"] == ring_left.instance_id
        assert pc.equipped["right_finger"] == ring_right.instance_id
        assert ring3.instance_id not in pc.equipped.values()
        assert discord.drain() == []
    finally:
        ring_left.extra_flags &= ~ExtraFlag.NO_REMOVE
        ring_right.extra_flags &= ~ExtraFlag.NO_REMOVE
        _gone(pc)


def test_collar_wear_message_matches_stock_neck_text(booted_world, discord):
    """Fix round 1, item 4: stock act_obj.c's WEAR_NECK_1 and WEAR_NECK_2
    use identical "$n wears $p around $s neck." / "You wear $p around
    your neck." text (act_obj.c ~1438-1447). The port's second neck slot
    ("collar") said "around your/$s collar" instead."""
    pc = make_pc(name="Collarwearer", room_vnum=3001, level=20)
    item = spawn_item(RING, pc)
    bystander = make_pc(name="Collarwitness", room_vnum=3001)
    try:
        pc.verbose_wear_strings(item, "collar")

        char_out = "".join(pc.captured)
        room_out = "".join(bystander.captured)
        assert "around your neck" in char_out, char_out
        assert "collar" not in char_out
        assert "neck" in room_out, room_out
        assert "collar" not in room_out
        assert discord.drain() == []
    finally:
        _gone(pc)
        _gone(bystander)


def test_wear_all_skips_items_already_worn(booted_world, discord):
    """Stock do_wear 'all' wears only obj->wear_loc == WEAR_NONE objects."""
    pc = make_pc(name="Eqringer", room_vnum=3001, level=20)
    ring = spawn_item(RING, pc)
    try:
        run(pc, "wear all")
        run(pc, "wear all")

        worn = [slot for slot, i in pc.equipped.items() if i == ring.instance_id]
        assert len(worn) == 1
        assert discord.drain() == []
    finally:
        _gone(pc)


def test_a_worn_item_is_not_found_as_carried(booted_world, discord):
    """Stock get_obj_carry skips worn objects, so 'wear' cannot re-wear one."""
    pc = make_pc(name="Eqrewearer", room_vnum=3001, level=20)
    ring = spawn_item(RING, pc)
    try:
        run(pc, "wear ring")

        out = run(pc, "wear ring")

        assert "You do not have that item." in out
        assert list(pc.equipped.values()).count(ring.instance_id) == 1
        assert discord.drain() == []
    finally:
        _gone(pc)


def test_inventory_lists_only_unworn_items(booted_world, discord):
    """Stock show_list_to_char shows only obj->wear_loc == WEAR_NONE objects."""
    pc = make_pc(name="Eqlister", room_vnum=3001, level=20)
    sword = spawn_item(SWORD, pc)
    vest = spawn_item(VEST, pc)
    try:
        run(pc, "wear vest")

        inv = run(pc, "inventory")
        eq = run(pc, "equipment")

        assert sword.short_descr in inv
        assert vest.short_descr not in inv
        assert vest.short_descr in eq
        assert discord.drain() == []
    finally:
        _gone(pc)


def test_taking_a_worn_item_from_its_wearer_unequips_it(booted_world, discord):
    """Stock obj_from_char calls unequip_char on a worn object."""
    pc = make_pc(name="Eqtaker", room_vnum=3001, level=20)
    sword = spawn_item(SWORD, pc)
    try:
        run(pc, "wield sword")

        pc.get(sword)

        assert pc.equipped["main_hand"] is None
        assert sword.instance_id not in pc.inventory
        assert sword.environment is None
        sword.extract()
        assert discord.drain() == []
    finally:
        _gone(pc)


def test_old_pfile_with_a_duplicate_loads_without_it(booted_world, player_dir, discord):
    pc = make_pc(name="Eqdupeload", room_vnum=3001, level=20)
    sword = spawn_item(SWORD, pc)
    run(pc, "wield sword")
    pc.save(force=True)
    pc.extract(True)
    pfile = player_dir / "e" / "Eqdupeload" / "player.json"
    with open(pfile) as fp:
        raw = json.load(fp)
    # What the old raw_unequip produced: the worn id appended a second time.
    raw["__class__/rom24.handler_pc.Pc"]["inventory"] += [sword.instance_id]
    with open(pfile, "w") as fp:
        json.dump(raw, fp)

    loaded = handler_pc.Pc.load("Eqdupeload")
    try:
        _room(3001).put(loaded)  # as nanny does after the load
        assert loaded.inventory == [sword.instance_id]
        assert loaded.equipped["main_hand"] == sword.instance_id
        assert instance.items[sword.instance_id].equipped_to == "main_hand"
        loaded.extract(True)
        assert sword.instance_id not in instance.items
        assert discord.drain() == []
    finally:
        _gone(loaded)


def test_old_pfile_with_a_slot_missing_from_inventory_carries_it(
    booted_world, player_dir, discord
):
    """The old drop/put/sell-a-worn-item bug saved a slot for an item no
    longer in the inventory. Stock wears only what it carries, so the
    worn item is carried again on load, once, and extract frees it."""
    pc = make_pc(name="Eqslotload", room_vnum=3001, level=20)
    sword = spawn_item(SWORD, pc)
    run(pc, "wield sword")
    pc.save(force=True)
    weight, number = pc.carry_weight, pc.carry_number
    pc.extract(True)
    pdir = player_dir / "e" / "Eqslotload"
    with open(pdir / "player.json") as fp:
        raw = json.load(fp)
    raw["__class__/rom24.handler_pc.Pc"]["inventory"] = []
    raw["__class__/rom24.handler_pc.Pc"]["carry_weight"] = 0
    raw["__class__/rom24.handler_pc.Pc"]["carry_number"] = 0
    with open(pdir / "player.json", "w") as fp:
        json.dump(raw, fp)
    # The item was dropped while worn: its file says it lies in a room.
    item_file = pdir / "inventory" / ("%d-item.json" % sword.instance_id)
    with open(item_file) as fp:
        iraw = json.load(fp)
    iraw["__class__/rom24.handler_item.Items"]["_environment"] = _room(3001).instance_id
    with open(item_file, "w") as fp:
        json.dump(iraw, fp)

    loaded = handler_pc.Pc.load("Eqslotload")
    try:
        _room(3001).put(loaded)  # as nanny does after the load
        worn = instance.items[sword.instance_id]
        assert loaded.inventory == [sword.instance_id]
        assert loaded.equipped["main_hand"] == sword.instance_id
        assert worn.environment is loaded
        assert worn.equipped_to == "main_hand"
        assert sword.instance_id not in _room(3001).items
        assert (loaded.carry_weight, loaded.carry_number) == (weight, number)
        loaded.extract(True)
        assert sword.instance_id not in instance.items
        assert discord.drain() == []
    finally:
        _gone(loaded)
        if sword.instance_id in instance.items:
            instance.items[sword.instance_id].extract()


@pytest.mark.parametrize("npc", [True, False])
def test_make_corpse_takes_each_worn_and_carried_item_once(booted_world, discord, npc):
    room = _room(3005)
    if npc:
        victim = spawn_mob(3062, room)
    else:
        victim = make_pc(name="Eqcorpser", room_vnum=3005, level=20)
    worn = [spawn_item(vnum, victim) for vnum in (SWORD, VEST, SHIELD)]
    worn[1].extra_flags |= ExtraFlag.NO_REMOVE  # obj_from_char unequips it all the same
    for item, slot in zip(worn, ("main_hand", "body", "off_hand")):
        victim.equip(item, to_loc=slot)
    carried = [spawn_item(3032, victim), spawn_item(RING, victim)]
    assert {s: i for s, i in victim.equipped.items() if i} == {
        "main_hand": worn[0].instance_id,
        "body": worn[1].instance_id,
        "off_hand": worn[2].instance_id,
    }
    try:
        fight.make_corpse(victim)

        corpse = instance.items[room.items[0]]
        assert corpse.item_type in (merc.ITEM_CORPSE_NPC, merc.ITEM_CORPSE_PC)
        ids = [i.instance_id for i in worn + carried]
        assert sorted(corpse.inventory) == sorted(ids)
        assert victim.inventory == []
        assert not any(victim.equipped.values())
        for item in worn + carried:
            assert item.environment is corpse
        assert discord.drain() == []
    finally:
        _gone(victim)
        if room.items and instance.items[room.items[0]].item_type in (
            merc.ITEM_CORPSE_NPC, merc.ITEM_CORPSE_PC
        ):
            instance.items[room.items[0]].extract()


# --- Items.extract ----------------------------------------------------------------


def test_extracting_a_container_with_no_environment_extracts_its_contents(booted_world, discord):
    bag = object_creator.create_item(instance.item_templates[3032], 0)
    assert bag.environment is None
    inner = spawn_item(3032, bag)
    nested = spawn_item(SWORD, inner)
    loose = spawn_item(SWORD, bag)

    bag.extract()

    for item in (bag, inner, nested, loose):
        assert item.instance_id not in instance.items
        assert item.instance_id not in instance.instances_by_item.get(item.vnum, [])
    assert discord.drain() == []


# --- mstat, p_reset, number_fuzzy ---------------------------------------------------


def _unused_mob_vnum():
    return next(
        vnum for vnum, tpl in instance.npc_templates.items()
        if not instance.instances_by_npc.get(vnum) and not tpl.pShop
    )


def _unused_item_vnum(item_type=None):
    return next(
        vnum for vnum, tpl in instance.item_templates.items()
        if not instance.instances_by_item.get(vnum)
        and (item_type is None or tpl.item_type == item_type)
    )


def test_mstat_count_is_the_live_vnum_count(booted_world, discord):
    imm = make_pc(name="Eqstatter", room_vnum=3001, level=merc.MAX_LEVEL)
    vnum = _unused_mob_vnum()
    mobs = [spawn_mob(vnum, imm.in_room) for _ in range(2)]
    try:
        out = run(imm, "mstat %s" % mobs[0].name.split()[0])

        assert "Count: 2 " in out
        assert discord.drain() == []
    finally:
        for mob in mobs:
            _gone(mob)
        _gone(imm)


def test_p_reset_fills_the_newest_container(booted_world, discord):
    """Stock get_obj_type returns the head of object_list: the newest copy."""
    box_vnum = _unused_item_vnum(merc.ITEM_CONTAINER)
    older = spawn_item(box_vnum, _room(3014))
    newer = spawn_item(box_vnum, _room(3014))
    item_vnum = _unused_item_vnum()
    area = SimpleNamespace(
        reset_list=[SimpleNamespace(command="P", arg1=item_vnum, arg2=-1, arg3=box_vnum, arg4=1)],
        player_count=0,
    )
    try:
        db.reset_area(area)

        assert older.inventory == []
        assert [instance.items[i].vnum for i in newer.inventory] == [item_vnum]
        assert discord.drain() == []
    finally:
        older.extract()
        newer.extract()


@pytest.mark.parametrize("bits, number, expected", [
    (0, 10, 9),
    (1, 10, 10),
    (2, 10, 10),
    (3, 10, 11),
    (0, 1, 1),   # UMAX(1, number)
    (0, 0, 1),
    (1, -5, 1),
])
def test_number_fuzzy_follows_stock_number_bits_2(monkeypatch, bits, number, expected):
    widths = []

    def number_bits(width):
        widths.append(width)
        return bits

    pin_bits(monkeypatch, number_bits)

    assert game_utils.number_fuzzy(number) == expected
    assert widths == [2]
