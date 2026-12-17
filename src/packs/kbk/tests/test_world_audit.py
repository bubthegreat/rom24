"""tools/audit_world.py finds no error in KBK's world.

The audit boots the pack in a child process of its own, so this test runs in
the main suite too. The fixes are in tools/area_fixes.json, which
convert_areas.py applies.
"""

import json
import os
import pathlib
import subprocess
import sys

import pytest

ROOT = pathlib.Path(__file__).parents[4]


@pytest.fixture(scope="module")
def report(tmp_path_factory):
    home = tmp_path_factory.mktemp("audit")
    env = {k: v for k, v in os.environ.items() if not k.startswith(("PYROM_", "ROM24_"))} | {"HOME": str(home)}
    done = subprocess.run(
        [sys.executable, str(ROOT / "tools" / "audit_world.py"), "kbk", "--json"],
        cwd=home,
        env=env,
        capture_output=True,
        text=True,
        timeout=600,
    )
    assert done.returncode in (0, 1), done.stderr
    return json.loads(done.stdout)["kbk"]


def test_kbk_has_no_error(report):
    assert report["errors"] == []


def test_air_is_reached_the_way_stock_reaches_it(report):
    """air.are is in the game (area_fixes.json). KBK kept Midgaard's "In the
    air..." (3057) but cut its exits; area_fixes.json gives back stock's:
    Temple Square 3005 up to 3057, 3057 up to air's 1017 and down to 3005."""
    notes = report["notes"]
    assert not any(note.startswith("one-way exit: 1017 down") for note in notes)
    assert not any(note.startswith("one-way exit: 3057") for note in notes)
    assert "unreachable room: 1017" not in notes
    assert "unreachable room: 3057" not in notes


# The areas area.lst leaves out that the pack loads (area_fixes.json), by the
# vnums of their files.
JOINED = {
    "astral": (7700, 7799),
    "catacomb": (2000, 2099),
    "drow": (5100, 5199),
    "marsh": (8300, 8399),
    "moria": (3900, 4199),
    "nirvana": (9000, 9099),
    "pyramid": (8700, 8799),
    "sewer": (7000, 7499),
}
# Two rooms the sewer's builder never joined, in stock ROM too.
APART = {7130, 7301}


def test_the_areas_kbk_left_out_are_reached(report):
    vnums = {int(note.split()[2]) for note in report["notes"] if note.startswith("unreachable room: ")}
    apart = {vnum for vnum in vnums if any(low <= vnum <= high for low, high in JOINED.values())}
    assert apart == APART
    assert not {vnum for vnum in vnums if 6500 <= vnum <= 6599}  # the dwarves, whose only way in was Moria
    assert 23600 in vnums  # newcity is one room with no name, and no exits
