"""How much of KBK is here: each named thing of KBK's C, and who has it.

    python src/packs/kbk/tools/port_status.py <KBK's src folder> [--write FILE]

It boots the game with KBK on (in a scratch folder, no player files touched)
and checks four lists of KBK's C against what is registered:

- commands: interp.c cmd_table;
- spells: the skill_table rows of const.c with a spell function;
- specials: special.c spec_table;
- progs: iprog.c, mprog.c and rprog.c, by the vnums the converted areas give them.

Each is "kbk" (the pack has its own), "stock" (core's, under the same name:
check it does what KBK's does), or "missing". With --write the table goes to
FILE as markdown (the pack keeps it in PORT_STATUS.md).
"""

from __future__ import annotations

import argparse
import os
import re
import sys
import tempfile
from collections import Counter

_PACK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
_SRC = os.path.dirname(os.path.dirname(_PACK))

# KBK's spell function for "no spell": the row is a skill, done by a command or the fight code.
_NO_SPELL = {"0", "NULL", "spell_null"}


def _read(path: str) -> str:
    with open(path, encoding="latin-1") as fp:
        text = re.sub(r"/\*.*?\*/", "", fp.read(), flags=re.S)
    return re.sub(r"^[ \t]*//[^\n]*", "", text, flags=re.M)  # a row KBK has put out of use


def _block(text: str, start: str) -> str:
    """The brace initializer that follows ``start``."""
    at = text.index("{", text.index(start))
    depth = 0
    i = at
    while i < len(text):
        c = text[i]
        if c in "\"'":  # a C string or character: braces in it do not count
            i += 1
            while text[i] != c:
                i += 2 if text[i] == "\\" else 1
        elif c == "/" and text[i + 1] == "/":
            i = text.index("\n", i)
        elif c == "{":
            depth += 1
        elif c == "}":
            depth -= 1
            if not depth:
                return text[at : i + 1]
        i += 1
    raise ValueError("no end to %s" % start)


def kbk_names(src: str) -> dict[str, list[str]]:
    """KBK's commands, spells, specials and progs, in its tables' order."""
    rows = re.findall(r'\{\s*"([^"]+)"\s*,\s*(do_\w+)', _block(_read(os.path.join(src, "interp.c")), "cmd_table[]"))
    # KBK lists short forms ("l", "lo") as rows of their own, so that they come
    # first; the engine finds them by the word's start. One per function.
    longest: dict[str, str] = {}
    for name, fun in rows:
        if len(name) > len(longest.get(fun, "")):
            longest[fun] = name
    commands = [name for name, fun in rows if longest[fun] == name]
    rows = re.findall(
        r'\{\s*"([^"]+)"\s*,\s*\{[^}]*\}\s*,\s*\{[^}]*\}\s*,\s*(\w+)',
        _block(_read(os.path.join(src, "const.c")), "skill_table[MAX_SKILL]"),
    )
    spells = [name for name, fun in rows if fun not in _NO_SPELL and name != "reserved"]
    specials = re.findall(r'\{\s*"(spec_\w+)"', _block(_read(os.path.join(src, "special.c")), "spec_table[]"))
    progs = []
    for name, table in (("iprog.c", "iprog_table[]"), ("mprog.c", "mprog_table[]"), ("rprog.c", "rprog_table[]")):
        progs += re.findall(r'\{\s*"\w+"\s*,\s*"(\w+)"', _block(_read(os.path.join(src, name)), table))
    return {
        "commands": _unique(commands),
        "spells": _unique(spells),
        "specials": _unique(specials),
        "progs": _unique(progs),
    }


def _unique(names: list[str]) -> list[str]:
    return list(dict.fromkeys(names))


def _boot() -> None:
    """Boot the world with KBK on, in a scratch folder."""
    scratch = tempfile.mkdtemp(prefix="kbk-status-")
    for name, folder in (("WORLD", "w"), ("PLAYER", "p"), ("SYSTEM", "s"), ("DOC", "d")):
        os.makedirs(os.path.join(scratch, folder))
        os.environ["PYROM_%s_DIR" % name] = os.path.join(scratch, folder)
    os.environ["PYROM_PACKS"] = "kbk"
    os.environ.setdefault("ROM24_LOGGING_LEVEL", "WARNING")
    os.environ.pop("PYROM_DISCORD_WEBHOOK", None)
    sys.path.insert(0, _SRC)
    from rom24 import db, packs

    packs.load_pack_code()
    db.boot_db()


def _owner(kind: object, key: object) -> str:
    if key not in getattr(kind, "table"):  # noqa: B009
        return "missing"
    layers = getattr(kind, "_layers").get(key)  # noqa: B009 the registry's own record of who added what
    return "kbk" if layers and layers[-1].source.startswith("kbk/") else "stock"


def here(names: dict[str, list[str]]) -> dict[str, dict[str, str]]:
    """Each name's status: "kbk", "stock" or "missing"."""
    from rom24 import const, instance, interp, prog_triggers, special

    found: dict[str, dict[str, str]] = {}
    found["commands"] = {name: _owner(interp.COMMANDS, name) for name in names["commands"]}
    spells = {}
    for name in names["spells"]:
        row = const.skill_table.get(name)
        spells[name] = _owner(const.SPELLS, name) if row is not None and getattr(row, "spell_fun", None) else "missing"
    found["spells"] = spells
    found["specials"] = {name: _owner(special.SPECIALS, name) for name in names["specials"]}
    # A prog is written when every vnum whose converted row names it has code.
    named: dict[str, list[tuple[str, int]]] = {}
    for start, templates in (
        ("object ", instance.item_templates),
        ("", instance.npc_templates),
        ("", instance.room_templates),
    ):
        for vnum, thing in templates.items():
            for trigger, name in thing.packs["kbk"].progs.items():
                named.setdefault(name, []).append((start + {"sac": "sacrifice"}.get(trigger, trigger), vnum))
    progs = {}
    for name in names["progs"]:
        keys = named.get(name)
        if not keys:
            progs[name] = "no area here names it"
        else:
            progs[name] = "kbk" if all(key in prog_triggers.PROGS.table for key in keys) else "missing"
    found["progs"] = progs
    return found


def markdown(status: dict[str, dict[str, str]]) -> str:
    """Turn the status of each kind into a markdown table, then a list of the missing names of each kind."""
    lines = [
        "# What of KBK is here",
        "",
        'Made by `tools/port_status.py`; do not edit by hand. "stock" means core\'s',
        "thing of the same name answers: check that it does what KBK's does.",
        "",
        "| Kind | KBK has | kbk | stock | missing | other |",
        "| --- | --- | --- | --- | --- | --- |",
    ]
    for kind, names in status.items():
        counts = Counter(names.values())
        other = sum(n for word, n in counts.items() if word not in ("kbk", "stock", "missing"))
        lines.append(
            "| %s | %d | %d | %d | %d | %d |"
            % (kind, len(names), counts["kbk"], counts["stock"], counts["missing"], other)
        )
    for kind, names in status.items():
        missing = [name for name, word in names.items() if word == "missing"]
        if missing:
            lines += ["", "## Missing %s (%d)" % (kind, len(missing)), "", ", ".join(missing)]
    return "\n".join(lines) + "\n"


def main(argv: list[str] | None = None) -> int:
    """Command line: print the table of what of KBK is here, and with --write also save it to a file. Gives 0."""
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("src", help="KBK's src folder")
    parser.add_argument("--write", help="write the markdown table to this file")
    args = parser.parse_args(argv)
    names = kbk_names(args.src)
    _boot()
    text = markdown(here(names))
    if args.write:
        with open(args.write, "w", encoding="utf-8") as fp:
            fp.write(text)
    print(text.split("\n## ")[0])
    return 0


if __name__ == "__main__":
    sys.exit(main())
