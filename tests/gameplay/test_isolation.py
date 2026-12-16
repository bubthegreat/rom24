"""Wave 2 Task 10 (carry-ins 8 and 11): one test's objects must not leak into the next.

The booted world is session-scoped, so every test shares the same rooms.
A mob, item or player a test makes and never extracts stays in its room
for every later test. That made results depend on test order: a leftover
cityguard in the school room made ``switch cityguard`` pick the wrong mob,
and leftover bags and swords changed what ``get`` found.

The repo-root conftest now snapshots every registered object id before
each test (``helpers.live_ids``) and, after the test's fixtures are torn
down, extracts every character and item that is new
(``helpers.extract_new_objects``). It uses the production extract path,
skips what the test already extracted, and never raises: an extract that
fails is logged and the object is removed from its holder and the
registries by hand.
"""
import logging

import pytest
from helpers import (
    _room,
    extract_new_objects,
    live_ids,
    make_pc,
    spawn_item,
    spawn_mob,
)

from rom24 import instance, merc

CITYGUARD = 3068
LONGSWORD = 3022
BAG = 3032  # a container


def _registered(oid):
    return (
        oid in instance.global_instances
        or oid in instance.characters
        or oid in instance.items
    )


def test_extract_new_objects_removes_everything_the_test_made(booted_world):
    room = _room(merc.ROOM_VNUM_SCHOOL)
    before = live_ids()
    pc = make_pc(name="Isolpc")
    carried = spawn_item(LONGSWORD, pc)
    mob = spawn_mob(CITYGUARD, room)
    bag = spawn_item(BAG, room)
    in_bag = spawn_item(LONGSWORD, bag)
    made = [pc.instance_id, carried.instance_id, mob.instance_id,
            bag.instance_id, in_bag.instance_id]

    removed = extract_new_objects(before)

    assert sorted(removed) == sorted(made)
    assert live_ids() == before
    for oid in made:
        assert not _registered(oid), oid
        assert oid not in room.inventory, oid
    assert pc.instance_id not in instance.players
    assert mob.instance_id not in instance.npcs


def test_extract_new_objects_leaves_older_objects_alone(booted_world):
    room = _room(merc.ROOM_VNUM_SCHOOL)
    older = spawn_mob(CITYGUARD, room)
    before = live_ids()
    newer = spawn_mob(CITYGUARD, room)

    assert extract_new_objects(before) == [newer.instance_id]

    assert older.instance_id in instance.characters
    assert older.instance_id in room.people
    assert not _registered(newer.instance_id)


def test_extract_new_objects_skips_what_the_test_already_extracted(booted_world):
    room = _room(merc.ROOM_VNUM_SCHOOL)
    before = live_ids()
    mob = spawn_mob(CITYGUARD, room)
    sword = spawn_item(LONGSWORD, room)
    mob.extract(True)
    sword.extract()

    assert extract_new_objects(before) == []


def test_a_renamed_live_pc_extracts_cleanly(booted_world, caplog):
    """Wave 3 task 3 item 9 fixed handler_pc.Pc.remove_from_char_list: it
    used to index instances_by_player by self.name at REMOVAL time, so a
    Pc renamed after registration (add_to_char_list, the real
    CON_READ_MOTD path) raised KeyError there, leaving the stale
    instance.characters entry behind for this harness's "removed by
    hand" fallback to clean up with a warning. The fix remembers the
    name the id was filed under, so this now extracts cleanly -- no
    stale entry, no warning."""
    room = _room(merc.ROOM_VNUM_SCHOOL)
    before = live_ids()
    pc = make_pc(name="Isolrename")
    pc.add_to_char_list()  # the real CON_READ_MOTD registration path
    pc.name = "Isolrenamed"

    with caplog.at_level(logging.WARNING):
        removed = extract_new_objects(before)

    assert removed == [pc.instance_id]
    assert not _registered(pc.instance_id)
    assert pc.instance_id not in instance.players
    assert pc.instance_id not in room.inventory
    assert pc.instance_id not in instance.instances_by_player.get("Isolrename", [])
    assert pc.instance_id not in instance.instances_by_player.get("Isolrenamed", [])
    assert "removing it by hand" not in caplog.text
    assert live_ids() == before


def test_a_pc_whose_extract_raises_is_removed_by_hand(booted_world, caplog):
    """Fix round 1, minor item 4: the item 9 rewrite of this file dropped
    the only test of the guard's fallback for a Living (not just an
    Items) whose extract fails. A broken Pc.extract must still be caught,
    logged, and removed from every registry _remove_by_hand touches --
    including instance.players, which the Items case never had to
    clean up."""
    room = _room(merc.ROOM_VNUM_SCHOOL)
    before = live_ids()
    pc = make_pc(name="Isolbroken")
    pc.add_to_char_list()  # the real CON_READ_MOTD registration path

    def broken_extract(fPull):
        raise RuntimeError("pc extract broke")

    pc.extract = broken_extract

    with caplog.at_level(logging.WARNING):
        removed = extract_new_objects(before)

    assert removed == [pc.instance_id]
    assert not _registered(pc.instance_id)
    assert pc.instance_id not in instance.players
    assert pc.instance_id not in room.inventory
    assert pc.instance_id not in instance.instances_by_player.get("Isolbroken", [])
    assert "pc extract broke" in caplog.text
    assert live_ids() == before


def test_an_object_whose_extract_raises_is_removed_by_hand(booted_world, caplog):
    room = _room(merc.ROOM_VNUM_SCHOOL)
    before = live_ids()
    sword = spawn_item(LONGSWORD, room)

    def broken_extract():
        raise RuntimeError("extract broke")

    sword.extract = broken_extract

    with caplog.at_level(logging.WARNING):
        assert extract_new_objects(before) == [sword.instance_id]

    assert not _registered(sword.instance_id)
    assert sword.instance_id not in room.inventory
    assert sword.instance_id not in instance.instances_by_item[LONGSWORD]
    assert "extract broke" in caplog.text


# --- the autouse guard itself, end to end ------------------------------------
# These two run in file order: the first leaves objects behind on purpose,
# the second checks the guard extracted them between the two tests.

_LEAKED = {}


def test_guard_part_1_a_test_leaves_objects_behind(booted_world):
    room = _room(merc.ROOM_VNUM_SCHOOL)
    pc = make_pc(name="Isolleaker")
    mob = spawn_mob(CITYGUARD, room)
    bag = spawn_item(BAG, room)
    sword = spawn_item(LONGSWORD, bag)
    _LEAKED.update(room=room, ids=[pc.instance_id, mob.instance_id,
                                   bag.instance_id, sword.instance_id])


def test_guard_part_2_the_leftovers_were_extracted(booted_world):
    if not _LEAKED:
        pytest.skip("runs after test_guard_part_1_a_test_leaves_objects_behind")
    room = _LEAKED["room"]
    for oid in _LEAKED["ids"]:
        assert not _registered(oid), oid
        assert oid not in room.inventory, oid


# --- Wave-4 backlog item 41: a salt for the per-test seed ---------------------
# The root conftest seeds the RNG for each test from its node id, so every
# test gets the same rolls in any order. A test that passes only on its own
# lucky rolls hides behind that. PYROM_TEST_SEED_SALT adds a salt to the
# seed, so a run with another salt gives every test other rolls.


def test_the_seed_is_the_salted_node_id(monkeypatch):
    import hashlib

    from helpers import seed_digest

    monkeypatch.delenv("PYROM_TEST_SEED_SALT", raising=False)
    assert seed_digest("a/b.py::t") == hashlib.sha256(b"a/b.py::t").digest()
    monkeypatch.setenv("PYROM_TEST_SEED_SALT", "x")
    assert seed_digest("a/b.py::t") == hashlib.sha256(b"xa/b.py::t").digest()


def _stock_first_draw(seed):
    """The first glibc random() after srandom(seed). It reseeds the stock
    generator; the root conftest seeds it again before the next test."""
    from rom24 import stock_rng

    stock_rng.srandom(seed)
    return stock_rng.random()


def test_seed_rng_uses_the_salt(monkeypatch):
    """helpers.seed_rng is the body of the root conftest's _seed_rng. With
    a salt set, the game's RNGs draw what the salted digest gives, which
    is not what the bare node id gives: the stock generator (every game
    roll, wave 4 Task 7) from the digest's first 8 bytes cut to 32 bits,
    and the module-level random from all 8."""
    import hashlib
    import random

    from helpers import seed_rng

    from rom24 import stock_rng

    def seed_of(text):
        return int.from_bytes(hashlib.sha256(text.encode("utf-8")).digest()[:8], "big")

    def first_draw(text):
        return random.Random(seed_of(text)).random()

    monkeypatch.setenv("PYROM_TEST_SEED_SALT", "x")
    seed_rng("a/b.py::t")
    stock_draw = stock_rng.random()
    assert random.random() == first_draw("xa/b.py::t")
    assert first_draw("xa/b.py::t") != first_draw("a/b.py::t")
    salted = seed_of("xa/b.py::t") & 0xFFFFFFFF
    assert stock_draw == _stock_first_draw(salted)
    assert stock_draw != _stock_first_draw(seed_of("a/b.py::t") & 0xFFFFFFFF)


def test_the_rng_is_seeded_from_the_seed_digest(request):
    """The autouse _seed_rng fixture seeds the game's RNGs from
    seed_digest, with whatever salt this run has: the stock generator and
    the module-level random."""
    import random

    from helpers import seed_digest

    from rom24 import stock_rng

    stock_draw = stock_rng.random()
    digest = seed_digest(request.node.nodeid)
    seed = int.from_bytes(digest[:8], "big")
    expected = random.Random(seed).random()
    assert random.random() == expected
    assert stock_draw == _stock_first_draw(seed & 0xFFFFFFFF)
