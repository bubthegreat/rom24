"""A mob holds the name of its special procedure, not the function: a pack
file that is loaded again then reaches the mobs already in the game."""

import json
import os

import pytest
from helpers import _room, make_pc, run, spawn_mob

from rom24 import area_loader_json, instance, merc, object_creator, registry, settings, special, update
from rom24.flags import ActFlag

CITYGUARD = 3060
SPEC = """
from rom24 import api

@api.special("spec_zztest")
def spec_zztest(mob):
    mob.told.append("%s")
    return True
"""


@pytest.fixture
def mob(booted_world, monkeypatch):
    mob = spawn_mob(CITYGUARD, _room(merc.ROOM_VNUM_SCHOOL))
    mob.act |= ActFlag.UPDATE_ALWAYS
    mob.told = []
    monkeypatch.setattr(instance, "characters", {mob.instance_id: mob})
    yield mob
    monkeypatch.undo()
    registry.unload("zz/specials.py")
    mob.extract(True)


def test_a_mob_holds_the_name_of_its_special(mob):
    assert instance.npc_templates[CITYGUARD].spec_fun == mob.spec_fun == "spec_guard"
    copy = object_creator.create_mobile(instance.npc_templates[CITYGUARD])
    object_creator.clone_mobile(mob, copy)
    assert copy.spec_fun == "spec_guard"


def test_a_reloaded_special_is_used_by_a_living_mob(mob, tmp_path):
    path = tmp_path / "specials.py"
    mob.spec_fun = "spec_zztest"
    for said in ("one", "another"):
        path.write_text(SPEC % said)
        registry.load(str(path), "zz/specials.py")
        update.npc_update()
    assert mob.told == ["one", "another"]


def test_a_mob_with_an_unknown_special_acts_without_one(mob, discord):
    mob.spec_fun = "spec_gone"
    assert special.run(mob) is False
    update.npc_update()
    assert discord.drain() == []
    imm = make_pc(name="Speclooker", level=merc.MAX_LEVEL)
    instance.characters[mob.instance_id] = mob
    try:
        mob.name = "speccedmob"
        assert "Mobile has special procedure spec_gone.\n" in run(imm, "stat mob speccedmob")
    finally:
        imm.extract(True)


def test_an_area_tells_once_of_each_special_no_code_has(booted_world, tmp_path, caplog, monkeypatch):
    for table in ("area_templates", "npc_templates", "areas"):
        monkeypatch.setattr(instance, table, dict(getattr(instance, table)))
    with open(os.path.join(settings.AREAS_DIR, "midgaard", "mobiles.json")) as fp:
        row = json.load(fp)[0]
    with open(os.path.join(settings.AREAS_DIR, "midgaard", "area.json")) as fp:
        area = {**json.load(fp), "name": "zzspecland"}
    folder = tmp_path / "zzspecland"
    folder.mkdir()
    mobs = [
        {**row, "vnum": vnum, "spec_fun": spec}
        for vnum, spec in ((99001, "spec_gone"), (99002, "spec_gone"), (99003, "spec_fido"))
    ]
    for name, rows in (
        ("area", area),
        ("mobiles", mobs),
        ("rooms", []),
        ("objects", []),
        ("resets", []),
        ("shops", []),
    ):
        (folder / (name + ".json")).write_text(json.dumps(rows))
    area_loader_json.load_area(str(folder))
    told = [record.getMessage() for record in caplog.records if "spec_" in record.getMessage()]
    assert told == ["area zzspecland: no loaded code has special procedure 'spec_gone' (mobs 99001, 99002)"]
    assert instance.npc_templates[99001].spec_fun == "spec_gone"
