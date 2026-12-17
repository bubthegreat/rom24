"""Wave 3 final fix wave: the small items the whole-branch review queued.

Each test pins one item of
.superpowers/sdd/2026-10-09-parity-wave-3/final-fix-wave.md.
"""

import os
import re

import pytest
from helpers import _room, make_pc, run, spawn_item, spawn_mob

from rom24 import instance, merc, settings
from rom24.flags import ActFlag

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
    the area folder) has been gone since the areas became JSON (the
    old pickler was an empty stub, since deleted)."""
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
    gainer.act |= ActFlag.GAIN  # a gain guildmaster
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
        assert gainer.act & ActFlag.GAIN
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


# Wave-4 backlog item 40: the three PLR_OMNI sites below had no test. Each
# test shows the id to the omni immortal and hides it from an immortal
# switched into a gain guildmaster (ACT_GAIN is PLR_OMNI's bit), so
# dropping the site's `not ch.is_npc()` gate, or the site itself, fails.


def test_list_shows_the_omni_vnum_to_a_player_only(booted_world, discord):
    """do_list.py 84: omni adds each item's vnum to its `list` line. Stock
    act_obj.c do_list 2808-2829 has no such id; a switched gain mob (bit
    bb set, but an NPC) must not get it."""
    from rom24 import shop_utils

    room = _room(3010)  # the grocer
    imm = make_pc(name="Omnilister", room_vnum=3010, level=60)
    keeper = shop_utils.find_keeper(imm)
    torch = spawn_item(3030, keeper)
    gainer = spawn_mob(CITYGUARD, room)
    gainer.name = "zzgainer"
    gainer.act |= ActFlag.GAIN  # a gain guildmaster

    def torch_line(out):
        return [line for line in out.splitlines() if "torch" in line.lower()][0]

    try:
        assert run(imm, "switch zzgainer") == "Ok.\n"
        try:
            assert "(%d)" % torch.vnum not in torch_line(_as_mob(imm, gainer, "list"))
        finally:
            _as_mob(imm, gainer, "return")
        assert run(imm, "omni") == "Omnimode enabled.\n"
        assert torch_line(run(imm, "list")).endswith("(%d)" % torch.vnum)
        assert discord.drain() == []
    finally:
        _gone(torch, gainer, imm)


def test_look_shows_a_resting_mobs_omni_vnum_to_a_player_only(omni_room, discord):
    """handler_ch.py 370 (show_char_to_char_0, a mob away from its start
    position): omni adds the mob's vnum to its line. A switched gain mob
    must not get it."""
    room, imm, gainer, guard, sword = omni_room
    guard.position = merc.POS_RESTING

    def resting_line(out):
        [line] = [line for line in out.splitlines() if "is resting here" in line]
        return line

    assert run(imm, "switch zzgainer") == "Ok.\n"
    try:
        assert resting_line(_as_mob(imm, gainer, "look")).endswith("is resting here.")
    finally:
        _as_mob(imm, gainer, "return")
    assert run(imm, "omni") == "Omnimode enabled.\n"
    assert resting_line(run(imm, "look")).endswith("is resting here.(%d)" % CITYGUARD)
    assert discord.drain() == []


def test_exits_shows_an_exit_to_nowhere_to_an_omni_player_only(omni_room, discord):
    """do_exits.py 31: omni lists every exit, and one that leads nowhere
    shows as " #dir#". Stock act_info.c do_exits 1341-1344 skips an exit
    with no room behind it, and so must a switched gain mob."""
    from rom24 import world_classes

    room, imm, gainer, guard, sword = omni_room
    door = room.exit.index(None)
    nowhere = world_classes.Exit()
    nowhere.to_room_vnum = -1
    nowhere.is_broken = True  # what the loader makes of a vnum of 0 or less
    mark = " #%s#" % merc.dir_name[door]
    room.exit[door] = nowhere
    try:
        assert run(imm, "switch zzgainer") == "Ok.\n"
        try:
            assert mark not in _as_mob(imm, gainer, "exits")
        finally:
            _as_mob(imm, gainer, "return")
        assert mark not in run(imm, "exits")
        assert run(imm, "omni") == "Omnimode enabled.\n"
        assert mark in run(imm, "exits")
        assert discord.drain() == []
    finally:
        room.exit[door] = None


def test_exits_puts_an_exit_to_nowhere_on_its_own_line(omni_room, discord):
    """Stock act_info.c do_exits 1352-1364 ends every exit line of the
    list ("\n\r"). Omni's " #dir#" for an exit to nowhere (a port extra)
    had no line end, so the next exit's line ran into it. In "exits auto"
    the exits share one line, so it stays inline there."""
    from rom24 import world_classes

    room, imm, gainer, guard, sword = omni_room
    door = room.exit.index(None)
    later = next(n for n in range(door + 1, len(room.exit)) if room.exit[n] is not None)
    nowhere = world_classes.Exit()
    nowhere.to_room_vnum = -1
    nowhere.is_broken = True
    mark = " #%s#" % merc.dir_name[door]
    room.exit[door] = nowhere
    try:
        assert run(imm, "omni") == "Omnimode enabled.\n"
        lines = run(imm, "exits").split("\n")
        assert mark in lines
        assert lines[lines.index(mark) + 1].startswith(merc.dir_name[later].capitalize() + " ")
        auto = run(imm, "exits auto")
        assert mark in auto
        assert auto.count("\n") == 1 and auto.endswith("]\n")
        assert discord.drain() == []
    finally:
        room.exit[door] = None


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
