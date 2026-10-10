"""Wave 3 Task 17: the stock save.c and recycle.c audit.

Stock save_char_obj writes the whole character every time it is called:
fwrite_char, then fwrite_obj for what it carries, then fwrite_pet. Then
load_char_obj (new_char, new_pcdata, a few defaults) and fread_char,
fread_obj and fread_pet read it back, with the fixups at the end of
load_char_obj. The port keeps a JSON pfile (PORT-DESIGN). These tests check
the meaning of a save and a load, not the file format. Each test names the
stock lines it follows.
"""
import json
import os

import pytest

from helpers import _room, make_pc, run, spawn_item
from test_new_character_login import (  # noqa: F401 (new_login is a fixture)
    _connect,
    _creation,
    _create_and_quit,
    _log_back_in,
    _pfile_dir,
    _play,
    _type,
    new_login,
)

from rom24 import (
    comm,
    const,
    game_utils,
    handler_game,
    handler_item,
    handler_pc,
    instance,
    merc,
    nanny,
    object_creator,
    pet_persist,
    settings,
    world_classes,
)

PC_KEY = "__class__/rom24.handler_pc.Pc"
ITEM_KEY = "__class__/rom24.handler_item.Items"


def _player_path(name):
    return os.path.join(_pfile_dir(name), "player.json")


def _read_pfile(name):
    with open(_player_path(name)) as fp:
        return json.load(fp)[PC_KEY]


def _edit_pfile(name, **fields):
    with open(_player_path(name)) as fp:
        data = json.load(fp)
    data[PC_KEY].update(fields)
    with open(_player_path(name), "w") as fp:
        json.dump(data, fp)


def _item_path(name, item_id):
    return os.path.join(_pfile_dir(name), "inventory", "%d-item.json" % item_id)


def _edit_item_file(name, item_id, **fields):
    with open(_item_path(name, item_id)) as fp:
        data = json.load(fp)
    data[ITEM_KEY].update(fields)
    with open(_item_path(name, item_id), "w") as fp:
        json.dump(data, fp)


def _quit_to_disk(pc):
    """Save the character and take it (and what it carries) out of the
    world, as do_quit does, so its pfile can load again."""
    pc.save()
    pc.extract(True)


def _load(name):
    loaded = handler_pc.Pc.load(name)
    assert loaded is not None
    return loaded


def _reload(pc):
    name = pc.name
    _quit_to_disk(pc)
    return _load(name)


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


def _aff(sn, **kw):
    fields = dict(
        where=merc.TO_AFFECTS,
        type=sn,
        level=10,
        duration=5,
        location=merc.APPLY_NONE,
        modifier=0,
        bitvector=0,
    )
    fields.update(kw)
    return handler_game.AFFECT_DATA(**fields)


# --- save_char_obj (save.c 106-157) -----------------------------------------


def test_a_second_save_within_five_minutes_is_still_written(booted_world):
    """save.c 106-157: save_char_obj writes the pfile on every call. The port
    skipped any unforced save within SAVE_LIMITER (300 s) of the last one."""
    pc = make_pc(name="Ausavetwice", level=10)
    pc.gold = 1
    pc.save()
    pc.gold = 777
    pc.save()
    assert _read_pfile("Ausavetwice")["gold"] == 777
    _gone(pc)


def test_a_password_change_reaches_the_pfile_at_once(booted_world):
    """act_info.c do_password ends with save_char_obj, which always writes.
    The port's throttle dropped the new password when the last save was
    under 300 s old, so the old password stayed on disk."""
    pc = make_pc(name="Aupassword", level=10)
    pc.pwd = "oldpass1" if not settings.ENCRYPT_PASSWORD else _hash("oldpass1")
    pc.save()
    out = run(pc, "password oldpass1 newpass2")
    assert "Ok." in out
    expected = "newpass2" if not settings.ENCRYPT_PASSWORD else _hash("newpass2")
    assert _read_pfile("Aupassword")["pwd"] == expected
    with open(os.path.join(_pfile_dir("Aupassword"), "login.json")) as fp:
        assert json.load(fp)["pwd"] == expected
    _gone(pc)


def _hash(text):
    import hashlib

    return hashlib.sha512(text.encode()).hexdigest()


def test_keys_maps_and_items_too_high_are_not_saved(booted_world):
    """save.c fwrite_obj 420-423 ("Castrate storage characters"): a key, a
    map whose value[0] is 0, and any object other than a container more
    than two levels above the character are not written, nor what they
    hold. A container is kept whatever its level."""
    pc = make_pc(name="Aucastrate", level=10)
    key = spawn_item(3120, pc)
    blank_map = spawn_item(3162, pc)
    blank_map.value[0] = 0
    real_map = spawn_item(3163, pc)
    too_high = spawn_item(3005, pc)  # level 42 scimitar
    just_ok = spawn_item(3005, pc)
    just_ok.level = 12  # ch->level < obj->level - 2 is false at 12
    high_bag = spawn_item(1396, pc)  # level 50 container: kept
    bag = spawn_item(3032, pc)
    key_in_bag = spawn_item(3121, bag)
    sword_in_bag = spawn_item(3022, bag)
    held = spawn_item(3005, pc)  # level 42, worn: the slot is not kept
    pc.slots._equipped["held"] = held.instance_id

    kept = {real_map.instance_id, just_ok.instance_id, high_bag.instance_id, bag.instance_id}
    lost = {key.instance_id, blank_map.instance_id, too_high.instance_id, held.instance_id}
    loaded = _reload(pc)
    try:
        assert set(loaded.inventory) == kept
        assert not lost & set(instance.items)
        assert loaded.slots._equipped["held"] is None
        new_bag = instance.items[bag.instance_id]
        assert new_bag.inventory == [sword_in_bag.instance_id]
        assert key_in_bag.instance_id not in instance.items
    finally:
        _gone(loaded)


def test_a_save_leaves_no_file_for_an_object_no_longer_carried(booted_world):
    """save.c 136-155: each save rewrites the one pfile, so an object the
    character no longer carries is not in it. The port left the old item
    files in inventory/ for ever (430 of them in one test pfile)."""
    pc = make_pc(name="Austale", level=10)
    sword = spawn_item(3022, pc)
    pc.save()
    assert os.path.isfile(_item_path("Austale", sword.instance_id))
    pc.get(sword)
    _room(3001).put(sword)
    pc.save()
    assert not os.path.isfile(_item_path("Austale", sword.instance_id))
    # Picked up again, unchanged: it must be written again.
    sword.in_room.get(sword)
    pc.put(sword)
    pc.save()
    assert os.path.isfile(_item_path("Austale", sword.instance_id))
    _gone(pc)


# --- fwrite_char (save.c 164-327) -------------------------------------------


def test_negative_coins_are_saved_as_zero(booted_world):
    """save.c 205-212: Gold and Silv are written as 0 unless positive."""
    pc = make_pc(name="Aucoins", level=10)
    pc.gold = -5
    pc.silver = -7
    pc.save()
    data = _read_pfile("Aucoins")
    assert (data["gold"], data["silver"]) == (0, 0)
    _gone(pc)


def test_a_fighting_position_is_saved_as_standing(booted_world):
    """save.c 225-226: Pos is POS_STANDING when the character is fighting,
    whether or not it still has a fighting target."""
    pc = make_pc(name="Aufightpos", level=10)
    pc.position = merc.POS_FIGHTING
    pc.save()
    assert _read_pfile("Aufightpos")["position"] == merc.POS_STANDING
    assert pc.position == merc.POS_FIGHTING  # the live character is untouched
    _gone(pc)


def test_the_version_written_is_always_five(booted_world):
    """save.c 174: `Vers 5`, whatever ch->version was read as."""
    pc = make_pc(name="Auversion", level=10)
    pc.version = 3
    pc.save()
    assert _read_pfile("Auversion")["version"] == 5
    assert pc.version == 3
    _gone(pc)


def test_a_character_in_no_room_is_saved_in_the_temple(booted_world):
    """save.c 197-201: Room is 3001 when ch->in_room is NULL."""
    pc = make_pc(name="Aunoroom", level=10)
    pc.in_room.get(pc)
    pc.save()
    data = _read_pfile("Aunoroom")
    assert data["_room_vnum"] == merc.ROOM_VNUM_TEMPLE
    _gone(pc)


def test_an_affect_of_no_skill_is_not_saved(booted_world):
    """save.c 309-312: an affect whose type is not a skill is skipped."""
    pc = make_pc(name="Aubadaff", level=10)
    pc.affected.insert(0, _aff("no such skill"))
    pc.affected.insert(0, _aff("bless"))
    pc.save()
    types = [a["__class__/rom24.handler_game.AFFECT_DATA"]["type"] for a in _read_pfile("Aubadaff")["affected"]]
    assert types == ["bless"]
    _gone(pc)


# --- fread_char and load_char_obj (save.c 539-693, 727-1126) ----------------


def test_aliases_keep_their_order(booted_world):
    """save.c 281-289 writes the aliases in array order and fread_char
    774-788 reads them back in that order, at most MAX_ALIAS of them."""
    pc = make_pc(name="Aualias", level=10)
    pc.alias = {"zz": "say last", "aa": "say first", "mm": "say middle"}
    loaded = _reload(pc)
    try:
        assert list(loaded.alias.items()) == [
            ("zz", "say last"),
            ("aa", "say first"),
            ("mm", "say middle"),
        ]
    finally:
        _gone(loaded)


def test_too_many_aliases_are_cut_at_max_alias(booted_world):
    """save.c fread_char 776-781: past MAX_ALIAS the line is skipped."""
    pc = make_pc(name="Aualiasmax", level=10)
    pc.save()
    _edit_pfile(
        "Aualiasmax",
        alias=[["a%d" % i, "say %d" % i] for i in range(merc.MAX_ALIAS + 2)],
    )
    pc.extract(True)
    loaded = _load("Aualiasmax")
    try:
        assert list(loaded.alias) == ["a%d" % i for i in range(merc.MAX_ALIAS)]
    finally:
        _gone(loaded)


def test_old_dict_aliases_still_load(booted_world):
    """A pfile written before the alias order was kept holds a dict."""
    pc = make_pc(name="Aualiasold", level=10)
    pc.save()
    _edit_pfile("Aualiasold", alias={"bb": "say b", "aa": "say a"})
    pc.extract(True)
    loaded = _load("Aualiasold")
    try:
        assert loaded.alias == {"bb": "say b", "aa": "say a"}
    finally:
        _gone(loaded)


# --- the room (fread_char 1036-1043, nanny CON_READ_MOTD) --------------------


# --- fwrite_obj / fread_obj (save.c 405-532, 1344-1664) ----------------------


# --- fwrite_pet / fread_pet (save.c 330-400, 1129-1340) ----------------------

PET_SHOP_ROOM = 3031


def _player_with_pet(d, name):
    """Create `name`, buy a kitten in the pet shop, and return the live
    character and its pet."""
    for line in _creation(name):
        _type(d, line)
    assert d.is_connected(nanny.con_playing)
    ch = d.character
    ch.in_room.get(ch)
    _room(PET_SHOP_ROOM).put(ch)
    ch.gold = 50
    _play(d, "buy kitten")
    assert ch.pet is not None
    return ch, instance.characters[ch.pet]


# --- recycle.c new_char / new_pcdata / get_pc_id ------------------------------


