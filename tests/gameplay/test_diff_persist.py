"""Divergences the persistence sweeps found (parity wave 4, Task 17).

A reboot's second boot (tools/difftest s.restart) showed mobs of New
Ofcol acting while no player was there (notes and persist sweeps: an RNG
drift right after the logins), and Midgaard's reset crashing on
"'Items' object has no attribute 'exit'" (weather sweep: no area reset
after the first age-15 one). Both came from one port fault: the port
numbers every object with an instance id, and its counter
(settings.INSTANCE_NUM_FILE) is written only on area pulses. A player
made or an object carried since the last pulse was saved with an id the
next boot's world then took again, so loading that pfile put the player
or its object in place of a room or a mob.

Stock has no ids: after a reboot every room, mob and object of the world
is new, and fread_obj (save.c 1344-1664) makes each carried object anew
(create_object), so a pfile never replaces a world object. The port's
boot now starts its counter above every id a pfile holds.
"""

import json
import os

from rom24 import db, instance, settings


def _pfile(player_dir, name, pc_id, item_ids=(), equipment_ids=()):
    folder = os.path.join(player_dir, name[0].lower(), name.capitalize())
    os.makedirs(os.path.join(folder, "inventory"))
    os.makedirs(os.path.join(folder, "equipment"))
    with open(os.path.join(folder, "login.json"), "w") as fp:
        json.dump({"format": 2, "name": name, "id": pc_id}, fp)
    for item_id in item_ids:
        with open(os.path.join(folder, "inventory", "%d-item.json" % item_id), "w") as fp:
            fp.write("{}")
    for item_id in equipment_ids:
        with open(os.path.join(folder, "equipment", "%d-item.json" % item_id), "w") as fp:
            fp.write("{}")


def _boot_counter(tmp_path, monkeypatch, tracker):
    """Run db.init_instance (boot_db's id counter set-up) on a tracker
    file that says ``tracker``; return the counter it leaves."""
    num_file = tmp_path / "instance_tracker.txt"
    num_file.write_text(str(tracker))
    monkeypatch.setattr(settings, "INSTANCE_NUM_FILE", str(num_file))
    monkeypatch.setattr(instance, "max_instance_id", instance.max_instance_id)
    monkeypatch.setattr(instance, "not_to_instance", list(instance.not_to_instance))
    db.init_instance()
    return instance.max_instance_id


def test_boot_counts_above_every_id_a_pfile_holds(tmp_path, monkeypatch):
    player_dir = tmp_path / "pfiles"
    player_dir.mkdir()
    (player_dir / ".difftest").write_text("a marker file, not a pfile\n")
    _pfile(str(player_dir), "Witnessa", 7573, item_ids=(7574, 7580), equipment_ids=(7581,))
    _pfile(str(player_dir), "Stormy", 7600, item_ids=(7602,))
    monkeypatch.setattr(settings, "PLAYER_DIR", str(player_dir))
    # The tracker was last written at 7554, before both players were made.
    assert _boot_counter(tmp_path, monkeypatch, 7554) == 7602


def test_a_tracker_above_every_pfile_id_is_kept(tmp_path, monkeypatch):
    player_dir = tmp_path / "pfiles"
    player_dir.mkdir()
    _pfile(str(player_dir), "Witnessa", 7573, item_ids=(7574,))
    monkeypatch.setattr(settings, "PLAYER_DIR", str(player_dir))
    assert _boot_counter(tmp_path, monkeypatch, 15108) == 15108


def test_an_empty_or_missing_player_dir_leaves_the_tracker(tmp_path, monkeypatch):
    monkeypatch.setattr(settings, "PLAYER_DIR", str(tmp_path / "nobody-here"))
    assert _boot_counter(tmp_path, monkeypatch, 42) == 42


def test_a_broken_stub_or_a_stray_file_does_not_stop_the_boot(tmp_path, monkeypatch):
    player_dir = tmp_path / "pfiles"
    player_dir.mkdir()
    _pfile(str(player_dir), "Witnessa", 7573, item_ids=(7574,))
    broken = player_dir / "b" / "Broken"
    (broken / "inventory").mkdir(parents=True)
    (broken / "login.json").write_text("{not json")
    (broken / "inventory" / "notes.txt").write_text("not an item\n")
    monkeypatch.setattr(settings, "PLAYER_DIR", str(player_dir))
    assert _boot_counter(tmp_path, monkeypatch, 100) == 7574


def test_a_deeply_nested_stub_is_skipped(tmp_path, monkeypatch):
    """json.load raises RecursionError on deep nesting; the boot skips the
    file (Task 17 fix round 1, minor 1)."""
    player_dir = tmp_path / "pfiles"
    player_dir.mkdir()
    _pfile(str(player_dir), "Witnessa", 7573, item_ids=(7574,))
    deep = player_dir / "d" / "Deep"
    deep.mkdir(parents=True)
    (deep / "login.json").write_text("[" * 200000 + "]" * 200000)
    monkeypatch.setattr(settings, "PLAYER_DIR", str(player_dir))
    assert _boot_counter(tmp_path, monkeypatch, 100) == 7574


def test_an_item_file_named_with_other_digits_is_skipped(tmp_path, monkeypatch):
    """ "²" passes str.isdigit but not int(); "٣" passes both. The port
    writes ids in ASCII digits only, so anything else is not an id."""
    player_dir = tmp_path / "pfiles"
    player_dir.mkdir()
    _pfile(str(player_dir), "Witnessa", 7573, item_ids=(7574,))
    inventory = player_dir / "w" / "Witnessa" / "inventory"
    for name in ("²-item.json", "٣٣٣٣٣-item.json", "-item.json", "12.tmp-item.json"):
        (inventory / name).write_text("{}")
    monkeypatch.setattr(settings, "PLAYER_DIR", str(player_dir))
    assert _boot_counter(tmp_path, monkeypatch, 100) == 7574
