"""tools/convert_players.py: the old player files in the form the game reads.

The two fixtures are whole characters, written by older builds of the port.
Most tests change one thing in one of them and convert it.
"""

import json
import os
import pathlib
import shutil
import subprocess
import sys

import pytest

from rom24 import game_utils, instance, merc, player_files
from rom24.flags import ActFlag, AffectFlag, CommFlag, ExtraFlag, PlrFlag, WeaponFlag, WearFlag
from tools import convert_players
from tools.convert_players import CannotConvert, convert_character, convert_object, convert_pet, convert_player

FIXTURES = pathlib.Path(__file__).parents[1] / "gameplay" / "fixtures"
SWORD = 3022  # a long sword
SUB_SWORD = 3702  # its index has one extra description, "sword"

pytestmark = pytest.mark.usefixtures("booted_world")


def _old(name="player.json", era="master"):
    """A fixture file's fields, decoded."""
    with open(FIXTURES / (era + "_pfile") / name) as fp:
        return convert_players.decode(json.load(fp))


def _player(**fields):
    return convert_player({**_old(), "repairs": [], **fields}, "player.json")


def _object(oldest_first=False, **fields):
    return convert_object({"vnum": SWORD, "instance_id": 9, **fields}, "9-item.json", oldest_first, [])


def _tree(folder):
    return {str(p.relative_to(folder)): p.read_bytes() for p in sorted(pathlib.Path(folder).rglob("*")) if p.is_file()}


def _copy(tmp_path, era="master"):
    old = tmp_path / "old" / "f" / "Fixture"
    shutil.copytree(FIXTURES / (era + "_pfile"), old, ignore=shutil.ignore_patterns("README.md"))
    return old, tmp_path / "new" / "f" / "Fixture"


# --- whole characters ---------------------------------------------------------


@pytest.mark.parametrize("era", ["master", "wave2"])
def test_a_whole_character_converts(tmp_path, era):
    old, new = _copy(tmp_path, era)
    before = _tree(old)
    assert convert_character(str(old), str(new)) == []
    assert _tree(old) == before

    player = player_files.read(str(new / "player.json"), player_files.PlayerFile)
    login = player_files.read(str(new / "login.json"), player_files.LoginFile)
    objects = {
        one.id: one
        for one in (player_files.read(str(p), player_files.ObjectFile) for p in new.glob("inventory/*.json"))
    }
    assert (login.name, login.id, login.pwd) == (player.name, player.id, player.pwd)
    assert player.title == " the Fixture Maker"
    assert player.alias == [["k", "kill"], ["l", "look"]]
    assert [(paf.type, paf.modifier, paf.location) for paf in player.affects] == [("armor", -20, merc.APPLY_AC)]
    assert player.pet.vnum == merc.MOB_VNUM_FIDO
    worn = {slot: objects[number].vnum for slot, number in player.worn.items()}
    assert worn == {"main_hand": merc.OBJ_VNUM_SCHOOL_SWORD, "body": merc.OBJ_VNUM_SCHOOL_VEST}
    (bag,) = (objects[number] for number in player.inventory if objects[number].vnum == 3032)
    assert sorted(objects[number].vnum for number in bag.contents) == [3020, 3021]
    assert len(objects) == 5
    # The index's copied extra descriptions and equal fields are gone.
    assert all(one.extra_descr == [] and one.name is None and one.value is None for one in objects.values())


def test_leftover_files_are_told_and_missing_ones_too(tmp_path):
    old, new = _copy(tmp_path)
    player = json.loads((old / "player.json").read_text())
    (fields,) = player.values()
    one = next(old.glob("inventory/*.json"))
    number = int(one.name.split("-")[0])
    # One object is only in equipment/, one lies in both, one has no list,
    # one has no file, and one is of a vnum no area has.
    (old / "equipment").mkdir()
    for leftover, vnum in ((number, 1), (900001, SWORD), (900002, SWORD), (900004, 99999)):
        (old / "equipment" / ("%d-item.json" % leftover)).write_text(
            json.dumps({"__class__/rom24.handler_item.Items": {"vnum": vnum, "instance_id": leftover}})
        )
    fields["inventory"] += [900001, 900003, 900004]
    (old / "player.json").write_text(json.dumps(player))

    assert sorted(convert_character(str(old), str(new))) == [
        "object 900002: no list names it; left out",
        "object 900003 has no file; the game drops it",
        "object 900004: no area has vnum 99999; the game drops it",
    ]
    read = {p.name: json.loads(p.read_text()) for p in new.glob("inventory/*.json")}
    assert read["900001-item.json"]["vnum"] == SWORD
    assert read["%d-item.json" % number]["vnum"] != 1
    assert not new.joinpath("equipment").exists()


def test_a_damaged_character_is_named_and_the_others_convert(tmp_path):
    _copy(tmp_path)
    root = tmp_path / "old"
    for name, text in (("Cut", '{"a": '), ("Empty", "[]"), ("New", '{"format": 2}')):
        folder = root / name[0].lower() / name
        shutil.copytree(root / "f" / "Fixture", folder)
        (folder / "player.json").write_text(text)
    (root / "n" / "Nologin").mkdir(parents=True)
    shutil.copy(root / "f" / "Fixture" / "player.json", root / "n" / "Nologin")
    done, failed = convert_players.convert_all(str(root), str(tmp_path / "new"))
    assert done == 1
    assert set(failed) == {"c/Cut", "e/Empty", "n/New", "n/Nologin"}
    assert "new form already" in failed["n/New"]
    assert "player.json" in failed["c/Cut"] and "login.json" in failed["n/Nologin"]
    assert sorted(p.name for p in (tmp_path / "new").glob("*/*")) == ["Fixture"]


@pytest.mark.parametrize("change", ["{", "[]", '{"__class__/rom24.handler_item.Items": {"instance_id": 1}}'])
def test_a_damaged_object_file_is_named(tmp_path, change):
    old, new = _copy(tmp_path)
    bad = sorted(old.glob("inventory/*.json"))[2]
    bad.write_text(change)
    with pytest.raises(CannotConvert, match=bad.name):
        convert_character(str(old), str(new))
    assert not new.exists()


def test_the_command(tmp_path):
    _copy(tmp_path)
    old, new = str(tmp_path / "old"), str(tmp_path / "new")
    before = _tree(old)
    for wrong in ([str(tmp_path / "none"), new], [old, old], [old, os.path.join(old, "new")], [new, old]):
        with pytest.raises(SystemExit) as caught:
            convert_players.main(wrong)
        assert caught.value.code == 2
    assert _tree(old) == before
    command = [sys.executable, convert_players.__file__, old, new]
    ran = subprocess.run(command, capture_output=True, text=True)
    assert (ran.returncode, ran.stdout) == (0, "1 characters converted, 0 not.\n"), ran.stderr
    assert sorted(p.name for p in (tmp_path / "new" / "f" / "Fixture").iterdir()) == [
        "inventory",
        "login.json",
        "player.json",
    ]
    # A second run does not write over the first.
    ran = subprocess.run(command, capture_output=True, text=True)
    assert ran.returncode == 2 and "is not empty" in ran.stderr
    (tmp_path / "old" / "f" / "Fixture" / "login.json").write_text("{")
    ran = subprocess.run([*command[:-1], str(tmp_path / "again")], capture_output=True, text=True)
    assert ran.returncode == 1 and "NOT CONVERTED f/Fixture" in ran.stderr
    assert not (tmp_path / "again").exists()


# --- the old codec ------------------------------------------------------------


def test_the_oldest_files_hold_a_flags_whole_table():
    """Before the tables were named, a flag value carried its whole table."""
    table = {"__type__/OrderedDict": [["blind", {"__type__/namedtuple": {"type": "flag_type", "values": ["blind"]}}]]}
    bit = {"__class__/rom24.bit.Bit": {"bits": 5, "_flags": table}}
    assert convert_players.decode({"affected_by": bit}) == {"affected_by": 5}
    assert _player(affected_by=5).affected_by == AffectFlag(5)


def test_an_affects_skill_saved_as_its_table_row_is_its_name():
    row = {"__type__/namedtuple": {"type": "skill_type", "values": ["giant strength", {}, 11]}}
    (paf,) = _player(affected=convert_players.decode([{"type": row, "modifier": 2}])).affects
    assert (paf.type, paf.modifier) == ("giant strength", 2)


def test_an_objects_sets_of_names_become_its_three_flag_values():
    sets = {
        "equips_to": {"__type__/set": ["main_hand"]},
        "item_attributes": {"__type__/set": ["glow", "take", "shop_inventory"]},
        "item_restrictions": {"__type__/set": ["no_drop", "no_sac"]},
        "weapon_attributes": {"__type__/set": ["flaming"]},
    }
    flags = convert_players.decode({"__class__/rom24.item_flags.ItemFlags": sets})
    assert flags == (
        ExtraFlag.GLOW | ExtraFlag.INVENTORY | ExtraFlag.NO_DROP,
        WearFlag.TAKE | WearFlag.WIELD | WearFlag.NO_SAC,
        WeaponFlag.FLAMING,
    )


# --- a character --------------------------------------------------------------


def test_the_field_an_old_flee_left_is_dropped():
    """Until 2cc99998, do_flee wrote a room's id to ch.in_environment, which nothing read."""
    assert _player(in_environment=714610) == _player()


def test_a_field_nobody_knows_stops_the_character():
    with pytest.raises(CannotConvert, match="unknown fields: kills"):
        _player(kills=3)
    with pytest.raises(CannotConvert, match="unknown fields: gem"):
        _object(gem=1)
    with pytest.raises(CannotConvert, match="version 4"):
        _player(version=4)


@pytest.mark.parametrize(
    "fields, key, want",
    [
        # Trust 1 above level 1 was a default, not a grant.
        ({"_trust": 1, "level": 10}, "trust", 0),
        ({"_trust": 1, "level": 1}, "trust", 1),
        ({"_trust": 2, "level": 10}, "trust", 2),
        ({"_trust": 60, "level": 10}, "trust", 60),
        ({"condition": [48, 48, 48, 0]}, "condition", [0, 48, 48, 48]),
        ({"condition": [10, 20, 30, 40]}, "condition", [10, 20, 30, 40]),
        # Three hours a level, when no time was ever counted.
        ({"played": 0, "level": 25}, "played", 270000),
        ({"played": 0, "level": 1}, "played", 0),
        ({"played": 100, "level": 25}, "played", 100),
    ],
)
def test_the_wave_4_repairs(fields, key, want):
    assert getattr(_player(**fields), key) == want


def test_a_repaired_file_is_not_repaired_again():
    player = _player(_trust=1, level=10, condition=[48, 48, 48, 0], played=0, repairs=["wave4", "other"])
    assert (player.trust, player.condition, player.played) == (1, [48, 48, 48, 0], 0)


def test_values_old_bugs_left():
    player = _player(
        act=None,
        affected_by=None,
        comm=None,
        _guild=None,
        _race=None,
        _clan="",
        id=None,
        position=merc.POS_FIGHTING,
        learned={"dagger": 40, "sword": 0, "axe": -1},
        group_known={"rom basics": True, "attack": False},
        alias={"k": "kill"},
    )
    assert player.act == PlrFlag.NOSUMMON
    assert player.affected_by == 0
    assert player.comm == CommFlag.COMBINE | CommFlag.PROMPT
    assert (player.guild, player.race, player.clan, player.pc_id) == ("mage", "human", None, 0)
    assert player.position == merc.POS_STANDING
    assert player.learned == {"dagger": 40}
    assert player.groups == ["rom basics"]
    assert player.alias == [["k", "kill"]]


def test_lists_saved_oldest_first_are_turned_round():
    assert _player(inventory=[1, 2, 3, 2], list_order=None).inventory == [3, 2, 1]
    assert _player(inventory=[1, 2, 3], list_order="newest_first").inventory == [1, 2, 3]
    assert _object(oldest_first=True, inventory=[1, 2, 3]).contents == [3, 2, 1]
    assert _object(inventory=[1, 2, 3]).contents == [1, 2, 3]


def test_a_two_handed_weapon_is_worn_once():
    slots = {"equipped": {"main_hand": 7, "off_hand": 7, "body": 8, "head": None}}
    assert _player(slots=slots).worn == {"main_hand": 7, "body": 8}


def test_the_room_of_a_character_saved_in_limbo_is_the_one_it_left():
    assert _player(_room_vnum=3014).room == 3014
    assert _player(_room_vnum=merc.ROOM_VNUM_LIMBO, was_in_room={"vnum": 3001}).room == 3001
    assert _player(_room_vnum=merc.ROOM_VNUM_LIMBO, was_in_room=None).room == merc.ROOM_VNUM_LIMBO


# --- an object ----------------------------------------------------------------


def test_an_objects_fields_are_kept_when_its_index_changed(monkeypatch):
    """A file that wrote every field keeps each one its index no longer has."""
    index = instance.item_templates[SWORD]
    whole = {
        key: getattr(index, key)
        for key in ("name", "short_descr", "description", "item_type", "weight", "level", "extra_flags", "wear_flags")
    }
    whole["value"] = list(index.value)
    assert _object(**whole).model_dump(exclude_defaults=True, exclude_unset=True) == {
        "format": 2,
        "vnum": SWORD,
        "id": 9,
    }
    monkeypatch.setattr(index, "name", "changed")
    monkeypatch.setattr(index, "weight", index.weight + 1)
    monkeypatch.setattr(index, "extra_flags", index.extra_flags | ExtraFlag.GLOW)
    row = _object(**whole)
    assert (row.name, row.weight, row.extra_flags) == (whole["name"], whole["weight"], whole["extra_flags"])
    assert row.short_descr is None and row.wear_flags is None


def test_a_weapons_names_win_over_a_stale_value_4():
    index = instance.item_templates[SWORD]
    flags = (index.extra_flags, index.wear_flags, WeaponFlag.POISON)
    assert _object(flags=flags, value=["sword", 2, 5, 3, 0]).value == ["sword", 2, 5, 3, WeaponFlag.POISON]


def test_an_objects_flag_numbers_win_over_its_old_names():
    index = instance.item_templates[SWORD]
    names = (ExtraFlag.GLOW, index.wear_flags, WeaponFlag(0))
    row = _object(flags=names, extra_flags=int(ExtraFlag.HUM), wear_flags=int(index.wear_flags))
    assert row.extra_flags == ExtraFlag.HUM


@pytest.mark.parametrize("vnum", [None, "3022", True])
def test_an_object_with_no_number_for_its_vnum_is_refused(vnum):
    with pytest.raises(CannotConvert, match="is no vnum"):
        _object(vnum=vnum)


def test_an_objects_copied_index_affects_are_left_to_its_index():
    index_copy = {"type": -1, "location": merc.APPLY_SPELL_AFFECT, "modifier": 1}
    plain = {"type": -1, "location": merc.APPLY_HITROLL, "modifier": 2}
    spell = {"type": "bless", "location": merc.APPLY_SAVES, "modifier": -1}
    rows = [index_copy, plain, spell]
    assert [paf.type for paf in _object(affected=rows).affects] == ["bless"]
    # An enchanted object carries its own plain ones (stock "Enchanted").
    assert [paf.type for paf in _object(affected=rows, enchanted=True).affects] == [-1, "bless"]


def _texts(*entries, notes=None, **fields):
    row = convert_object(
        {
            "vnum": SUB_SWORD,
            "instance_id": 9,
            "extra_descr": [{"keyword": keyword, "description": text} for keyword, text in entries],
            **fields,
        },
        "9-item.json",
        False,
        [] if notes is None else notes,
    )
    return [(one.keyword, one.description) for one in row.extra_descr]


def test_the_copy_of_the_indexs_extra_descriptions_is_taken_off():
    text = instance.item_templates[SUB_SWORD].extra_descr[0].description
    own = [("glyph", "A glyph.\n"), ("rune", "A rune.\n")]
    assert _texts() == []
    assert _texts(("sword", text)) == []
    assert _texts(("sword", "The text before an area fix.\n")) == []  # only the copy: its keyword tells
    assert _texts(*own, ("sword", text.rstrip())) == own  # the older converter lost a final newline
    notes = []
    assert _texts(*own, ed_own_only=True, notes=notes) == own
    assert notes == []


@pytest.mark.parametrize(
    "entries",
    [
        [("glyph", "A glyph.\n"), ("sword", "Old text.\n")],
        [("sword", "My own text.\n"), ("blade", "The old index text.\n")],
        [("blade", "The old index text.\n"), ("sword", "My own text.\n")],
    ],
)
def test_texts_that_cannot_be_told_from_own_ones_are_all_kept(entries):
    """In the order that loads as the old file did: a load turns them round."""
    notes = []
    assert _texts(*entries, notes=notes) == entries[::-1]
    assert notes == ["object 9: cannot tell its own extra descriptions from an old copy of its index's; kept all"]


# --- a pet --------------------------------------------------------------------


def _pet(vnum, repair=True, **fields):
    return convert_pet({**_old()["pet_save"], "vnum": vnum, **fields}, repair, "player.json")


def test_an_old_pet_gets_its_indexs_armor_and_loses_a_leaked_cleric_flag():
    index = instance.npc_templates[merc.MOB_VNUM_FIDO]
    weak = [game_utils.c_div(a, 10) for a in index.armor]
    old = {"armor": weak, "act": index.act | ActFlag.CLERIC}
    pet = _pet(index.vnum, **old)
    assert pet.armor == list(index.armor)
    assert not pet.act & ActFlag.CLERIC
    assert _pet(index.vnum, repair=False, **old).armor == weak
    # An armor spell on top: not the bug's value.
    spelled = [a - 20 for a in weak]
    assert _pet(index.vnum, armor=spelled).armor == spelled


def test_a_pet_whose_index_is_a_cleric_stays_one():
    cleric = next(t for t in instance.npc_templates.values() if t.act & ActFlag.CLERIC)
    assert _pet(cleric.vnum, act=int(cleric.act)).act & ActFlag.CLERIC
