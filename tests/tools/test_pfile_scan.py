"""Task 8 (parity wave 5, backlog Data 1): a read-only scan for stale extra
descriptions in pfiles.

The scan agrees with the load (`handler_item.split_index_tail` and
`Items._read_from_pfile`): it reads each unmarked object file's saved
extra-description list and compares its tail's keywords with the live
area index's, using real area vnums so the index lookup is the real one
(vnum 3702, Midgaard's practice sword, has one index extra description,
"sword"; vnum 602 has none)."""

import hashlib
import json
from pathlib import Path

import pytest

from tools import pfile_scan

VNUM_WITH_ED = 3702  # Midgaard practice sword index: one extra descr, "sword".
VNUM_NO_ED = 602  # An index with no extra descriptions at all.

_ED_KEY = "__class__/rom24.world_classes.ExtraDescrData"
_ITEMS_KEY = "__class__/rom24.handler_item.Items"


def _ed(keyword, description="placeholder text"):
    return {_ED_KEY: {"keyword": keyword, "description": description}}


def _item_file(vnum, extra_descr, ed_own_only=None):
    inner = {
        "vnum": vnum,
        "extra_descr": extra_descr,
        "instance_id": 1,
        "inventory": [],
    }
    if ed_own_only is not None:
        inner["ed_own_only"] = ed_own_only
    return {_ITEMS_KEY: inner}


def tree_hash(root):
    h = hashlib.sha256()
    for path in sorted(Path(root).rglob("*")):
        h.update(str(path.relative_to(root)).encode())
        if path.is_file():
            h.update(path.read_bytes())
    return h.hexdigest()


def section_lines(out, title):
    """The lines under one section title, up to the next blank line."""
    lines = out.splitlines()
    start = lines.index(title) + 1
    end = lines.index("", start) if "" in lines[start:] else len(lines)
    return "\n".join(lines[start:end])


@pytest.fixture
def scan_tree(tmp_path):
    """Writes one object file per scan case into
    tmp_path/<x>/<Name>/inventory/, plus one marked file and one clean
    unmarked file that must not be listed. Returns (tmp_path, expected),
    where expected is [(section title, file name), ...] for the three
    listed cases."""
    inv = tmp_path / "t" / "TestChar" / "inventory"
    inv.mkdir(parents=True)

    # Case 1: OWN ENTRIES BEFORE A COPY. An own entry sits before a tail
    # whose keyword matches the index's ("sword"); unmarked.
    own_before_copy = _item_file(
        VNUM_WITH_ED,
        [_ed("hilt"), _ed("sword")],
    )
    (inv / "own-before-copy-item.json").write_text(json.dumps(own_before_copy))

    # Case 2: NO INDEX COPY AT THE END. The list's tail keyword does not
    # match the index's ("sword"); unmarked.
    no_index_copy = _item_file(VNUM_WITH_ED, [_ed("notsword")])
    (inv / "no-index-copy-item.json").write_text(json.dumps(no_index_copy))

    # Case 3: INDEX HAS NONE. The index (vnum 602) has no extra
    # descriptions, but the list is not empty; unmarked.
    index_has_none = _item_file(VNUM_NO_ED, [_ed("stray")])
    (inv / "index-has-none-item.json").write_text(json.dumps(index_has_none))

    # Marked: holds the same shape as case 1, but "ed_own_only" says the
    # load already handles it. Must never be listed.
    marked = _item_file(
        VNUM_WITH_ED,
        [_ed("hilt"), _ed("sword")],
        ed_own_only=True,
    )
    (inv / "marked-item.json").write_text(json.dumps(marked))

    # Clean: unmarked, and its list is only the index's current tail (no
    # own entries before it). This is the common, healthy case. Must
    # never be listed.
    clean = _item_file(VNUM_WITH_ED, [_ed("sword")])
    (inv / "clean-item.json").write_text(json.dumps(clean))

    expected = [
        ("OWN ENTRIES BEFORE A COPY", "own-before-copy-item.json"),
        ("NO INDEX COPY AT THE END", "no-index-copy-item.json"),
        ("INDEX HAS NONE", "index-has-none-item.json"),
    ]
    return tmp_path, expected


def test_each_case_is_listed_once_and_nothing_else(scan_tree, capsys):
    root, expected = scan_tree
    before = tree_hash(root)
    pfile_scan.main([str(root)])
    out = capsys.readouterr().out
    for section, path in expected:
        assert path in section_lines(out, section)
    assert "clean-item.json" not in out
    assert "marked-item.json" not in out
    assert tree_hash(root) == before


def test_exits_zero(scan_tree):
    root, _ = scan_tree
    assert pfile_scan.main([str(root)]) == 0


def test_count_line_matches_flagged_total(scan_tree, capsys):
    root, expected = scan_tree
    pfile_scan.main([str(root)])
    out = capsys.readouterr().out
    lines = [line for line in out.splitlines() if line.strip()]
    count_line = lines[-1]
    assert str(len(expected)) in count_line
