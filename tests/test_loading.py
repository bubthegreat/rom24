"""A wrong area or code file is left out, and one report tells what loaded."""

import json
import os
import shutil
import subprocess
import sys

import pytest

from rom24 import area_files, area_loader_json, hooks, instance, loading, registry, settings

BOOT = """
import json, logging, os, sys
os.environ["ROM24_LOGGING_LEVEL"] = "ERROR"
from rom24 import boundary, packs
reported = []
from rom24 import notify
notify.report_exception = lambda exc, **context: reported.append([context.get("subsystem"), str(exc).splitlines()[0]])
packs.load_pack_code()
from rom24 import db, hooks, instance, interp, loading, registry
db.boot_db()
print(json.dumps({
    "report": loading.report.text(), "reported": reported,
    "rooms": [vnum for vnum in (3001, 3014, 9001, 9100, 9101) if vnum in instance.room_templates],
    "commands": [name for name in ("zzgood", "zzlost") if name in interp.cmd_table],
    "exits": [bool(e and e.to_room) for e in instance.rooms[instance.instances_by_room[9100][0]].exit] if 9100 in instance.room_templates else None,
}))
"""


@pytest.fixture
def boot(tmp_path):
    """boot(files): a real boot in a process of its own, with core and a pack
    "zz" made of those files. Three stock areas only, to be quick."""
    areas = tmp_path / "stock"
    for name in ("limbo", "midgaard", "mud_school", "_global"):
        shutil.copytree(os.path.join(settings.AREAS_DIR, name), areas / name)
    root = tmp_path / "packs"
    root.mkdir()
    (root / "core").symlink_to(os.path.join(settings.PACKS_DIR, "core"))

    def run(files, code_dirs=("commands",)):
        pack = root / "zz"
        pack.mkdir()
        manifest = {"name": "zz", "version": "1", "depends": ["core"], "code_dirs": list(code_dirs)}
        for path, text in {"pack.json": manifest, **files}.items():
            (pack / path).parent.mkdir(parents=True, exist_ok=True)
            (pack / path).write_text(text if isinstance(text, str) else json.dumps(text))
        env = {
            **os.environ,
            "PYROM_PACKS_DIR": str(root),
            "PYROM_AREAS_DIR": str(areas),
            "PYROM_PACKS": "zz",
            "PYTHONPATH": os.path.dirname(os.path.dirname(registry.__file__)),
        }
        for folder in ("PLAYER", "WORLD", "SYSTEM", "DOC"):
            env["PYROM_%s_DIR" % folder] = str(tmp_path / folder)
        env.pop("PYROM_DISCORD_WEBHOOK", None)
        ran = subprocess.run([sys.executable, "-c", BOOT], capture_output=True, text=True, env=env)
        return json.loads(ran.stdout.splitlines()[-1]) if ran.returncode == 0 else ran.stderr

    run.areas = areas
    return run


COMMAND = "from rom24 import api\n@api.command('%s', pos=api.POS_DEAD)\ndef do_%s(ctx):\n    pass\n"


def _files(folder, area):
    return {"areas/%s/%s.json" % (folder, name): rows for name, rows in area.items()}


def test_the_boot_goes_on_and_tells(boot):
    with open(os.path.join(settings.AREAS_DIR, "mud_school", "area.json")) as fp:
        area = json.load(fp)
    with open(os.path.join(settings.AREAS_DIR, "mud_school", "rooms.json")) as fp:
        room = {key: value for key, value in json.load(fp)[0].items() if key != "exits"}
    empty = {"mobiles": [], "objects": [], "resets": [], "shops": []}
    broken = {"area": {**area, "name": "Broken"}, "rooms": [{**room, "vnum": 9001, "sektor": 1}], **empty}
    good = {
        "area": {**area, "name": "Good"},
        "rooms": [
            {**room, "vnum": 9100, "exits": {"north": {"to": 9001}, "east": {"to": 9101}}},
            {**room, "vnum": 9101},
        ],
        **empty,
    }
    told = boot(
        {
            **_files("broken", broken),
            "areas/broken/code.py": COMMAND % ("zzlost", "zzlost"),
            **_files("good", good),
            "areas/good/code.py": COMMAND % ("zzgood", "zzgood"),
            "commands/bad.py": "import nothing_like_it\n",
            "commands/look.py": "from rom24 import api\n@api.command('look', pos=api.POS_DEAD, override=True)\ndef do_look(ctx):\n    pass\n",
        }
    )
    assert told["rooms"] == [3001, 3014, 9100, 9101]
    assert told["commands"] == ["zzgood"]
    assert told["exits"][:2] == [False, True]
    assert sorted(subsystem for subsystem, _text in told["reported"]) == [
        "load_area zz/areas/broken",
        "load_pack_code zz/commands/bad.py",
    ]
    lines = told["report"].splitlines()
    assert lines[0] == "Loaded:" and lines[1].startswith("  core: ")
    overrides = lines.index("Overrides:")
    assert lines[2:overrides] == [
        "  zz: command 1, command function 1, area 1",
        "  zz/areas/good: command 1, command function 1",
    ]
    assert ", table row " in lines[1] and lines[1].endswith(", area 3")
    assert lines[overrides : lines.index("Failed:") + 1][:3] == [
        "Overrides:",
        "  command 'look': zz/commands/look.py over core/commands/do_look.py",
        "  command function 'do_look': zz/commands/look.py over core/commands/do_look.py",
    ]
    failed = lines[lines.index("Failed:") + 1 :]
    assert failed[0] == "  zz/commands/bad.py: ModuleNotFoundError: No module named 'nothing_like_it'"
    assert (
        failed[1].startswith("  zz/areas/broken: AreaFileError: bad area file ")
        and "row 9001, field 'sektor'" in failed[1]
    )


@pytest.mark.parametrize("file, text", [("rooms", None), ("area", None), ("area", "[]"), ("shops", "{")])
def test_a_lost_or_empty_file_costs_one_area(boot, file, text):
    folder = boot.areas / "zzhalf"
    shutil.copytree(os.path.join(settings.AREAS_DIR, "limbo"), folder)
    if text is None:
        (folder / (file + ".json")).unlink()
    else:
        (folder / (file + ".json")).write_text(text)
    told = boot({})
    assert told["rooms"] == [3001, 3014]
    assert [subsystem for subsystem, _text in told["reported"]] == ["load_area areas/zzhalf"]


def test_no_greeting_no_boot(boot):
    """A new connection is shown one."""
    (boot.areas / "_global" / "helps.json").write_text("[]")
    assert "ValueError: no pack that is on has a help with the keyword 'greeting'" in boot({})


def test_no_temple_no_boot(boot):
    path = boot.areas / "midgaard" / "rooms.json"
    path.write_text(path.read_text().replace('"vnum": 3001,', '"vnum": "3001",', 1))
    told = boot({})
    assert "ValueError: no area that loaded has room 3001, where the game puts characters" in told


def test_a_vnum_belongs_to_one_area(booted_world, tmp_path):
    shutil.copytree(os.path.join(settings.AREAS_DIR, "mud_school"), tmp_path / "copy")
    with pytest.raises(area_files.AreaFileError) as caught:
        area_loader_json.load_area(str(tmp_path / "copy"))
    text = str(caught.value)
    name = instance.room_templates[3700].area
    assert "another area has the name %r" % name in text
    assert "rooms.json: vnum 3700 is in area %r already" % name in text
    assert "objects.json: vnum 3700 is in area" in text and "mobiles.json: vnum" in text


def test_a_failure_is_an_event(booted_world, monkeypatch, discord):
    monkeypatch.setattr(loading, "report", loading.Report())
    told = []

    @hooks.hook(hooks.load_failed)
    def hear(source, error):
        told.append((source, error))

    try:
        loading.failed("load_area", "zz/areas/x", "/x", ValueError("first\nsecond"))
        assert told == [("zz/areas/x", "ValueError: first")]
        assert loading.report.failed == {"zz/areas/x": ("/x", "ValueError: first")}
    finally:
        hooks.HOOKS._put(("load_failed", "the engine", "hear"), [])


def test_the_engines_listeners_are_no_packs(booted_world):
    """Reloading a pack file must not take Discord's notices away."""
    from_packs = [source for source, kinds in registry.sources().items() if "hook" in kinds]
    assert from_packs == []
    assert ("boot_finished", "the engine", "_post_boot") in hooks.HOOKS.table
