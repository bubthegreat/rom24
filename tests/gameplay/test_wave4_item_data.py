"""Parity wave 4 Task 5: item data parity (backlog items 5 and 21).

Item 5 (merc.h IS_WEAPON_STAT; handler.c affect_to_obj 1137-1140 and
affect_remove_obj 1218-1221): stock keeps a weapon's flags in one place,
obj->value[4]. So does the port: item.weapon_flags is a view of it.

Item 21 (save.c fwrite_obj 433-467; fread_obj 1375): stock writes Name,
ShD, Desc, ExtF, WeaF, Ityp, Wt, Lev and Val only when they differ from
the object's index. fread_obj starts from create_object, so a field that
was not written comes from the index as it is at load. The port's pfile
keys for these are name, short_descr, description, item_type, weight,
level and value; ExtF and WeaF are extra_flags and wear_flags.

Item 21 also covers extra descriptions. fwrite_obj writes only the
object's own obj->extra_descr (save.c 520-524), and look reads the
index's list live (act_info.c 1121 and 1130, 1153 and 1161).
"""

import json
import logging
import os
import pathlib

import pytest

from helpers import make_pc, run, spawn_item

from rom24 import flags, handler_game, handler_pc, instance, merc, object_creator, world_classes
from rom24.flags import ExtraFlag, WeaponFlag, WearFlag

LONG_SWORD = 3022
SUB_SWORD = 3702  # its index has one extra description, "sword"
LANTERN = 3031
BAG = 3032
# Every pfile key that holds one of stock's index-optional fields.
INDEX_KEYS = (
    "name",
    "short_descr",
    "description",
    "extra_flags",
    "wear_flags",
    "item_type",
    "weight",
    "level",
    "value",
)


def _item_path(name, item_id):
    return os.path.join(handler_pc.pfile_dir(name), "inventory", "%d-item.json" % item_id)


def _item_fields(name, item_id):
    with open(_item_path(name, item_id)) as fp:
        return json.load(fp)


def _eds(item):
    return [(ed.keyword, ed.description) for ed in item.extra_descr]


def _first_index(pick):
    for vnum in sorted(instance.item_templates):
        if pick(instance.item_templates[vnum]):
            return vnum
    raise AssertionError("no index fits")


def _load(name):
    loaded = handler_pc.Pc.load(name)
    assert loaded is not None
    return loaded


def _gone(ch):
    """Extract a character. A loaded character the nanny never placed
    names its room without standing in it: put it there first."""
    if ch is None or ch.instance_id not in instance.characters:
        return
    room = ch.in_room
    if room is not None and ch.instance_id not in room.people:
        ch._environment = None
        room.put(ch)
    ch.extract(True)


def _quit_to_disk(pc):
    pc.save(force=True)
    pc.extract(True)


def _set_index_value(request, index, i, value):
    """index.value[i] = value for this test only. (monkeypatch.setitem
    needs a dict, and monkeypatch.setattr of "value" would keep a view of
    the patched list to restore.)"""
    old = index.value[i]
    index.value[i] = value
    request.addfinalizer(lambda: index.value.__setitem__(i, old))


def _flags(item):
    return (item.extra_flags, item.wear_flags, item.weapon_flags)


# --- item 5: a weapon's value[4] is its flags -----------------------------------


def test_weapon_value_4_follows_item_flags(booted_world, discord):
    """merc.h IS_WEAPON_STAT reads value[4]. A flag set on
    item.weapon_flags shows there, a write to value[4] sets the flags, and a
    pfile round trip keeps them. A bag's value[4] is no flag."""
    pc = make_pc(name="Wfivevalue", level=10)
    sword = spawn_item(LONG_SWORD, pc)
    bag = spawn_item(BAG, pc)
    loaded = None
    try:
        assert sword.value[4] == 0
        sword.weapon_flags |= WeaponFlag.FLAMING
        assert sword.value[4] == WeaponFlag.FLAMING
        assert sword.value[4] & WeaponFlag.FLAMING

        sword.value[4] = WeaponFlag.FROST | WeaponFlag.SHARP
        assert sword.weapon_flags & WeaponFlag.FROST and sword.weapon_flags & WeaponFlag.SHARP
        assert not sword.weapon_flags & WeaponFlag.FLAMING
        sword.value[4] |= WeaponFlag.FLAMING
        bits = WeaponFlag.FLAMING | WeaponFlag.FROST | WeaponFlag.SHARP
        assert sword.value[4] == bits
        assert sword.weapon_flags & WeaponFlag.FLAMING

        assert sword.value == ["sword", 2, 5, 3, bits]
        assert bag.value[4] == 100
        bag.value[4] = 50
        assert bag.value[4] == 50
        assert bag.weapon_flags == 0
        bag.weapon_flags |= WeaponFlag.FLAMING  # no weapon: nothing to set
        assert bag.value[4] == 50

        _quit_to_disk(pc)
        assert _item_fields("Wfivevalue", sword.instance_id)["value"][4] == bits
        loaded = _load("Wfivevalue")
        new_sword = instance.items[sword.instance_id]
        assert new_sword.weapon_flags & WeaponFlag.FLAMING and new_sword.weapon_flags & WeaponFlag.FROST and new_sword.weapon_flags & WeaponFlag.SHARP
        assert new_sword.value[4] == bits
        assert instance.items[bag.instance_id].value[4] == 50
    finally:
        _gone(loaded if loaded is not None else pc)
    assert discord.drain() == []


# --- item 21: fields that match the index ----------------------------------------


def test_fields_matching_the_index_are_not_saved(booted_world, discord):
    """save.c fwrite_obj 433-467: Name, ShD, Desc, ExtF, WeaF, Ityp, Wt,
    Lev and Val are written only when they differ from the index."""
    pc = make_pc(name="Wfiveunsaved", level=10)
    plain = spawn_item(LONG_SWORD, pc)
    renamed = spawn_item(LONG_SWORD, pc)
    renamed.name = "sword long renamed"
    blessed = spawn_item(LONG_SWORD, pc)
    blessed.extra_flags |= ExtraFlag.BLESS
    poisoned = spawn_item(LONG_SWORD, pc)
    poisoned.weapon_flags |= WeaponFlag.POISON
    try:
        pc.save(force=True)

        fields = _item_fields("Wfiveunsaved", plain.instance_id)
        assert [key for key in INDEX_KEYS if key in fields] == []

        fields = _item_fields("Wfiveunsaved", renamed.instance_id)
        assert [key for key in INDEX_KEYS if key in fields] == ["name"]
        assert fields["name"] == "sword long renamed"

        # ExtF alone: the wear flags still match.
        fields = _item_fields("Wfiveunsaved", blessed.instance_id)
        assert [key for key in INDEX_KEYS if key in fields] == ["extra_flags"]
        assert fields["extra_flags"] == ["bless"]

        # A weapon flag is value[4], so it is Val (all five values).
        fields = _item_fields("Wfiveunsaved", poisoned.instance_id)
        assert [key for key in INDEX_KEYS if key in fields] == ["value"]
        assert fields["value"] == ["sword", 2, 5, 3, WeaponFlag.POISON]
    finally:
        _gone(pc)
    assert discord.drain() == []


def test_missing_fields_are_filled_from_the_index_at_load(
    booted_world, discord, monkeypatch, request
):
    """save.c fread_obj 1375 starts from create_object(index, -1): a field
    the pfile did not write comes from the index as it is at load. The
    index's value is create_object's (db.c 1877-1880): a LIGHT's 999
    becomes -1, so a light made from it saves no value and loads -1."""
    pc = make_pc(name="Wfivefill", level=10)
    sword = spawn_item(LONG_SWORD, pc)
    blessed = spawn_item(LONG_SWORD, pc)
    blessed.extra_flags |= ExtraFlag.BLESS
    light_index = instance.item_templates[LANTERN]
    _set_index_value(request, light_index, 2, 999)
    lantern = object_creator.create_item(light_index, 0)
    pc.put(lantern)
    loaded = None
    try:
        assert lantern.value[2] == -1
        _quit_to_disk(pc)

        sword_index = instance.item_templates[LONG_SWORD]
        monkeypatch.setattr(sword_index, "short_descr", "a gleaming long sword")
        monkeypatch.setattr(sword_index, "weight", 51)
        loaded = _load("Wfivefill")

        new_sword = instance.items[sword.instance_id]
        assert new_sword.short_descr == "a gleaming long sword"
        assert new_sword.weight == 51
        assert new_sword.name == "sword long"
        assert list(new_sword.value) == ["sword", 2, 5, 3, 0]
        assert _flags(new_sword) == _flags(sword_index)
        # The wear flags come from the index; the saved ExtF overlays it.
        new_blessed = instance.items[blessed.instance_id]
        assert new_blessed.short_descr == "a gleaming long sword"
        assert new_blessed.extra_flags & ExtraFlag.BLESS
        assert new_blessed.wear_flags & WearFlag.TAKE and new_blessed.wear_flags & WearFlag.WIELD
        assert "value" not in _item_fields("Wfivefill", lantern.instance_id)
        assert instance.items[lantern.instance_id].value[2] == -1
    finally:
        _gone(loaded if loaded is not None else pc)
    assert discord.drain() == []


def test_index_fields_are_create_objects_values(booted_world, discord, request):
    """object_creator.index_fields is what a field the pfile left out
    reads as: create_object(index, -1) (db.c 1824-1966). Check it against
    create_item(index, -1) for one index of every item type, and a LIGHT
    whose index says 999."""
    _set_index_value(request, instance.item_templates[LANTERN], 2, 999)
    by_type = {}
    for template in instance.item_templates.values():
        by_type.setdefault(template.item_type, template)
    by_type[merc.ITEM_LIGHT] = instance.item_templates[LANTERN]
    assert merc.ITEM_JUKEBOX in by_type
    for template in by_type.values():
        item = object_creator.create_item(template, -1)
        try:
            fresh = object_creator.index_fields(template)
            for key, value in fresh.items():
                got = list(item.value) if key == "value" else getattr(item, key)
                assert got == value, (template.vnum, key)
            assert _flags(item) == _flags(template), template.vnum
        finally:
            item.extract()
    assert object_creator.index_fields(instance.item_templates[LANTERN])["value"][2] == -1
    assert discord.drain() == []


# --- a pack's flags on an object ----------------------------------------------


def test_a_flag_no_pack_names_survives_two_saves(booted_world, discord):
    """The pack that added bit 40 may be off when the pfile loads. Its flag
    must still be there when the pack is back."""
    pc = make_pc(name="Wfiveflags", level=merc.MAX_LEVEL)
    sword = spawn_item(LONG_SWORD, pc)
    high = 1 << 40
    sword.extra_flags |= high | ExtraFlag.GLOW
    sword.wear_flags |= high
    sword.weapon_flags |= high | WeaponFlag.SHARP
    want = _flags(sword)
    loaded = None
    try:
        _quit_to_disk(pc)
        for _ in range(2):
            loaded = _load("Wfiveflags")
            assert _flags(instance.items[sword.instance_id]) == want
            loaded.save(force=True)
            _gone(loaded)
        loaded = _load("Wfiveflags")
    finally:
        _gone(loaded if loaded is not None else pc)
    assert discord.drain() == []


def test_a_weapon_affect_sets_and_clears_only_its_own_bits(booted_world, discord):
    """handler.c affect_to_obj 1126-1143 and affect_remove_obj 1205-1225."""
    pc = make_pc(name="Wfiveaffect", level=10)
    sword = spawn_item(LONG_SWORD, pc)
    sword.weapon_flags |= WeaponFlag.SHARP
    before = _flags(sword)
    try:
        for where, bits in ((merc.TO_WEAPON, WeaponFlag.FLAMING), (merc.TO_OBJECT, ExtraFlag.BLESS)):
            sword.affect_add(handler_game.AFFECT_DATA(where=where, type="bless", bitvector=bits))
        assert sword.value[4] == WeaponFlag.SHARP | WeaponFlag.FLAMING
        assert sword.extra_flags == before[0] | ExtraFlag.BLESS
        for paf in list(sword.affected):
            sword.affect_remove(paf)
        assert _flags(sword) == before
        assert sword.value[4] == WeaponFlag.SHARP
    finally:
        _gone(pc)
    assert discord.drain() == []


# --- item 21: extra descriptions ---------------------------------------------------


def test_a_pfile_saves_only_the_objects_own_extra_descriptions(booted_world, discord):
    """save.c fwrite_obj 520-524 writes only obj->extra_descr. The index's
    is not on the object; "string obj ... ed" adds the object's own
    (act_wiz.c do_string)."""
    imm = make_pc(name="Wfiveedsave", level=merc.MAX_LEVEL)
    sword = spawn_item(SUB_SWORD, imm)
    try:
        assert run(imm, "string obj sub ed rune A carved rune.") == ""
        assert [ed.keyword for ed in sword.extra_descr] == ["rune"]
        imm.save(force=True)
        fields = _item_fields("Wfiveedsave", sword.instance_id)
        assert [ed["keyword"] for ed in fields["extra_descr"]] == ["rune"]
    finally:
        _gone(imm)
    assert discord.drain() == []


def test_an_area_extra_description_fix_reaches_a_carried_copy(booted_world, discord, monkeypatch):
    """Stock reads the index's extra descriptions live, so a fix to the
    area's text shows on every carried copy. The object's own one stays."""
    imm = make_pc(name="Wfiveedfix", level=merc.MAX_LEVEL)
    sword = spawn_item(SUB_SWORD, imm)
    loaded = None
    try:
        assert run(imm, "string obj sub ed rune A carved rune.") == ""
        _quit_to_disk(imm)
        index = instance.item_templates[SUB_SWORD]
        monkeypatch.setattr(
            index,
            "extra_descr",
            [world_classes.ExtraDescrData(keyword="sword", description="A fixed text.\n")],
        )
        loaded = _load("Wfiveedfix")
        assert _eds(instance.items[sword.instance_id]) == [("rune", "A carved rune.\n")]
        room, loaded._environment = loaded.in_room, None
        room.put(loaded)
        loaded.captured, loaded.desc = [], imm.desc
        loaded.desc.character = loaded
        loaded.send = loaded.captured.append
        assert run(loaded, "look sword") == "A fixed text.\n"
        assert run(loaded, "look rune") == "A carved rune.\n"
    finally:
        _gone(loaded if loaded is not None else imm)
    assert discord.drain() == []

