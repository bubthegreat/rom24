"""The engine's ways for a pack's combat and state: api.pack_module (a pack's
shared code), the decisions deal_damage, round_of_blows and affect_location,
and the sections of an affect. Stock is unchanged when no pack answers; a
pack's answer is used when one does."""

import json
import logging
import os
import shutil

import pytest
from helpers import _room, make_pc, spawn_mob

from rom24 import (
    api,
    fight,
    handler_game,
    handler_item,
    loading,
    merc,
    packs,
    player_files,
    registry,
    reload,
    sections,
    settings,
)

CITYGUARD = 3060
HEAD = "from rom24 import api\ntold = []\n"


@pytest.fixture
def pack(booted_world, tmp_path, monkeypatch):
    """pack(files): write the files of the pack zzpack, which is on next to
    core, and reload it. Its folders: lib, then code."""
    (tmp_path / "core").symlink_to(os.path.join(settings.PACKS_DIR, "core"))
    monkeypatch.setattr(settings, "PACKS_DIR", str(tmp_path))
    monkeypatch.setattr(settings, "PACKS", ["zzpack"])
    monkeypatch.setattr(packs, "running", ["core", "zzpack"])
    monkeypatch.setattr(loading, "report", loading.Report())
    folder = tmp_path / "zzpack"
    for code in ("lib", "code"):
        (folder / code).mkdir(parents=True)
    manifest = {"name": "zzpack", "version": "1", "depends": ["core"], "code_dirs": ["lib", "code"]}
    (folder / "pack.json").write_text(json.dumps(manifest))

    def write(files):
        for path, text in files.items():
            (folder / path).write_text(text)
        reload.reload("zzpack")

    yield write
    for code in ("lib", "code"):
        shutil.rmtree(folder / code)
        (folder / code).mkdir()
    reload.reload("zzpack")


# --- a pack's shared code ----------------------------------------------------------------


def test_a_pack_file_gets_another_s_module_as_it_is_now(pack):
    helper = "def boost(dam):\n    return dam + {more}\n"
    user = (
        "from rom24 import api\n"
        "loaded = api.pack_module('zzpack/lib/sums.py').boost(1)  # lib loads first\n"
        "def hit():\n"
        "    return api.pack_module('zzpack/lib/sums.py').boost(10)\n"
    )
    pack({"lib/sums.py": helper.format(more=1), "code/user.py": user})
    user_module = registry.module_of("zzpack/code/user.py")
    assert (user_module.loaded, user_module.hit()) == (2, 11)
    pack({"lib/sums.py": helper.format(more=100)})
    assert registry.module_of("zzpack/code/user.py").hit() == 110  # the new helper, by a reload of the pack
    assert api.pack_module("zzpack/lib/sums.py").boost(0) == 100
    with pytest.raises(LookupError, match="no file 'zzpack/lib/gone.py' is loaded"):
        api.pack_module("zzpack/lib/gone.py")


# --- decisions -----------------------------------------------------------------------------


@pytest.fixture
def hook_file(booted_world, tmp_path):
    """hook_file(text): load a pack file of hook handlers. Gives back its `told`."""
    sources = []

    def load(text):
        source = "zz/hooks%d.py" % len(sources)
        path = tmp_path / source.replace("/", "_")
        path.write_text(HEAD + text)
        registry.load(str(path), source)
        sources.append(source)
        return registry.module_of(source).told

    yield load
    registry.change([], gone=sources)


@pytest.fixture
def guard(booted_world):
    mob = spawn_mob(CITYGUARD, _room(merc.ROOM_VNUM_SCHOOL))
    mob.hit = mob.max_hit = 1000
    yield mob
    mob.fighting = None
    mob.extract(True)


def test_damage_is_stocks_when_no_pack_answers(guard, monkeypatch):
    ch = make_pc(name="Hookdam", level=10)
    calls = []
    monkeypatch.setattr(fight, "stock_damage", lambda *args: calls.append(args) or True)
    assert fight.damage(ch, guard, 30, merc.TYPE_HIT, merc.DAM_SLASH, False) is True
    assert calls == [(ch, guard, 30, merc.TYPE_HIT, merc.DAM_SLASH, False)]
    ch.extract(True)


def test_a_packs_damage_is_used(guard, hook_file):
    ch = make_pc(name="Hookdam", level=10)
    told = hook_file(
        "@api.hook(api.hooks.deal_damage)\n"
        "def deal(ch, victim, dam, dt, dam_type, show):\n"
        "    told.append((dam, dt)); victim.hit -= 7; return False\n"
    )
    assert fight.damage(ch, guard, 30, "fireball", merc.DAM_FIRE, True) is False
    assert told == [(30, "fireball")] and guard.hit == 993
    ch.extract(True)


def test_a_round_is_stocks_when_no_pack_answers(guard, monkeypatch):
    ch = make_pc(name="Hookround", level=10)
    calls = []
    monkeypatch.setattr(fight, "stock_multi_hit", lambda *args: calls.append(args))
    fight.multi_hit(ch, guard, merc.TYPE_UNDEFINED)
    assert calls == [(ch, guard, merc.TYPE_UNDEFINED)]
    ch.extract(True)


def test_a_packs_round_is_used(guard, hook_file, monkeypatch):
    ch = make_pc(name="Hookround", level=10)
    monkeypatch.setattr(fight, "stock_multi_hit", lambda *args: pytest.fail("stock's round ran"))
    told = hook_file(
        "@api.hook(api.hooks.round_of_blows)\ndef blows(ch, victim, dt):\n    told.append(dt); return True\n"
    )
    fight.multi_hit(ch, guard, "backstab")
    assert told == ["backstab"]
    ch.extract(True)


def test_an_unknown_location_is_stocks_or_the_packs(booted_world, hook_file, caplog):
    ch = make_pc(name="Hookloc", level=10)
    paf = handler_game.AFFECT_DATA(type="giant strength", duration=3, location=28, modifier=-20)
    with caplog.at_level(logging.ERROR):
        ch.affect_add(paf)
    assert "Affect_modify: unknown location 28." in caplog.text
    told = hook_file(
        "@api.hook(api.hooks.affect_location)\n"
        "def where(ch, location, modifier):\n"
        "    if location != 28:\n"
        "        return None\n"
        "    told.append(modifier); return True\n"
    )
    caplog.clear()
    ch.affect_remove(ch.affected[0])
    ch.affect_add(paf)
    assert told == [20, -20] and "unknown location" not in caplog.text
    ch.extract(True)


# --- an affect's sections -------------------------------------------------------------------


AFFECT_SECTION = (
    "from rom24 import api\n"
    "@api.section('affect', 'zzpack')\n"
    "class Own(api.Section):\n"
    "    kind: int = 0\n"
    "    owner: str = ''\n"
)


def test_an_affect_has_no_sections_in_stock(booted_world):
    paf = handler_game.AFFECT_DATA(type="bless")
    assert paf.packs == {}
    assert handler_item.affect_rows([paf]) == [
        {
            "type": "bless",
            "where": 0,
            "level": 0,
            "duration": 0,
            "location": 0,
            "modifier": 0,
            "bitvector": 0,
            "packs": {},
        }
    ]
    row = player_files.AffectFile.model_validate({"type": "bless"})
    assert "packs" not in player_files.dump(row)  # a stock file is as before


def test_an_affect_keeps_a_packs_data(pack):
    pack({"code/own.py": AFFECT_SECTION})
    ch = make_pc(name="Hookaff", level=10)
    paf = handler_game.AFFECT_DATA(type="bless", duration=3)
    assert type(paf.packs["zzpack"]) is sections.SECTIONS.table["affect", "zzpack"]
    paf.packs["zzpack"].kind = 3
    ch.affect_add(paf)
    held = ch.affected[0]
    assert (
        held.packs["zzpack"].kind == 3 and held.packs["zzpack"] is not paf.packs["zzpack"]
    )  # a copy, as stock's struct
    held.packs["zzpack"].owner = "Bob"
    rows = handler_item.affect_rows(ch.affected)
    assert rows[0]["packs"] == {"zzpack": {"kind": 3, "owner": "Bob"}}
    back = handler_item.affects_from([player_files.AffectFile.model_validate(rows[0])])
    assert (back[0].packs["zzpack"].kind, back[0].packs["zzpack"].owner) == (3, "Bob")

    # A new version of the section reads the affects in the game again.
    pack({"code/own.py": AFFECT_SECTION + "    more: int = 5\n"})
    assert (ch.affected[0].packs["zzpack"].kind, ch.affected[0].packs["zzpack"].more) == (3, 5)
    ch.extract(True)
