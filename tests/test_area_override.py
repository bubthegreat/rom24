"""A pack's area row with "__override__": true takes the place of an earlier
pack's room, mob or object (rom24.area_loader_json), as a table's row does.

Each test boots a game of its own: core with three stock areas, and the packs
"zz" and "yy", which add areas to stock's.
"""

import json
import os
import shutil
import subprocess
import sys

import pytest

from rom24 import registry, settings

SQUARE, TEMPLE = 3014, 3001
BAKER, GUARD, SWORD = 3001, 3060, 3022

SCRIPT = """
import json, os, pathlib, sys
os.environ["ROM24_LOGGING_LEVEL"] = "ERROR"
from rom24 import packs
packs.load_pack_code()
from rom24 import db, instance, loading, merc, object_creator, reload
db.boot_db()

def see():
    room = instance.rooms[instance.instances_by_room[3014][0]]
    way = room.exit[merc.DIR_NORTH]
    baker, guard, sword = instance.npc_templates[3001], instance.npc_templates[3060], instance.item_templates[3022]
    return {
        "room": [room.name, instance.room_templates[3014].name, room.in_area.name, room.area],
        "north": instance.rooms[way.to_room].vnum if way and way.to_room else None,
        "guard": [guard.short_descr, guard.area], "guards": len(instance.instances_by_npc.get(3060, [])),
        "shop": baker.pShop.profit_buy if baker.pShop else None, "baker": baker.short_descr,
        "sword": object_creator.create_item(sword, 0).short_descr,
        "report": loading.report.text(),
    }

told = [see()]
for step in json.loads(sys.argv[1]):
    for path, text in step["files"].items():
        pathlib.Path(path).write_text(json.dumps(text))
    try:
        line = reload.reload(step["reload"])
    except reload.ReloadError as exc:
        line = "ReloadError: %s" % exc
    told.append({**see(), "line": line})
print(json.dumps(told))
"""


def _stock(name, vnum):
    with open(os.path.join(settings.AREAS_DIR, "midgaard", name + ".json"), encoding="utf-8") as fp:
        return next(row for row in json.load(fp) if row["vnum"] == vnum)


def _over(file, vnum, **changes):
    return {**_stock(file, vnum), "__override__": True, **changes}


def _area(title, **rows):
    area = {
        "name": title,
        "credits": title,
        "file_name": title + ".are",
        "index": 1,
        "min_vnum": 60000,
        "max_vnum": 60099,
    }
    return {"area": area, "rooms": [], "mobiles": [], "objects": [], "resets": [], "shops": [], **rows}


@pytest.fixture
def play(tmp_path):
    """play({pack: area}, steps): what the game has after its boot, and after
    each reload. A step is (area's name, {path in tmp_path: new rows})."""
    areas = tmp_path / "stock"
    for name in ("limbo", "midgaard", "mud_school", "_global"):
        shutil.copytree(os.path.join(settings.AREAS_DIR, name), areas / name)
    root = tmp_path / "packs"
    root.mkdir()
    (root / "core").symlink_to(os.path.join(settings.PACKS_DIR, "core"))

    def run(packs, *steps):
        before = "core"
        for pack, rows in packs.items():
            folder = root / pack / "areas" / (pack + "land")
            folder.mkdir(parents=True)
            (root / pack / "pack.json").write_text(json.dumps({"name": pack, "version": "1", "depends": [before]}))
            for name, data in rows.items():
                (folder / (name + ".json")).write_text(json.dumps(data))
            before = pack
        env = {
            **os.environ,
            "PYROM_PACKS_DIR": str(root),
            "PYROM_AREAS_DIR": str(areas),
            "PYROM_PACKS": ",".join(packs),
            "PYTHONPATH": os.path.dirname(os.path.dirname(registry.__file__)),
        }
        for name in ("PLAYER", "WORLD", "SYSTEM", "DOC"):
            env["PYROM_%s_DIR" % name] = str(tmp_path / name)
        env.pop("PYROM_DISCORD_WEBHOOK", None)
        told = [
            {"reload": target, "files": {str(tmp_path / path): rows for path, rows in files.items()}}
            for target, files in steps
        ]
        ran = subprocess.run([sys.executable, "-c", SCRIPT, json.dumps(told)], capture_output=True, text=True, env=env)
        assert ran.returncode == 0, ran.stderr[-3000:]
        return json.loads(ran.stdout.splitlines()[-1])

    return run


def test_a_packs_row_takes_the_place_of_stocks(play):
    (told,) = play(
        {
            "zz": _area(
                "Zzland",
                rooms=[
                    _over("rooms", SQUARE, name="The New Square", exits={"north": {"to": 60001}}),
                    {"vnum": 60001, "name": "A Shed", "description": "Dark.\n", "sector_type": 0},
                ],
                mobiles=[
                    _over("mobiles", GUARD, short_descr="a zz guard"),
                    _over("mobiles", BAKER, short_descr="the zz baker"),
                ],
                objects=[_over("objects", SWORD, short_descr="a zz sword")],
            )
        }
    )
    # It stands where stock's stood: in stock's area, with its resets and shop.
    assert told["room"] == ["The New Square", "The New Square", "Midgaard", "Midgaard"]
    assert told["north"] == 60001
    assert told["guard"] == ["a zz guard", "Midgaard"] and told["guards"] > 0
    assert told["baker"] == "the zz baker" and told["shop"] == 110
    assert told["sword"] == "a zz sword"
    for what in ("room 3014", "mob 3060", "mob 3001", "object 3022"):
        assert "%s: zz/areas/zzland over areas/midgaard" % what in told["report"]
    assert "Failed" not in told["report"]


def test_the_last_pack_wins_and_may_change_a_shop(play):
    shop = {"keeper": BAKER, "buy_type": [], "profit_buy": 300, "profit_sell": 10, "open_hour": 0, "close_hour": 23}
    (told,) = play(
        {
            "zz": _area("Zzland", mobiles=[_over("mobiles", BAKER, short_descr="the zz baker")], shops=[shop]),
            "yy": _area("Yyland", mobiles=[_over("mobiles", BAKER, short_descr="the yy baker")]),
        }
    )
    assert told["baker"] == "the yy baker" and told["shop"] == 300
    assert "mob 3001: yy/areas/yyland over zz/areas/zzland over areas/midgaard" in told["report"]


@pytest.mark.parametrize(
    ("rows", "why"),
    [
        (
            {"rooms": [{**_stock("rooms", SQUARE), "name": "Mine"}]},
            "rooms.json: vnum 3014 is in area 'Midgaard' already",
        ),
        (
            {"rooms": [{**_stock("rooms", SQUARE), "vnum": 60050, "__override__": True}]},
            "rooms.json: vnum 60050 has __override__, and no earlier pack has it",
        ),
        ({"rooms": [{**_stock("rooms", SQUARE), "__override__": 1}]}, "field '__override__'"),
    ],
)
def test_a_clash_is_still_a_mistake(play, rows, why):
    (told,) = play({"zz": _area("Zzland", **rows)})
    assert why in told["report"] and told["room"][0] == "Market Square"


def test_reload_keeps_the_order_of_the_layers(play):
    """Stock's area comes in again under the pack's row; the pack's area
    without its row gives stock's back."""
    with open(os.path.join(settings.AREAS_DIR, "midgaard", "rooms.json"), encoding="utf-8") as fp:
        rooms = [{**row, "name": "Stock's New Square"} if row["vnum"] == SQUARE else row for row in json.load(fp)]
    over = _over("rooms", SQUARE, name="The New Square", exits={})
    first, under, changed, gone = play(
        {"zz": _area("Zzland", rooms=[over], mobiles=[_over("mobiles", BAKER, short_descr="the zz baker")])},
        ("midgaard", {"stock/midgaard/rooms.json": rooms}),
        (
            "zz/zzland",
            {"packs/zz/areas/zzland/rooms.json": [{**over, "name": "Newer Still", "exits": {"north": {"to": TEMPLE}}}]},
        ),
        ("zz/zzland", {"packs/zz/areas/zzland/rooms.json": [], "packs/zz/areas/zzland/mobiles.json": []}),
    )
    assert first["room"][0] == "The New Square" and first["north"] is None
    assert under["room"] == first["room"] and under["north"] is None and under["shop"] == 110
    assert changed["room"][:2] == ["Newer Still", "Newer Still"] and changed["north"] == TEMPLE
    assert gone["room"][:2] == ["Stock's New Square", "Stock's New Square"] and gone["north"] == 3005
    assert gone["baker"] == "the baker" and gone["shop"] == 110
    assert "over areas/midgaard" not in gone["report"]


def test_a_room_that_a_pack_overrides_cannot_go(play):
    with open(os.path.join(settings.AREAS_DIR, "midgaard", "rooms.json"), encoding="utf-8") as fp:
        rooms = [row for row in json.load(fp) if row["vnum"] != SQUARE]
    _first, told = play(
        {"zz": _area("Zzland", rooms=[_over("rooms", SQUARE, name="The New Square")])},
        ("midgaard", {"stock/midgaard/rooms.json": rooms}),
    )
    assert "ReloadError: room 3014 is gone, and zz/areas/zzland overrides it" in told["line"]
    assert told["room"][0] == "The New Square"
