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
        cwd=home, env=env, capture_output=True, text=True, timeout=600,
    )
    assert done.returncode in (0, 1), done.stderr
    return json.loads(done.stdout)["kbk"]


def test_kbk_has_no_error(report):
    assert report["errors"] == []


def test_air_loads_and_nothing_leads_there(report):
    """air.are is in the game (area_fixes.json). KBK leads no exit into it, and
    its one way out goes down to Midgaard's "In the air..." (3057), which KBK
    left with no exits: the owner rules on a way in."""
    notes = report["notes"]
    assert "one-way exit: 1017 down -> 3057 (3057 has no up)" in notes
    assert "unreachable room: 1017" in notes
