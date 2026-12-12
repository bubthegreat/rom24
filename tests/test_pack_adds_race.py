"""The payoff test: a second pack adds a playable race with no core edit.

Loads real ``packs/core`` data plus a tiny throwaway addon pack into a fresh
race table (never the global ``const.race_table``) so the session stays clean.
"""
import json
import os
import shutil
import types

import pytest

from rom24 import settings, packs, const, flags
from rom24.database import tracker
from rom24.database.read import read_tables as rt
from rom24.flags import AffectFlag


def _core_dir():
    return os.path.join(settings.PACKS_DIR, "core")


def _assemble_root(tmp_path, addon_name, race_body):
    root = str(tmp_path)
    shutil.copytree(_core_dir(), os.path.join(root, "core"))
    addon = os.path.join(root, addon_name)
    os.makedirs(addon)
    with open(os.path.join(addon, "pack.json"), "w") as fp:
        json.dump(
            {"name": addon_name, "version": "1.0.0", "depends": ["core"], "data_dir": "."},
            fp,
        )
    with open(os.path.join(addon, "race_table.json"), "w") as fp:
        json.dump(race_body, fp)
    ordered = packs.resolve_load_order(packs.discover_packs(root))
    return [p.data_dir for p in ordered]


def _fresh_race_only(monkeypatch):
    """A throwaway race_table token so we never touch the global one."""
    table = {}
    tok = tracker.SaveToken("race_table", table, const.Race, pick=const.race_class)
    monkeypatch.setattr(rt, "tables", [tok])
    return table


def _race(name, **change):
    empty = {field: [] for field in ("act", "aff", "off", "imm", "res", "vuln", "form", "parts")}
    return {"name": name, **empty, **change}


def test_addon_pack_adds_race(tmp_path, monkeypatch):
    locs = _assemble_root(tmp_path, "zzaddon", {"testkin": _race("testkin")})
    table = _fresh_race_only(monkeypatch)
    rt.read_tables(locs=locs)
    assert "testkin" in table  # addon race present
    assert "human" in table  # core race still present
    assert table["testkin"].name == "testkin"


def test_duplicate_race_across_packs_is_rejected(tmp_path, monkeypatch):
    # Addon redefines a core race ("human") without __override__ -> hard error.
    locs = _assemble_root(tmp_path, "zzdupe", {"human": _race("human")})
    _fresh_race_only(monkeypatch)
    with pytest.raises(ValueError):
        rt.read_tables(locs=locs)


def test_a_pack_overrides_a_core_race_it_says_it_overrides(tmp_path, monkeypatch):
    """The new row takes the old one's place: prefix lookups walk the table
    in order."""
    with open(os.path.join(_core_dir(), "race_table.json")) as fp:
        human = json.load(fp)["human"]
    locs = _assemble_root(
        tmp_path, "zzover", {"human": {**human, "aff": ["flying"], "__override__": True}, "testkin": _race("testkin")}
    )
    table = _fresh_race_only(monkeypatch)
    rt.read_tables(locs=locs[:1])
    core = list(table)
    table.clear()
    rt.read_tables(locs=locs)
    assert table["human"].aff == AffectFlag.FLYING
    assert list(table) == core + ["testkin"]


def test_every_mistake_in_a_file_is_named(tmp_path, monkeypatch):
    bad = {"testkin": {**_race("testkin", aff=["flyng"]), "act": "npc"}, "otherkin": _race("otherkin", afff=[])}
    locs = _assemble_root(tmp_path, "zzbad", bad)
    table = _fresh_race_only(monkeypatch)
    with pytest.raises(ValueError) as caught:
        rt.read_tables(locs=locs)
    assert str(caught.value).splitlines() == [
        "bad table file %s: row 'testkin', field 'act': expected a list of flag names"
        % os.path.join(locs[1], "race_table.json"),
        "row 'testkin', field 'aff': AffectFlag has no flag 'flyng'",
        "row 'otherkin', field 'afff': Extra inputs are not permitted",
    ]
    assert table == {}


@pytest.mark.parametrize("body", [{"testkin": ["testkin", False]}, ["testkin"]], ids=["row", "file"])
def test_the_old_list_form_is_refused(tmp_path, monkeypatch, body):
    locs = _assemble_root(tmp_path, "zzold", body)
    _fresh_race_only(monkeypatch)
    with pytest.raises(ValueError, match="bad table file .*race_table.json: "):
        rt.read_tables(locs=locs)


def test_tableload_with_a_bad_row_keeps_the_old_tables(tmp_path, monkeypatch):
    """The immortal sees what is wrong, and the game keeps playing."""
    locs = _assemble_root(tmp_path, "zzlive", {"testkin": _race("testkin", aff=["flyng"])})
    table = _fresh_race_only(monkeypatch)
    table["old"] = "kept"
    heard = []
    rt.read_tables(types.SimpleNamespace(send=heard.append), locs=locs)
    assert table == {"old": "kept"}
    (line,) = heard
    assert line.startswith("Tables not reloaded; the old tables are kept: bad table file ")
    assert "row 'testkin', field 'aff': AffectFlag has no flag 'flyng'" in line


def test_core_tables_load_when_a_pack_overrides_a_core_flag(tmp_path, monkeypatch):
    """KBK will take the swim bit for waterbreathing. Core's water fowl row
    still says swim, and means the same bit."""
    monkeypatch.setattr(flags, "_names", {family: dict(known) for family, known in flags._names.items()})
    water = flags.flag(AffectFlag, "waterbreathing", 1 << 27, override=True)
    locs = _assemble_root(tmp_path, "zzwater", {"testkin": _race("testkin", aff=["waterbreathing"])})
    table = _fresh_race_only(monkeypatch)
    rt.read_tables(locs=locs)
    assert table["water fowl"].aff & water
    assert table["testkin"].aff == water
    # So no pack may give the old name to another bit.
    with pytest.raises(flags.FlagError, match="swim"):
        flags.flag(AffectFlag, "swim", 1 << 30)


def test_an_override_of_nothing_is_refused(tmp_path, monkeypatch):
    """A misspelled key would add a race and leave the core one as it was."""
    locs = _assemble_root(tmp_path, "zzmiss", {"humann": {**_race("humann"), "__override__": True}})
    _fresh_race_only(monkeypatch)
    with pytest.raises(ValueError, match="row 'humann': __override__ is true, but no earlier pack has this row"):
        rt.read_tables(locs=locs)


def test_the_override_mark_is_true_or_false(tmp_path, monkeypatch):
    locs = _assemble_root(tmp_path, "zzmark", {"human": {**_race("human"), "__override__": "false"}})
    _fresh_race_only(monkeypatch)
    with pytest.raises(ValueError, match="row 'human': __override__ must be true or false, not 'false'"):
        rt.read_tables(locs=locs)


def test_a_rows_name_is_its_key(tmp_path, monkeypatch):
    locs = _assemble_root(tmp_path, "zzname", {"testkin": _race("tstkin")})
    _fresh_race_only(monkeypatch)
    with pytest.raises(ValueError, match="row 'testkin': its name is 'tstkin'"):
        rt.read_tables(locs=locs)


def test_a_skill_row_cannot_hide_a_spell(booted_world, tmp_path, monkeypatch):
    """fireball is code (core/spells): a row of that name would take its place
    and the spell would do nothing."""
    with open(os.path.join(_core_dir(), "skill_table.json")) as fp:
        kick = json.load(fp)["kick"]
    locs = _assemble_root(tmp_path, "zzskill", {})
    with open(os.path.join(locs[1], "skill_table.json"), "w") as fp:
        json.dump({"fireball": {**kick, "name": "fireball"}}, fp)
    with pytest.raises(ValueError, match="row 'fireball': core/spells/spell_fireball.py registers a spell of that name"):
        rt.read_tables(locs=locs)
