"""rom24.registry: what pack and area code registers, and from which file."""

import json
import sys
import textwrap

import pytest

from rom24 import interp, living, packs, prog_triggers, registry
from rom24.registry import CollisionError, Kind


@pytest.fixture
def kind():
    made = Kind("thing", {"old": "engine's"})
    yield made
    registry._kinds.remove(made)


@pytest.fixture
def code(tmp_path, kind, monkeypatch):
    """code(source, text): load a file with that text, which sees `kind`."""
    monkeypatch.setattr(registry, "a_kind", kind, raising=False)

    def load(source, text):
        path = tmp_path / source.replace("/", "_")
        path.write_text("from rom24.registry import a_kind as kind\n" + text)
        registry.load(str(path), source)

    return load


def test_a_file_registers_all_or_nothing(code, kind):
    with pytest.raises(RuntimeError, match="half way"):
        code("a/x.py", "kind.add('one', 1)\nraise RuntimeError('half way')\n")
    assert kind.table == {"old": "engine's"}
    with pytest.raises(CollisionError):
        code("a/x.py", "kind.add('one', 1)\nkind.add('old', 2)\n")
    assert kind.table == {"old": "engine's"}
    code("a/x.py", "kind.add('one', 1)\n")
    assert kind.table == {"old": "engine's", "one": 1}
    assert (kind.source("one"), kind.source("old"), kind.source("none")) == ("a/x.py", "the engine", None)


def test_two_sources_for_one_name_is_an_error_naming_both(code):
    code("a/x.py", "kind.add('one', 1)\n")
    with pytest.raises(CollisionError, match="b/y.py: thing 'one' is a/x.py's already"):
        code("b/y.py", "kind.add('one', 2)\n")
    with pytest.raises(CollisionError, match="c/z.py: thing 'two' twice"):
        code("c/z.py", "kind.add('two', 1)\nkind.add('two', 2)\n")
    code("c/z.py", "kind.add('two', kind)\nkind.add('two', kind)\n")  # the same thing


def test_an_override_is_declared_and_has_something_to_override(code, kind):
    code("b/y.py", "kind.add('old', 'ours', override=True)\n")
    assert kind.table["old"] == "ours"
    assert kind.source("old") == "b/y.py"
    with pytest.raises(CollisionError, match="b/z.py: thing 'new' overrides nothing"):
        code("b/z.py", "kind.add('new', 1, override=True)\n")


def test_unloading_an_override_brings_the_old_one_back_in_place(code, kind):
    code("a/x.py", "kind.add('one', 1)\nkind.add('two', 2)\n")
    code("b/y.py", "kind.add('one', 'ours', override=True)\nkind.add('old', 'ours', override=True)\n")
    assert list(kind.table.items()) == [("old", "ours"), ("one", "ours"), ("two", 2)]
    registry.unload("b/y.py")
    assert list(kind.table.items()) == [("old", "engine's"), ("one", 1), ("two", 2)]
    registry.unload("a/x.py")
    assert kind.table == {"old": "engine's"}


def test_loading_again_replaces_and_drops_what_is_gone(code, kind):
    code("a/x.py", "kind.add('one', 1)\nkind.add('two', 2)\nkind.add('three', 3)\n")
    code("a/x.py", "kind.add('three', 33)\nkind.add('one', 11)\nkind.add('four', 4)\n")
    assert list(kind.table.items()) == [("old", "engine's"), ("one", 11), ("three", 33), ("four", 4)]


def test_a_reload_of_the_overridden_file_stays_under_the_override(code, kind):
    code("a/x.py", "kind.add('one', 1)\n")
    code("b/y.py", "kind.add('one', 'ours', override=True)\n")
    code("a/x.py", "kind.add('one', 11)\n")
    assert kind.table["one"] == "ours"
    registry.unload("b/y.py")
    assert kind.table["one"] == 11


def test_a_file_that_fails_again_keeps_its_old_version(code, kind):
    code("a/x.py", "kind.add('one', 1)\n")
    module = sys.modules["rom24_pack.a.x"]
    with pytest.raises(SyntaxError):
        code("a/x.py", "kind.add('one', 2)\ndef broken(:\n")
    assert kind.table["one"] == 1
    assert sys.modules["rom24_pack.a.x"] is module


def test_a_kind_is_told_what_changed(code):
    told = []
    made = Kind("told", {}, lambda key, thing: told.append((key, thing)))
    registry.a_kind = made
    try:
        code("a/x.py", "kind.add('one', 1)\n")
        code("b/y.py", "kind.add('one', 2, override=True)\n")
        code("a/x.py", "kind.add('one', 11)\n")  # under the override: nothing live changes
        registry.unload("b/y.py")
        registry.unload("a/x.py")
        assert told == [("one", 1), ("one", 2), ("one", 11), ("one", None)]
    finally:
        registry._kinds.remove(made)


def test_sources_counts_each_kind(code):
    code("a/x.py", "kind.add('one', 1)\nkind.add('two', 2)\n")
    assert registry.sources()["a/x.py"] == {"thing": 2}


# --- several files at once ------------------------------------------------------


@pytest.fixture
def files(tmp_path, kind, monkeypatch):
    """files({source: text}): (path, source) for each, for registry.change."""
    monkeypatch.setattr(registry, "a_kind", kind, raising=False)

    def write(texts):
        found = []
        for source, text in texts.items():
            path = tmp_path / source.replace("/", "_")
            path.write_text("from rom24.registry import a_kind as kind\n" + text)
            found.append((str(path), source))
        return found

    return write


def test_several_files_change_together_or_not_at_all(files, kind):
    registry.change(files({"a/x.py": "kind.add('one', 1)\n", "a/y.py": "kind.add('two', 2)\n"}))
    before = list(kind.table.items())
    for bad, error in (("kind.add('old', 0)\n", CollisionError), ("1 / 0\n", ZeroDivisionError)):
        with pytest.raises(error):
            registry.change(files({"a/x.py": "kind.add('one', 11)\n", "a/y.py": bad}))
        assert list(kind.table.items()) == before
        assert kind.source("one") == "a/x.py"


def test_a_thing_may_move_to_another_file(files, kind):
    registry.change(files({"a/x.py": "kind.add('one', 1)\nkind.add('two', 2)\n"}))
    registry.change(files({"b/over.py": "kind.add('one', 'ours', override=True)\n"}))
    registry.change(files({"a/y.py": "kind.add('one', 11)\n", "a/x.py": "kind.add('two', 22)\n"}))
    assert (kind.table["one"], kind.table["two"], kind.source("one")) == ("ours", 22, "b/over.py")
    # A file that is gone goes in the same change.
    registry.change(files({"a/new.py": "kind.add('one', 111)\nkind.add('two', 222)\n"}), gone=["a/x.py", "a/y.py"])
    assert kind.table["two"] == 222 and "a/x.py" not in registry.sources()
    registry.unload("b/over.py")
    assert kind.table["one"] == 111


def test_a_change_can_be_undone(files, kind):
    registry.change(files({"a/x.py": "kind.add('one', 1)\nkind.add('two', 2)\nkind.add('three', 3)\n"}))
    before, module = list(kind.table.items()), sys.modules["rom24_pack.a.x"]
    undo = registry.change(files({"a/x.py": "kind.add('three', 33)\nkind.add('four', 4)\n", "a/y.py": "x = 1\n"}))
    assert kind.table == {"old": "engine's", "three": 33, "four": 4}
    undo()
    assert list(kind.table.items()) == before
    assert sys.modules["rom24_pack.a.x"] is module and "rom24_pack.a.y" not in sys.modules
    assert registry.sources()["a/x.py"] == {"thing": 3}


def test_an_unloaded_file_leaves_no_module(files):
    registry.change(files({"a/x.py": "kind.add('one', 1)\n"}))
    registry.unload("a/x.py")
    assert "rom24_pack.a.x" not in sys.modules


def test_an_edit_in_the_same_second_is_seen(code, kind):
    """Python's bytecode cache tells versions apart by size and whole seconds."""
    for number in range(5):
        code("a/x.py", "kind.add('one', %d)\n" % number)
        assert kind.table["one"] == number


@pytest.mark.parametrize("lines", [("", ", override=True"), (", override=True", "")])
def test_an_override_said_once_counts_for_the_key(code, kind, lines):
    code("b/y.py", "".join("kind.add('old', kind%s)\n" % said for said in lines))
    assert kind.source("old") == "b/y.py"


# --- the kinds of the game ----------------------------------------------------


def _pack(root, name, files, depends=()):
    folder = root / name / "commands"
    folder.mkdir(parents=True)
    (root / name / "pack.json").write_text(
        json.dumps({"name": name, "version": "1", "code_dirs": ["commands"], "depends": list(depends)})
    )
    for file, text in files.items():
        (folder / file).write_text("from rom24 import api\n" + text)


@pytest.fixture
def unloaded():
    """Take away what the test's packs and areas registered."""
    before = set(registry.sources())
    yield
    for source in set(registry.sources()) - before:
        registry.unload(source)


ZZLOOK = """
@api.command("{name}", pos=api.POS_DEAD, override={override})
def {function}(ctx):
    ctx.send("{said}")
"""


def test_a_pack_command_overrides_and_gives_back(booted_world, tmp_path, unloaded):
    core, bound = interp.cmd_table["look"], living.Living.do_look
    order = list(interp.cmd_table)
    _pack(tmp_path, "zzover", {"a.py": ZZLOOK.format(name="look", override=True, function="do_look", said="dark")})
    packs.load_pack_code(str(tmp_path))
    assert interp.cmd_table["look"] is not core
    assert living.Living.do_look is interp.cmd_table["look"].do_fun
    assert list(interp.cmd_table) == order
    registry.unload("zzover/commands/a.py")
    assert interp.cmd_table["look"] is core and living.Living.do_look is bound


def test_a_commands_function_name_cannot_be_taken_silently(booted_world, tmp_path, unloaded, discord):
    """Engine code calls ch.do_look(): another command's function of that
    name would take its place."""
    bound = living.Living.do_look
    _pack(tmp_path, "zztake", {"a.py": ZZLOOK.format(name="glance", override=False, function="do_look", said="")})
    packs.load_pack_code(str(tmp_path))
    (post,) = discord.drain()
    assert "command function 'do_look' is core/commands/do_look.py's already" in post
    assert living.Living.do_look is bound and "glance" not in interp.cmd_table


def test_two_files_cannot_both_claim_a_mobs_trigger(booted_world, tmp_path, unloaded, discord):
    prog = "@api.on_speech(mob=99901, keyword='%s')\ndef hear(ctx):\n    pass\n"
    _pack(tmp_path, "zzprog", {"a.py": prog % "one" + prog % "two", "b.py": prog % "three"})
    packs.load_pack_code(str(tmp_path))
    (post,) = discord.drain()
    assert "prog ('speech', 99901) is zzprog/commands/a.py's already" in post
    assert [word for word, _func in prog_triggers.PROGS.table["speech", 99901]] == ["one", "two"]


def test_a_packs_class_finds_the_names_of_its_own_file(booted_world, tmp_path, unloaded, monkeypatch, discord):
    from rom24 import sections

    monkeypatch.setattr(sections.SECTIONS, "table", {})
    text = """
    class Merit(api.Section):
        name: str = ""

    @api.section("player", "zzsec")
    class Player(api.Section):
        merits: list[Merit] = []
    """
    _pack(tmp_path, "zzsec", {"a.py": ""})
    path = tmp_path / "zzsec" / "commands" / "a.py"
    path.write_text("from __future__ import annotations\nfrom rom24 import api\n" + textwrap.dedent(text))
    packs.load_pack_code(str(tmp_path))
    assert discord.drain() == []
    assert sections.read("player", {"zzsec": {"merits": [{"name": "x"}]}})["zzsec"].merits[0].name == "x"


def test_a_command_with_an_alias_overrides(booted_world, tmp_path, unloaded, discord):
    text = """
@api.command("look", pos=api.POS_DEAD, aliases=("zzpeer",), override=True)
def do_zzpeer(ctx):
    pass
"""
    _pack(tmp_path, "zzalias", {"a.py": text})
    packs.load_pack_code(str(tmp_path))
    assert discord.drain() == []
    assert interp.COMMANDS.source("look") == interp.COMMANDS.source("zzpeer") == "zzalias/commands/a.py"


def test_a_command_cannot_take_a_method_of_every_character(booted_world, tmp_path, unloaded, discord):
    is_npc = living.Living.is_npc
    _pack(tmp_path, "zzmeth", {"a.py": ZZLOOK.format(name="zzm", override=False, function="is_npc", said="")})
    packs.load_pack_code(str(tmp_path))
    (post,) = discord.drain()
    assert "is_npc is a method of every character already" in post
    assert living.Living.is_npc is is_npc


def test_a_spell_unloaded_and_loaded_again_keeps_its_place(booted_world):
    """Prefix lookup walks the skills in stock's order."""
    import os

    from rom24 import const, settings

    order, source = list(const.skill_table), "core/spells/spell_fireball.py"
    assert const.SPELLS.source("fireball") == source
    registry.unload(source)
    assert "fireball" not in const.skill_table
    registry.load(os.path.join(settings.PACKS_DIR, source), source)
    assert list(const.skill_table) == order


def test_an_area_whose_rows_are_wrong_leaves_no_code(booted_world, tmp_path, unloaded):
    from rom24 import area_files, area_loader_json

    folder = tmp_path / "zzland"
    folder.mkdir()
    (folder / "progs.py").write_text("from rom24 import api\n@api.on_greet(mob=99902)\ndef greet(ctx):\n    pass\n")
    (folder / "area.json").write_text('{"name": "Zzland"}')
    with pytest.raises(area_files.AreaFileError):
        area_loader_json.load_area(str(folder))
    assert ("greet", 99902) not in prog_triggers.PROGS.table
