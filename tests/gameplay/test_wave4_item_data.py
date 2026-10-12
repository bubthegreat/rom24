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

Item 21 also covers extra descriptions. fwrite_obj writes only the
object's own obj->extra_descr (save.c 520-524), and look reads the
index's list live (act_info.c 1121 and 1130, 1153 and 1161). The port keeps a
copy of the index's list as the tail of each object's own; a pfile now
saves only the own head (with the "ed_own_only" marker), and a load adds
fresh copies of the index's list.
"""

import json
import logging
import os
import pathlib

import pytest

from helpers import copy_pfile_with_fresh_ids, make_pc, run, spawn_item

from rom24 import handler_pc, instance, merc, object_creator, state_checks, world_classes

ITEM_KEY = "__class__/rom24.handler_item.Items"
ED_KEY = "__class__/rom24.world_classes.ExtraDescrData"
LONG_SWORD = 3022
SUB_SWORD = 3702  # its index has one extra description, "sword"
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


def _old_file_fields(item, **overrides):
    """Every field of `item`, as a pfile written before this change held
    them (the old save wrote the whole to_json dict), with `overrides`."""
    fields = json.loads(json.dumps(instance.to_json(item)[ITEM_KEY]))
    fields.update(overrides)
    return fields


def _write_item_file(name, item_id, fields):
    with open(_item_path(name, item_id), "w") as fp:
        json.dump({ITEM_KEY: fields}, fp)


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
        sword.flags.poison = True
        # Every field, as the old save wrote it, with value[4] still 0.
        old = _old_file_fields(sword, value=["sword", 2, 5, 3, 0])
        assert old["item_type"] == merc.ITEM_WEAPON
        _quit_to_disk(pc)
        _write_item_file("Wfivestale", sword.instance_id, old)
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
    index's value is create_object's (db.c 1877-1880): a LIGHT's 999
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


# --- item 21: flag names that stock's bits cannot hold ---------------------------


def _ring_on_one_finger(item):
    item.flags._equips_to.discard("right_finger")


def _bag_with_a_weapon_flag(item):
    item.flags._weapon_attributes.add("flaming")


def _a_port_only_attribute(item):
    item.flags._item_attributes.add("custom_port_flag")


def _no_drop_filed_as_an_attribute(item):
    item.flags._item_attributes.add("no_drop")


@pytest.mark.parametrize(
    "change, pick",
    [
        (_ring_on_one_finger, lambda t: "left_finger" in t.flags._equips_to),
        (_bag_with_a_weapon_flag, lambda t: t.item_type == merc.ITEM_CONTAINER),
        (_a_port_only_attribute, lambda t: t.item_type == merc.ITEM_ARMOR),
        (_no_drop_filed_as_an_attribute, lambda t: t.item_type == merc.ITEM_ARMOR),
    ],
    ids=["ring_on_one_finger", "bag_with_a_weapon_flag", "port_only_attribute", "no_drop_as_attribute"],
)
def test_flags_that_stock_bits_cannot_hold_are_saved_whole(booted_world, discord, change, pick):
    """Stock's ExtF, WeaF and Val bits cannot hold these flag names (one
    finger of a pair, a weapon flag on a bag, a name stock has no bit for,
    a restriction filed with the attributes). The pfile must keep the
    port's whole "flags" key, so the names survive two loads."""
    pc = make_pc(name="Wfiveflags", level=merc.MAX_LEVEL)
    item = spawn_item(_first_index(pick), pc)
    change(item)
    want = _flag_sets(item.flags)
    loaded = None
    try:
        pc.save(force=True)
        assert "flags" in _item_fields("Wfiveflags", item.instance_id)
        pc.extract(True)
        loaded = _load("Wfiveflags")
        assert _flag_sets(instance.items[item.instance_id].flags) == want
        loaded.save(force=True)
        _gone(loaded)
        loaded = _load("Wfiveflags")
        assert _flag_sets(instance.items[item.instance_id].flags) == want
    finally:
        _gone(loaded if loaded is not None else pc)
    assert discord.drain() == []


# --- item 21: extra descriptions ---------------------------------------------------


def test_a_pfile_saves_only_the_objects_own_extra_descriptions(booted_world, discord):
    """save.c fwrite_obj 520-524 writes only obj->extra_descr. The index's
    copy at the tail of the port's list is not saved; "string obj ... ed"
    puts the object's own one at the head (act_wiz.c do_string)."""
    imm = make_pc(name="Wfiveedsave", level=merc.MAX_LEVEL)
    sword = spawn_item(SUB_SWORD, imm)
    try:
        assert run(imm, "string obj sub ed rune A carved rune.") == ""
        assert [ed.keyword for ed in sword.extra_descr] == ["rune", "sword"]
        imm.save(force=True)
        fields = _item_fields("Wfiveedsave", sword.instance_id)
        assert [ed[ED_KEY]["keyword"] for ed in fields["extra_descr"]] == ["rune"]
        assert fields["ed_own_only"] is True
    finally:
        _gone(imm)
    assert discord.drain() == []


def test_an_area_extra_description_fix_reaches_a_carried_copy(booted_world, discord, monkeypatch):
    """Stock reads the index's extra descriptions live, so a fix to the
    area's text shows on every carried copy. The object's own one stays,
    and the index's appears once."""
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
        assert _eds(instance.items[sword.instance_id]) == [
            ("rune", "A carved rune.\n"),
            ("sword", "A fixed text.\n"),
        ]
    finally:
        _gone(loaded if loaded is not None else imm)
    assert discord.drain() == []


@pytest.mark.parametrize("fixture", sorted(FIXTURES))
def test_an_old_pfile_extra_descriptions_are_not_doubled(booted_world, discord, fixture):
    """An old pfile saved the index's copy with the object. The load
    replaces that copy once with the index's current text (wave2's copy
    lacks the final newline Task 16 restored), and the next saves write
    no copy, so it stays single over two saves and two loads."""
    name = "Wave4Fixture"
    _, files = copy_pfile_with_fresh_ids(FIXTURES[fixture], name)

    def index_eds(item_id):
        return _eds(instance.item_templates[files[item_id]["vnum"]])

    assert sum(len(index_eds(i)) for i in files) == 2  # the sword and the vest
    loaded = _load(name)
    try:
        for item_id in files:
            assert _eds(instance.items[item_id]) == index_eds(item_id), item_id
        for _ in range(2):
            loaded.save(force=True)
            for item_id in files:
                saved = _item_fields(name, item_id)
                assert saved["extra_descr"] == [], item_id
                assert saved["ed_own_only"] is True, item_id
            _gone(loaded)
            loaded = _load(name)
            for item_id in files:
                assert _eds(instance.items[item_id]) == index_eds(item_id), item_id
    finally:
        _gone(loaded)
    assert discord.drain() == []


WARNED = "keeping them and adding no index copy"
POTION = 311  # its index has two: "potion clear", then "leather"
REPO_PLAYERS = pathlib.Path(__file__).resolve().parents[2] / "src" / "data" / "players"


def _ed_json(keyword, description):
    return instance.to_json(world_classes.ExtraDescrData(keyword=keyword, description=description))


def _saved_eds(fields):
    return [(e[ED_KEY]["keyword"], e[ED_KEY]["description"]) for e in fields["extra_descr"]]


def _cycle_old_file(name, vnum, entries, caplog, cycles=3):
    """Write an old (unmarked) file whose object holds `entries`, then run
    `cycles` load/save cycles. Returns (each load's extra descriptions,
    each saved file's (extra descriptions, marker), each load's warning)."""
    caplog.set_level(logging.WARNING, logger="rom24.handler_item")
    imm = make_pc(name=name, level=merc.MAX_LEVEL)
    obj = spawn_item(vnum, imm)
    loads, files, warned = [], [], []
    loaded = None
    try:
        old = _old_file_fields(obj, extra_descr=[_ed_json(k, d) for k, d in entries])
        _quit_to_disk(imm)
        _write_item_file(name, obj.instance_id, old)
        for _ in range(cycles):
            caplog.clear()
            loaded = _load(name)
            loads.append(_eds(instance.items[obj.instance_id]))
            warned.append(WARNED in caplog.text)
            loaded.save(force=True)
            saved = _item_fields(name, obj.instance_id)
            files.append((_saved_eds(saved), saved.get("ed_own_only")))
            _gone(loaded)
            loaded = None
    finally:
        _gone(loaded if loaded is not None else imm)
    return loads, files, warned


def test_an_old_file_with_own_entries_and_an_outdated_copy_keeps_everything(
    booted_world, discord, caplog
):
    """Controller ruling (fix round 3): when own entries come before the
    tail, the tail is the index's copy only if its text matches the
    index's too (ignoring trailing whitespace). Here the copy's text is
    out of date, so it cannot be told from an own entry: the load keeps
    every entry in the file's order, adds no copy, and warns, each time."""
    entries = [
        ("glyph", "A faint glyph.\n"),
        ("rune", "A carved rune.\n"),
        ("sword", "Old text."),
    ]
    loads, files, warned = _cycle_old_file("Wfiveedold", SUB_SWORD, entries, caplog)
    assert loads == [entries] * 3
    assert files == [(entries, None)] * 3
    assert warned == [True] * 3
    assert discord.drain() == []


def test_an_old_file_with_own_entries_and_a_copy_off_by_trailing_space_is_refreshed(
    booted_world, discord, caplog
):
    """The old area converter's copies differ from today's index text only
    by the final newline. Compared after rstrip, such a copy is still the
    index's: the own entries load once, reversed as fread_obj does
    (save.c 1480-1491), the copy is replaced by the index's current text,
    and the file is saved marked with the own entries only."""
    index = instance.item_templates[SUB_SWORD]
    own = [("glyph", "A faint glyph.\n"), ("rune", "A carved rune.\n")]
    entries = own + [("sword", index.extra_descr[0].description.rstrip())]
    loads, files, warned = _cycle_old_file(
        "Wfiveedspace", SUB_SWORD, entries, caplog, cycles=1
    )
    assert loads == [own[::-1] + _eds(index)]
    assert files == [(own[::-1], True)]
    assert warned == [False]
    assert discord.drain() == []


@pytest.mark.parametrize(
    "description",
    ["Old index text.\n", None],
    ids=["text_an_area_fixed", "missing_final_newline"],
)
def test_an_old_file_that_is_only_the_copy_is_refreshed(
    booted_world, discord, caplog, description
):
    """Every port version saved the index's copy with each object. A list
    that is only that copy (no entry before it) is the copy by its
    keywords alone, whatever its text: it is replaced by the index's
    current text, with no warning."""
    index = instance.item_templates[SUB_SWORD]
    if description is None:
        description = index.extra_descr[0].description.rstrip("\n")
    loads, files, warned = _cycle_old_file(
        "Wfiveedtail", SUB_SWORD, [("sword", description)], caplog, cycles=2
    )
    assert loads == [_eds(index)] * 2
    assert files == [([], True)] * 2
    assert warned == [False] * 2
    assert discord.drain() == []


def test_an_old_file_whose_copy_no_longer_matches_keeps_every_entry_in_order(
    booted_world, discord, caplog
):
    """An old file whose tail keywords no longer match the index's (an
    area renamed the keyword) cannot tell its own extra descriptions from
    a stale copy. It keeps them all, in the file's order, adds no index
    copy (which could double one), and says so in the log, at every load.
    Here the own entry's keyword is the index's own ("sword"): a load
    that reversed the list would put it last, and the next save would
    take it for the index's copy and drop its text."""
    entries = [("sword", "My own sword text.\n"), ("blade", "The old index text.\n")]
    loads, files, warned = _cycle_old_file("Wfiveedgone", SUB_SWORD, entries, caplog)
    # The own text is never lost, in memory or on disk.
    assert all(("sword", "My own sword text.\n") in eds for eds in loads), loads
    assert all(("sword", "My own sword text.\n") in eds for eds, _ in files), files
    # Every load gives the file's list, in order, with no index copy.
    assert loads == [entries] * 3
    assert files == [(entries, None)] * 3
    assert warned == [True] * 3
    assert discord.drain() == []


@pytest.mark.parametrize(
    "vnum, entries, own",
    [
        (
            SUB_SWORD,
            [("blade", "The old index text.\n"), ("sword", "My own sword text.\n")],
            [("sword", "My own sword text.\n")],
        ),
        (
            POTION,
            [
                ("hide", "A stale hide text.\n"),
                ("potion vial", "A stale vial text.\n"),
                ("potion clear", "My own potion text.\n"),
                ("leather", "My own leather text.\n"),
            ],
            [("potion clear", "My own potion text.\n"), ("leather", "My own leather text.\n")],
        ),
    ],
    ids=["sword", "potion"],
)
def test_an_own_entry_after_a_stale_copy_keeps_its_text(
    booted_world, discord, caplog, vnum, entries, own
):
    """Master's loader (6df7696) reversed a list whose tail did not match,
    and saved it, so its files can hold a stale copy FIRST and own entries
    with the index's keywords LAST. The keywords alone would take those
    own entries for the index's copy and replace their text. Their text
    differs from the index's, so they are own (fix round 3): every entry
    is kept, in order, with a warning, over three cycles."""
    loads, files, warned = _cycle_old_file(
        "Wfiveedfirst" + "ab"[vnum == POTION], vnum, entries, caplog
    )
    for eds in loads + [eds for eds, _ in files]:
        for entry in own:
            assert eds.count(entry) == 1, (entry, loads, files)
    assert loads == [entries] * 3
    assert files == [(entries, None)] * 3
    assert warned == [True] * 3
    assert discord.drain() == []


SOURCES = {
    "master": (FIXTURES["master"], "Wave4Fixture"),
    "wave2": (FIXTURES["wave2"], "Wave4Fixture"),
    "Bub": (REPO_PLAYERS / "b" / "Bub", "Bub"),
    "Ztestchar": (REPO_PLAYERS / "z" / "Ztestchar", "Ztestchar"),
}


@pytest.mark.parametrize("source", sorted(SOURCES))
def test_own_entries_after_a_stale_copy_survive_in_real_pfiles(
    booted_world, discord, caplog, source
):
    """The stale-first shape on a copy of each fixture and real pfile
    (read only; copied with fresh ids): every object whose index has extra
    descriptions gets stale entries first, then own entries with the
    index's keywords. No own text is lost or doubled over three cycles."""
    caplog.set_level(logging.WARNING, logger="rom24.handler_item")
    src, name = SOURCES[source]
    _, files = copy_pfile_with_fresh_ids(src, name)
    own_of = {}
    for item_id, fields in files.items():
        index = instance.item_templates.get(fields["vnum"])
        if index is None or not index.extra_descr:
            continue
        own = [(ed.keyword, "Own %d %s.\n" % (item_id, ed.keyword)) for ed in index.extra_descr]
        stale = [("wfivestale%d" % j, "A stale text.\n") for j in range(len(own))]
        old = dict(fields, extra_descr=[_ed_json(k, d) for k, d in stale + own])
        old.pop("ed_own_only", None)
        _write_item_file(name, item_id, old)
        own_of[item_id] = own
    assert own_of, "no object with index extra descriptions in %s" % source
    loaded = None
    try:
        for _ in range(3):
            loaded = _load(name)
            for item_id, own in own_of.items():
                if item_id in instance.items:
                    eds = _eds(instance.items[item_id])
                    for entry in own:
                        assert eds.count(entry) == 1, (item_id, entry, eds)
            loaded.save(force=True)
            _gone(loaded)
            loaded = None
    finally:
        _gone(loaded)
    assert discord.drain() == []


@pytest.mark.parametrize(
    "entries",
    [
        [("sword", "My own sword text.\n"), ("blade", "The old index text.\n")],
        [("blade", "The old index text.\n"), ("sword", "My own sword text.\n")],
    ],
    ids=["own_first", "stale_first"],
)
def test_a_clone_of_an_unmatched_object_keeps_its_own_text(booted_world, discord, caplog, entries):
    """Stock clone_object (db.c 2003-2010) puts each of the parent's own
    extra descriptions at the head of the clone's list, so they end up
    reversed. A parent whose list cannot be split from its index's copy
    is copied in its own order instead (fix round 3), and the clone keeps
    the own text through a save and a reload."""
    caplog.set_level(logging.WARNING, logger="rom24.handler_item")
    name = "Wfiveedclone" + "ab"[entries[0][0] == "blade"]
    imm = make_pc(name=name, level=merc.MAX_LEVEL)
    sword = spawn_item(SUB_SWORD, imm)
    loaded = None
    try:
        old = _old_file_fields(sword, extra_descr=[_ed_json(k, d) for k, d in entries])
        _quit_to_disk(imm)
        _write_item_file(name, sword.instance_id, old)
        loaded = _load(name)
        parent = instance.items[sword.instance_id]
        clone = object_creator.create_item(instance.item_templates[SUB_SWORD], 0)
        object_creator.clone_item(parent, clone)
        loaded.put(clone)
        assert _eds(clone) == entries
        loaded.save(force=True)
        _gone(loaded)
        loaded = _load(name)
        assert _eds(instance.items[clone.instance_id]) == entries
    finally:
        _gone(loaded if loaded is not None else imm)
    assert discord.drain() == []


def test_an_old_file_with_no_extra_descriptions_gets_the_index_copy(
    booted_world, discord, caplog
):
    """An old file whose object holds no extra description at all (its
    index gained one after the save) has nothing that could double: it
    gets the index's copy, with no warning."""
    imm = make_pc(name="Wfiveednone", level=merc.MAX_LEVEL)
    sword = spawn_item(SUB_SWORD, imm)
    loaded = None
    try:
        old = _old_file_fields(sword, extra_descr=[])
        _quit_to_disk(imm)
        _write_item_file("Wfiveednone", sword.instance_id, old)
        loaded = _load("Wfiveednone")
        index = instance.item_templates[SUB_SWORD]
        assert _eds(instance.items[sword.instance_id]) == _eds(index)
        assert "adding no index copy" not in caplog.text
    finally:
        _gone(loaded if loaded is not None else imm)
    assert discord.drain() == []
