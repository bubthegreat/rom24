"""tools/audit_world.py: the world audit.

The unit tests give ``audit`` a small made-up world. The last test boots
stock in a child process and pins the errors stock ROM ships with: stock's
areas must not change, so a new error fails the test, and a fixed one does too
(take it off the list).
"""

from __future__ import annotations

import json
import os
import subprocess
import sys
from pathlib import Path

from tools import audit_world

ROOT = Path(__file__).resolve().parents[2]


def world(**more):
    """Two rooms of one area joined north-south, and nothing else."""
    found = {
        "start_rooms": [1],
        "areas": {"Test": {"min_vnum": 1, "max_vnum": 99}},
        "rooms": {
            1: {"area": "Test", "exits": {"north": {"to": 2, "key": -1, "flags": []}}},
            2: {"area": "Test", "exits": {"south": {"to": 1, "key": -1, "flags": []}}},
        },
        "mobs": {},
        "objects": {},
        "resets": [],
    }
    found.update(more)
    return found


def keys(findings):
    return [finding.key for finding in findings]


def test_a_clean_world_has_nothing():
    report = audit_world.audit(world())
    assert keys(report.errors) == []
    assert keys(report.notes) == []


def test_an_exit_to_a_missing_room_is_an_error():
    found = world()
    found["rooms"][2]["exits"]["east"] = {"to": 77, "key": -1, "flags": []}
    assert keys(audit_world.audit(found).errors) == ["exit to missing room: 2 east -> 77"]


def test_an_exit_to_nowhere_is_a_note():
    """Stock fix_exits: a vnum of 0 or less leads nowhere, quietly."""
    found = world()
    found["rooms"][2]["exits"]["east"] = {"to": -1, "key": -1, "flags": []}
    report = audit_world.audit(found)
    assert keys(report.errors) == []
    assert keys(report.notes) == ["exit to nowhere: 2 east -> -1"]


def test_a_one_way_exit_is_a_note():
    found = world()
    found["rooms"][3] = {"area": "Test", "exits": {}}
    found["rooms"][2]["exits"]["up"] = {"to": 3, "key": -1, "flags": []}
    found["rooms"][3]["exits"]["west"] = {"to": 1, "key": -1, "flags": []}
    report = audit_world.audit(found)
    assert keys(report.errors) == []
    assert keys(report.notes) == [
        "one-way exit: 2 up -> 3 (3 has no down)",
        "one-way exit: 3 west -> 1 (1 has no east)",
    ]


def test_a_reverse_exit_to_another_room_is_a_note():
    found = world()
    found["rooms"][3] = {"area": "Test", "exits": {"south": {"to": 1, "key": -1, "flags": []}}}
    found["rooms"][1]["exits"]["west"] = {"to": 3, "key": -1, "flags": []}
    found["rooms"][3]["exits"]["east"] = {"to": 2, "key": -1, "flags": []}
    notes = keys(audit_world.audit(found).notes)
    assert "one-way exit: 1 west -> 3 (3 east -> 2)" in notes


def test_a_locked_door_nothing_opens_is_an_error():
    """No key, no pick (key -1, or pickproof) and no pass door (nopass)."""
    found = world()
    found["rooms"][1]["exits"]["north"] = {"to": 2, "key": -1, "flags": ["isdoor", "closed", "locked", "nopass"]}
    found["rooms"][2]["exits"]["south"] = {
        "to": 1,
        "key": 0,
        "flags": ["isdoor", "closed", "locked", "pickproof", "nopass"],
    }
    assert keys(audit_world.audit(found).errors) == [
        "locked door with no key: 1 north",
        "locked door with no key: 2 south",
    ]


def test_a_locked_side_whose_other_side_takes_a_key_is_an_error():
    """The key opens the door from one side only: who goes in with it is
    locked in at the next reset."""
    found = world(objects={5: {"area": "Test", "item_type": "key", "value": [0, 0, 0, 0, 0]}})
    found["rooms"][1]["exits"]["north"] = {"to": 2, "key": 5, "flags": ["isdoor", "closed", "locked"]}
    found["rooms"][2]["exits"]["south"] = {"to": 1, "key": -1, "flags": ["isdoor", "closed", "locked"]}
    assert keys(audit_world.audit(found).errors) == ["locked door with no key: 2 south (the other side takes 5)"]


def test_a_locked_door_a_pick_or_pass_door_opens_is_a_note():
    """Stock do_pick: a key of 0 may be picked, -1 not; pass door goes
    through a door that is not nopass."""
    found = world()
    found["rooms"][1]["exits"]["north"] = {"to": 2, "key": 0, "flags": ["isdoor", "closed", "locked", "nopass"]}
    found["rooms"][2]["exits"]["south"] = {"to": 1, "key": -1, "flags": ["isdoor", "closed", "locked", "pickproof"]}
    report = audit_world.audit(found)
    assert keys(report.errors) == []
    assert keys(report.notes) == [
        "locked door only a pick or pass door opens: 1 north",
        "locked door only a pick or pass door opens: 2 south",
    ]


def test_a_door_a_reset_locks_needs_a_key_too():
    found = world(resets=[{"area": "Test", "command": "D", "arg1": 1, "arg2": 0, "arg3": 2, "arg4": 0}])
    found["rooms"][1]["exits"]["north"]["flags"] = ["isdoor", "nopass"]
    found["rooms"][2]["exits"]["south"]["flags"] = ["isdoor", "nopass"]
    assert keys(audit_world.audit(found).errors) == ["locked door with no key: 1 north"]


def test_a_key_no_object_has_is_an_error():
    found = world(objects={5: {"area": "Test", "item_type": "key", "value": [0, 0, 0, 0, 0]}})
    found["rooms"][1]["exits"]["north"] = {"to": 2, "key": 6, "flags": ["isdoor", "closed", "locked"]}
    found["rooms"][2]["exits"]["south"] = {"to": 1, "key": 5, "flags": ["isdoor", "closed", "locked"]}
    assert keys(audit_world.audit(found).errors) == ["key is no object: 1 north key 6"]


def test_a_door_on_one_side_only_is_an_error():
    found = world()
    found["rooms"][1]["exits"]["north"]["flags"] = ["isdoor"]
    assert keys(audit_world.audit(found).errors) == ["door on one side only: 1 north (2 south is no door)"]


def test_door_sides_that_reset_differently_are_a_note():
    """One side resets locked, the other open: opening either opens both,
    so it may be meant, but it is worth a look."""
    found = world(
        objects={5: {"area": "Test", "item_type": "key", "value": [0, 0, 0, 0, 0]}},
        resets=[{"area": "Test", "command": "D", "arg1": 1, "arg2": 0, "arg3": 2, "arg4": 0}],
    )
    found["rooms"][1]["exits"]["north"] = {"to": 2, "key": 5, "flags": ["isdoor"]}
    found["rooms"][2]["exits"]["south"] = {"to": 1, "key": 5, "flags": ["isdoor", "closed"]}
    report = audit_world.audit(found)
    assert keys(report.errors) == []
    assert keys(report.notes) == ["door sides differ: 1 north locked, 2 south closed"]


def test_resets_that_name_missing_things_are_errors():
    resets = [
        {"command": "M", "arg1": 10, "arg2": 1, "arg3": 1, "arg4": 1},
        {"command": "M", "arg1": 11, "arg2": 1, "arg3": 50, "arg4": 1},
        {"command": "G", "arg1": 20, "arg2": -1, "arg3": 0, "arg4": 0},
        {"command": "E", "arg1": 21, "arg2": -1, "arg3": 16, "arg4": 0},
        {"command": "O", "arg1": 21, "arg2": 0, "arg3": 60, "arg4": 0},
        {"command": "P", "arg1": 20, "arg2": 1, "arg3": 22, "arg4": 1},
        {"command": "D", "arg1": 70, "arg2": 0, "arg3": 1, "arg4": 0},
        {"command": "D", "arg1": 2, "arg2": 0, "arg3": 1, "arg4": 0},
        {"command": "D", "arg1": 1, "arg2": 0, "arg3": 1, "arg4": 0},
        {"command": "R", "arg1": 80, "arg2": 6, "arg3": 0, "arg4": 0},
    ]
    found = world(
        mobs={11: "Test"},
        objects={21: {"area": "Test", "item_type": "trash", "value": [0, 0, 0, 0, 0]}},
        resets=[{"area": "Test", **reset} for reset in resets],
    )
    assert keys(audit_world.audit(found).errors) == [
        "reset names missing mob: Test reset 1 M 10",
        "reset names missing room: Test reset 2 M room 50",
        "reset names missing object: Test reset 3 G 20",
        "reset names missing room: Test reset 5 O room 60",
        "reset names missing object: Test reset 6 P 20",
        "reset names missing object: Test reset 6 P container 22",
        "reset names missing room: Test reset 7 D room 70",
        "reset names missing exit: Test reset 8 D 2 north",
        "reset names no door: Test reset 9 D 1 north",
        "reset names missing room: Test reset 10 R room 80",
    ]


def test_a_give_with_no_mob_before_it_is_an_error():
    found = world(
        objects={21: {"area": "Test", "item_type": "trash", "value": [0, 0, 0, 0, 0]}},
        resets=[{"area": "Test", "command": "G", "arg1": 21, "arg2": -1, "arg3": 0, "arg4": 0}],
    )
    assert keys(audit_world.audit(found).errors) == ["reset gives to no mob: Test reset 1 G 21"]


def test_rooms_nothing_reaches_are_notes():
    found = world()
    found["rooms"][3] = {"area": "Test", "exits": {"north": {"to": 4, "key": -1, "flags": []}}}
    found["rooms"][4] = {"area": "Test", "exits": {"south": {"to": 3, "key": -1, "flags": []}}}
    assert keys(audit_world.audit(found).notes) == ["unreachable room: 3", "unreachable room: 4"]


def test_a_portal_a_reset_puts_in_a_room_reaches_its_room():
    found = world(
        objects={30: {"area": "Test", "item_type": "portal", "value": [0, 0, 0, 3, 0]}},
        resets=[{"area": "Test", "command": "O", "arg1": 30, "arg2": 0, "arg3": 2, "arg4": 0}],
    )
    found["rooms"][3] = {"area": "Test", "exits": {}}
    assert keys(audit_world.audit(found).notes) == []


def test_areas_whose_vnums_overlap_are_a_note():
    found = world()
    found["areas"]["Other"] = {"min_vnum": 50, "max_vnum": 150}
    assert keys(audit_world.audit(found).notes) == ["areas overlap: Other 50-150 and Test 1-99"]


def test_a_snapshot_survives_json():
    """The child process writes the snapshot as JSON: the numbers come back."""
    found = json.loads(json.dumps(world()))
    assert keys(audit_world.audit(found).errors) == []


# Stock ROM 2.4's own errors, as the stock areas have them today. Stock's
# areas must not change (the C-differential sweeps compare them with the C
# game), so these stay. A new error, or one gone, fails the test.
STOCK_ERRORS: list[str] = [
    "door on one side only: 937 west (938 east is no door)",
    "door on one side only: 939 up (948 down is no door)",
    "door on one side only: 1124 south (1125 north is no door)",
    "door on one side only: 1134 north (1135 south is no door)",
    "locked door with no key: 1327 south (the other side takes 1323)",
    "door on one side only: 1381 north (1379 south is no door)",
    "door on one side only: 1436 west (1437 east is no door)",
    "key is no object: 1473 north key 1473",
    "key is no object: 1474 north key 1474",
    "key is no object: 1474 south key 1473",
    "key is no object: 1475 north key 1475",
    "key is no object: 1475 south key 1474",
    "key is no object: 1476 south key 1475",
    "door on one side only: 2201 north (2202 south is no door)",
    "key is no object: 2205 east key 2297",
    "door on one side only: 2211 east (2212 west is no door)",
    "door on one side only: 2222 west (2232 east is no door)",
    "key is no object: 2223 west key 2297",
    "door on one side only: 5142 east (5146 west is no door)",
    "door on one side only: 5210 east (5244 west is no door)",
    "door on one side only: 5310 east (5344 west is no door)",
    "door on one side only: 6152 west (6151 east is no door)",
    "door on one side only: 6154 up (6153 down is no door)",
    "door on one side only: 6601 south (6602 north is no door)",
    "key is no object: 6904 west key 3301",
    "door on one side only: 7102 down (7400 up is no door)",
    "door on one side only: 7207 west (7204 east is no door)",
    "door on one side only: 8306 west (8305 east is no door)",
    "locked door with no key: 8727 east (the other side takes 8712)",
    "door on one side only: 9138 north (9139 south is no door)",
    "door on one side only: 9522 north (9667 south is no door)",
    "door on one side only: 9531 east (9668 west is no door)",
    "key is no object: 9594 south key 7901",
    "door on one side only: 9653 north (9544 south is no door)",
    "door on one side only: 9672 south (9671 north is no door)",
    "door on one side only: 9677 south (9676 north is no door)",
    "door on one side only: 9682 south (9681 north is no door)",
    "door on one side only: 9682 west (9687 east is no door)",
    "door on one side only: 9687 north (9688 south is no door)",
    "door on one side only: 9689 north (9690 south is no door)",
    "door on one side only: 9689 south (9688 north is no door)",
]


def test_stock_has_only_its_known_errors(tmp_path):
    env = {k: v for k, v in os.environ.items() if not k.startswith(("PYROM_", "ROM24_"))} | {"HOME": str(tmp_path)}
    done = subprocess.run(
        [sys.executable, str(ROOT / "tools" / "audit_world.py"), "stock", "--json"],
        cwd=tmp_path,
        env=env,
        capture_output=True,
        text=True,
        timeout=600,
    )
    assert done.returncode in (0, 1), done.stderr
    report = json.loads(done.stdout)["stock"]
    assert report["errors"] == STOCK_ERRORS
