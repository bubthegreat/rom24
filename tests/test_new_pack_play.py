"""A newcomer's way, played for real. tools/new_pack.py makes a pack in a
folder of its own. The code of docs/building-a-mud.md (a skill, a special, a
section) goes in, as the guide says. Then a game with the pack boots, as the
guide says, and a player plays each example over telnet, with the Server and
Player of tools/play_check.py. Each session takes some seconds."""

from __future__ import annotations

import json
import os
import re
import subprocess
import sys
from pathlib import Path

import pytest

from tools.play_check import PROMPT_RE, Player, Server

ROOT = Path(__file__).resolve().parents[1]
GUIDE = ROOT / "docs" / "building-a-mud.md"


def _guide_code(pack: Path) -> None:
    """Put the guide's Python examples in a code folder of the pack, and what
    they need: the skill's row, a class that learns it, a mob with the
    special."""
    blocks = re.findall(r"```python\n(.*?)```", GUIDE.read_text(encoding="utf-8"), re.S)
    assert len(blocks) >= 3, "the guide's examples of a skill, a special and a section"
    folder = pack / "guide"
    folder.mkdir()
    for number, block in enumerate(blocks):
        (folder / ("example_%d.py" % number)).write_text(block, encoding="utf-8")  # each is a whole file
    manifest = json.loads((pack / "pack.json").read_text(encoding="utf-8"))
    manifest["code_dirs"].append("guide")  # "A new folder ... needs its name added there."
    (pack / "pack.json").write_text(json.dumps(manifest, indent=4), encoding="utf-8")

    core = json.loads((ROOT / "src" / "packs" / "core" / "skill_table.json").read_text(encoding="utf-8"))
    row = {**core["mace"], "name": "fishing", "skill_level": {"druid": 1}, "rating": {"druid": 2}, "beats": 12}
    blast = next(
        json.loads(block)
        for block in re.findall(r"```json\n(.*?)```", GUIDE.read_text(encoding="utf-8"), re.S)
        if "acid blast" in block
    )
    (pack / "skill_table.json").write_text(json.dumps({"fishing": row, **blast}, indent=4), encoding="utf-8")
    guilds = json.loads((pack / "guild_table.json").read_text(encoding="utf-8"))
    guilds["druid"]["skills"]["fishing"] = [1, 2]
    (pack / "guild_table.json").write_text(json.dumps(guilds, indent=4), encoding="utf-8")
    glade = pack / "areas" / "glade"
    mobs = json.loads((glade / "mobiles.json").read_text(encoding="utf-8"))
    mobs[0]["spec_fun"] = "spec_heron"
    (glade / "mobiles.json").write_text(json.dumps(mobs, indent=4), encoding="utf-8")


def _guide_portal(pack: Path) -> None:
    """The guide's portal into the glade from stock's temple: a row of the
    glade's objects.json and one of its resets.json ("Getting into a new
    area"); and its long sword in the place of stock's."""
    portal, reset, sword, _blast = (
        json.loads(block) for block in re.findall(r"```json\n(.*?)```", GUIDE.read_text(encoding="utf-8"), re.S)
    )
    glade = pack / "areas" / "glade"
    for name, row in (("objects.json", portal), ("resets.json", reset), ("objects.json", sword)):
        rows = json.loads((glade / name).read_text(encoding="utf-8"))
        (glade / name).write_text(json.dumps([*rows, row], indent=4), encoding="utf-8")


def _create(p: Player, school: str) -> None:
    """A new sprite druid, the pack's race and class."""
    p.wait_for(r"By what name do you wish to be known\?")
    p.answer("Zorbo", r"Did I get that right, Zorbo \(Y/N\)\?")
    p.answer("y", r"Give me a password for Zorbo:")
    p.answer("secret1", r"Please retype password:")
    p.answer("secret1", r"The following races are available:.*sprite.*What is your race")
    p.answer("sprite", r"What is your sex \(M/F\)\?")
    p.answer("m", r"Select a class \[mage cleric thief warrior druid\]:")
    p.answer("druid", r"Which alignment \(G/N/E\)\?")
    p.answer("n", r"Customize \(Y/N\)\?")
    p.answer("n", r"Your choice\?")
    p.answer("dagger", r"Hit Return to continue")
    p.answer("", r"you are now\s+the IMPLEMENTOR.*%s.*%s" % (school, PROMPT_RE.pattern))
    p.settle()


@pytest.mark.parametrize("world", [False, True], ids=["plain", "world"])
def test_a_new_pack_is_played_over_telnet(tmp_path: Path, world: bool) -> None:
    into = tmp_path / "packs"
    made = subprocess.run(
        [
            sys.executable,
            str(ROOT / "tools" / "new_pack.py"),
            "mygame",
            *(["--world"] if world else []),
            "--into",
            str(into),
        ],
        cwd=ROOT,
        capture_output=True,
        text=True,
        check=False,
        env={k: v for k, v in os.environ.items() if not k.startswith("PYROM_")} | {"HOME": str(tmp_path / "home")},
    )
    assert made.returncode == 0, made.stdout + made.stderr
    pack = into / "mygame"
    _guide_code(pack)
    if not world:
        _guide_portal(pack)

    server = Server("newpack", "core,mygame", tmp_path / "game", str(into))
    (server.work / "players" / ".play_check").unlink()  # an empty player folder: the first player is the implementor
    p = Player(server, "Zorbo")
    try:
        _create(p, "Entrance to the School" if world else "Entrance to Mud School")
        p.cmd("score", expect=r"Race: sprite  Sex: male  Class: druid")
        p.cmd("hello", expect=r"Hello, everyone! This is the mygame pack\.")  # the command
        p.cmd("sset Zorbo glimmer 100")
        p.cmd("cast glimmer", expect=r"A soft glimmer surrounds you\.")  # the spell
        p.cmd("sset Zorbo armor 100")
        p.cmd("cast armor", expect=r"You feel someone protecting you\.")
        p.cmd("affects", expect=r"Spell: armor .*for 48 hours")  # the guide's hook, over stock's 24
        p.cmd("sset Zorbo fishing 100")
        p.cmd("fish", expect=r"You catch a trout!")  # the guide's skill
        p.cmd("newbie hi", expect=r"You newbie 'hi'")  # the guide's channel
        p.cmd("channels", expect=r"newbie         ON")
        p.cmd("recall", expect=r"The Temple")
        if world:  # the world's temple has an exit to the glade
            p.cmd("east", expect=r"A Quiet Glade")
        else:  # stock's has none: the guide's portal ("Getting into a new area")
            p.cmd("enter ripple", expect=r"A Quiet Glade")
            p.cmd("load obj 3022")
            p.cmd("inventory", expect=r"a glass sword")  # the guide's row over stock's
        p.cmd("get acorn", expect=r"You get a silver acorn\.")  # the area's object and its reset
        p.cmd("north", expect=r"A glade sprite says 'Welcome to the glade, Zorbo\.'")  # the prog
        p.cmd("look", expect=r"\(Sprite\) A glade sprite hovers here")  # the hook answer, and the mob's reset
        p.wait_for(r"A glade sprite snaps at a fish\.", timeout=30, what="the guide's special")
        p.cmd(
            "reload", expect=r"mygame: .*section 1.*special procedure 1.*'acid blast': mygame over core/spells"
        )  # the guide's section, special and row loaded

        # Live reload: new words in the command's file, then `reload mygame`.
        hello = pack / "commands" / "do_hello.py"
        hello.write_text(hello.read_text(encoding="utf-8").replace("Hello, %s!", "Good day, %s!"), encoding="utf-8")
        p.cmd("reload mygame", expect=r"Reloaded mygame")
        p.cmd("hello", expect=r"Good day, everyone! This is the mygame pack\.")
        rooms = pack / "areas" / "glade" / "rooms.json"
        rooms.write_text(
            rooms.read_text(encoding="utf-8").replace("Beside a Still Pool", "Beside a Clear Pool"), encoding="utf-8"
        )
        p.cmd("reload mygame/glade", expect=r"Reloaded mygame/glade: room 2")
        p.cmd("look", expect=r"Beside a Clear Pool")
        p.send("quit")
        p.wait_for(r"Alas, all good things must come to an end\.")
        server.check_log()
    finally:
        p.close()
        server.stop()
