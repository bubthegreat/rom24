"""Area files: named, checked rows (rom24.area_files), and the templates the
loader builds from them."""

import json

import pytest

from rom24 import area_files, area_loader_json, flags, handler_item, handler_npc, instance, object_creator, sections
from rom24.flags import AffectFlag, ExitFlag, ExtraFlag, RoomFlag, WearFlag

AREA = {
    "name": "Testland",
    "credits": "Testland",
    "file_name": "test.are",
    "index": 99,
    "min_vnum": 99000,
    "max_vnum": 99099,
}
ROOM = {
    "vnum": 99001,
    "name": "A Test Room",
    "description": "Bare.\n",
    "sector_type": 1,
    "room_flags": ["dark", "law"],
    "exits": {
        "north": {
            "to": 99002,
            "description": "A door.\n",
            "keyword": "door",
            "key": 99003,
            "flags": ["isdoor", "closed", "locked"],
        },
        "down": {"to": None},
    },
    "extra_descr": [{"keyword": "wall", "description": "It is bare.\n"}],
}
MOB = {
    "vnum": 99001,
    "name": "tester",
    "short_descr": "the tester",
    "long_descr": "A tester is here.\n",
    "description": "Dull.\n",
    "race": "human",
    "sex": 1,
    "level": 10,
    "act": ["npc", "sentinel"],
    "hit_dice": [1, 1, 99],
    "mana_dice": [1, 1, 99],
    "dam_dice": [1, 2, 3],
    "dam_type": 3,
    "armor": [10, 10, 10, 10],
    "start_pos": 8,
    "default_pos": 8,
    "size": 2,
}
OBJECT = {
    "vnum": 99001,
    "name": "probe",
    "short_descr": "a probe",
    "description": "A probe lies here.",
    "item_type": "weapon",
    "value": ["dagger", 1, 4, 2, 0],
    "level": 5,
    "weight": 10,
    "cost": 7,
    "extra_flags": ["glow", "no_drop"],
    "wear_flags": ["take", "wield"],
    "affects": [{"location": 18, "modifier": 1, "level": 5}],
}


def _write(folder, **files):
    folder.mkdir(exist_ok=True)
    rows = {"area": AREA, "rooms": [], "mobiles": [], "objects": [], "resets": [], "shops": [], **files}
    for name, data in rows.items():
        (folder / (name + ".json")).write_text(json.dumps(data))
    return str(folder)


@pytest.fixture
def templates(booted_world, monkeypatch):
    """The test's areas and templates go when it ends."""
    for name in ("area_templates", "room_templates", "npc_templates", "item_templates", "areas", "rooms"):
        monkeypatch.setattr(instance, name, dict(getattr(instance, name)))
    for name in ("instances_by_room", "instances_by_area", "global_instances"):
        monkeypatch.setattr(instance, name, dict(getattr(instance, name)))


@pytest.mark.parametrize(
    "file, row, told",
    [
        ("rooms", {**ROOM, "sektor": 1}, "row 99001, field 'sektor': Extra inputs"),
        ("rooms", {**ROOM, "room_flags": ["drak"]}, "row 99001, field 'room_flags': RoomFlag has no flag 'drak'"),
        ("rooms", {**ROOM, "exits": {"nroth": {"to": 1}}}, "row 99001, field 'exits"),
        ("mobiles", {k: v for k, v in MOB.items() if k != "race"}, "row 99001, field 'race': Field required"),
        ("mobiles", {**MOB, "hit_dice": [1, 1]}, "row 99001, field 'hit_dice': "),
        (
            "objects",
            {**OBJECT, "affects": [{"location": "x", "modifier": 1, "level": 5}]},
            "row 99001, field 'affects.0.location': ",
        ),
        ("resets", {"command": "M", "arg1": 1}, "row 0, field 'arg2': Field required"),
    ],
)
def test_a_mistake_names_the_file_the_row_and_the_field(templates, tmp_path, file, row, told):
    folder = _write(tmp_path / "testland", **{"objects": [OBJECT], file: [row]})
    with pytest.raises(ValueError) as caught:
        area_loader_json.load_area(folder)
    assert str(caught.value).startswith("bad area file %s/%s.json: " % (folder, file))
    assert told in str(caught.value)
    # Every file is checked before anything is built.
    assert "Testland" not in instance.area_templates
    assert 99001 not in instance.item_templates


def test_a_whole_area_loads(templates, tmp_path):
    folder = _write(
        tmp_path / "testland",
        rooms=[ROOM],
        mobiles=[MOB],
        objects=[OBJECT],
        shops=[
            {
                "keeper": 99001,
                "buy_type": [2, 3],
                "profit_buy": 120,
                "profit_sell": 80,
                "open_hour": 0,
                "close_hour": 23,
            }
        ],
    )
    area_loader_json.load_area(folder)
    room, mob, item = (getattr(instance, name)[99001] for name in ("room_templates", "npc_templates", "item_templates"))
    assert (room.area, mob.area, item.area) == ("Testland",) * 3
    assert room.room_flags == RoomFlag.DARK | RoomFlag.LAW and type(room.room_flags) is int
    north, down = room.exit[0], room.exit[5]
    assert (north.to_room_vnum, north.key, north.keyword) == (99002, 99003, "door")
    assert north.exit_info == ExitFlag.ISDOOR | ExitFlag.CLOSED | ExitFlag.LOCKED
    assert down.to_room_vnum is None and room.exit[1:5] == [None] * 4
    assert [(ed.keyword, ed.description) for ed in room.extra_descr] == [("wall", "It is bare.\n")]
    assert mob._race == "human" and mob.is_npc() and mob.armor == [10] * 4 and mob.pShop.buy_type == {0: 2, 1: 3}
    assert item.extra_flags == ExtraFlag.GLOW | ExtraFlag.NO_DROP and item.wear_flags == WearFlag.TAKE | WearFlag.WIELD
    (paf,) = item.affected
    assert (paf.type, paf.where, paf.duration, paf.location, paf.modifier) == (-1, 1, -1, 18, 1)


def test_a_row_writes_only_what_is_not_the_default():
    row = area_files.ObjectRow.model_validate({k: v for k, v in OBJECT.items() if k != "affects"})
    assert area_files.dump(row) == {k: v for k, v in OBJECT.items() if k != "affects"}
    full = {**ROOM, "exits": {"north": ROOM["exits"]["north"]}}
    assert area_files.dump(area_files.RoomRow.model_validate(full)) == full


def test_save_writes_a_file_load_reads_back(tmp_path):
    """Short lists (flags, dice, values) go on one line."""
    path = str(tmp_path / "objects.json")
    rows = [area_files.ObjectRow.model_validate({**OBJECT, "name": 'odd "]" [name'})] * 2
    area_files.save(path, rows)
    assert area_files.load(path, area_files.ObjectRow) == rows
    text = (tmp_path / "objects.json").read_text()
    assert '  "value": ["dagger", 1, 4, 2, 0],\n' in text and '  "wear_flags": ["take", "wield"],\n' in text
    area = area_files.AreaRow.model_validate(AREA)
    area_files.save(path, area)
    assert json.loads((tmp_path / "objects.json").read_text()) == AREA


def test_a_packs_flag_and_an_overridden_core_flag_load(templates, tmp_path, monkeypatch):
    monkeypatch.setattr(flags, "_names", {family: dict(known) for family, known in flags._names.items()})
    camouflage = flags.flag(AffectFlag, "camouflage", 1 << 30)
    water = flags.flag(AffectFlag, "waterbreathing", 1 << 27, override=True)
    area_loader_json.load_area(_write(tmp_path / "testland", mobiles=[{**MOB, "affected_by": ["camouflage", "swim"]}]))
    assert instance.npc_templates[99001].affected_by == camouflage | water


# --- pack sections ----------------------------------------------------------


@pytest.mark.parametrize("kind, file, row", [("mob", "mobiles", MOB), ("object", "objects", OBJECT)])
def test_a_section_reaches_each_live_copy_and_is_its_own(templates, tmp_path, monkeypatch, kind, file, row):
    monkeypatch.setattr(sections.SECTIONS, "table", {})

    @sections.section(kind, "kbk")
    class Extra(sections.Section):
        uses: int = 0
        marks: list[str] = []

    packs = {"kbk": {"uses": 2, "marks": ["old"]}, "off": {"kept": [1]}}
    area_loader_json.load_area(_write(tmp_path / "testland", **{file: [{**row, "packs": packs}]}))
    template = (instance.npc_templates if kind == "mob" else instance.item_templates)[99001]
    make = object_creator.create_mobile if kind == "mob" else lambda t: object_creator.create_item(t, 1)
    one, two = make(template), make(template)
    try:
        assert one.packs == {"kbk": Extra(uses=2, marks=["old"]), "off": {"kept": [1]}}
        one.packs["kbk"].uses = 9
        one.packs["kbk"].marks.append("new")
        one.packs["off"]["kept"].append(2)
        for other in (two, template):
            assert other.packs == {"kbk": Extra(uses=2, marks=["old"]), "off": {"kept": [1]}}
    finally:
        for thing in (one, two):
            if isinstance(thing, (handler_npc.Npc,)):
                thing.extract(True)
            elif isinstance(thing, handler_item.Items):
                thing.extract()


def test_a_room_and_its_area_hold_sections(templates, tmp_path, monkeypatch):
    monkeypatch.setattr(sections.SECTIONS, "table", {})

    @sections.section("room", "kbk")
    class Extra(sections.Section):
        altar: bool = False

    area_loader_json.load_area(
        _write(
            tmp_path / "testland",
            area={**AREA, "packs": {"off": 1}},
            rooms=[{**ROOM, "packs": {"kbk": {"altar": True}}}],
        )
    )
    (live,) = (instance.rooms[i] for i in instance.instances_by_room[99001])
    assert live.packs["kbk"].altar is True
    assert live.in_area.packs == {"off": 1}


def test_a_bad_section_names_the_file_and_the_row(templates, tmp_path, monkeypatch):
    monkeypatch.setattr(sections.SECTIONS, "table", {})

    @sections.section("room", "kbk")
    class Extra(sections.Section):
        altar: bool = False

    folder = _write(tmp_path / "testland", rooms=[{**ROOM, "packs": {"kbk": {"alter": True}}}])
    with pytest.raises(ValueError, match="rooms.json: row 99001: section 'kbk', field 'alter': Extra"):
        area_loader_json.load_area(folder)
    assert 99001 not in instance.room_templates


def test_a_clone_has_its_parents_section(templates, tmp_path, monkeypatch):
    """db.c clone_object and clone_mobile: a duplicate, so the pack's data
    too. It is the clone's own."""
    monkeypatch.setattr(sections.SECTIONS, "table", {})
    for kind in ("mob", "object"):
        sections.section(kind, "kbk")(type("Extra", (sections.Section,), {"__annotations__": {"uses": int}, "uses": 0}))
    area_loader_json.load_area(_write(tmp_path / "testland", mobiles=[MOB], objects=[OBJECT]))
    mob, item = instance.npc_templates[99001], instance.item_templates[99001]
    for make, clone in (
        (lambda: object_creator.create_mobile(mob), object_creator.clone_mobile),
        (lambda: object_creator.create_item(item, 1), object_creator.clone_item),
    ):
        parent, copied = make(), make()
        try:
            parent.packs["kbk"].uses = 4
            clone(parent, copied)
            assert copied.packs["kbk"].uses == 4
            copied.packs["kbk"].uses = 5
            assert parent.packs["kbk"].uses == 4
        finally:
            for thing in (parent, copied):
                thing.extract(True) if isinstance(thing, handler_npc.Npc) else thing.extract()
