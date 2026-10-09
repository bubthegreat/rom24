"""Wave 3 Task 4 item 2: atomic_file edge cases.

rom24.atomic_file backs pfile, board and ban saves (handler_pc, notes, ban)
and, as of this task, item saves too (handler_item). Three gaps:

(a) load_json_list treated a 0-byte file -- e.g. one left behind by a crash
    right after the file was created but before any content was written --
    the same as a file with unparseable content: renamed aside and logged
    as an ERROR. A 0-byte file is just empty; it should load as [] with no
    rename and no log line.
(b) write_text's temp file did not inherit the real file's permission
    mode, so a save through os.replace could silently change it.
(c) if os.replace itself failed, the temp file it tried to replace with
    was left behind.
"""
import json
import os
import stat

from rom24 import atomic_file


# ---------------------------------------------------------------------------
# (a) a 0-byte file loads as empty, not corrupt
# ---------------------------------------------------------------------------


def test_load_json_list_zero_byte_file_is_empty_not_corrupt(tmp_path, caplog):
    path = tmp_path / "board.json"
    path.write_text("")

    with caplog.at_level("ERROR"):
        result = atomic_file.load_json_list(str(path), __import__("logging").getLogger("x"))

    assert result == []
    assert os.path.isfile(path), "a 0-byte file must not be renamed aside"
    assert not any(n.endswith(".corrupt") or ".corrupt-" in n for n in os.listdir(tmp_path))
    assert not any(r.levelname == "ERROR" for r in caplog.records)


def test_load_json_list_nonempty_unparseable_file_is_still_set_aside(tmp_path, caplog):
    path = tmp_path / "board.json"
    path.write_text("[{not json")
    log = __import__("logging").getLogger("y")

    with caplog.at_level("ERROR", logger="y"):
        result = atomic_file.load_json_list(str(path), log)

    assert result == []
    assert not os.path.exists(path)
    corrupt = [n for n in os.listdir(tmp_path) if ".corrupt-" in n]
    assert len(corrupt) == 1
    assert any(r.levelname == "ERROR" for r in caplog.records)


def test_load_json_list_missing_file_is_empty(tmp_path):
    path = tmp_path / "missing.json"
    log = __import__("logging").getLogger("z")
    assert atomic_file.load_json_list(str(path), log) == []


# ---------------------------------------------------------------------------
# (b) write_text keeps the old file's permission mode across os.replace
# ---------------------------------------------------------------------------


def test_write_text_keeps_existing_file_mode_across_replace(tmp_path):
    path = tmp_path / "data.json"
    path.write_text(json.dumps({"a": 1}))
    os.chmod(path, 0o640)

    atomic_file.write_text(str(path), json.dumps({"a": 2}))

    mode = stat.S_IMODE(os.stat(path).st_mode)
    assert mode == 0o640, "save must keep the file's existing permission mode"
    assert json.loads(path.read_text()) == {"a": 2}


def test_write_text_to_a_new_file_needs_no_existing_mode(tmp_path):
    # No file exists yet: write_text must not blow up trying to copy a mode
    # from something that is not there.
    path = tmp_path / "brand_new.json"
    atomic_file.write_text(str(path), json.dumps({"a": 1}))
    assert json.loads(path.read_text()) == {"a": 1}


# ---------------------------------------------------------------------------
# (c) a failed os.replace leaves no temp file behind
# ---------------------------------------------------------------------------


def test_write_text_removes_temp_file_when_replace_fails(tmp_path, monkeypatch):
    path = tmp_path / "data.json"
    path.write_text("before")

    def _boom(src, dst):
        raise OSError(28, "No space left on device")

    monkeypatch.setattr(os, "replace", _boom)

    try:
        atomic_file.write_text(str(path), "after")
        assert False, "write_text should have propagated the os.replace failure"
    except OSError:
        pass

    assert path.read_text() == "before", "the real file must be untouched"
    assert not (tmp_path / "data.json.tmp").exists(), "the temp file must not be left behind"
