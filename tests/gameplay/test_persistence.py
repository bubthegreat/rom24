"""Tier 3: persistence — deep save/load round-trip, and PC death/respawn.

test_e2e_smoke round-trips only name + level. This asserts the parts most
likely to break the JSON codec survive: coin, experience, permanent stats,
carried inventory, and an equipped weapon. Death/respawn checks a slain player
lands at the altar, stays alive, and leaves a corpse behind.
"""
import json
import os
import tempfile

from helpers import make_pc, spawn_item, corpse_in_room
from rom24 import merc, instance, handler_pc, settings, fight


def test_deep_save_load_roundtrip(booted_world):
    """Coin, xp, stats, inventory, and equipment survive a save/load."""
    orig_dir = settings.PLAYER_DIR
    settings.PLAYER_DIR = tempfile.mkdtemp()
    try:
        pc = make_pc(name="Roundtripper", room_vnum=3001, level=25)
        pc.gold = 42
        pc.silver = 7
        pc.exp = 12345
        for i in range(merc.MAX_STATS):
            pc.perm_stat[i] = 17
        spawn_item(3032, pc)                       # a bag in inventory
        sword = spawn_item(3022, pc)               # a long sword, wielded
        pc.equip(sword, True)
        inv_before = len(list(pc.inventory))

        pc.save(force=True)
        loaded = handler_pc.Pc.load("Roundtripper")

        assert loaded is not None, "load returned nothing"
        assert loaded.gold == 42 and loaded.silver == 7, "coin not preserved"
        assert loaded.exp == 12345, "experience not preserved"
        assert loaded.level == 25, "level not preserved"
        assert loaded.perm_stat[0] == 17, "permanent stats not preserved"
        assert len(list(loaded.inventory)) == inv_before, "inventory count changed"
        mh = loaded.get_eq("main_hand")
        assert mh is not None and "sword" in mh.name, "equipped weapon not preserved"
    finally:
        settings.PLAYER_DIR = orig_dir


def test_pc_death_respawns_at_altar(booted_world):
    """A slain player respawns at the altar, alive, leaving a corpse behind."""
    pc = make_pc(name="Doomed", room_vnum=3005, level=10)
    death_room = instance.global_instances[instance.instances_by_room[3005][0]]
    pc.hit = 1
    fight.raw_kill(pc)

    assert pc.in_room.vnum == merc.ROOM_VNUM_ALTAR, (
        "did not respawn at altar (in room %s)" % pc.in_room.vnum
    )
    assert pc.position > merc.POS_DEAD and pc.hit > 0, "player did not survive death"
    assert corpse_in_room(death_room) is not None, "no corpse left where the player died"


# --- Final fix wave: pfile writes are atomic. --------------------------------
# Pc.save_stub and Pc.save wrote login.json and player.json with
# open(path, "w"): the file is truncated first, so a crash or a full disk
# mid-write left a half-written pfile and the character could not load.
# They now write a temp file in the same folder and os.replace it over the
# real one (as the note and ban boards do).

import builtins

import pytest
from rom24.flags import AffectFlag, CommFlag, PlrFlag


def _fail_mid_write(monkeypatch, target_name):
    """Every open() for writing a file named `target_name`, or its temp
    file, writes half the text and then raises, like a full disk."""
    real_open = builtins.open

    class _HalfWriter:
        def __init__(self, fp):
            self._fp = fp

        def write(self, text):
            self._fp.write(text[: len(text) // 2])
            self._fp.flush()
            raise OSError(28, "No space left on device")

        def __enter__(self):
            return self

        def __exit__(self, *exc):
            self._fp.close()
            return False

        def __getattr__(self, name):
            return getattr(self._fp, name)

    def fake_open(path, mode="r", *args, **kwargs):
        fp = real_open(path, mode, *args, **kwargs)
        name = os.path.basename(str(path))
        if "w" in mode and name.startswith(target_name):
            return _HalfWriter(fp)
        return fp

    monkeypatch.setattr(builtins, "open", fake_open)


@pytest.mark.parametrize("target_name", ["login.json", "player.json"])
def test_failed_pfile_write_leaves_the_old_file_intact(booted_world, target_name):
    pc = make_pc(name="Atomicsaver" + target_name[0])
    pc.save(force=True)
    folder = handler_pc.pfile_dir(pc.name)
    path = os.path.join(folder, target_name)
    with open(path) as fp:
        before = fp.read()

    pc.level += 1  # the next save writes different text
    pc.pwd = "changed"
    # Its own MonkeyPatch: the test's one also holds the conftest's
    # PLAYER_DIR redirect, which must stay in place.
    with pytest.MonkeyPatch.context() as mp:
        _fail_mid_write(mp, target_name)
        with pytest.raises(OSError):
            pc.save(force=True)

    with open(path) as fp:
        assert fp.read() == before
    json.loads(before)  # still a whole pfile
    assert sorted(os.listdir(folder)) == sorted(
        n for n in os.listdir(folder) if not n.endswith(".tmp")
    )


# --- Wave 3 Task 4 item 1: item files are written atomically too. ------------
# handler_item.Items.save wrote "<id>-item.json" with open(path, "w"): the
# same truncate-first bug login.json/player.json had. It now goes through
# atomic_file.write_text, the same helper the pfile save above uses.


def test_failed_item_write_leaves_the_old_file_intact(booted_world):
    pc = make_pc(name="Atomicitemsaver")
    bag = spawn_item(3032, pc)
    pc.save()

    folder = os.path.join(handler_pc.pfile_dir(pc.name), "inventory")
    target_name = "%d-item.json" % bag.instance_id
    path = os.path.join(folder, target_name)
    with open(path) as fp:
        before = fp.read()

    bag.short_descr = "a changed bag"  # the next save writes different text
    with pytest.MonkeyPatch.context() as mp:
        _fail_mid_write(mp, target_name)
        with pytest.raises(OSError):
            pc.save()

    with open(path) as fp:
        assert fp.read() == before
    json.loads(before)  # still a whole item file
    assert sorted(os.listdir(folder)) == sorted(
        n for n in os.listdir(folder) if not n.endswith(".tmp")
    )
