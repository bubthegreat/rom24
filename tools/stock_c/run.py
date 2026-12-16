"""Start a stock ROM 2.4b6 C server from the build that build.py made.

``start(port, workdir, seed, epoch, lockstep_port)`` lays out a private
copy of the game under ``workdir`` and returns the running
``subprocess.Popen``::

    workdir/area/      a copy of the build's area/ (the server's cwd)
    workdir/player/    pfiles (stock PLAYER_DIR "../player/")
    workdir/gods/      immortal logs (stock GOD_DIR "../gods/")
    workdir/log/
    workdir/src/rom    a copy of the binary, run as ../src/rom <port>
    workdir/rom.log    the server's stdout and stderr

The environment turns on the harness hooks of 0002-harness.patch:
``ROM_HARNESS=1 ROM_SEED=<seed> ROM_EPOCH=<epoch>
ROM_LOCKSTEP_PORT=<lockstep_port>``. A ``None`` value leaves that one
variable out: no ``lockstep_port`` means the server runs in real time.
With the harness on, ``rng_trace=<path>`` adds ``ROM_RNGTRACE=<path>``
(made absolute), the RNG draw trace of 0003-rngtrace.patch.
``TZ=UTC`` fixes what ``ctime()`` prints. ``harness=False`` sets none of
the ROM_* variables, which is plain stock behavior.

The caller owns the process: kill it and wait for it when done. Nothing
here touches the repo's players dir. See tools/stock_c/README.md for the
lockstep protocol.

As a script it starts one server and waits for it::

    uv run python tools/stock_c/run.py --port 4100 --workdir /tmp/stock
"""

from __future__ import annotations

import argparse
import os
import pathlib
import shutil
import subprocess
import sys
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from collections.abc import Sequence

KIT = pathlib.Path(__file__).resolve().parent
REPO = KIT.parents[1]
BUILD = REPO / ".superpowers" / "stock_c"
HARNESS_VARS = ("ROM_HARNESS", "ROM_SEED", "ROM_EPOCH", "ROM_LOCKSTEP_PORT", "ROM_RNGTRACE")


def start(
    port: int,
    workdir: str | os.PathLike[str],
    seed: int | None,
    epoch: int | None,
    lockstep_port: int | None,
    *,
    build: str | os.PathLike[str] = BUILD,
    harness: bool = True,
    rng_trace: str | os.PathLike[str] | None = None,
) -> subprocess.Popen[bytes]:
    """Lay out ``workdir`` and start ``../src/rom <port>`` in ``workdir/area``."""
    build = pathlib.Path(build)
    binary = build / "src" / "rom"
    if not binary.is_file():
        raise FileNotFoundError("no stock C build at %s; run `uv run python tools/stock_c/build.py`" % binary)

    workdir = pathlib.Path(workdir).resolve()
    workdir.mkdir(parents=True, exist_ok=True)
    shutil.copytree(build / "area", workdir / "area", symlinks=True, dirs_exist_ok=True)
    for sub in ("player", "gods", "log", "src"):
        (workdir / sub).mkdir(exist_ok=True)
    shutil.copy2(binary, workdir / "src" / "rom")

    env = {key: value for key, value in os.environ.items() if key not in HARNESS_VARS}
    env["TZ"] = "UTC"
    if harness:
        env["ROM_HARNESS"] = "1"
        for key, value in (("ROM_SEED", seed), ("ROM_EPOCH", epoch), ("ROM_LOCKSTEP_PORT", lockstep_port)):
            if value is not None:
                env[key] = str(int(value))
        if rng_trace is not None:
            # The server's cwd is workdir/area, so the path is made absolute.
            env["ROM_RNGTRACE"] = str(pathlib.Path(rng_trace).resolve())

    with open(workdir / "rom.log", "ab") as log:
        return subprocess.Popen(
            ["../src/rom", str(int(port))],
            cwd=workdir / "area",
            env=env,
            stdin=subprocess.DEVNULL,
            stdout=log,
            stderr=subprocess.STDOUT,
        )


def main(argv: Sequence[str] | None = None) -> int:
    """Start one stock C server from the command line and wait for it. Ctrl-C kills it. Gives its exit code."""
    parser = argparse.ArgumentParser(description="Run one stock ROM 2.4b6 C server.")
    parser.add_argument("--port", type=int, required=True)
    parser.add_argument("--workdir", required=True)
    parser.add_argument("--seed", type=int)
    parser.add_argument("--epoch", type=int)
    parser.add_argument("--lockstep-port", type=int)
    parser.add_argument("--rng-trace", help="write the RNG draw trace (0003-rngtrace.patch) to this file")
    parser.add_argument("--no-harness", action="store_true", help="plain stock: set no ROM_* variable")
    args = parser.parse_args(argv)
    proc = start(
        args.port,
        args.workdir,
        args.seed,
        args.epoch,
        args.lockstep_port,
        harness=not args.no_harness,
        rng_trace=args.rng_trace,
    )
    print("stock C pid %d on port %d; log in %s" % (proc.pid, args.port, pathlib.Path(args.workdir) / "rom.log"))
    try:
        return proc.wait()
    except KeyboardInterrupt:
        proc.kill()
        return proc.wait()


if __name__ == "__main__":
    sys.exit(main())
