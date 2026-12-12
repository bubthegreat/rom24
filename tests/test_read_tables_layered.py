import json
import os

import pytest

from rom24.database import tracker
from rom24.database.read import read_tables as rt


def _mini_token(monkeypatch):
    """Point the tables registry at a single throwaway dict table for the test."""
    table = {}
    tok = tracker.SaveToken("mini_table", table, None)
    monkeypatch.setattr(tracker, "tables", [tok])
    monkeypatch.setattr(rt, "tables", [tok])
    return table


def _write(dirpath, body):
    os.makedirs(dirpath, exist_ok=True)
    with open(os.path.join(dirpath, "mini_table.json"), "w") as fp:
        json.dump(body, fp)


def test_layers_merge_disjoint_keys(tmp_path, monkeypatch):
    table = _mini_token(monkeypatch)
    a, b = str(tmp_path / "a"), str(tmp_path / "b")
    _write(a, {"elf": {"name": "elf"}})
    _write(b, {"gnome": {"name": "gnome"}})
    rt.read_tables(locs=[a, b])
    assert set(table.keys()) == {"elf", "gnome"}


def test_collision_raises(tmp_path, monkeypatch):
    _mini_token(monkeypatch)
    a, b = str(tmp_path / "a"), str(tmp_path / "b")
    _write(a, {"elf": {"name": "elf"}})
    _write(b, {"elf": {"name": "elf2"}})
    with pytest.raises(ValueError):
        rt.read_tables(locs=[a, b])


def test_override_allows_replace(tmp_path, monkeypatch):
    table = _mini_token(monkeypatch)
    a, b = str(tmp_path / "a"), str(tmp_path / "b")
    _write(a, {"elf": {"name": "elf"}})
    _write(b, {"elf": {"name": "elf2", "__override__": True}})
    rt.read_tables(locs=[a, b])
    assert table["elf"]["name"] == "elf2"


def test_a_bad_file_is_fatal(tmp_path, monkeypatch):
    table = _mini_token(monkeypatch)
    a, b = str(tmp_path / "a"), str(tmp_path / "b")
    os.makedirs(a, exist_ok=True)
    with open(os.path.join(a, "mini_table.json"), "w") as fp:
        fp.write("{ broken json")
    _write(b, {"gnome": {"name": "gnome"}})
    with pytest.raises(ValueError, match="bad table file .*mini_table.json"):
        rt.read_tables(locs=[a, b])
    assert table == {}


# A live tableload (an immortal's listener is given) reads and checks every
# file first, then swaps the tables in. Any error keeps the old tables. The
# old code cleared every table first, so a bad file or a key conflict left a
# live game with empty tables. tableload is a port tool the owner kept
# (owner rulings 2026-10-12, "Port extras kept"); no stock code to cite.


class _Listener:
    def __init__(self):
        self.lines = []

    def send(self, text):
        self.lines.append(text)


def _two_tokens(monkeypatch):
    first = {"old_a": {"name": "old_a"}}
    second = {"old_b": {"name": "old_b"}}
    tokens = [tracker.SaveToken("first_table", first, None), tracker.SaveToken("second_table", second, None)]
    monkeypatch.setattr(tracker, "tables", tokens)
    monkeypatch.setattr(rt, "tables", tokens)
    return first, second


def _write_named(dirpath, name, text):
    os.makedirs(dirpath, exist_ok=True)
    with open(os.path.join(dirpath, name + ".json"), "w") as fp:
        fp.write(text)


def test_live_reload_with_a_bad_file_keeps_every_old_table(tmp_path, monkeypatch):
    first, second = _two_tokens(monkeypatch)
    a = str(tmp_path / "a")
    _write_named(a, "first_table", json.dumps({"new_a": {"name": "new_a"}}))
    _write_named(a, "second_table", "{ broken json")
    listener = _Listener()

    rt.read_tables(listener, locs=[a])

    assert first == {"old_a": {"name": "old_a"}}
    assert second == {"old_b": {"name": "old_b"}}
    assert len(listener.lines) == 1
    assert listener.lines[0].startswith("Tables not reloaded; the old tables are kept: ")
    assert os.path.join(a, "second_table.json") in listener.lines[0]


def test_live_reload_with_a_key_conflict_keeps_every_old_table(tmp_path, monkeypatch):
    first, second = _two_tokens(monkeypatch)
    a, b = str(tmp_path / "a"), str(tmp_path / "b")
    _write_named(a, "first_table", json.dumps({"new_a": {"name": "new_a"}}))
    _write_named(a, "second_table", json.dumps({"elf": {"name": "elf"}}))
    _write_named(b, "second_table", json.dumps({"elf": {"name": "elf2"}}))
    listener = _Listener()

    rt.read_tables(listener, locs=[a, b])  # must not raise

    assert first == {"old_a": {"name": "old_a"}}
    assert second == {"old_b": {"name": "old_b"}}
    assert len(listener.lines) == 1
    assert "key 'elf' defined by both" in listener.lines[0]


def test_live_reload_with_good_files_swaps_the_tables_in(tmp_path, monkeypatch):
    first, second = _two_tokens(monkeypatch)
    a, b = str(tmp_path / "a"), str(tmp_path / "b")
    _write_named(a, "first_table", json.dumps({"new_a": {"name": "new_a"}}))
    _write_named(a, "second_table", json.dumps({"elf": {"name": "elf"}}))
    _write_named(b, "second_table", json.dumps({"elf": {"name": "elf2", "__override__": True}, "gnome": {}}))
    listener = _Listener()

    rt.read_tables(listener, locs=[a, b])

    assert first == {"new_a": {"name": "new_a"}}
    assert second == {"elf": {"name": "elf2"}, "gnome": {}}
    assert list(second) == ["elf", "gnome"]
    assert listener.lines == ["Tables cleared. Rebuilding...\n"]
