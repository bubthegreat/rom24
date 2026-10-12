"""Parity wave 4 Task 5: item data parity (backlog items 5 and 21).

Item 5 (merc.h IS_WEAPON_STAT; handler.c affect_to_obj 1137-1140 and
affect_remove_obj 1218-1221): stock keeps a weapon's flags in one place,
obj->value[4]. The port keeps them as names in item.flags, and value[4]
went stale when code wrote item.flags directly. A weapon's value[4] is now
a view of item.flags, so both always give one answer.

Item 21 (save.c fwrite_obj 433-467; fread_obj 1375): stock writes Name,
ShD, Desc, ExtF, WeaF, Ityp, Wt, Lev and Val only when they differ from
the object's index. fread_obj starts from create_object, so a field that
was not written comes from the index as it is at load. The port's pfile
keys for these are name, short_descr, description, item_type, weight,
level and value; ExtF and WeaF are extra_flags and wear_flags (stock's
bits). The port's own "flags" key (all the flag names) is written only
when those bits cannot rebuild the object's flags from the index.
"""

import json
import os

import pytest

from helpers import copy_pfile_with_fresh_ids, make_pc, spawn_item

from rom24 import handler_pc, instance, merc, object_creator, state_checks

ITEM_KEY = "__class__/rom24.handler_item.Items"
LONG_SWORD = 3022
LANTERN = 3031
BAG = 3032
FIXTURES = {
    "master": os.path.join(os.path.dirname(__file__), "fixtures", "master_pfile"),
    "wave2": os.path.join(os.path.dirname(__file__), "fixtures", "wave2_pfile"),
}
# Every pfile key that holds one of stock's index-optional fields.
INDEX_KEYS = (
    "name",
    "short_descr",
    "description",
    "extra_flags",
    "wear_flags",
    "flags",
    "item_type",
    "weight",
    "level",
    "value",
)


def _item_path(name, item_id):
    return os.path.join(handler_pc.pfile_dir(name), "inventory", "%d-item.json" % item_id)


def _item_fields(name, item_id):
    with open(_item_path(name, item_id)) as fp:
        return json.load(fp)[ITEM_KEY]


def _edit_item_file(name, item_id, **fields):
    with open(_item_path(name, item_id)) as fp:
        data = json.load(fp)
    data[ITEM_KEY].update(fields)
    with open(_item_path(name, item_id), "w") as fp:
        json.dump(data, fp)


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


def _flag_sets(flags):
    return (
        set(flags._equips_to),
        set(flags._item_attributes),
        set(flags._item_restrictions),
        set(flags._weapon_attributes),
    )


def _saved_flag_sets(fields):
    saved = fields["flags"]["__class__/rom24.item_flags.ItemFlags"]
    return tuple(
        set(saved[key]["__type__/set"])
        for key in ("equips_to", "item_attributes", "item_restrictions", "weapon_attributes")
    )


# --- item 5: a weapon's value[4] is its flags -----------------------------------


def test_weapon_value_4_follows_item_flags(booted_world, discord):
    """merc.h IS_WEAPON_STAT reads value[4]. A flag set on item.flags
    directly (no affect) must show there, a write to value[4] must set the
    flags (stock's value[4] is the flags), and a pfile round trip keeps one
    answer. Every other value stays an ordinary list entry."""
    pc = make_pc(name="Wfivevalue", level=10)
    sword = spawn_item(LONG_SWORD, pc)
    bag = spawn_item(BAG, pc)
    loaded = None
    try:
        assert sword.value[4] == 0
        sword.flags.flaming = True
        assert sword.value[4] == merc.WEAPON_FLAMING
        assert state_checks.IS_WEAPON_STAT(sword, merc.WEAPON_FLAMING)

        sword.value[4] = merc.WEAPON_FROST | merc.WEAPON_SHARP
        assert sword.flags.frost and sword.flags.sharp
        assert not sword.flags.flaming
        sword.value[4] |= merc.WEAPON_FLAMING
        bits = merc.WEAPON_FLAMING | merc.WEAPON_FROST | merc.WEAPON_SHARP
        assert sword.value[4] == bits
        assert sword.flags.flaming

        # Still list-like, and only a weapon's value[4] is a view.
        assert sword.value == ["sword", 2, 5, 3, bits]
        assert list(sword.value) == ["sword", 2, 5, 3, bits]
        assert sword.value[1:3] == [2, 5]
        assert sword.value[-1] == bits
        assert len(sword.value) == 5
        assert bag.value[4] == 100
        bag.value[4] = 50
        assert bag.value[4] == 50
        assert bag.flags._weapon_attributes == set()

        _quit_to_disk(pc)
        assert _item_fields("Wfivevalue", sword.instance_id)["value"][4] == bits
        loaded = _load("Wfivevalue")
        new_sword = instance.items[sword.instance_id]
        assert new_sword.flags.flaming and new_sword.flags.frost and new_sword.flags.sharp
        assert new_sword.value[4] == bits
        assert instance.items[bag.instance_id].value[4] == 50
    finally:
        _gone(loaded if loaded is not None else pc)
    assert discord.drain() == []


def test_an_old_weapon_file_keeps_its_flags_over_a_stale_value_4(booted_world, discord):
    """A pfile written before this change holds both copies. Its value[4]
    can be stale: an affect before Task 14, or a direct write to
    item.flags, changed only the flags, and fight.py read only the flags.
    The flags are what played, so they win, and value[4] shows them."""
    pc = make_pc(name="Wfivestale", level=10)
    sword = spawn_item(LONG_SWORD, pc)
    loaded = None
    try:
        poisoned = instance.to_json(sword.flags)
        poisoned["__class__/rom24.item_flags.ItemFlags"]["weapon_attributes"] = {
            "__type__/set": ["poison"]
        }
        _quit_to_disk(pc)
        _edit_item_file(
            "Wfivestale", sword.instance_id, flags=poisoned, value=["sword", 2, 5, 3, 0]
        )
        loaded = _load("Wfivestale")
        new_sword = instance.items[sword.instance_id]
        assert new_sword.flags.poison
        assert new_sword.value[4] == merc.WEAPON_POISON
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
    blessed.flags.bless = True
    poisoned = spawn_item(LONG_SWORD, pc)
    poisoned.flags.poison = True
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
        assert fields["extra_flags"] == merc.ITEM_BLESS

        # A weapon flag is value[4], so it is Val (all five values).
        fields = _item_fields("Wfiveunsaved", poisoned.instance_id)
        assert [key for key in INDEX_KEYS if key in fields] == ["value"]
        assert fields["value"] == ["sword", 2, 5, 3, merc.WEAPON_POISON]
    finally:
        _gone(pc)
    assert discord.drain() == []


def test_missing_fields_are_filled_from_the_index_at_load(
    booted_world, discord, monkeypatch, request
):
    """save.c fread_obj 1375 starts from create_object(index, -1): a field
    the pfile did not write comes from the index as it is at load. The
    index's value is create_object's (db.c 1867-1870): a LIGHT's 999
    becomes -1, so a light made from it saves no value and loads -1."""
    pc = make_pc(name="Wfivefill", level=10)
    sword = spawn_item(LONG_SWORD, pc)
    blessed = spawn_item(LONG_SWORD, pc)
    blessed.flags.bless = True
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
        assert _flag_sets(new_sword.flags) == _flag_sets(sword_index.flags)
        # The wear flags come from the index; the saved ExtF overlays it.
        new_blessed = instance.items[blessed.instance_id]
        assert new_blessed.short_descr == "a gleaming long sword"
        assert new_blessed.flags.bless
        assert new_blessed.flags.take and new_blessed.flags.main_hand
        assert not hasattr(new_blessed, "extra_flags")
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
            assert _flag_sets(item.flags) == _flag_sets(template.flags), template.vnum
        finally:
            item.extract()
    assert object_creator.index_fields(instance.item_templates[LANTERN])["value"][2] == -1
    assert discord.drain() == []


@pytest.mark.parametrize("fixture", sorted(FIXTURES))
def test_an_object_saved_with_every_field_keeps_its_values(
    booted_world, discord, monkeypatch, request, fixture
):
    """Review Focus 1. A pfile saved before this change wrote every field,
    so each one must load as saved and never be overwritten by the index.
    Every index field changes here first, so a load that read the index
    would show it. A second save writes the fields (they now differ from
    the index), and the second load keeps them too."""
    name = "Wave4Fixture"
    _, files = copy_pfile_with_fresh_ids(FIXTURES[fixture], name)
    for fields in files.values():
        index = instance.item_templates[fields["vnum"]]
        monkeypatch.setattr(index, "name", index.name + " changed")
        monkeypatch.setattr(index, "short_descr", index.short_descr + " changed")
        monkeypatch.setattr(index, "description", index.description + " changed")
        monkeypatch.setattr(index, "weight", index.weight + 1)
        monkeypatch.setattr(index, "level", index.level + 1)
        _set_index_value(request, index, 1, 7)
        monkeypatch.setattr(index.flags, "_item_attributes", index.flags._item_attributes | {"glow"})

    def check(loaded):
        for item_id, fields in files.items():
            item = instance.items[item_id]
            for key in ("name", "short_descr", "description", "item_type", "weight", "level"):
                assert getattr(item, key) == fields[key], (item_id, key)
            assert list(item.value) == fields["value"], item_id
            assert _flag_sets(item.flags) == _saved_flag_sets(fields), item_id

    loaded = _load(name)
    try:
        check(loaded)
        loaded.save(force=True)
        for item_id in files:
            saved = _item_fields(name, item_id)
            for key in ("name", "short_descr", "description", "weight", "level", "value"):
                assert key in saved, (item_id, key)
        _gone(loaded)
        loaded = _load(name)
        check(loaded)
    finally:
        _gone(loaded)
    assert discord.drain() == []
