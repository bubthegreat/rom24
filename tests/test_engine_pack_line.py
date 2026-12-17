"""The line between stock and the packs, checked by machine (AGENTS.md).

Stock is the engine (src/rom24) and stock's own pack (src/packs/core). Stock
never names another pack: not in code, not in a comment, not in data. When a
pack needs the engine to act otherwise, the engine gets a generic extension
point (a hook, a registry, a table row) and the pack answers it.

The engine may name "core": core is stock, and the pack loader must know which
pack holds stock's areas. A pack's name must not be a word that stock uses."""

from __future__ import annotations

import json
import pathlib
import re

import pytest

ROOT = pathlib.Path(__file__).resolve().parents[1]
PACKS = ROOT / "src" / "packs"
STOCK = (ROOT / "src" / "rom24", PACKS / "core")


def _other_packs() -> set[str]:
    """The folder name and the manifest name of each pack in src/packs but core."""
    names: set[str] = set()
    for manifest in PACKS.glob("*/pack.json"):
        names |= {manifest.parent.name, json.loads(manifest.read_text(encoding="utf-8"))["name"]}
    return names - {"core"}


def test_stock_names_no_other_pack() -> None:
    names = _other_packs()
    if not names:
        pytest.skip("no pack but core in src/packs")
    # A name as a word of its own: "kbk", "KBK's" and "kbk_skills" count, "kbkfoo" does not.
    word = re.compile(r"(?<![a-z0-9])(?:%s)(?![a-z0-9])" % "|".join(map(re.escape, sorted(names))), re.I)
    named = [
        "%s:%d: %s" % (path.relative_to(ROOT), number, line.strip())
        for top in STOCK
        for path in sorted(top.rglob("*"))
        if path.is_file() and "__pycache__" not in path.parts
        for number, line in enumerate(path.read_bytes().decode("utf-8", "replace").splitlines(), 1)
        if word.search(line)
    ]
    assert named == [], (
        "stock names a pack; give the engine a generic extension point instead (AGENTS.md):\n" + "\n".join(named)
    )
