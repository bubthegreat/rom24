"""Every character we have files for loads, saves and loads again with
nothing changed: the two fixtures (written by older builds of the port) and
each one under src/data/players, which is only read.

Stock's fread_char, fread_obj and fread_pet put each affect and extra
description at the head of its list, so one load turns a list round and two
give it back.
"""

import json
import pathlib

import pytest
from helpers import copy_pfile

from rom24 import handler_pc, instance, merc, player_files, settings

REPO_PLAYERS = pathlib.Path(__file__).resolve().parents[2] / "src" / "data" / "players"
FIXTURES = pathlib.Path(__file__).parent / "fixtures"
SOURCES = {
    **{p.parent.name: p.parent for p in sorted(REPO_PLAYERS.glob("*/*/player.json"))},
    "master fixture": FIXTURES / "master_pfile",
    "wave2 fixture": FIXTURES / "wave2_pfile",
}

# What a load sets for itself: the times, and hit, mana and move for the time
# away (save.c 916-931).
LOAD_SETS = {"last_login", "last_logout", "logoff", "hit", "mana", "move", "played", "pc_id", "affects"}


def _files(name):
    """{path: its JSON} for the character's player.json and objects."""
    folder = pathlib.Path(handler_pc.pfile_dir(name))
    paths = [folder / "player.json", *sorted(folder.glob("inventory/*.json"))]
    return {str(p.relative_to(folder)): json.loads(p.read_text()) for p in paths}


def _reverse(entries):
    return None if entries is None else entries[::-1]


def _gone(ch):
    if ch is None or ch.instance_id not in instance.characters:
        return
    room = ch.in_room
    if room is not None and ch.instance_id not in room.people:
        ch._environment = None
        room.put(ch)
    ch.extract(True)


def _load_and_save(name):
    ch = handler_pc.Pc.load(name)
    try:
        ch.save()
    finally:
        _gone(ch)
    return _files(name)


@pytest.mark.parametrize("source", sorted(SOURCES))
def test_every_character_comes_back_the_same(booted_world, discord, monkeypatch, source):
    monkeypatch.setattr(merc, "current_time", 1_800_000_000)
    name = "Fixture" if "fixture" in source else source
    copy_pfile(SOURCES[source], name)
    before = _files(name)
    assert len(before) > 1, "%s holds no objects" % source
    first = _load_and_save(name)
    second = _load_and_save(name)

    # Every object is written again, but those stock does not write (save.c
    # fwrite_obj 420-423) and what they hold.
    assert set(first) <= set(before)
    assert set(second) == set(first)

    for path, was in before.items():
        if path not in first:
            continue
        for key in {*was, *first[path]} - LOAD_SETS:
            got, want = first[path].get(key), was.get(key)
            if key == "extra_descr":
                want = _reverse(want)
            elif key in ("inventory", "contents"):
                want = [i for i in want or [] if "inventory/%d-item.json" % i in first] or None
            elif key == "pet":
                got, want = ({k: v for k, v in (pet or {}).items() if k != "logoff"} for pet in (got, want))
            elif key == "learned":  # a known group gives its skills (gn_add)
                got = {sn: value for sn, value in got.items() if sn in want}
            elif key == "groups":  # the order a group's own groups come in
                got, want = set(got), set(want)
            elif key == "title":  # one space in front, whatever was there (save.c 1086-1098)
                want = " " + (want or "").lstrip()
            assert got == want, (path, key)
        assert first[path].get("affects") == _reverse(was.get("affects"))
        assert second[path].get("affects") == was.get("affects")
        for key in {*first[path], *second[path]} - LOAD_SETS - {"extra_descr", "pet"}:
            assert second[path].get(key) == first[path].get(key), (path, key)
        assert second[path].get("extra_descr") == was.get("extra_descr")
    assert discord.drain() == []


def test_the_real_player_folder_is_only_read(booted_world):
    assert pathlib.Path(settings.PLAYER_DIR).resolve() != REPO_PLAYERS.resolve()


def test_the_game_does_not_read_the_old_form(booted_world):
    for source in ("master_pfile", "wave2_pfile"):
        with pytest.raises(player_files.OldFileError, match="convert_players"):
            player_files.read(str(FIXTURES / source / "player.json"), player_files.PlayerFile)
