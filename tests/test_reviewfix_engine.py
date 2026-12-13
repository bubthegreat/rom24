"""Fixes from a review of the engine's extension points: each one keeps stock
play as it was and makes a pack's answer behave as its docstring says."""
import os
import pathlib
import sys

import pytest
from helpers import _room, make_pc, run, spawn_item, spawn_mob

from rom24 import fight, handler_game, hooks, instance, merc, notify, prog_triggers, registry, reload, settings
from rom24.flags import ExitFlag, ExtraFlag, PlrFlag, RoomFlag

HEAD = "from rom24 import api\ntold = []\n"
ROOM = 3008  # The Defunct Reception: empty, lit, not safe
SWORD = merc.OBJ_VNUM_SCHOOL_SWORD  # weight 30
BACKPACK = 1345  # a container, WEIGHT_MULT 50
POUCH = 1364  # a container, WEIGHT_MULT 20
CITYGUARD = 3060
DIRS = ("north", "east", "south", "west", "up", "down")


@pytest.fixture
def pack(booted_world, tmp_path):
    """pack(source, text): load a pack file. Gives back its `told` list."""
    sources = []

    def load(source, text):
        path = tmp_path / source.replace("/", "_")
        path.write_text(HEAD + text)
        registry.load(str(path), source)
        sources.append(source)
        return sys.modules[registry._module_name(source)].told

    yield load
    registry.change([], gone=sources)


# --- 1. contents_counted: put and get ask what get_number asks ---------------------------


def test_contents_counted_per_container_keeps_carry_number_true(pack):
    """A pack counts what the pouch holds but not what the backpack holds.
    get_number(backpack) stops at the backpack, so a sword put in the pouch
    inside it must not be charged to the carrier: dropping the backpack
    would leave the 1 behind."""
    pack("a/one.py", "@api.hook(api.hooks.contents_counted)\ndef counted(container):\n"
                     "    return container.vnum != %d\n" % BACKPACK)
    pc = make_pc(name="Bagdrift", room_vnum=ROOM)
    bag, pouch, sword = spawn_item(BACKPACK, pc), spawn_item(POUCH, pc), spawn_item(SWORD, pc)
    try:
        pc.get(pouch)
        bag.put(pouch)
        pc.get(sword)
        pouch.put(sword)
        assert pc.carry_number == bag.get_number() == 0
        pouch.get(sword)
        assert pc.carry_number == 0
        pouch.put(sword)
        pc.get(bag)
        assert pc.carry_number == 0
    finally:
        bag.extract()


# --- 2. reload renews the sections of a room's affects ----------------------------------


def test_reload_renews_the_sections_of_a_rooms_affects(booted_world):
    room = _room(merc.ROOM_VNUM_TEMPLE)
    room.affect_add(handler_game.AFFECT_DATA(type="zzfog", duration=3))
    held = room.affected[0]
    try:
        renewed = reload._renewed_sections({("affect", "zzother"): object})  # ty: ignore[invalid-argument-type] any table that is not the live one
        assert any(thing is held for thing, _data in renewed)
    finally:
        room.affect_remove(held)


# --- 4. can_see_item asks the pack for a holylight viewer too ----------------------------


def test_a_pack_is_asked_whether_a_holylight_viewer_sees_an_object(pack):
    told = pack("a/one.py", "@api.hook(api.hooks.sees_object)\ndef sees(ch, item):\n"
                            "    told.append(item)\n    return False\n")
    pc = make_pc(name="Holysees", room_vnum=ROOM, level=merc.MAX_LEVEL)
    pc.act |= PlrFlag.HOLYLIGHT
    sword = spawn_item(SWORD, pc)
    try:
        assert pc.can_see_item(sword) is False and told == [sword]
    finally:
        pc.extract(True)


def test_stock_holylight_still_sees_everything(booted_world):
    pc = make_pc(name="Holystock", room_vnum=ROOM, level=merc.MAX_LEVEL)
    pc.act |= PlrFlag.HOLYLIGHT
    sword = spawn_item(SWORD, pc)
    sword.extra_flags |= ExtraFlag.VIS_DEATH
    try:
        assert pc.can_see_item(sword) is True
    finally:
        pc.extract(True)


# --- 5. a turned walk must still lead to a room one can see ------------------------------


def _ways(room):
    found = []
    for door in range(6):
        pexit = room.exit[door]
        if pexit is None or not pexit.to_room or pexit.exit_info & (ExitFlag.CLOSED | ExitFlag.ISDOOR):
            continue
        found.append((door, instance.rooms[pexit.to_room]))
    return found


def test_a_turned_walk_cannot_go_to_a_room_it_cannot_see(pack):
    walker = make_pc(name="Turnwalker", level=50, room_vnum=3005)
    walker.move = walker.max_move = 1000
    start = walker.in_room
    (typed, _), (door, there) = _ways(start)[:2]
    pack("a/one.py", "@api.hook(api.hooks.move_direction)\ndef turn(ch, door, to_room):\n    return %d\n" % door)
    was = there.room_flags
    there.room_flags |= RoomFlag.NEWBIES_ONLY  # a level 50 mortal cannot see it
    try:
        assert run(walker, DIRS[typed]) == "Alas, you cannot go that way.\n"
        assert walker.in_room is start
    finally:
        there.room_flags = was
        walker.extract(True)


# --- 6. a prog's mob and object are named ------------------------------------------------


@pytest.mark.parametrize("trigger", [prog_triggers.on_fight, prog_triggers.on_death, prog_triggers.on_pulse])
def test_a_prog_of_a_mob_or_an_object_names_which(trigger):
    with pytest.raises(TypeError):
        trigger(1234)  # ty: ignore[too-many-positional-arguments] the point of the test


# --- 7. raw_kill's cry and killer are named ----------------------------------------------


def test_raw_kill_takes_cry_and_killer_by_name():
    with pytest.raises(TypeError):
        fight.raw_kill(object(), False)  # ty: ignore[too-many-positional-arguments, invalid-argument-type] the point of the test
    with pytest.raises(TypeError):
        fight.raw_kill(object(), True, None)  # ty: ignore[too-many-positional-arguments, invalid-argument-type] the point of the test


# --- 8. one join rule; a missing room affect does not end --------------------------------


def test_a_room_affect_join_asks_the_join_rule(pack, booted_world):
    told = pack("a/one.py", "@api.hook(api.hooks.joined_duration)\ndef join(old, new, holder):\n"
                            "    told.append(holder)\n    return old.duration\n")
    room = _room(merc.ROOM_VNUM_TEMPLE)
    try:
        room.affect_join(handler_game.AFFECT_DATA(type="zzfog", duration=5))
        room.affect_join(handler_game.AFFECT_DATA(type="zzfog", duration=9))
        assert [paf.duration for paf in room.affected] == [5] and told == [room]
    finally:
        room.affect_strip("zzfog")


def test_stock_room_join_adds_the_durations(booted_world):
    room = _room(merc.ROOM_VNUM_TEMPLE)
    try:
        room.affect_join(handler_game.AFFECT_DATA(type="zzfog", duration=5))
        room.affect_join(handler_game.AFFECT_DATA(type="zzfog", duration=9))
        assert [paf.duration for paf in room.affected] == [14]
    finally:
        room.affect_strip("zzfog")


def test_an_affect_the_room_lacks_does_not_end(pack, booted_world):
    told = pack("a/one.py", "@api.hook(api.hooks.room_affect_ended)\ndef ended(room, paf):\n    told.append(paf.type)\n")
    room = _room(merc.ROOM_VNUM_TEMPLE)
    room.affect_add(handler_game.AFFECT_DATA(type="zzfog", duration=5))
    try:
        room.affect_remove(handler_game.AFFECT_DATA(type="zzmist", duration=5))
        assert told == []
    finally:
        room.affect_strip("zzfog")
    assert told == ["zzfog"]


# --- 9. no derived game's names in the engine --------------------------------------------


def test_the_engine_names_no_derived_game():
    engine = pathlib.Path(hooks.__file__).parent
    named = [
        "%s:%d" % (path.name, number)
        for path in sorted(engine.glob("*.py"))
        for number, line in enumerate(path.read_text().splitlines(), 1)
        if "kbk" in line.lower()
    ]
    assert named == []


# --- 10. a fight prog that ends the fight: no assist --------------------------------------


def test_no_assist_after_a_fight_prog_ends_the_fight(booted_world, monkeypatch):
    ch = make_pc(name="Fightend", level=20)
    mob = spawn_mob(CITYGUARD, ch.in_room, level=1)
    monkeypatch.setitem(prog_triggers.PROGS.table, ("fight", CITYGUARD),
                        [(None, lambda ctx: fight.stop_fighting(ctx.mob, False))])
    monkeypatch.setattr(fight, "multi_hit", lambda ch, victim, dt: None)
    assisted = []
    monkeypatch.setattr(fight, "check_assist", lambda ch, victim: assisted.append((ch, victim)))
    fight.set_fighting(mob, ch)
    monkeypatch.setattr(instance, "characters", {mob.instance_id: mob, ch.instance_id: ch})
    fight.violence_update()
    assert mob.fighting is None and assisted == []
    monkeypatch.undo()
    fight.stop_fighting(ch, True)
    mob.extract(True)
    ch.extract(True)


# --- 11. the folders of EXTRA_PACKS_DIRS are ours ----------------------------------------


def test_a_file_of_an_extra_pack_folder_is_named_from_that_folder(monkeypatch, tmp_path):
    extra = tmp_path / "games"
    (extra / "mypack").mkdir(parents=True)
    source = extra / "mypack" / "boom.py"
    source.write_text("def boom():\n    raise ValueError('x')\n")
    monkeypatch.setattr(settings, "EXTRA_PACKS_DIRS", [str(extra)])
    assert notify._file_name(str(source)) == os.path.join("mypack", "boom.py")
    scope: dict[str, object] = {}
    exec(compile(source.read_text(), str(source), "exec"), scope)

    def caller():
        scope["boom"]()  # ty: ignore[call-non-callable] the function defined above

    with pytest.raises(ValueError) as caught:
        caller()
    assert notify.fingerprint(caught.value) == "ValueError@%s:2" % os.path.join("mypack", "boom.py")


def test_a_failed_reload_names_a_file_of_an_extra_pack_folder_from_it(booted_world, monkeypatch, tmp_path):
    extra = str(tmp_path / "games")
    monkeypatch.setattr(settings, "EXTRA_PACKS_DIRS", [extra])

    def bad(target):
        raise ValueError("bad at %s" % os.path.join(extra, "mypack", "code", "a.py"))

    monkeypatch.setattr(reload, "_read", bad)
    with pytest.raises(reload.ReloadError) as caught:
        reload.reload("mypack")
    assert str(caught.value) == "bad at %s" % os.path.join("mypack", "code", "a.py")
