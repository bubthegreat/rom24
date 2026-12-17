"""npc_update: mobs act only in occupied areas (ROM mobile_update semantics).

ROM skips a mob when its area is empty, unless the mob is ACT_UPDATE_ALWAYS:

    if (ch->in_room->area->empty && !IS_SET(ch->act, ACT_UPDATE_ALWAYS))
        continue;
"""

import pytest
from helpers import _room, spawn_mob

from rom24 import instance, merc, special, update
from rom24.flags import ActFlag


@pytest.fixture
def lone_mob(booted_world, monkeypatch):
    """One standing mob with a recording spec_fun; only it ticks."""
    mob = spawn_mob(3068, _room(merc.ROOM_VNUM_SCHOOL))
    ran = []

    def spec_record(npc):
        ran.append(npc)
        return True  # "handled": skip the rest of this mob's tick

    monkeypatch.setitem(special.spec_table, "spec_record", spec_record)
    mob.spec_fun = "spec_record"
    mob.act &= ~ActFlag.UPDATE_ALWAYS
    monkeypatch.setattr(instance, "characters", {mob.instance_id: mob})
    return mob, ran


def test_mob_in_occupied_area_runs_its_spec_fun(lone_mob, monkeypatch):
    mob, ran = lone_mob
    monkeypatch.setattr(mob.in_area, "empty", False)

    update.npc_update()

    assert ran == [mob]


def test_mob_in_empty_area_stays_idle(lone_mob, monkeypatch):
    mob, ran = lone_mob
    monkeypatch.setattr(mob.in_area, "empty", True)

    update.npc_update()

    assert ran == []


def test_update_always_mob_acts_in_empty_area(lone_mob, monkeypatch):
    mob, ran = lone_mob
    monkeypatch.setattr(mob.in_area, "empty", True)
    mob.act |= ActFlag.UPDATE_ALWAYS

    update.npc_update()

    assert ran == [mob]
