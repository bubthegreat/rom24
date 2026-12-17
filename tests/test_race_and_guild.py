"""A race and a class are one object each: a table row with behavior."""

import json
import os
import shutil

import pytest
from helpers import make_pc, run

from rom24 import const, game_utils, handler_pc, instance, loading, merc, packs, registry, settings
from rom24.database.read import read_tables
from rom24.flags import AffectFlag

STR, INT = merc.STAT_STR, merc.STAT_INT


def test_every_race_and_class_has_all_its_data(booted_world):
    assert list(const.pc_race_table) == ["human", "elf", "dwarf", "giant"]
    for name, race in const.pc_race_table.items():
        assert race is const.race_table[name] and isinstance(race, const.PcRace)
    assert not isinstance(const.race_table["bat"], const.PcRace)
    for guild in const.guild_table.values():
        assert len(guild.titles) == merc.MAX_LEVEL + 1 and len(guild.poses) == 17
    assert const.guild_table["thief"].titles[1] == ["Pilferer", "Pilferess"]
    assert const.guild_table["mage"].poses[0] == [
        "You sizzle with energy.",
        "$n sizzles with energy.",
    ]


@pytest.mark.parametrize(
    "race, stat_caps, train_caps",
    [
        # (a class's prime stat, another): handler.c get_curr_stat 735-749
        # and get_max_train 753-771. A human gets one more.
        ("human", (18 + 4 + 2 + 1, 18 + 4 + 1), (18 + 3, 18)),
        ("elf", (20 + 4 + 2, 20 + 4), (20 + 2, 20)),
    ],
)
def test_the_caps_of_a_stat(booted_world, race, stat_caps, train_caps):
    row = const.pc_race_table[race]
    assert (row.stat_cap(INT, True), row.stat_cap(INT, False)) == stat_caps
    assert (row.train_cap(INT, True), row.train_cap(INT, False)) == train_caps
    mage, cleric = (make_pc(name="Cap" + guild, race=race, guild=guild) for guild in ("mage", "cleric"))
    for ch, cap, train in ((mage, stat_caps[0], train_caps[0]), (cleric, stat_caps[1], train_caps[1])):
        ch.perm_stat[INT], ch.mod_stat[INT] = 25, 25
        assert ch.stat(INT) == min(cap, 25)
        assert ch.get_max_train(INT) == min(train, 25)
        ch.extract(True)


def test_only_a_thief_may_flee_unseen(booted_world, monkeypatch):
    """fight.c do_flee 2848-2855: number_percent() < 3 * (level / 2), and no
    draw for another class (&&)."""
    rolls = []
    monkeypatch.setattr(game_utils, "number_percent", lambda: rolls.append(1) or 29)
    thief, warrior = make_pc(name="Fleethief", guild="thief", level=21), make_pc(name="Fleewar", level=21)
    assert thief.guild.flees_unseen(thief) is True  # 29 < 30
    thief.level = 19
    assert thief.guild.flees_unseen(thief) is False
    assert len(rolls) == 2
    assert warrior.guild.flees_unseen(warrior) is False
    assert len(rolls) == 2
    thief.extract(True)
    warrior.extract(True)


# --- a pack's own ----------------------------------------------------------------

LICH = """
from rom24 import api

@api.race("testlich")
class Lich(api.PcRace):
    phylactery: int

    def stat_cap(self, stat, prime):
        return self.phylactery

@api.guild("testnecro")
class Necromancer(api.Guild):
    def flees_unseen(self, ch):
        return True
"""


@pytest.fixture
def lich_pack(booted_world, tmp_path, monkeypatch):
    """Core and a pack with a race, a class and their code. Gives the data
    folders; loads the code."""
    shutil.copytree(
        settings.PACKS_DIR, tmp_path, dirs_exist_ok=True, ignore=shutil.ignore_patterns("commands", "spells")
    )
    pack = tmp_path / "zzlich"
    (pack / "races").mkdir(parents=True)
    (pack / "pack.json").write_text(
        json.dumps({"name": "zzlich", "version": "1", "depends": ["core"], "code_dirs": ["races"]})
    )
    (pack / "races" / "lich.py").write_text(LICH)
    core = tmp_path / "core"
    elf = json.loads((core / "race_table.json").read_text())["elf"]
    mage = json.loads((core / "guild_table.json").read_text())["mage"]
    (pack / "race_table.json").write_text(json.dumps({"testlich": {**elf, "name": "testlich", "phylactery": 7}}))
    (pack / "guild_table.json").write_text(json.dumps({"testnecro": {**mage, "name": "testnecro"}}))
    packs.load_code(packs.folder_files(str(pack / "races"), "zzlich/races"))
    locs = [str(core), str(pack)]
    yield locs
    registry.unload("zzlich/races/lich.py")
    read_tables.read_tables()
    assert "testlich" not in const.race_table and "testlich" not in const.pc_race_table


def test_a_pack_race_brings_its_own_class(lich_pack, discord):
    read_tables.read_tables(locs=lich_pack)
    lich = const.pc_race_table["testlich"]
    assert (type(lich).__name__, lich.phylactery, lich.aff) == ("Lich", 7, AffectFlag.INFRARED)
    ch = make_pc(name="Lichone", race="testlich", guild="testnecro")
    assert ch.stat(STR) == 7
    assert ch.guild.flees_unseen(ch) is True
    ch.extract(True)
    assert discord.drain() == []


def test_a_pack_gives_a_stock_race_a_class_with_a_field(lich_pack):
    """Only the row that wins is checked: core's human has no souls."""
    folder = lich_pack[1]
    code = (
        LICH
        + """
@api.race("human", override=True)
class Human(api.PcRace):
    souls: int
"""
    )
    with open(os.path.join(folder, "races", "lich.py"), "w") as fp:
        fp.write(code)
    with open(os.path.join(lich_pack[0], "race_table.json")) as fp:
        human = json.load(fp)["human"]
    path = os.path.join(folder, "race_table.json")
    with open(path) as fp:
        rows = json.load(fp)
    with open(path, "w") as fp:
        json.dump({**rows, "human": {**human, "souls": 3, "__override__": True}}, fp)
    registry.load(os.path.join(folder, "races", "lich.py"), "zzlich/races/lich.py")
    read_tables.read_tables(locs=lich_pack)
    assert const.pc_race_table["human"].souls == 3
    assert list(const.race_table)[:2] == ["unique", "human"]


def test_a_class_file_that_failed_does_not_stop_the_boot(lich_pack, caplog, discord):
    """The row of its race has a field only the class knows."""
    with open(os.path.join(lich_pack[1], "races", "lich.py"), "w") as fp:
        fp.write("import nothing_of_that_name\n")
    registry.unload("zzlich/races/lich.py")
    loading.start()
    packs.load_code(packs.folder_files(os.path.join(lich_pack[1], "races"), "zzlich/races"))
    try:
        read_tables.read_tables(locs=lich_pack)
        assert "testlich" not in const.race_table and "human" in const.race_table
        assert "race_table.json: row 'testlich' left out" in caplog.text
        assert len(discord.drain()) == 1
        # An area that failed is no reason to drop a row that a typo spoils.
        loading.start()
        loading.report.failed["zzlich/areas/x"] = ("/x", "wrong")
        with pytest.raises(ValueError, match="row 'testlich'"):
            read_tables.read_tables(locs=lich_pack)
    finally:
        loading.start()


def test_a_playable_race_needs_a_playable_class(lich_pack):
    with open(os.path.join(lich_pack[1], "races", "lich.py"), "w") as fp:
        fp.write(LICH.replace("api.PcRace", "api.Race"))
    registry.load(os.path.join(lich_pack[1], "races", "lich.py"), "zzlich/races/lich.py")
    with pytest.raises(ValueError, match="row 'testlich', field 'points': Extra inputs"):
        read_tables.read_tables(locs=lich_pack)


def test_a_row_without_its_classs_field_is_refused(lich_pack):
    path = os.path.join(lich_pack[1], "race_table.json")
    with open(path) as fp:
        data = json.load(fp)
    del data["testlich"]["phylactery"]
    with open(path, "w") as fp:
        json.dump(data, fp)
    with pytest.raises(ValueError, match="race_table.json: row 'testlich', field 'phylactery': Field required"):
        read_tables.read_tables(locs=lich_pack)


def test_a_class_without_a_row_is_told(lich_pack, caplog):
    read_tables.read_tables(locs=lich_pack[:1])
    assert "zzlich/races/lich.py has a class for race 'testlich', but no table has that row" in caplog.text


def test_a_decorator_needs_the_right_base():
    from rom24 import api

    with pytest.raises(TypeError, match="a race needs a subclass of api.Race"):
        api.race("x")(int)
    with pytest.raises(TypeError, match="a class needs a subclass of api.Guild"):
        api.guild("x")(const.Race)


def test_tableload_keeps_the_behavior(booted_world):
    read_tables.read_tables()
    assert type(const.race_table["human"]).__name__ == "Human"
    assert const.pc_race_table["human"] is const.race_table["human"]
    assert type(const.guild_table["thief"]).__name__ == "Thief"


def test_a_race_or_class_whose_pack_is_off(booted_world):
    """The character plays as a human and as the first class, and its file
    keeps what it is."""
    ch = make_pc(name="Unknownrace")
    ch._race, ch._guild = "gone", "gone"
    assert ch.race is const.race_table["human"] and ch.guild is const.first_guild()
    for command in ("score", "worth", "practice", "gain list", "skills", "who"):
        run(ch, command)
    ch.save(force=True)
    with open(os.path.join(handler_pc.pfile_dir("Unknownrace"), "player.json")) as fp:
        held = json.load(fp)
    assert (held["race"], held["guild"]) == ("gone", "gone")
    ch.extract(True)


def test_a_mob_has_no_class(booted_world):
    assert all(mob.guild is None for mob in instance.npcs.values())


def test_a_title_for_every_level(booted_world):
    mage = const.guild_table["mage"].model_dump(mode="json")
    const.Guild.model_validate(mage)
    with pytest.raises(ValueError, match="titles"):
        const.Guild.model_validate({**mage, "titles": mage["titles"][:-1]})
