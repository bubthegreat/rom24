"""Stock's NULL spell_fun is resolved as read_tables reads each skill (wave 7, Task 14).

skill_table.json spells stock's NULL spell_fun (only "reserved" has one,
const.c's sn-0 placeholder) as the text "NULL". read_tables used to build
each skill with that text and swap it for const.SPELL_FUN_NULL only after
the last table was read. So a table read that raised part way (tableload
on a pack with a broken table file) left the text in skill_table. The text
is truthy, so the port's `if skill.spell_fun:` guards took "reserved" for a
spell, which stock never casts (`sn < 1`). Now read_tables puts
SPELL_FUN_NULL in place before it builds the skill.
"""

import json
import os

import pytest

from rom24 import const, settings
from rom24.database.read import read_tables


def _core_reserved():
    path = os.path.join(settings.PACKS_DIR, "core", "skill_table.json")
    with open(path) as fp:
        return json.load(fp)["reserved"]


def test_a_skill_read_holds_stock_null_before_a_later_table_fails(booted_world, monkeypatch, tmp_path):
    # The entry is put back after the test (setitem keeps its place).
    monkeypatch.setitem(const.skill_table, "reserved", const.skill_table["reserved"])
    raw = _core_reserved()
    assert raw[3] == "NULL"
    (tmp_path / "skill_table.json").write_text(json.dumps({"reserved": raw}))
    # group_table is read after skill_table; an entry with one field of
    # group_type's three makes namedtuple._make raise TypeError.
    (tmp_path / "group_table.json").write_text(json.dumps({"broken": ["broken"]}))

    with pytest.raises(TypeError):
        read_tables.read_tables(locs=[str(tmp_path)])

    assert const.skill_table["reserved"].spell_fun is const.SPELL_FUN_NULL
    assert "broken" not in const.group_table


def test_a_full_read_still_gives_reserved_stock_null(booted_world, monkeypatch, tmp_path):
    monkeypatch.setitem(const.skill_table, "reserved", const.skill_table["reserved"])
    (tmp_path / "skill_table.json").write_text(json.dumps({"reserved": _core_reserved()}))

    read_tables.read_tables(locs=[str(tmp_path)])

    assert const.skill_table["reserved"].spell_fun is const.SPELL_FUN_NULL
    assert not const.skill_table["reserved"].spell_fun
