"""Which packs are on (settings.PACKS), and packs that replace a whole set."""
import json
import os
import subprocess
import sys
import types

import pytest

from rom24 import area_loader_json, const, interp, living, loading, merc, packs, registry, settings
from rom24.database.read import read_tables
from rom24.tables import size_table

CORE = os.path.join(settings.PACKS_DIR, "core")


@pytest.fixture
def game(booted_world, tmp_path, monkeypatch):
    """game(pack, manifest, files): write a pack next to core, turn it on, and
    load its code and the tables as a boot does. Core's code stays loaded."""
    (tmp_path / "core").symlink_to(CORE)
    monkeypatch.setattr(settings, "PACKS_DIR", str(tmp_path))
    before = set(registry.sources())

    def write(name, manifest, files):
        folder = tmp_path / name
        folder.mkdir()
        (folder / "pack.json").write_text(json.dumps({"name": name, "version": "1", "depends": ["core"], **manifest}))
        for path, text in files.items():
            (folder / path).parent.mkdir(parents=True, exist_ok=True)
            (folder / path).write_text(text if isinstance(text, str) else json.dumps(text))
        monkeypatch.setattr(settings, "PACKS", [name])
        for code in manifest.get("code_dirs", ()):
            packs.load_code(packs.folder_files(str(folder / code), "%s/%s" % (name, code)))

    yield write
    monkeypatch.undo()
    registry.change([], gone=set(registry.sources()) - before)
    reload()


def reload():
    """tableload. Raises what it would tell the immortal."""
    told = []
    read_tables.read_tables(listener=types.SimpleNamespace(send=told.append))
    for line in told:
        if "not reloaded" in line:
            raise ValueError(line)


def _core(table):
    with open(os.path.join(CORE, table + ".json")) as fp:
        return json.load(fp)


def test_core_alone_is_the_default(monkeypatch):
    assert settings.PACKS == ["core"]
    assert [pack.name for pack in packs.active()] == ["core"]


def test_a_pack_brings_what_it_depends_on(game):
    game("zzpack", {}, {})
    assert [pack.name for pack in packs.active()] == ["core", "zzpack"]


def test_a_pack_nobody_has_stops_the_boot(game, monkeypatch):
    monkeypatch.setattr(settings, "PACKS", ["core", "kkb"])
    with pytest.raises(ValueError, match="PYROM_PACKS names the pack 'kkb', and .* has none"):
        packs.load_pack_code()
    game("zzpack", {"depends": ["zzgone"]}, {})
    with pytest.raises(ValueError, match="pack 'zzpack' needs pack 'zzgone', and there is none"):
        packs.active()


def test_a_pack_that_is_off_does_nothing(game, monkeypatch):
    game("zzpack", {}, {"race_table.json": {"broken": 1}})
    monkeypatch.setattr(settings, "PACKS", ["core"])
    reload()
    assert "broken" not in const.race_table


def test_a_pack_replaces_a_table_whole(game):
    mage = {**_core("guild_table")["mage"], "name": "zznecro"}
    game("zzpack", {"replaces": ["guild_table"]}, {"guild_table.json": {"zznecro": mage}})
    reload()
    assert list(const.guild_table) == ["zznecro"]
    assert len(const.race_table) == 29 and len(size_table) == 6


def test_replaces_must_name_a_set(game):
    game("zzpack", {"replaces": ["clases"]}, {})
    with pytest.raises(ValueError, match="pack 'zzpack' replaces 'clases', which is no set"):
        packs.active()


@pytest.mark.parametrize(
    "word, file", [("race_table", "race_table.json"), ("areas", "areas"), ("skills", "skill_order.json"), ("commands", "command_order.json")]
)
def test_what_replaces_must_be_there(game, word, file):
    game("zzpack", {"replaces": [word]}, {})
    with pytest.raises(ValueError, match="pack 'zzpack' replaces the %s, so it needs %s" % (word, file)):
        packs.active()


def test_two_packs_of_one_name(game):
    game("zzpack", {}, {})
    game("zzother", {"name": "zzpack"}, {})
    with pytest.raises(ValueError, match="two packs have the name 'zzpack': .*zzother and .*zzpack"):
        packs.active()


def test_an_empty_setting_is_core():
    for text, want in (("", ["core"]), (" core , kbk,", ["core", "kbk"])):
        ran = subprocess.run(
            [sys.executable, "-c", "from rom24 import settings; print(settings.PACKS)"],
            capture_output=True, text=True, env={**os.environ, "PYROM_PACKS": text},
        )
        assert ran.stdout.splitlines()[-1] == str(want)


def test_a_pack_replaces_the_commands(game):
    """Only what its list names can be typed. Engine code still reaches a
    stock command's function."""
    text = "from rom24 import api\n@api.command('glance', pos=api.POS_DEAD)\ndef do_zzglance(ctx):\n    pass\n"
    files = {"commands/a.py": text, "command_order.json": ["score", "glance", "north", "get", "goto", "nothere"]}
    game("zzpack", {"replaces": ["commands"], "code_dirs": ["commands"]}, files)
    reload()
    assert [name for name, _cmd in interp.ordered_commands()] == ["score", "glance", "north", "get", "goto"]
    assert interp.find_command("g", merc.MAX_LEVEL).name == "glance"
    assert interp.find_command("look", merc.MAX_LEVEL) is None
    assert living.Living.do_look is interp.FUNCTIONS.table["do_look"]


def test_a_pack_gives_the_commands_another_order(game):
    """Without replacing: those it does not name come after, in load order."""
    game("zzpack", {}, {"command_order.json": ["goto", "get"]})
    reload()
    assert interp.find_command("g", merc.MAX_LEVEL).name == "goto"
    assert interp.find_command("look", 0).name == "look"


def test_a_pack_replaces_the_skills(game):
    game("zzpack", {"replaces": ["skills"]}, {"skill_order.json": ["sword", "fireball", "armor"]})
    reload()
    assert list(const.skill_table) == ["sword", "fireball", "armor"]


@pytest.mark.parametrize("text", ["[oops", '["sword", "sword"]', "{}"])
def test_a_wrong_order_changes_nothing(game, text):
    game("zzpack", {}, {"skill_order.json": text})
    before, races = list(const.skill_table), dict(const.pc_race_table)
    with pytest.raises(ValueError, match="skill_order.json"):
        reload()
    assert list(const.skill_table) == before and dict(const.pc_race_table) == races


def test_a_later_packs_command_and_skill_are_not_hidden(game, monkeypatch):
    """Only what came before the pack that replaces them goes."""
    game("zzpack", {"replaces": ["commands", "skills"]}, {"command_order.json": ["north"], "skill_order.json": ["sword"]})
    kick = _core("skill_table")["kick"]
    text = "from rom24 import api\n@api.command('zzadd', pos=api.POS_DEAD)\ndef do_zzadd(ctx):\n    pass\n"
    game("zzadd", {"depends": ["zzpack"], "code_dirs": ["commands"]}, {
        "commands/a.py": text, "skill_table.json": {"zzskill": {**kick, "name": "zzskill"}},
    })
    reload()
    assert [name for name, _cmd in interp.ordered_commands()] == ["north", "zzadd"]
    assert list(const.skill_table) == ["sword", "zzskill"]
    told = loading.report.text()
    assert "\n  commands: zzpack replaces those of core; " in told and "\n  skills: zzpack replaces those of core; " in told


def test_the_report_of_a_table_that_was_replaced(game):
    races = _core("race_table")
    game("zzpack", {}, {"race_table.json": {"elf": {**races["elf"], "__override__": True}}})
    reload()
    assert "  race_table 'elf': zzpack over core" in loading.report.text().splitlines()
    game("zzlast", {"depends": ["zzpack"], "replaces": ["race_table"]}, {"race_table.json": {"human": races["human"]}})
    reload()
    told = loading.report.text().splitlines()
    assert "  race_table: zzlast replaces all before it" in told and not any("over core" in line for line in told)
    assert "  zzlast: table row 1" in told


def test_after_the_pack_all_is_stock_again(booted_world):
    reload()
    assert interp.find_command("g", merc.MAX_LEVEL).name == "get"
    assert len(const.skill_table) == 135 and list(const.guild_table) == ["mage", "cleric", "thief", "warrior"]


def test_a_pack_has_areas(game, monkeypatch):
    """After core's, or in their place."""
    game("zzpack", {}, {"areas/zzland/area.json": {}})
    folder = os.path.join(settings.PACKS_DIR, "zzpack", "areas")
    assert area_loader_json.area_roots() == {settings.AREAS_DIR: "areas", folder: "zzpack/areas"}
    with open(os.path.join(settings.PACKS_DIR, "zzpack", "pack.json"), "w") as fp:
        json.dump({"name": "zzpack", "version": "1", "depends": ["core"], "replaces": ["areas"]}, fp)
    assert area_loader_json.area_roots() == {folder: "zzpack/areas"}


def test_a_packs_helps_come_first_and_its_socials_replace(booted_world, tmp_path):
    helps, socials = list(merc.help_list), list(merc.social_list)
    (tmp_path / "_global").mkdir()
    with open(os.path.join(settings.AREAS_DIR, "_global", "socials.json")) as fp:
        social = json.load(fp)[3]
    (tmp_path / "_global" / "helps.json").write_text(json.dumps([{"keyword": "zzhelp", "level": 0, "text": "x"}]))
    (tmp_path / "_global" / "socials.json").write_text(json.dumps([{**social, "char_no_arg": "Other."}]))
    try:
        area_loader_json._load_globals([settings.AREAS_DIR, str(tmp_path)])
        assert merc.help_list[0].keyword == "zzhelp" and len(merc.help_list) == len(helps) + 1
        assert len(merc.social_list) == len(socials)
        assert (merc.social_list[3].name, merc.social_list[3].char_no_arg) == (social["name"], "Other.")
    finally:
        area_loader_json._load_globals([settings.AREAS_DIR])
    assert [h.keyword for h in merc.help_list] == [h.keyword for h in helps]
