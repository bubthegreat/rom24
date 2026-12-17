"""A game has one world and one set of packs, so the tests of this pack in the
game run in a process of their own, with the pack on."""

from __future__ import annotations

import os
import pathlib
import subprocess
import sys

import pytest

from rom24 import settings

PACK = pathlib.Path(__file__).parents[1]


@pytest.mark.skipif("__PACK__" in settings.PACKS, reason="this is that process")
def test_the_pack_in_the_game() -> None:
    """Run this pack's own tests in a second process with the pack on, and fail if they fail or the last line shows a skip."""
    env = {**os.environ, "PYROM_PACKS": "core,__PACK__"}
    if os.path.abspath(PACK.parent) != os.path.abspath(settings.PACKS_DIR):
        env["PYROM_EXTRA_PACKS_DIRS"] = os.pathsep.join([str(PACK.parent), *settings.EXTRA_PACKS_DIRS])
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
            str(PACK / "tests"),
            "--ignore",
            __file__,
        ],
        cwd=settings.INSTALLED_DIR,
        capture_output=True,
        text=True,
        env=env,
        check=False,
    )
    assert ran.returncode == 0, ran.stdout[-6000:] + ran.stderr[-2000:]
    assert " passed" in ran.stdout and "skipped" not in ran.stdout.splitlines()[-1]
