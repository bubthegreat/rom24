"""Task 8 (parity wave 5, backlog Data 1): a read-only scan for stale extra
descriptions in pfiles.

The scan agrees with the load (`handler_item.split_index_tail` and
`Items._read_from_pfile`): it reads each unmarked object file's saved
extra-description list and compares its tail's keywords with the live
area index's, using real area vnums so the index lookup is the real one
(vnum 3702, Midgaard's practice sword, has one index extra description,
"sword"; vnum 3031 has two, "lantern" and "letters", in that order; vnum
602 has none).

Fix round 1 (task review) adds:
- the marked check reads "ed_own_only"'s value, as the load does
  (handler_item.py:1092, 1148), not just whether the key is present;
- a path that is not an existing directory is an argparse error, not a
  silent, falsely-clean report;
- every file the scan could not classify (no Items object, or no index
  for its vnum) is counted and named, instead of silently dropped; and
- the child process that reads the real area indexes never writes
  outside its own temporary directory, even when the caller's own
  environment points PYROM_PLAYER_DIR/WORLD_DIR/SYSTEM_DIR or HOME
  somewhere real.

Fix round 2 (task review) closes the rest of that last point: a fresh
checkout does not track src/data/docs or src/data/system (`git ls-files`
is empty for both), so settings.py's import-time makedirs created a real
directory inside a fresh clone, or crashed outright inside a read-only
one. `test_fresh_clone_gains_nothing_a_scan_can_leave` and
`test_the_scan_still_runs_from_a_read_only_checkout` run the scan from an
actual `git clone` of this repo to catch exactly that."""

import hashlib
import json
import os
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

from tools import pfile_scan

VNUM_WITH_ED = 3702  # Midgaard practice sword index: one extra descr, "sword".
VNUM_WITH_TWO_ED = 3031  # Midgaard lantern index: two, "lantern" then "letters".
VNUM_NO_ED = 602  # An index with no extra descriptions at all.
VNUM_NO_INDEX = 999999  # No area ships an object with this vnum.

_ED_KEY = "__class__/rom24.world_classes.ExtraDescrData"
_ITEMS_KEY = "__class__/rom24.handler_item.Items"


def _ed(keyword, description="placeholder text"):
    return {_ED_KEY: {"keyword": keyword, "description": description}}


def _item_file(vnum, extra_descr, ed_own_only=None, top_level_marker=None):
    inner = {
        "vnum": vnum,
        "extra_descr": extra_descr,
        "instance_id": 1,
        "inventory": [],
    }
    if ed_own_only is not None:
        inner["ed_own_only"] = ed_own_only
    raw = {_ITEMS_KEY: inner}
    if top_level_marker is not None:
        # A marker outside the Items object (handler_item.py's own save
        # code never puts it there). Must be ignored: the file still
        # reads as unmarked.
        raw["ed_own_only"] = top_level_marker
    return raw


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
    return [line for line in lines[start:end] if line]


def occurrences(out, path):
    return sum(1 for line in out.splitlines() if path in line)


@pytest.fixture
def scan_tree(tmp_path):
    """Writes one object file per scan case into
    tmp_path/<x>/<Name>/inventory/, plus the files that must never be
    listed under any of the three sections. Returns (tmp_path, expected),
    where expected is [(section title, file name), ...] for the listed
    cases, in output order."""
    inv = tmp_path / "t" / "TestChar" / "inventory"
    inv.mkdir(parents=True)

    # Case 1: OWN ENTRIES BEFORE A COPY. An own entry sits before a tail
    # whose keyword matches the index's ("sword"); unmarked.
    own_before_copy = _item_file(VNUM_WITH_ED, [_ed("hilt"), _ed("sword")])
    (inv / "own-before-copy-item.json").write_text(json.dumps(own_before_copy))

    # Case 1, with the marker at the JSON's top level instead of inside
    # the Items object: a save that never puts it there, so the load (and
    # the scan) reads this file as unmarked too.
    top_level_marked = _item_file(
        VNUM_WITH_ED, [_ed("hilt"), _ed("sword")], top_level_marker=True
    )
    (inv / "top-level-marker-item.json").write_text(json.dumps(top_level_marked))

    # Case 1, with "ed_own_only": false inside the Items object: the load
    # reads the value, not just whether the key exists, so this is also
    # unmarked.
    false_marked = _item_file(
        VNUM_WITH_ED, [_ed("hilt"), _ed("sword")], ed_own_only=False
    )
    (inv / "false-marker-item.json").write_text(json.dumps(false_marked))

    # Case 2: NO INDEX COPY AT THE END. The list's tail keyword does not
    # match the index's ("sword"); unmarked.
    no_index_copy = _item_file(VNUM_WITH_ED, [_ed("notsword")])
    (inv / "no-index-copy-item.json").write_text(json.dumps(no_index_copy))

    # Case 2, by a short list: the index (vnum 3031) wants two keywords,
    # in order ("lantern", "letters"); this file's list holds only one.
    short_list = _item_file(VNUM_WITH_TWO_ED, [_ed("lantern")])
    (inv / "short-list-item.json").write_text(json.dumps(short_list))

    # Case 3: INDEX HAS NONE. The index (vnum 602) has no extra
    # descriptions, but the list is not empty; unmarked.
    index_has_none = _item_file(VNUM_NO_ED, [_ed("stray")])
    (inv / "index-has-none-item.json").write_text(json.dumps(index_has_none))

    # Marked: holds the same shape as case 1, but "ed_own_only" says the
    # load already handles it. Must never be listed.
    marked = _item_file(VNUM_WITH_ED, [_ed("hilt"), _ed("sword")], ed_own_only=True)
    (inv / "marked-item.json").write_text(json.dumps(marked))

    # Clean: unmarked, and its list is only the index's current tail (no
    # own entries before it). This is the common, healthy case. Must
    # never be listed.
    clean = _item_file(VNUM_WITH_ED, [_ed("sword")])
    (inv / "clean-item.json").write_text(json.dumps(clean))

    # Empty list, index has entries: not the copy, not own entries --
    # nothing to find. Must never be listed.
    empty_list = _item_file(VNUM_WITH_ED, [])
    (inv / "empty-list-item.json").write_text(json.dumps(empty_list))

    # Unreadable as an Items object at all (no "__class__/...Items" key).
    # Must be counted as skipped, with a reason, never flagged.
    (inv / "not-an-item-item.json").write_text(json.dumps({"something": "else"}))

    # A vnum no area ships. Must be counted as skipped, with a reason,
    # never flagged.
    no_index = _item_file(VNUM_NO_INDEX, [_ed("whatever")])
    (inv / "no-index-item.json").write_text(json.dumps(no_index))

    expected = [
        ("OWN ENTRIES BEFORE A COPY", "own-before-copy-item.json"),
        ("OWN ENTRIES BEFORE A COPY", "top-level-marker-item.json"),
        ("OWN ENTRIES BEFORE A COPY", "false-marker-item.json"),
        ("NO INDEX COPY AT THE END", "no-index-copy-item.json"),
        ("NO INDEX COPY AT THE END", "short-list-item.json"),
        ("INDEX HAS NONE", "index-has-none-item.json"),
    ]
    not_listed = [
        "marked-item.json",
        "clean-item.json",
        "empty-list-item.json",
    ]
    skipped = [
        ("not-an-item-item.json", "no Items object"),
        ("no-index-item.json", "no index for vnum %d" % VNUM_NO_INDEX),
    ]
    total_files = 11
    return tmp_path, expected, not_listed, skipped, total_files


def test_each_case_is_listed_exactly_once_and_nothing_else(scan_tree, capsys):
    root, expected, not_listed, skipped, _total = scan_tree
    before = tree_hash(root)
    exit_code = pfile_scan.main([str(root)])
    out = capsys.readouterr().out
    assert exit_code == 0
    for section, path in expected:
        lines = section_lines(out, section)
        matches = [line for line in lines if path in line]
        assert len(matches) == 1, (section, path, lines)
    for path in not_listed:
        assert occurrences(out, path) == 0
    assert tree_hash(root) == before


def test_skipped_files_are_named_with_their_reason_and_never_flagged(scan_tree, capsys):
    root, expected, _not_listed, skipped, _total = scan_tree
    pfile_scan.main([str(root)])
    out = capsys.readouterr().out
    for section, _path in expected:
        for skipped_path, _reason in skipped:
            assert skipped_path not in section_lines(out, section)
    for path, reason in skipped:
        matches = [line for line in out.splitlines() if path in line]
        assert len(matches) == 1, (path, matches)
        assert reason in matches[0]


def test_read_and_skipped_and_flagged_counts_are_exact(scan_tree, capsys):
    root, expected, _not_listed, skipped, total_files = scan_tree
    pfile_scan.main([str(root)])
    out = capsys.readouterr().out
    read_count = total_files - len(skipped)
    assert "%d object file(s) read, %d skipped" % (read_count, len(skipped)) in out
    assert "%d object file(s) flagged" % len(expected) in out


def test_exits_zero(scan_tree):
    root, *_ = scan_tree
    assert pfile_scan.main([str(root)]) == 0


def test_missing_directory_is_an_argparse_error_not_a_false_all_clear(tmp_path, capsys):
    missing = tmp_path / "does-not-exist"
    with pytest.raises(SystemExit) as exc_info:
        pfile_scan.main([str(missing)])
    assert exc_info.value.code == 2
    out, err = capsys.readouterr()
    assert "flagged" not in out
    assert str(missing) in err or missing.name in err


def test_a_relative_path_resolves_against_the_callers_cwd_not_the_repo_root(
    scan_tree, capsys, monkeypatch
):
    root, expected, *_ = scan_tree
    monkeypatch.chdir(root)
    exit_code = pfile_scan.main(["."])
    out = capsys.readouterr().out
    assert exit_code == 0
    for section, path in expected:
        assert any(path in line for line in section_lines(out, section))


def test_child_writes_nothing_outside_its_own_scratch_directory(
    scan_tree, monkeypatch, tmp_path_factory
):
    """Fix round 1, Important 1: the child must not touch the caller's
    real HOME (~/.rom24 logs, ~/rom24 BASE_DIR) or the repo checkout
    (PYROM_PLAYER_DIR/WORLD_DIR/SYSTEM_DIR default under src/data, and
    .pyc files), even when the caller's own environment already points
    at something real."""
    root, *_ = scan_tree
    fake_home = tmp_path_factory.mktemp("fake_home")
    monkeypatch.setenv("HOME", str(fake_home))
    repo_root = pfile_scan._REPO_ROOT
    watched_dirs = [
        repo_root / "src" / "data" / "world",
        repo_root / "src" / "data" / "players",
        repo_root / "src" / "data" / "system",
        repo_root / "src" / "data" / "docs",
    ]
    code_dirs = [repo_root / "src" / "rom24", repo_root / "tools"]

    def listing(dirs):
        return {d: sorted(d.rglob("*")) for d in dirs if d.is_dir()}

    def pycaches():
        return {d / "__pycache__" for d in code_dirs if (d / "__pycache__").is_dir()}

    before = listing(watched_dirs)
    pycache_before = pycaches()

    pfile_scan.main([str(root)])

    assert list(fake_home.iterdir()) == []
    assert listing(watched_dirs) == before
    assert pycaches() == pycache_before


def _git_clone_of_head(dest):
    """A real, local `git clone` of the checkout `tools.pfile_scan` was
    imported from, at its current HEAD -- not a copy of the working
    tree. Fast (a local clone; seconds, not network-bound)."""
    subprocess.run(
        ["git", "clone", "--quiet", str(pfile_scan._REPO_ROOT), str(dest)],
        check=True,
        capture_output=True,
        text=True,
    )


def _run_scan_from(repo_dir, player_dir):
    """Runs `python -m tools.pfile_scan <player_dir>` as its own process,
    with `repo_dir` as both its cwd and the source of its own `rom24` and
    `tools` packages (PYTHONPATH's `<repo_dir>/src` comes before this
    dev checkout's own install), so this exercises *that* checkout's
    settings.py and pfile_scan.py -- not the one running the test."""
    env = dict(os.environ)
    env["PYTHONPATH"] = os.pathsep.join(
        [str(Path(repo_dir) / "src"), env.get("PYTHONPATH", "")]
    )
    env["PYTHONDONTWRITEBYTECODE"] = "1"
    return subprocess.run(
        [sys.executable, "-m", "tools.pfile_scan", str(player_dir)],
        cwd=str(repo_dir),
        env=env,
        capture_output=True,
        text=True,
    )


# The clone tests need the git command and a checkout with its .git (a
# directory, or a file in a worktree); a source tarball has neither. They
# skip then, as test_difftest.py's needs_stock_c skips without the build.
needs_git_checkout = pytest.mark.skipif(
    shutil.which("git") is None or not (pfile_scan._REPO_ROOT / ".git").exists(),
    reason="needs the git command and a git checkout to clone",
)


@pytest.fixture
def fresh_clone(tmp_path_factory):
    clone_dir = tmp_path_factory.mktemp("pfile_scan_clone") / "rom24"
    _git_clone_of_head(clone_dir)
    return clone_dir


@needs_git_checkout
def test_fresh_clone_gains_nothing_a_scan_can_leave(fresh_clone, tmp_path):
    """Fix round 2 (task review): a fresh `git clone` does not track
    src/data/docs or src/data/system (`git ls-files` is empty for both),
    so settings.py's import-time makedirs used to create a real,
    untracked directory inside the clone. `git status --porcelain
    --ignored` must show nothing new -- not even a file the clone's own
    .gitignore would otherwise hide."""
    empty_player_dir = tmp_path / "players"
    empty_player_dir.mkdir(exist_ok=True)

    proc = _run_scan_from(fresh_clone, empty_player_dir)

    assert proc.returncode == 0, proc.stderr
    status = subprocess.run(
        ["git", "status", "--porcelain", "--ignored"],
        cwd=str(fresh_clone),
        check=True,
        capture_output=True,
        text=True,
    )
    assert status.stdout == ""


@needs_git_checkout
def test_the_scan_still_runs_from_a_read_only_checkout(fresh_clone, tmp_path):
    """Fix round 2 (task review): in a checkout the scan cannot write
    into at all (an image, or a read-only mount), the old, unredirected
    `os.makedirs(DOC_DIR, ...)` raised PermissionError and crashed the
    scan outright, before it ever got to read a single pfile."""
    empty_player_dir = tmp_path / "players"
    empty_player_dir.mkdir(exist_ok=True)

    subprocess.run(["chmod", "-R", "a-w", str(fresh_clone)], check=True)
    try:
        proc = _run_scan_from(fresh_clone, empty_player_dir)
    finally:
        # Restore write access so the clone's own tmp_path cleanup can
        # remove it afterward.
        subprocess.run(["chmod", "-R", "u+w", str(fresh_clone)], check=True)

    assert proc.returncode == 0, proc.stderr
    assert "0 object file(s) read, 0 skipped" in proc.stdout
    assert "0 object file(s) flagged" in proc.stdout
