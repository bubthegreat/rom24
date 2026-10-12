"""Parity wave 4 Task 3: one-time pfile repairs on load (backlog items 23,
35 and 36; wave-3 item 20; owner ruling 2026-10-12, "Saved data, repaired
once on load").

Each repair runs once, the first time an older pfile loads, keyed by a new
"repairs": ["wave4"] marker (the same pattern as "list_order", Task 2). A
pfile already carrying "wave4" in that list is left alone. See
Pc.__init__ (_repair_wave4) and pet_persist.repair_old_pet.
"""
import json
import os
import shutil

from helpers import _room, make_pc

from rom24 import bit, game_utils, handler_pc, instance, merc, object_creator, settings, tables

PC_KEY = "__class__/rom24.handler_pc.Pc"
FIXTURE_DIR = os.path.join(os.path.dirname(__file__), "fixtures", "master_pfile")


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

    # A pet whose AC differs for a real reason (an armor spell, here) keeps
    # its own AC; only the stale-index-bug value is replaced.
    spelled_armor = [a - 20 for a in template.armor]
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


# --- Review Focus 1: a master-format pfile round-trips stably ---------------


def test_master_pfile_round_trips_twice_stably(booted_world, discord):
    """The fixture at tests/gameplay/fixtures/master_pfile/ is a real pfile
    tree, written by master's own save code (see its README.md), copied
    fresh into this test's redirected PLAYER_DIR (the root conftest's
    `_no_repo_writes` points settings.PLAYER_DIR at a tmp_path for every
    test). It has never had the wave4 repairs, so the first load runs
    them; the second load must find nothing left to do, and both saves
    must agree field for field, apart from timestamps."""
    name = "Wave4Fixture"
    dest = handler_pc.pfile_dir(name)
    shutil.copytree(FIXTURE_DIR, dest, ignore=shutil.ignore_patterns("README.md"))

    loaded = _load(name)
    try:
        loaded.save(force=True)
        first = _read_pfile(name)
        _gone(loaded)

        reloaded = _load(name)
        try:
            reloaded.save(force=True)
            second = _read_pfile(name)
        finally:
            _gone(reloaded)

        _scrub_timestamps(first)
        _scrub_timestamps(second)
        assert first == second
        assert first["repairs"] == ["wave4"]
    finally:
        _gone(loaded)

    assert discord.drain() == []
