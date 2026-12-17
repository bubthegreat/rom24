"""A game has one world and one set of packs, so the tests of this pack in the
game run in a process of their own."""

import os
import pathlib
import subprocess
import sys

import pytest

from rom24 import settings


@pytest.mark.skipif("kbk" in settings.PACKS, reason="this is that process")
def test_the_pack_in_the_game():
    root = pathlib.Path(__file__).parents[4]
    ran = subprocess.run(
        [
            sys.executable,
            "-m",
            "pytest",
            "--no-cov",
            "-q",
            "-p",
            "no:cacheprovider",
            "-p",
            "no:xdist",
            "src/packs/kbk/tests/in_game",
        ],
        cwd=root,
        capture_output=True,
        text=True,
        env={**os.environ, "PYROM_PACKS": "kbk"},
    )
    assert ran.returncode == 0, ran.stdout[-6000:] + ran.stderr[-2000:]
    assert " passed" in ran.stdout and "skipped" not in ran.stdout.splitlines()[-1]
