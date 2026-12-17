"""A new version of an area goes into the running game (rom24.reload)."""

import copy
import json
import os
import shutil

import pytest
from helpers import make_pc, run, spawn_item

from rom24 import area_loader_json, db, instance, loading, merc, registry, reload, settings
from rom24.flags import ExitFlag, RoomFlag
from rom24.reload import ReloadError

HALL, LIBRARY, STAIRS, BALCONY, CHAIN, ENTRANCE = 7901, 7902, 7909, 7912, 7914, 7900
KNIGHT, COINS, CHEST = 7900, 7909, 7910
SWORD = 3022


def _live(vnum):
    return instance.rooms[instance.instances_by_room[vnum][0]]


@pytest.fixture
def area(booted_world, tmp_path, monkeypatch):
    """Redferne's residence, from a copy. area.rooms and so on are its rows;
    area.save() writes them."""
    stock = settings.AREAS_DIR
    folder = tmp_path / "areas" / "redferne_s"
    shutil.copytree(os.path.join(stock, "redferne_s"), folder)
    shutil.copytree(os.path.join(stock, "_global"), tmp_path / "areas" / "_global")
    monkeypatch.setattr(settings, "AREAS_DIR", str(tmp_path / "areas"))
    monkeypatch.setattr(loading, "report", loading.Report())

    class Copy:
        path = folder
        files = {
            name: json.loads((folder / (name + ".json")).read_text())
            for name in ("area", "rooms", "mobiles", "objects", "resets", "shops")
        }

        def __getattr__(self, name):
            return self.files[name]

        def row(self, name, vnum):
            return next(row for row in self.files[name] if row["vnum"] == vnum)

        def drop(self, name, vnum):
            self.files[name].remove(self.row(name, vnum))

        def save(self):
            for name, rows in self.files.items():
                (folder / (name + ".json")).write_text(json.dumps(rows))

    knights = list(instance.instances_by_npc.get(KNIGHT, ()))
    yield Copy()
    monkeypatch.setattr(settings, "AREAS_DIR", stock)
    if "areas/redferne_s" not in area_loader_json.loaded:
        area_loader_json.loaded["areas/redferne_s"] = "Redferne's"
    for number in [*instance.instances_by_npc.get(KNIGHT, ())]:
        if number not in knights:
            instance.npcs[number].extract(True)
    reload.reload("redferne_s")


def test_a_room_changes_under_those_in_it(area):
    ch = make_pc(name="Areareload", room_vnum=LIBRARY)
    sword = spawn_item(SWORD, _live(LIBRARY))
    room, door = _live(LIBRARY), _live(LIBRARY).exit[merc.DIR_EAST]
    door.exit_info &= ~ExitFlag.CLOSED
    area.row("rooms", LIBRARY).update(name="The New Library", description="All new.\n", room_flags=["dark"])
    area.row("rooms", LIBRARY)["exits"]["up"] = {"to": STAIRS}
    area.save()
    assert reload.reload("redferne_s") == "redferne_s: room 17, mob 1, object 3, reset 32, shop 0"
    assert ch.in_room is room and sword.in_room is room
    assert (room.name, room.description) == ("The New Library", "All new.\n")
    assert room.room_flags & RoomFlag.DARK
    assert room.exit[merc.DIR_EAST] is door and not door.exit_info & ExitFlag.CLOSED
    assert room.exit[merc.DIR_UP].to_room == _live(STAIRS).instance_id
    assert "The New Library" in run(ch, "look") or ch.in_room.is_dark()
    run(ch, "up")
    assert ch.in_room is _live(STAIRS)
    ch.extract(True)
    sword.extract()


def test_a_changed_exit_is_made_new(area):
    _live(HALL).exit[merc.DIR_WEST].exit_info &= ~ExitFlag.CLOSED
    area.row("rooms", HALL)["exits"]["west"] = {"to": STAIRS, "keyword": "curtain"}
    del area.row("rooms", HALL)["exits"]["east"]
    area.save()
    reload.reload("redferne_s")
    west = _live(HALL).exit[merc.DIR_WEST]
    assert (west.to_room, west.keyword, west.exit_info) == (_live(STAIRS).instance_id, "curtain", 0)
    assert _live(HALL).exit[merc.DIR_EAST] is None


def test_a_maze_stays_shuffled(area):
    """A reset "R" moves a room's exits round (db.c reset_area)."""
    exits = _live(HALL).exit
    exits[0], exits[1] = exits[1], exits[0]
    shuffled = list(exits)
    area.row("rooms", HALL)["exits"]["down"] = {"to": STAIRS}
    area.save()
    reload.reload("redferne_s")
    assert _live(HALL).exit[:5] == shuffled[:5]
    assert _live(HALL).exit[merc.DIR_DOWN].to_room == _live(STAIRS).instance_id
    exits[0], exits[1] = exits[1], exits[0]


def test_rooms_come_and_go(area):
    gone = _live(BALCONY)
    litter = spawn_item(SWORD, gone)
    count = len(instance.rooms)
    area.drop("rooms", BALCONY)  # 7911's south door led there
    new = {
        **copy.deepcopy(area.row("rooms", STAIRS)),
        "vnum": 7950,
        "name": "The Attic",
        "exits": {"down": {"to": STAIRS}},
    }
    area.rooms.append(new)
    area.row("rooms", STAIRS)["exits"]["north"] = {"to": 7950}
    area.save()
    assert reload.reload("redferne_s").endswith(", shop 0; 1 objects went with the rooms that are gone")
    assert len(instance.rooms) == count
    assert BALCONY not in instance.room_templates and BALCONY not in instance.instances_by_room
    assert gone.instance_id not in instance.global_instances and litter.instance_id not in instance.items
    assert _live(7911).exit[merc.DIR_SOUTH].to_room is None
    assert _live(7950).in_area is _live(STAIRS).in_area
    ch = make_pc(name="Areanew", room_vnum=STAIRS)
    run(ch, "north")
    assert ch.in_room is _live(7950)
    run(ch, "down")
    run(ch, "up")
    run(ch, "south")
    assert ch.in_room is _live(7911)
    ch.extract(True)


def test_mobs_and_objects_keep_their_state_and_the_next_are_new(area):
    db.reset_area(_live(HALL).in_area)
    (number, *_more) = instance.instances_by_npc[KNIGHT]
    knight = instance.npcs[number]
    instance.npc_templates[KNIGHT].killed = 7
    knight.hit = 5
    area.row("mobiles", KNIGHT)["short_descr"] = "the new knight"
    area.row("objects", CHEST)["short_descr"] = "a new chest"
    chest = instance.items[instance.instances_by_item[CHEST][0]]
    area.save()
    reload.reload("redferne_s")
    assert instance.npcs[number] is knight and knight.hit == 5 and knight.short_descr != "the new knight"
    assert chest.short_descr != "a new chest" and chest.instance_id in instance.items
    assert instance.npc_templates[KNIGHT].killed == 7
    knight.extract(True)
    chest.extract()
    db.reset_area(_live(HALL).in_area)
    assert instance.npcs[instance.instances_by_npc[KNIGHT][0]].short_descr == "the new knight"
    assert instance.items[instance.instances_by_item[CHEST][0]].short_descr == "a new chest"


def test_resets_and_shops_are_the_new_ones(area):
    shop = {"keeper": KNIGHT, "buy_type": [5], "profit_buy": 120, "profit_sell": 80, "open_hour": 0, "close_hour": 23}
    from rom24 import area_files

    area.files["shops"] = [{key: value for key, value in shop.items() if key in area_files.ShopRow.model_fields}]
    area.files["resets"] = [row for row in area.resets if row["command"] != "O"]
    area.save()
    coins = instance.item_templates[COINS].reset_num
    reload.reload("redferne_s")
    assert instance.npc_templates[KNIGHT].pShop.profit_buy == 120
    assert not any(reset.command == "O" for reset in _live(HALL).in_area.reset_list)
    assert (coins, instance.item_templates[COINS].reset_num) == (1, 0)
    area.files["shops"] = []
    area.save()
    reload.reload("redferne_s")
    assert instance.npc_templates[KNIGHT].pShop is None


@pytest.mark.parametrize(
    "change, why",
    [
        (
            "area.area.update(name='Redfern')",
            "the area's name was \"Redferne's\" and is 'Redfern'; that takes a restart",
        ),
        ("area.row('rooms', 7914).update(vnum=3001)", "rooms.json: vnum 3001 is in area 'Midgaard' already"),
        ("area.drop('rooms', 7902)", "Areastays is in room 7902, which is gone"),
        ("area.drop('mobiles', 7900)", "mob 7900 is gone, and the game has 1 of it"),
        ("area.drop('objects', 7910)", "object 7910 is gone, and the game has 1 of it"),
        ("area.row('rooms', 7902).update(sector='x')", "row 7902, field 'sector'"),
        (
            "area.resets.append({'command': 'D', 'arg1': 7901, 'arg2': 9, 'arg3': 1})",
            "arg2 of a 'D' reset is 9, which is no door",
        ),
        (
            "area.resets.append({'command': 'R', 'arg1': 7901, 'arg2': 7, 'arg3': 0})",
            "arg2 of a 'R' reset is 7, which is no door",
        ),
        ("area.resets.append({'command': 'X', 'arg1': 7901, 'arg2': 1, 'arg3': 0})", "field 'command'"),
        (
            "area.shops.append({'keeper': 3000, 'profit_buy': 1, 'profit_sell': 1, 'open_hour': 0, 'close_hour': 23})",
            "keeper 3000 is no mob of this area",
        ),
    ],
)
def test_what_cannot_be_done_changes_nothing(area, change, why):
    for number in [*instance.instances_by_npc.get(KNIGHT, ())][1:]:
        instance.npcs[number].extract(True)
    db.reset_area(_live(HALL).in_area)
    for number in [*instance.instances_by_item.get(CHEST, ())][1:]:
        instance.items[number].extract()
    ch = make_pc(name="Areastays", room_vnum=LIBRARY)
    area.row("rooms", HALL)["name"] = "Never seen"
    exec(change)
    area.save()
    (area.path / "code.py").write_text("from rom24 import api\n@api.on_entry(room=7901)\ndef enter(ctx):\n    pass\n")
    sources, rooms = registry.sources(), dict(instance.room_templates)
    with pytest.raises(ReloadError) as caught:
        reload.reload("redferne_s")
    assert why in str(caught.value)
    assert (registry.sources(), instance.room_templates) == (sources, rooms)
    assert _live(HALL).name != "Never seen"
    ch.extract(True)


def test_a_room_an_idle_player_left_cannot_go(area):
    """update.c char_update puts an idle player in limbo, and the next command
    brings it back to was_in_room."""
    ch = make_pc(name="Areaidle", room_vnum=merc.ROOM_VNUM_LIMBO)
    ch.was_in_room = _live(BALCONY)
    area.drop("rooms", BALCONY)
    area.save()
    with pytest.raises(ReloadError, match="Areaidle is in room 7912"):
        reload.reload("redferne_s")
    ch.extract(True)


def test_a_players_corpse_keeps_its_room(area):
    corpse = spawn_item(merc.OBJ_VNUM_CORPSE_PC, _live(BALCONY))
    area.drop("rooms", BALCONY)
    area.save()
    with pytest.raises(ReloadError, match="a player's corpse is in room 7912"):
        reload.reload("redferne_s")
    corpse.extract()


def test_an_areas_code_is_new_too(area):
    heard = "from rom24 import api\n@api.on_entry(room=7902)\ndef enter(ctx):\n    ctx.actor.send('%s\\n')\n"
    ch = make_pc(name="Areaprog", room_vnum=HALL)
    _live(HALL).exit[merc.DIR_WEST].exit_info &= ~ExitFlag.CLOSED
    _live(LIBRARY).exit[merc.DIR_EAST].exit_info &= ~ExitFlag.CLOSED
    for text in ("first", "second"):
        (area.path / "code.py").write_text(heard % text)
        reload.reload("redferne_s")
        assert text in run(ch, "west")
        run(ch, "east")
    ch.extract(True)


def test_an_areas_code_file_may_go_or_get_another_name(area):
    heard = "from rom24 import api\n@api.on_entry(room=7902)\ndef enter(ctx):\n    pass\n"
    (area.path / "a.py").write_text(heard)
    reload.reload("redferne_s")
    (area.path / "a.py").rename(area.path / "b.py")
    reload.reload("redferne_s")
    assert registry.files_of("areas/redferne_s") == ["areas/redferne_s/b.py"]
    (area.path / "b.py").unlink()
    reload.reload("redferne_s")
    assert registry.files_of("areas/redferne_s") == []


def test_a_live_keeper_opens_its_shop(area):
    """Stock reads the index's pShop (fight.c is_safe); a mob in the game has
    the port's own reference to it."""
    db.reset_area(_live(HALL).in_area)
    knight = instance.npcs[instance.instances_by_npc[KNIGHT][0]]
    assert knight.pShop is None
    area.files["shops"] = [
        {"keeper": KNIGHT, "buy_type": [5], "profit_buy": 1, "profit_sell": 1, "open_hour": 0, "close_hour": 23}
    ]
    area.save()
    reload.reload("redferne_s")
    assert knight.pShop is instance.npc_templates[KNIGHT].pShop is not None


def test_a_room_that_gets_an_exit_lets_mobs_in(area):
    """db.c fix_exits: a room with no exit gets ROOM_NO_MOB."""
    exits = area.row("rooms", LIBRARY)["exits"]
    area.row("rooms", LIBRARY).update(exits={}, room_flags=[])
    area.save()
    reload.reload("redferne_s")
    assert _live(LIBRARY).room_flags & RoomFlag.NO_MOB
    area.row("rooms", LIBRARY)["exits"] = exits
    area.save()
    reload.reload("redferne_s")
    assert not _live(LIBRARY).room_flags & RoomFlag.NO_MOB
    # A neighbour that the flag went to because of this area loses it too.
    _live(LIBRARY).room_flags |= RoomFlag.NO_MOB
    instance.room_templates[LIBRARY].room_flags |= RoomFlag.NO_MOB
    db._closed_rooms.add(LIBRARY)
    db.flag_closed_rooms()
    assert not _live(LIBRARY).room_flags & RoomFlag.NO_MOB


def test_one_wrong_area_does_not_stop_the_others_resets(booted_world, monkeypatch, discord):
    from rom24.world_classes import Reset

    areas = list(instance.areas.values())
    first, last = areas[0], areas[-1]
    monkeypatch.setattr(first, "reset_list", [Reset(command="D", arg1=HALL, arg2=9, arg3=1)])
    monkeypatch.setattr(last, "reset_list", [])
    for area in areas:
        monkeypatch.setattr(area, "age", 0)
    for area in (first, last):
        monkeypatch.setattr(area, "age", 31)
    db.area_update()
    assert last.age < 31
    (post,) = discord.drain()
    assert "subsystem=area_update %s" % first.name in post


def test_an_area_that_was_not_there_comes_in(area):
    """It failed at the boot: its rooms are missing, and the exits into it are
    closed. Mended, it loads and is reset."""
    for row in area.rooms:
        row["vnum"] += 80000
        for door in row["exits"].values():
            if 7900 <= door["to"] < 8000:
                door["to"] += 80000
    area.area["name"] = "Zzredferne"
    area.files.update(mobiles=[], objects=[], shops=[], resets=[{"command": "D", "arg1": 87902, "arg2": 1, "arg3": 1}])
    other = area.path.parent / "zznew"
    other.mkdir()
    _live(LIBRARY).exit[merc.DIR_DOWN] = None
    neighbour = _live(CHAIN)
    old = neighbour.exit[merc.DIR_DOWN].to_room_vnum
    neighbour.exit[merc.DIR_DOWN].to_room_vnum, neighbour.exit[merc.DIR_DOWN].to_room = 87900, None
    loading.report.failed["areas/zznew"] = ("/x", "wrong")
    for name, rows in area.files.items():
        (other / (name + ".json")).write_text(json.dumps(rows))
    try:
        assert reload.reload("zznew").startswith("zznew: room 17, ")
        assert neighbour.exit[merc.DIR_DOWN].to_room == _live(87900).instance_id
        assert _live(87901).exit[merc.DIR_WEST].to_room == _live(87902).instance_id
        assert _live(87902).exit[merc.DIR_EAST].exit_info & ExitFlag.CLOSED  # reset
        assert loading.report.failed == {}
    finally:
        neighbour.exit[merc.DIR_DOWN].to_room_vnum = old
        for vnum in [vnum for vnum in instance.room_templates if 87900 <= vnum < 88000]:
            reload._drop_room(vnum)
        live = instance.areas[instance.instances_by_area["Zzredferne"][0]]
        live.instance_destructor()
        del (
            instance.area_templates["Zzredferne"],
            area_loader_json.loaded["areas/zznew"],
            instance.instances_by_area["Zzredferne"],
        )
        # the copied area must be as it was for the fixture's last reload
        shutil.rmtree(other)


def test_reload_with_no_change_changes_nothing(area):
    """Every field of every room, live and template."""

    def world():
        found = {}
        for room in [*instance.rooms.values(), *instance.room_templates.values()]:
            found[room.instance_id, room.vnum] = {
                key: [vars(one) if hasattr(one, "__dict__") else one for one in value]
                if isinstance(value, list)
                else value
                for key, value in vars(room).items()
            }
        return copy.deepcopy(found)

    before = world()
    reload.reload("redferne_s")
    assert world() == before


def test_the_command_names_the_area(area):
    imm = make_pc(name="Areaimm", level=merc.MAX_LEVEL)
    assert run(imm, "reload redferne_s") == "Reloaded redferne_s: room 17, mob 1, object 3, reset 32, shop 0.\n"
    area.row("rooms", HALL)["sektor"] = 1
    area.save()
    told = run(imm, "reload redferne_s")
    assert told.startswith("Not reloaded; the old version stays.\nbad area file ") and "field 'sektor'" in told
    imm.extract(True)
