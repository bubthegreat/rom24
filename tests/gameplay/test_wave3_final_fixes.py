"""Wave 3 final fix wave: the small items the whole-branch review queued.

Each test pins one item of
.superpowers/sdd/2026-10-09-parity-wave-3/final-fix-wave.md.
"""
import os
import re

import pytest

from helpers import _room, make_pc, run, spawn_item, spawn_mob
from rom24 import instance, merc, settings

ROOM = 3008  # The Defunct Reception: empty, lit, not safe
CITYGUARD = 3068


def _gone(*things):
    for thing in things:
        if thing is None:
            continue
        if getattr(thing, "is_item", False):
            if thing.instance_id in instance.items:
                thing.extract()
        elif thing.instance_id in instance.characters:
            thing.extract(True)


# --- apickle (port-only immortal command) -----------------------------------


def test_apickle_does_not_raise_and_writes_nothing(booted_world, discord, monkeypatch, tmp_path):
    """The port-only apickle read settings.PAREA_LIST and merc.area_list,
    which do not exist, so it raised AttributeError after its first line.
    Its job (write the pickled areas and the area and social lists into
    the area folder) has been gone since the areas became JSON:
    save.area_pickler is an empty stub."""
    area_dir = tmp_path / "area"
    area_dir.mkdir()
    monkeypatch.setattr(settings, "LEGACY_AREA_DIR", str(area_dir))
    imm = make_pc(name="Pickler", level=60)
    try:
        out = run(imm, "apickle")
        assert out == "Areas are JSON now; there is nothing to pickle.\n"
        assert os.listdir(area_dir) == []
        assert discord.drain() == []
    finally:
        _gone(imm)


# --- PLR_OMNI is ACT_GAIN's bit (port-only omni mode) -----------------------


def _as_mob(imm, mob, line):
    """Run `line` as the mob imm is switched into; return its output."""
    start = len(imm.captured)
    mob.interpret(line)
    return "".join(imm.captured[start:])


@pytest.fixture
def omni_room(booted_world):
    room = _room(ROOM)
    imm = make_pc(name="Omniimm", room_vnum=ROOM, level=60)
    gainer = spawn_mob(CITYGUARD, room)
    gainer.name = "zzgainer"
    gainer.act.set_bit(merc.ACT_GAIN)  # a gain guildmaster
    guard = spawn_mob(CITYGUARD, room)
    sword = spawn_item(3022, room)
    yield room, imm, gainer, guard, sword
    _gone(sword, guard, gainer, imm)


def test_a_switched_gain_mob_does_not_see_omni_ids(omni_room, discord):
    """PLR_OMNI and ACT_GAIN are the same bit (bb), so an immortal switched
    into a gain guildmaster saw omni's room, object, mob and exit ids.
    Stock reads a PLR_ bit only on a player: `!IS_NPC(ch) &&
    IS_SET(ch->act, PLR_HOLYLIGHT)` (act_info.c 525, handler.c 2497)."""
    room, imm, gainer, guard, sword = omni_room
    assert run(imm, "switch zzgainer") == "Ok.\n"
    try:
        out = _as_mob(imm, gainer, "look")
        assert " Room[" not in out
        assert "(%d)" % sword.instance_id not in out
        assert "(%d)" % CITYGUARD not in out
        out = _as_mob(imm, gainer, "exits auto")
        assert "(" not in out
        assert discord.drain() == []
    finally:
        _as_mob(imm, gainer, "return")


def test_omni_in_a_switched_mob_leaves_its_act_bits_alone(omni_room, discord):
    """Like stock do_holylight (act_wiz.c: `if (IS_NPC(ch)) return;`), the
    port-only omni does nothing for an NPC. It flipped the mob's ACT_GAIN."""
    room, imm, gainer, guard, sword = omni_room
    assert run(imm, "switch zzgainer") == "Ok.\n"
    try:
        assert _as_mob(imm, gainer, "omni") == ""
        assert gainer.act.is_set(merc.ACT_GAIN)
        assert discord.drain() == []
    finally:
        _as_mob(imm, gainer, "return")


def test_omni_still_shows_ids_to_the_immortal(omni_room, discord):
    room, imm, gainer, guard, sword = omni_room
    assert run(imm, "omni") == "Omnimode enabled.\n"
    out = run(imm, "look")
    assert " Room[[%d]]" % room.instance_id in out
    assert "(%d)" % sword.instance_id in out
    assert "(%d)" % CITYGUARD in out
    out = run(imm, "exits auto")
    assert re.search(r" [a-z]+\(\d+\)", out)
    assert discord.drain() == []


# --- mstat's played hours and ostat's resets (act_wiz.c) --------------------


def test_mstat_played_hours_use_current_time(booted_world, discord, monkeypatch):
    """act_wiz.c do_mstat 1637-1639: `(victim->played + current_time -
    victim->logon) / 3600`. The port used time.time(), the wall clock, so
    a test clock (or a pass's frozen clock) did not drive it."""
    imm = make_pc(name="Mstatimm", room_vnum=ROOM, level=60)
    victim = make_pc(name="Mstatvictim", room_vnum=ROOM, level=10)
    monkeypatch.setattr(merc, "current_time", 100_000)
    victim.played = 3600
    victim.logon = 100_000 - 2 * 3600
    try:
        out = run(imm, "mstat mstatvictim")
        assert "Played: 3  " in out
        assert discord.drain() == []
    finally:
        _gone(victim, imm)


def test_ostat_resets_are_the_indexs(booted_world, discord):
    """act_wiz.c do_ostat 1228-1230 prints obj->pIndexData->reset_num. The
    port printed the object's own copy, taken when it was made (or read
    back from a pfile)."""
    imm = make_pc(name="Ostatimm", room_vnum=ROOM, level=60)
    sword = spawn_item(3022, imm)
    index = instance.item_templates[3022]
    sword.reset_num = index.reset_num + 7  # a stale copy
    try:
        out = run(imm, "ostat sword")
        assert "Resets: %d\n" % index.reset_num in out
        assert discord.drain() == []
    finally:
        _gone(sword, imm)
