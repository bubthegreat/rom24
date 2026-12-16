"""KBK's commands that run stock's with a part of their own before or after
it, or with an answer of KBK's to a hook (hooks/commands.py)."""

import os

import pytest
from helpers import _room, run, spawn_mob

from rom24 import api, handler_game, instance, settings
from rom24.flags import PlrFlag, RoomFlag

SWORD, CITYGUARD = 3022, 3060


def kstate():
    return api.pack_module("kbk/lib/state.py")


@pytest.fixture
def imm(players):
    return players("Partimm", level=60)


def test_weather_tells_the_moon(players, monkeypatch):
    ch = players("Skyward")
    assert run(ch, "weather") == "You can't see the weather indoors.\n"
    monkeypatch.setattr(ch.in_room, "room_flags", ch.in_room.room_flags & ~RoomFlag.INDOORS)
    monkeypatch.setattr(handler_game.time_info, "day", 14)
    assert run(ch, "weather").endswith("A full moon will be in the night sky.\n")
    monkeypatch.setattr(handler_game.time_info, "day", 33)
    assert run(ch, "weather").startswith("The sky is ") and "moon" not in run(ch, "weather")


def test_a_mob_has_no_description_to_write(players):
    guard = spawn_mob(CITYGUARD, _room(3001))
    before = guard.description
    try:
        guard.do_description("tall")
        assert guard.description == before
    finally:
        guard.extract(True)
    ch = players("Writer")
    assert run(ch, "description Tall.") == "Your description is:\nTall.\n"


def test_set_and_load_are_in_the_gods_log(imm, monkeypatch, tmp_path):
    monkeypatch.setattr(settings, "SYSTEM_DIR", str(tmp_path))
    assert run(imm, "set").startswith("Syntax:\n  set mob/char   <name>")
    assert run(imm, "set nothing 5").startswith("Syntax:\n  set mob/char   <name>")
    run(imm, "set char partimm gold 5")
    assert imm.gold == 5
    assert run(imm, "load thing") == "Syntax:\n  load mob <vnum>\n  load obj <vnum> <level>\n"
    run(imm, "load obj %d" % SWORD)
    assert [instance.items[number].vnum for number in imm.inventory] == [SWORD]
    assert (tmp_path / "glog.txt").read_text() == (
        "SET: Partimm is setting .\nSET: Partimm is setting nothing 5.\nSET: Partimm is setting .\n"
        "SET: Partimm is setting char partimm gold 5.\n"
        "LOAD: Partimm is loading thing.\nLOAD: Partimm is loading .\nLOAD: Partimm is loading obj 3022.\n"
    )


def test_deny_writes_history_and_puts_the_file_among_the_dead(imm, players, monkeypatch, tmp_path):
    monkeypatch.setattr(settings, "PLAYER_DIR", str(tmp_path))
    high = players("Highone", level=60)
    assert run(imm, "deny highone") == "You failed.\n" and not high.act & PlrFlag.DENY
    assert run(imm, "deny") == "Deny whom?\n"
    low = players("Lowone")
    kstate().char(low).pause = 5
    assert run(imm, "deny lowone").startswith("OK.\n")
    assert "You are denied access!\n" in low.captured
    assert kstate().char(low).pause == 0
    assert "AUTO: Denied by Partimm.\n" in kstate().char(low).history
    assert low.instance_id not in instance.characters
    kept = tmp_path / "dead" / "Lowone"
    assert kept.is_dir() and not os.path.exists(tmp_path / "l" / "Lowone")


def test_peace_makes_a_mob_forget(imm):
    guard = spawn_mob(CITYGUARD, imm.in_room)
    kstate().char(guard).last_fought = imm.instance_id
    try:
        assert run(imm, "peace") == "Ok.\n"
        assert not kstate().char(guard).last_fought
    finally:
        guard.extract(True)


def test_wiznet_s_is_status(imm):
    assert run(imm, "wiznet s").startswith("Wiznet status:\n")
    assert run(imm, "wiznet sh").startswith("Wiznet options available to you are:\n\n[[52]] on ")
