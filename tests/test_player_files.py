"""The player files (rom24.player_files): each is one checked row."""

import json
import os
from typing import Any, cast

import pytest

from rom24 import (
    db,
    flags,
    game_utils,
    handler_game,
    handler_pc,
    instance,
    merc,
    object_creator,
    player_files,
    sections,
    settings,
    world_classes,
)
from rom24.flags import AffectFlag, ExtraFlag, PlrFlag, WearFlag
from rom24.player_files import LoginFile, OldFileError, PlayerFile, PlayerFileError
from rom24.sections import Section

SWORD = 3022
BAG = 3032


@pytest.fixture
def saved(booted_world):
    """A character with a bag holding a sword, saved. Gives back its folder;
    the character is out of the game."""
    ch = handler_pc.Pc("Rowtest")
    bag, sword = (object_creator.create_item(instance.item_templates[vnum], 0) for vnum in (BAG, SWORD))
    ch.put(bag)
    bag.put(sword)
    sword.extra_flags |= ExtraFlag.BLESS | 1 << 40
    sword.affect_add(handler_game.AFFECT_DATA(type="poison", where=merc.TO_WEAPON, level=5, duration=9, bitvector=4))
    sword.extra_descr.insert(0, world_classes.ExtraDescrData(keyword="rune", description="Café.\n"))
    ch.act |= PlrFlag.AUTOLOOT
    ch.gold, ch.level, ch.title = 12, 10, "the Tester"
    ch.alias = {"k": "kill"}
    ch.save()
    ch.ids = bag.instance_id, sword.instance_id
    _gone(ch)
    ch.folder = handler_pc.pfile_dir("Rowtest")
    return ch


def _gone(ch):
    if ch.in_room is None or ch.instance_id not in ch.in_room.people:
        ch._environment = None
        game_utils.find_location(ch, str(merc.ROOM_VNUM_TEMPLE)).put(ch)
    ch.extract(True)


def _texts(folder):
    found = {}
    for root, _dirs, files in os.walk(folder):
        for name in files:
            with open(os.path.join(root, name), encoding="utf-8") as fp:
                found[os.path.relpath(os.path.join(root, name), folder)] = fp.read()
    return found


def _edit(path, **fields):
    with open(path, encoding="utf-8") as fp:
        data = json.load(fp)
    data.update(fields)
    with open(path, "w", encoding="utf-8") as fp:
        json.dump(data, fp)


def test_the_files_hold_names_and_leave_defaults_out(saved):
    bag, sword = saved.ids
    files = {path: json.loads(text) for path, text in _texts(saved.folder).items()}
    assert set(files) == {"login.json", "player.json", "inventory/%d-item.json" % bag, "inventory/%d-item.json" % sword}
    player = files["player.json"]
    assert player["format"] == files["login.json"]["format"] == 2
    assert "autoloot" in player["act"]
    assert player["alias"] == [["k", "kill"]]
    assert player["inventory"] == [bag]
    assert "silver" not in player and "pet" not in player and "packs" not in player
    # An object equal to its index says only which it is.
    assert files["inventory/%d-item.json" % bag] == {
        "format": 2,
        "vnum": BAG,
        "id": bag,
        "contents": [sword],
        "cost": 9,
    }
    held = files["inventory/%d-item.json" % sword]
    assert {"bless", "bit_40"} <= set(held["extra_flags"])
    assert "name" not in held and "wear_flags" not in held
    assert held["extra_descr"] == [{"keyword": "rune", "description": "Café.\n"}]


def test_a_load_and_a_save_write_the_same_files(saved, monkeypatch):
    monkeypatch.setattr(handler_pc.time, "time", lambda: 1_800_000_000.0)
    before = _texts(saved.folder)
    ch = handler_pc.Pc.load("Rowtest")
    sword = instance.items[saved.ids[1]]
    assert sword.extra_flags & 1 << 40 and type(sword.extra_flags) is ExtraFlag
    assert sword.wear_flags & WearFlag.WIELD
    ch.save()
    _gone(ch)
    after = _texts(saved.folder)
    for path in before:
        was, now = json.loads(before[path]), json.loads(after[path])
        for key in ("last_login", "last_logout", "logoff", "played", "hit", "mana", "move", "pc_id", "learned"):
            assert (key in was) >= (key in now) or key in ("last_login", "learned")
            was.pop(key, None), now.pop(key, None)
        assert was == now, path


@pytest.mark.parametrize(
    "name, row, fields, told",
    [
        ("player.json", PlayerFile, {"golds": 3}, "golds"),
        ("player.json", PlayerFile, {"gold": "3"}, "gold"),
        ("player.json", PlayerFile, {"act": ["autolot"]}, "autolot"),
        ("player.json", PlayerFile, {"armor": [1, 2]}, "armor"),
        ("login.json", LoginFile, {"pwd": 123}, "pwd"),
        ("login.json", LoginFile, {"format": 3}, "format"),
    ],
)
def test_a_wrong_file_is_refused_by_name(saved, name, row, fields, told):
    path = os.path.join(saved.folder, name)
    _edit(path, **fields)
    with pytest.raises(PlayerFileError) as caught:
        player_files.read(path, row)
    assert path in str(caught.value) and told in str(caught.value)


def test_a_file_in_the_old_form_says_how_to_convert_it(tmp_path):
    path = tmp_path / "login.json"
    path.write_text('{"name": "Old", "pwd": "x", "instance_id": 3}')
    with pytest.raises(OldFileError, match="python tools/convert_players.py"):
        player_files.read(str(path), LoginFile)


def test_a_value_that_cannot_be_saved_leaves_every_old_file(saved):
    before = _texts(saved.folder)
    ch = handler_pc.Pc.load("Rowtest")
    try:
        instance.items[saved.ids[1]].cost = "free"
        ch.gold = 99
        with pytest.raises(PlayerFileError, match="cost"):
            ch.save()
        assert _texts(saved.folder) == before
        instance.items[saved.ids[1]].cost = 5
        ch.save()
        assert json.loads(_texts(saved.folder)["player.json"])["gold"] == 99
    finally:
        _gone(ch)


def test_a_packs_data_on_a_character_and_an_object_is_saved(saved, monkeypatch):
    monkeypatch.setattr(sections.SECTIONS, "table", {})

    @sections.section("player", "kbk")
    @sections.section("object", "kbk")
    class _Deed(Section):
        count: int = 0

    _edit(os.path.join(saved.folder, "player.json"), packs={"kbk": {"count": 1}, "off": {"x": [1]}})
    item = os.path.join(saved.folder, "inventory", "%d-item.json" % saved.ids[1])
    _edit(item, packs={"kbk": {"count": 2}})

    ch = handler_pc.Pc.load("Rowtest")
    assert ch.packs["kbk"] == _Deed(count=1)
    assert instance.items[saved.ids[1]].packs["kbk"] == _Deed(count=2)
    ch.packs["kbk"] = _Deed(count=7)
    ch.save()
    _gone(ch)
    # The data of a pack that is off is kept as it was.
    files = _texts(saved.folder)
    assert json.loads(files["player.json"])["packs"] == {"kbk": {"count": 7}, "off": {"x": [1]}}
    assert json.loads(files["inventory/%d-item.json" % saved.ids[1]])["packs"] == {"kbk": {"count": 2}}


def test_the_boot_stops_at_a_folder_in_the_old_form(tmp_path, monkeypatch):
    """Named once for the whole folder, with the command that converts it."""
    for name in ("Ann", "Bea", "Cat"):
        folder = tmp_path / name[0].lower() / name
        folder.mkdir(parents=True)
        form = {"format": 2, "id": 5} if name == "Cat" else {"instance_id": 5}
        (folder / "login.json").write_text(json.dumps({"name": name, **form}))
    monkeypatch.setattr(settings, "PLAYER_DIR", str(tmp_path))
    with pytest.raises(OldFileError, match="holds 2 characters in the old form.*convert_players"):
        db._max_pfile_instance_id(str(tmp_path))


@pytest.mark.parametrize("fields", [{"golds": 3}, {"packs": {"kbk": {"cuont": 2}}}])
def test_a_wrong_object_stops_the_login_and_loses_nothing(saved, monkeypatch, fields):
    """An object whose file is gone is dropped (stock fread_obj frees one it
    cannot make). One whose file is wrong must not be: the next save would
    delete it."""
    monkeypatch.setattr(sections.SECTIONS, "table", {})

    @sections.section("object", "kbk")
    class _Deed(Section):
        count: int = 0

    item = os.path.join(saved.folder, "inventory", "%d-item.json" % saved.ids[1])
    _edit(item, **fields)
    before, live, characters = _texts(saved.folder), set(instance.items), set(instance.characters)
    with pytest.raises(PlayerFileError) as caught:
        handler_pc.Pc.load("Rowtest")
    assert item in str(caught.value)
    assert (set(instance.items), set(instance.characters)) == (live, characters)
    assert _texts(saved.folder) == before


@pytest.mark.parametrize("name", ["player", "mob"])
def test_a_wrong_pack_section_is_refused_by_name(saved, monkeypatch, name):
    monkeypatch.setattr(sections.SECTIONS, "table", {})

    @sections.section(name, "kbk")
    class _Deed(Section):
        count: int = 0

    path = os.path.join(saved.folder, "player.json")
    packs = {"kbk": {"count": "many"}}
    pet = {
        "vnum": merc.MOB_VNUM_FIDO,
        "name": "kitten",
        "logoff": 1,
        "sex": 1,
        "hit": 1,
        "max_hit": 1,
        "mana": 1,
        "max_mana": 1,
        "move": 1,
        "max_move": 1,
        "position": 8,
        "armor": [0] * 4,
        "perm_stat": [1] * 5,
        "mod_stat": [0] * 5,
        "packs": packs,
    }
    _edit(path, **({"packs": packs} if name == "player" else {"pet": pet}))
    with pytest.raises(PlayerFileError) as caught:
        player_files.read(path, PlayerFile)
    assert path in str(caught.value) and "kbk" in str(caught.value) and "count" in str(caught.value)


@pytest.fixture
def pack_flags(monkeypatch):
    """A pack that names a free player bit and renames a core affect."""
    monkeypatch.setattr(flags, "_names", {family: dict(held) for family, held in flags._names.items()})
    monkeypatch.setattr(flags, "_unsettable", dict(flags._unsettable))
    free = next(1 << bit for bit in range(40, 64))
    return flags.flag(PlrFlag, "warlord", free), flags.flag(
        AffectFlag, "waterbreathing", AffectFlag.SWIM, override=True
    )


def test_a_packs_flags_do_not_lock_the_character_out_without_the_pack(saved, pack_flags, monkeypatch):
    warlord, waterbreathing = pack_flags
    ch = handler_pc.Pc.load("Rowtest")
    ch.act |= warlord
    ch.affected_by |= waterbreathing
    ch.save()
    _gone(ch)
    monkeypatch.undo()  # the pack is off
    assert "warlord" not in flags.names(PlrFlag)
    monkeypatch.setattr(settings, "PLAYER_DIR", os.path.dirname(os.path.dirname(saved.folder)))
    file = player_files.read(os.path.join(saved.folder, "player.json"), PlayerFile)
    assert file.act & warlord and file.affected_by & AffectFlag.SWIM


def test_a_save_cut_short_loses_no_object_that_moved(saved, monkeypatch):
    """Whatever write the game dies at, each object is in some list."""
    bag, sword = saved.ids
    before = _texts(saved.folder)
    write = player_files.write
    for writes in range(8):
        for path, text in before.items():
            with open(os.path.join(saved.folder, path), "w", encoding="utf-8") as fp:
                fp.write(text)
        ch = handler_pc.Pc.load("Rowtest")
        instance.items[bag].get(instance.items[sword])
        ch.put(instance.items[sword])
        left = [writes]

        def cut(path, file):
            if not left[0]:
                raise OSError("the lights went out")
            left[0] -= 1
            write(path, file)

        monkeypatch.setattr(player_files, "write", cut)
        try:
            ch.save()
            done = True
        except OSError:
            done = False
        monkeypatch.setattr(player_files, "write", write)
        _gone(ch)
        ch = handler_pc.Pc.load("Rowtest")
        assert sword in instance.items, writes
        ch.save()
        _gone(ch)
        assert os.path.isfile(os.path.join(saved.folder, "inventory", "%d-item.json" % sword)), writes
        if done:
            break
    assert done


def test_a_login_file_that_holds_no_object_does_not_stop_the_boot(tmp_path):
    (tmp_path / "login.json").write_text("[]")
    (tmp_path / "7-item.json").write_text("{}")
    assert db._max_pfile_instance_id(str(tmp_path)) == 7


# --- what belongs to a pack, or an area, that is not loaded ---------------------------


def test_objects_wait_until_their_area_is_back(saved, monkeypatch):
    """A whole bag, and one thing inside another bag: they are not in the
    game, and no save loses them."""
    bag, sword = saved.ids
    ch = handler_pc.Pc.load("Rowtest")
    other = object_creator.create_item(instance.item_templates[BAG], 0)
    inner = object_creator.create_item(instance.item_templates[merc.OBJ_VNUM_MAP], 0)
    ch.put(other)
    other.put(inner)
    ch.equipped["hold"] = None
    ch.save()
    ids = other.instance_id, inner.instance_id
    _gone(ch)
    before = _texts(saved.folder)

    # The sword's area is off: it was in the first bag.
    with monkeypatch.context() as off:
        off.delitem(instance.item_templates, SWORD)
        ch = handler_pc.Pc.load("Rowtest")
        assert set(ch.inventory) == {bag, ids[0]} and instance.items[bag].inventory == [] and ch.waiting == [sword]
        ch.save()
        ch.save()
        _gone(ch)
        assert _texts(saved.folder)["inventory/%d-item.json" % sword] == before["inventory/%d-item.json" % sword]
    # The bags' area is off: what they hold waits with them.
    with monkeypatch.context() as off:
        off.delitem(instance.item_templates, BAG)
        ch = handler_pc.Pc.load("Rowtest")
        assert ch.inventory == [sword] and sorted(ch.waiting) == sorted([bag, ids[0]])
        ch.save()
        _gone(ch)
    ch = handler_pc.Pc.load("Rowtest")
    assert set(ch.inventory) == {sword, bag, ids[0]} and ch.waiting == []
    assert instance.items[ids[0]].inventory == [ids[1]]
    ch.save()
    assert "waiting" not in json.loads(_texts(saved.folder)["player.json"])
    _gone(ch)


def test_skills_and_groups_wait_until_their_pack_is_back(saved, monkeypatch):
    path = os.path.join(saved.folder, "player.json")
    _edit(path, learned={"sword": 70, "zzdark touch": 90}, groups=["rom basics", "zzdark arts"])
    ch = handler_pc.Pc.load("Rowtest")
    assert ch.learned["sword"] == 70 and "zzdark touch" not in ch.learned
    assert "zzdark arts" not in ch.group_known
    ch.save()
    _gone(ch)
    held = player_files.read(path, PlayerFile)
    assert held.learned["zzdark touch"] == 90 and held.learned["sword"] == 70
    assert set(held.groups) == {"rom basics", "zzdark arts"}


def test_an_affect_of_a_spell_that_is_gone_wears_off(saved, monkeypatch, discord):
    from rom24 import update

    ch = handler_pc.Pc.load("Rowtest")
    ch.affect_add(
        handler_game.AFFECT_DATA(
            type="zzdark touch", level=5, duration=1, location=merc.APPLY_STR, modifier=2, bitvector=0
        )
    )
    strong = ch.mod_stat[merc.STAT_STR]
    game_utils.find_location(ch, str(merc.ROOM_VNUM_TEMPLE)).put(ch)
    with monkeypatch.context() as only:
        only.setattr(instance, "characters", {ch.instance_id: ch})
        update.char_update()
        assert [af.type for af in ch.affected] == ["zzdark touch"]
        ch.save()
        held = player_files.read(os.path.join(saved.folder, "player.json"), PlayerFile)
        assert [row.type for row in held.affects] == ["zzdark touch"]
        update.char_update()
    assert ch.affected == [] and ch.mod_stat[merc.STAT_STR] == strong - 2
    assert discord.drain() == []
    ch.extract(True)


def test_one_seen_by_another_name_saves_under_its_own(booted_world):
    """Living.true_name: a pack may show a character by another name (a
    disguise); its file and its connection keep its own. Stock: the same."""
    from rom24 import comm, nanny

    ch = handler_pc.Pc("Truename")
    assert ch.true_name == "Truename"
    ch.true_name = ch.name
    ch.name = "cloaked figure"
    assert ch.true_name == "Truename"
    ch.save()
    assert os.path.isfile(os.path.join(handler_pc.pfile_dir("Truename"), "player.json"))
    assert not os.path.exists(handler_pc.pfile_dir("cloaked figure"))
    stub = handler_pc.Pc.load_stub("Truename")
    assert stub is not None and stub.name == "Truename"
    number = cast("int", ch.instance_id)
    instance.players[number] = ch
    try:
        dummy = nanny.CharDummy()
        dummy.name = "truename"
        d = type("D", (), {"character": dummy, "send": lambda self, text: None})()
        assert comm.check_reconnect(cast("Any", d), "truename", False)
    finally:
        instance.players.pop(number, None)
    back = handler_pc.Pc.load("Truename")
    assert back is not None and back.name == back.true_name == "Truename"
    handler_pc.retire_pfile("Truename")


TRACKED_PLAYERS = os.path.join(settings.DATA_DIR, "players")


def _tracked_names():
    return sorted(
        name
        for letter in os.listdir(TRACKED_PLAYERS)
        if os.path.isdir(os.path.join(TRACKED_PLAYERS, letter))
        for name in os.listdir(os.path.join(TRACKED_PLAYERS, letter))
    )


@pytest.mark.parametrize("name", _tracked_names())
def test_each_character_the_repo_keeps_loads(name, booted_world, monkeypatch):
    """A fresh clone boots on src/data/players, so each character there is
    in the form the game reads now, with every object it names."""
    monkeypatch.setattr(settings, "PLAYER_DIR", TRACKED_PLAYERS)
    stub = handler_pc.Pc.load_stub(name)
    assert stub is not None and stub.name == name
    file = player_files.read(os.path.join(handler_pc.pfile_dir(name), "player.json"), PlayerFile)
    ch = handler_pc.Pc.load(name)
    assert ch is not None and ch.name == name
    assert len(ch.inventory) == len(file.inventory) and not file.waiting
    _gone(ch)
