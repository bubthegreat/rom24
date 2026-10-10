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


# --- fwrite_char (save.c 164-327) -------------------------------------------


# --- fread_char and load_char_obj (save.c 539-693, 727-1126) ----------------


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


