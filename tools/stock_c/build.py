"""Build stock ROM 2.4b6 C with the harness patches.

Usage::

    uv run python tools/stock_c/build.py [--out DIR]

It copies ``.superpowers/ref/rom24b6/{src,area,player,gods,log,doc}`` into
the output dir (default ``.superpowers/stock_c``), applies
``tools/stock_c/patches/*.patch`` in name order and runs ``make`` with
``PROF`` (below). The binary path is the only thing printed on stdout;
patch and make output goes to stderr.

Each run deletes the output dir and starts again from a fresh copy, so
running it twice is safe. It refuses to delete a dir that it did not
make (one without the marker file). The reference tree is only read.
See tools/stock_c/README.md.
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
REF = REPO / ".superpowers" / "ref" / "rom24b6"
OUT = REPO / ".superpowers" / "stock_c"
PATCHES = KIT / "patches"
SUBDIRS = ("src", "area", "player", "gods", "log", "doc")
BINARY = OUT / "src" / "rom"
MARKER = ".stock_c_build"
# make's PROF (C_FLAGS and L_FLAGS both read it): stock's "-O -g", plus a
# fixed load address, so a return address in the RNG trace
# (0003-rngtrace.patch) resolves with `addr2line -f -e src/rom`. x86-64's
# __builtin_return_address(0) needs no frame pointer, and fewer flags move
# less of stock's undefined behavior.
PROF = "-O -g -no-pie"


class BuildError(Exception):
    """The build could not finish; the message says which step failed."""


def _clear(out: pathlib.Path) -> None:
    if not out.exists():
        return
    if any(out.iterdir()) and not (out / MARKER).is_file():
        raise BuildError("%s exists and was not made by build.py (no %s); not deleting it" % (out, MARKER))
    shutil.rmtree(out)


def _run(cmd: list[str]) -> None:
    # Tool output goes to stderr (fd 2), so stdout holds only the binary path.
    done = subprocess.run(cmd, stdout=2, stderr=2)
    if done.returncode != 0:
        raise BuildError("%s failed with exit code %d" % (" ".join(cmd), done.returncode))


def build(out: str | os.PathLike[str] = OUT, ref: str | os.PathLike[str] = REF) -> pathlib.Path:
    """Make a fresh patched copy in ``out``, run make, return the binary path."""
    out = pathlib.Path(out).resolve()
    ref = pathlib.Path(ref).resolve()
    missing = [sub for sub in SUBDIRS if not (ref / sub).is_dir()]
    if missing:
        raise BuildError("stock reference tree %s lacks %s" % (ref, ", ".join(missing)))
    patches = sorted(PATCHES.glob("*.patch"))
    if not patches:
        raise BuildError("no patches in %s" % PATCHES)

    _clear(out)
    out.mkdir(parents=True)
    (out / MARKER).write_text("made by tools/stock_c/build.py; deleted and rebuilt on each run\n")
    for sub in SUBDIRS:
        shutil.copytree(ref / sub, out / sub, symlinks=True)

    for patch in patches:
        # --ignore-whitespace: the patches keep stock's trailing whitespace
        # in their context lines; a whitespace-stripping editor or hook
        # must not break them. --fuzz=0: every context line must match, so
        # a drifted reference tree fails here instead of taking a hunk at
        # the wrong place.
        _run(
            [
                "patch",
                "-p1",
                "--batch",
                "--forward",
                "--fuzz=0",
                "--ignore-whitespace",
                "--no-backup-if-mismatch",
                "-d",
                str(out),
                "-i",
                str(patch),
            ]
        )

    _run(["make", "-C", str(out / "src"), "-j%d" % (os.cpu_count() or 1), "PROF=%s" % PROF])
    binary = out / "src" / "rom"
    if not binary.is_file():
        raise BuildError("make finished but %s is missing" % binary)
    return binary


def main(argv: Sequence[str] | None = None) -> int:
    """Command line: build the stock C game with the harness patches, and print the path of the binary. Gives 1 on a
    build error.
    """
    parser = argparse.ArgumentParser(description="Build stock ROM 2.4b6 C with the harness patches.")
    parser.add_argument("--out", default=str(OUT), help="output dir (default: %(default)s)")
    parser.add_argument("--ref", default=str(REF), help="stock reference tree (default: %(default)s)")
    args = parser.parse_args(argv)
    try:
        binary = build(args.out, args.ref)
    except BuildError as exc:
        print("build.py: %s" % exc, file=sys.stderr)
        return 1
    print(binary)
    return 0


if __name__ == "__main__":
    sys.exit(main())
