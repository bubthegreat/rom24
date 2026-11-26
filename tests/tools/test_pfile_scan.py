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
copy of this repo's tracked files to catch exactly that.

Wave 6, Task 5 (backlog Tests 13-17) changes how the tests are built:
- one fixture file comes from the real save code (`Items.save` through a
  real character), so a change to the save format's class key fails here;
- the child's answer comes back in a file, never on stdout;
- the copy tests copy the working tree's tracked files (`git ls-files`,
  each file read from the tree), not HEAD, so they test the code in the
  tree;
- the tests that read the same scan share one run (module-scoped
  fixtures);
- the scan leaves no `__pycache__` in a copy, with
  PYTHONDONTWRITEBYTECODE unset, and it runs as a plain script."""

import contextlib
import hashlib
import io
import json
import os
import shutil
import subprocess
import sys
from pathlib import Path

import pytest
from helpers import make_pc, spawn_item

from rom24 import settings, world_classes
from tools import pfile_scan

VNUM_WITH_ED = 3702  # Midgaard practice sword index: one extra descr, "sword".
VNUM_WITH_TWO_ED = 3031  # Midgaard lantern index: two, "lantern" then "letters".
VNUM_NO_ED = 602  # An index with no extra descriptions at all.
VNUM_NO_INDEX = 999999  # No area ships an object with this vnum.

# Hand-built fixtures name the save format's keys here. The one fixture
# the real save code writes (`real_save_item_text`) does not use them, and
# `test_a_real_save_still_uses_the_keys_the_fixtures_name` ties the two.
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


@pytest.fixture(scope="module")
def real_save_item_text(booted_world, tmp_path_factory):
    """The text of one object file written by the real save code: a real
    character holds a real sword (vnum 3702, whose index has the extra
    description "sword") whose own extra description does not match the
    index's, and `Pc.save` writes it through `Items.save`. The pfile goes
    to a temporary player directory, never to src/data/players."""
    players = tmp_path_factory.mktemp("real_save_players")
    patch = pytest.MonkeyPatch()
    patch.setattr(settings, "PLAYER_DIR", str(players))
    pc = make_pc(name="Realsave", level=10)
    try:
        sword = spawn_item(VNUM_WITH_ED, pc)
        sword.extra_descr = [
            world_classes.ExtraDescrData(keyword="notsword", description="real save text")
        ]
        pc.save(force=True)
        files = sorted((players / "r" / "Realsave" / "inventory").glob("*-item.json"))
        assert len(files) == 1, files
        return files[0].read_text()
    finally:
        pc.extract(True)
        patch.undo()


@pytest.fixture(scope="module")
def scan_tree(real_save_item_text, tmp_path_factory):
    """Writes one object file per scan case into
    tmp_path/<x>/<Name>/inventory/, plus the files that must never be
    listed under any of the three sections. Returns (root, expected,
    not_listed, skipped, total_files), where expected is [(section title,
    file name), ...] for the listed cases, in output order. One of the
    listed cases is the file the real save code wrote."""
    tmp_path = tmp_path_factory.mktemp("scan_tree")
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

    # Case 2, written by the real save code (Items.save through a real
    # character), not by hand: if the save format's class key ever
    # changes, the scan stops seeing this file's list and this fails.
    (inv / "real-save-item.json").write_text(real_save_item_text)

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
        ("NO INDEX COPY AT THE END", "real-save-item.json"),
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
    total_files = 12
    return tmp_path, expected, not_listed, skipped, total_files


class _SharedScan:
    """The one scan every test that reads `scan_tree` shares."""


@pytest.fixture(scope="module")
def shared_scan(scan_tree, tmp_path_factory):
    """Runs the scan once over `scan_tree`, with a throwaway HOME, and
    records what the tests below read: the exit code, the report, the
    tree's hash before and after, the HOME's contents, and the listings
    of the directories the scan must not touch. One child process (about
    3.5 s) serves them all."""
    root = scan_tree[0]
    fake_home = tmp_path_factory.mktemp("fake_home")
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

    patch = pytest.MonkeyPatch()
    patch.setenv("HOME", str(fake_home))
    shared = _SharedScan()
    shared.hash_before = tree_hash(root)
    listing_before = listing(watched_dirs)
    pycache_before = pycaches()
    out = io.StringIO()
    try:
        with contextlib.redirect_stdout(out):
            shared.exit_code = pfile_scan.main([str(root)])
    finally:
        patch.undo()
    shared.out = out.getvalue()
    shared.hash_after = tree_hash(root)
    shared.home_entries = list(fake_home.iterdir())
    shared.watched_unchanged = listing(watched_dirs) == listing_before
    shared.pycaches_unchanged = pycaches() == pycache_before
    return shared


def test_a_real_save_still_uses_the_keys_the_fixtures_name(real_save_item_text):
    """The hand-built fixtures name the save format's keys; the real save
    must agree, or they would test a format the game no longer writes."""
    raw = json.loads(real_save_item_text)
    assert _ITEMS_KEY in raw
    (entry,) = raw[_ITEMS_KEY]["extra_descr"]
    assert _ED_KEY in entry
    assert "ed_own_only" not in raw[_ITEMS_KEY]


def test_each_case_is_listed_exactly_once_and_nothing_else(scan_tree, shared_scan):
    _root, expected, not_listed, _skipped, _total = scan_tree
    out = shared_scan.out
    for section, path in expected:
        lines = section_lines(out, section)
        matches = [line for line in lines if path in line]
        assert len(matches) == 1, (section, path, lines)
    for path in not_listed:
        assert occurrences(out, path) == 0
    assert shared_scan.hash_after == shared_scan.hash_before


def test_skipped_files_are_named_with_their_reason_and_never_flagged(
    scan_tree, shared_scan
):
    _root, expected, _not_listed, skipped, _total = scan_tree
    out = shared_scan.out
    for section, _path in expected:
        for skipped_path, _reason in skipped:
            assert skipped_path not in section_lines(out, section)
    for path, reason in skipped:
        matches = [line for line in out.splitlines() if path in line]
        assert len(matches) == 1, (path, matches)
        assert reason in matches[0]


def test_read_and_skipped_and_flagged_counts_are_exact(scan_tree, shared_scan):
    _root, expected, _not_listed, skipped, total_files = scan_tree
    out = shared_scan.out
    read_count = total_files - len(skipped)
    assert "%d object file(s) read, %d skipped" % (read_count, len(skipped)) in out
    assert "%d object file(s) flagged" % len(expected) in out


def test_exits_zero(shared_scan):
    assert shared_scan.exit_code == 0


def test_missing_directory_is_an_argparse_error_not_a_false_all_clear(tmp_path, capsys):
    missing = tmp_path / "does-not-exist"
    with pytest.raises(SystemExit) as exc_info:
        pfile_scan.main([str(missing)])
    assert exc_info.value.code == 2
    out, err = capsys.readouterr()
    assert "flagged" not in out
    assert str(missing) in err or missing.name in err


def test_a_relative_path_resolves_against_the_callers_cwd_not_the_repo_root(
    tmp_path, monkeypatch
):
    """The path is resolved in the parent, against the caller's cwd, before
    the worker (which runs with cwd=_REPO_ROOT) ever sees it."""
    monkeypatch.chdir(tmp_path)
    assert pfile_scan._existing_dir(".") == tmp_path.resolve()


def test_child_writes_nothing_outside_its_own_scratch_directory(shared_scan):
    """Fix round 1, Important 1: the child must not touch the caller's
    real HOME (~/.rom24 logs, ~/rom24 BASE_DIR) or the repo checkout
    (PYROM_PLAYER_DIR/WORLD_DIR/SYSTEM_DIR default under src/data, and
    .pyc files), even when the caller's own environment already points
    at something real. The shared scan ran with a throwaway HOME."""
    assert shared_scan.home_entries == []
    assert shared_scan.watched_unchanged
    assert shared_scan.pycaches_unchanged


def _fake_worker(monkeypatch, payload, stdout="", returncode=0):
    """Replaces the scan's child process: it writes `payload` (when not
    None) to the file the parent named with --result-file, and returns a
    finished process whose stdout is `stdout`."""

    def fake_run(cmd, **kwargs):
        if payload is not None:
            result_path = cmd[cmd.index("--result-file") + 1]
            Path(result_path).write_text(json.dumps(payload))
        return subprocess.CompletedProcess(cmd, returncode, stdout, "")

    monkeypatch.setattr(pfile_scan.subprocess, "run", fake_run)


_EMPTY_ANSWER = {
    "sections": {title: [] for title in pfile_scan.SECTION_TITLES},
    "read": 3,
    "skipped": [],
}


def test_the_childs_answer_comes_from_its_file_not_from_stdout(tmp_path, monkeypatch):
    """Tests 14: anything the child's import chain prints must not touch
    the answer."""
    _fake_worker(monkeypatch, _EMPTY_ANSWER, stdout="a stray print from an import\n")
    result = pfile_scan.scan(str(tmp_path))
    assert result["read"] == 3
    assert result["skipped"] == []


def test_a_child_that_leaves_no_answer_is_an_error_not_an_all_clear(
    tmp_path, monkeypatch
):
    _fake_worker(monkeypatch, None, stdout=json.dumps(_EMPTY_ANSWER))
    with pytest.raises(RuntimeError, match="no readable answer"):
        pfile_scan.scan(str(tmp_path))


def test_a_child_that_fails_is_an_error(tmp_path, monkeypatch):
    _fake_worker(monkeypatch, _EMPTY_ANSWER, returncode=1)
    with pytest.raises(RuntimeError, match="worker failed"):
        pfile_scan.scan(str(tmp_path))


def _copy_of_working_tree(dest):
    """A plain copy of every file `git ls-files` lists, each read from the
    working tree (not from HEAD), so the copy holds the code in the tree,
    uncommitted edits included. A listed file that is gone from the tree
    is left out. It uses no git command that changes the tree."""
    root = pfile_scan._REPO_ROOT
    listing = subprocess.run(
        ["git", "ls-files", "-z"],
        cwd=str(root),
        check=True,
        capture_output=True,
    ).stdout
    for name in listing.decode().split("\0"):
        if not name:
            continue
        src = root / name
        if not src.is_file():
            continue
        target = Path(dest) / name
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(src, target, follow_symlinks=False)


def _start_scan_script(repo_dir, player_dir):
    """Starts `python tools/pfile_scan.py <player_dir>` from `repo_dir` as
    its own process, the documented command. PYTHONDONTWRITEBYTECODE is
    removed from its environment, so the tool must keep bytecode out of
    the checkout itself. No PYTHONPATH is set: the script finds its own
    checkout's `src`. Returns the running process."""
    env = dict(os.environ)
    env.pop("PYTHONDONTWRITEBYTECODE", None)
    env.pop("PYTHONPATH", None)
    return subprocess.Popen(
        [sys.executable, str(Path(repo_dir) / "tools" / "pfile_scan.py"), str(player_dir)],
        cwd=str(repo_dir),
        env=env,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
    )


# The copy tests need the git command and a git checkout to list the
# tracked files from; a source tarball has neither. They skip then, as
# test_difftest.py's needs_stock_c skips without the build.
needs_git_checkout = pytest.mark.skipif(
    shutil.which("git") is None or not (pfile_scan._REPO_ROOT / ".git").exists(),
    reason="needs the git command and a git checkout to list tracked files",
)


def _everything_under(root):
    return sorted(p.relative_to(root).as_posix() for p in Path(root).rglob("*"))


class _CopyRuns:
    """What the two script runs from a copy of the tree left behind."""


@pytest.fixture(scope="module")
def copy_runs(tmp_path_factory):
    """Copies the working tree's tracked files once (and that copy again),
    then runs the script scan from both copies at the same time: from the
    first with its tree writable, from the second with its tree read-only.
    The two runs share their wait, so the file pays for one child's time."""
    base = tmp_path_factory.mktemp("pfile_scan_copy")
    runs = _CopyRuns()
    runs.writable = base / "writable" / "rom24"
    runs.read_only = base / "read_only" / "rom24"
    _copy_of_working_tree(runs.writable)
    shutil.copytree(runs.writable, runs.read_only, symlinks=True)
    players = tmp_path_factory.mktemp("pfile_scan_copy_players")
    runs.before = _everything_under(runs.writable)
    try:
        subprocess.run(["chmod", "-R", "a-w", str(runs.read_only)], check=True)
        writable_proc = _start_scan_script(runs.writable, players)
        read_only_proc = _start_scan_script(runs.read_only, players)
        runs.writable_out, runs.writable_err = writable_proc.communicate(timeout=300)
        runs.writable_code = writable_proc.returncode
        runs.read_only_out, runs.read_only_err = read_only_proc.communicate(timeout=300)
        runs.read_only_code = read_only_proc.returncode
    finally:
        subprocess.run(["chmod", "-R", "u+w", str(base)], check=False)
    runs.after = _everything_under(runs.writable)
    return runs


@needs_git_checkout
def test_the_copy_holds_the_working_trees_files_not_heads(copy_runs):
    """Tests 15: the copy is of the tree. This test file is in it, and so
    is the tool exactly as it is on disk now."""
    here = Path(__file__).resolve()
    rel = here.relative_to(pfile_scan._REPO_ROOT)
    assert (copy_runs.writable / rel).read_bytes() == here.read_bytes()
    tool = Path(pfile_scan.__file__).resolve()
    assert (copy_runs.writable / "tools" / "pfile_scan.py").read_bytes() == tool.read_bytes()
    assert not (copy_runs.writable / ".git").exists()


@needs_git_checkout
def test_a_script_run_with_no_environment_variable_leaves_the_checkout_unchanged(
    copy_runs,
):
    """Fix round 2 (task review): a checkout does not track src/data/docs
    or src/data/system, so settings.py's import-time makedirs used to
    create a real directory inside it. Tests 17: and with
    PYTHONDONTWRITEBYTECODE unset, Python used to leave tools/__pycache__/.
    Nothing, not a directory and not a cache, may be new afterward."""
    assert copy_runs.writable_code == 0, copy_runs.writable_err
    assert "0 object file(s) read, 0 skipped" in copy_runs.writable_out
    assert [p for p in copy_runs.after if "__pycache__" in p] == []
    assert copy_runs.after == copy_runs.before


_PROBE = (
    "import runpy, sys\n"
    "module = runpy.run_path(sys.argv[1], run_name='pfile_scan_probe')\n"  # not __main__: no flag
    "sys.exit(module['main'](sys.argv[2:]))\n"
)


def _worker_run(repo_dir, scratch, via_main, env_flag):
    """Run the scan's worker in `repo_dir` with one safeguard on and the
    other off, and return the __pycache__ directories it left in the
    checkout's code. `via_main` runs the file as a script (it sets
    ``sys.dont_write_bytecode``); otherwise it is loaded under another
    name (it does not). `env_flag` sets PYTHONDONTWRITEBYTECODE."""
    env = dict(os.environ)
    env.pop("PYTHONDONTWRITEBYTECODE", None)
    env.pop("PYTHONPATH", None)
    for name in ("world", "players", "system", "docs", "area"):
        env["PYROM_%s_DIR" % name.upper()] = str(scratch / name)
    env["PYROM_AREAS_DIR"] = str(Path(repo_dir) / "src" / "areas")
    env["PYROM_PACKS_DIR"] = str(Path(repo_dir) / "src" / "packs")
    env["HOME"] = str(scratch)
    if env_flag:
        env["PYTHONDONTWRITEBYTECODE"] = "1"
    script = str(Path(repo_dir) / "tools" / "pfile_scan.py")
    tail = ["--worker", "--result-file", str(scratch / "result.json"), str(scratch / "players_in")]
    (scratch / "players_in").mkdir()
    cmd = [sys.executable, script, *tail] if via_main else [sys.executable, "-c", _PROBE, script, *tail]
    done = subprocess.run(cmd, cwd=str(repo_dir), env=env, capture_output=True, text=True, timeout=300)
    assert done.returncode == 0, done.stderr
    return sorted(
        p.relative_to(repo_dir).as_posix()
        for d in ("src/rom24", "tools")
        for p in (Path(repo_dir) / d).rglob("__pycache__")
    )


@pytest.fixture(scope="module")
def safeguard_runs(copy_runs, tmp_path_factory):
    """The worker run three ways in the copy: only the script flag, only
    the environment variable, and neither (the control). The copy has no
    __pycache__ before them (copy_runs asserts that), and the control must
    leave some, or the first two prove nothing. The control runs last."""
    repo_dir = copy_runs.writable
    runs = {}
    for name, via_main, env_flag in (("flag", True, False), ("env", False, True), ("neither", False, False)):
        scratch = tmp_path_factory.mktemp("safeguard_" + name)
        runs[name] = _worker_run(repo_dir, scratch, via_main, env_flag)
    return runs


@needs_git_checkout
def test_the_script_flag_alone_keeps_the_checkout_free_of_bytecode(safeguard_runs):
    assert safeguard_runs["flag"] == []


@needs_git_checkout
def test_the_environment_variable_alone_keeps_the_checkout_free_of_bytecode(safeguard_runs):
    assert safeguard_runs["env"] == []


@needs_git_checkout
def test_with_neither_safeguard_the_worker_does_write_bytecode(safeguard_runs):
    assert safeguard_runs["neither"] != []


def test_importing_the_module_leaves_the_importers_bytecode_setting_alone():
    """Task 5: the flag is set under __main__ only. A fresh interpreter
    that imports the module keeps ``dont_write_bytecode`` as it started."""
    code = "\n".join(
        [
            "import sys",
            "before = sys.dont_write_bytecode",
            "assert before is False",
            "import tools.pfile_scan",
            "assert sys.dont_write_bytecode is before",
        ]
    )
    env = {k: v for k, v in os.environ.items() if k != "PYTHONDONTWRITEBYTECODE"}
    done = subprocess.run(
        [sys.executable, "-c", code], cwd=str(pfile_scan._REPO_ROOT), env=env, capture_output=True, text=True
    )
    assert done.returncode == 0, done.stderr


@needs_git_checkout
def test_the_scan_still_runs_from_a_read_only_checkout(copy_runs):
    """Fix round 2 (task review): in a checkout the scan cannot write
    into at all (an image, or a read-only mount), the old, unredirected
    `os.makedirs(DOC_DIR, ...)` raised PermissionError and crashed the
    scan outright, before it ever got to read a single pfile."""
    assert copy_runs.read_only_code == 0, copy_runs.read_only_err
    assert "0 object file(s) read, 0 skipped" in copy_runs.read_only_out
    assert "0 object file(s) flagged" in copy_runs.read_only_out
