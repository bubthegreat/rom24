"""Make a new pack: a starting point for a game of one's own.

    python tools/new_pack.py <name> [--world] [--into DIR]

It copies tools/pack_template/base (and, with --world, tools/pack_template/world
over it) to DIR/<name>, with ``__PACK__`` in each file and file name changed to
the name. DIR is src/packs unless --into names another folder; a pack there is
found with PYROM_EXTRA_PACKS_DIRS=DIR. The pack's README.md tells how to grow
it; docs/building-a-mud.md tells the whole way.

The pack has one small working example of each kind: a command, a hook, a race,
a class, a spell, an area with a prog, and its tests. With --world it also
takes the place of stock's areas with a barebones world: the rooms and objects
the engine needs, a temple and a school.
"""

from __future__ import annotations

import argparse
import json
import keyword
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
TEMPLATE = pathlib.Path(__file__).resolve().parent / "pack_template"
PACKS = ROOT / "src" / "packs"
PLACEHOLDER = "__PACK__"
STOCK_GLOBALS = ROOT / "src" / "areas" / "_global"  # stock's helps and socials


def refusal(name: str, into: pathlib.Path) -> str | None:
    """Why a pack of that name cannot be made there, or None."""
    if not name.isidentifier() or keyword.iskeyword(name) or name.startswith("_"):
        return "%r is no valid name: use letters, digits and _, and start with a letter" % name
    if (into / name).exists():
        return "%s already exists" % (into / name)
    from rom24 import settings  # the extra folders of packs (PYROM_EXTRA_PACKS_DIRS)

    for folder in {into, PACKS, *map(pathlib.Path, settings.EXTRA_PACKS_DIRS)}:
        for manifest in folder.glob("*/pack.json") if folder.is_dir() else ():
            try:
                taken = json.loads(manifest.read_text(encoding="utf-8")).get("name")
            except (ValueError, OSError, AttributeError):
                continue
            if taken == name:
                return "a pack named %r already exists: %s" % (name, manifest.parent)
    return None


def files(world: bool) -> dict[pathlib.Path, pathlib.Path]:
    """Each file of the new pack (its path in the pack) and the template it comes
    from. The world's files take the place of the base's of the same path."""
    found: dict[pathlib.Path, pathlib.Path] = {}
    for part in ("base", "world") if world else ("base",):
        top = TEMPLATE / part
        for path in sorted(top.rglob("*")):
            if path.is_file() and "__pycache__" not in path.parts:
                found[path.relative_to(top)] = path
    return found


def make(name: str, into: pathlib.Path = PACKS, world: bool = False) -> pathlib.Path:
    """Write the pack and return its folder. ValueError says why it cannot."""
    why = refusal(name, into)
    if why:
        raise ValueError(why)
    pack = into / name
    for relative, template in files(world).items():
        target = pack / str(relative).replace(PLACEHOLDER, name)
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(template.read_text(encoding="utf-8").replace(PLACEHOLDER, name), encoding="utf-8")
    if world:
        copy_stock_globals(pack / "areas" / "_global")
    return pack


def copy_stock_globals(folder: pathlib.Path) -> None:
    """A world takes the place of stock's areas, and so of stock's helps and
    socials, which come with them. Give it a copy of them to edit: its own helps
    first (a help that has the keyword of one of them is left out), then the
    rest of stock's, and stock's socials."""
    helps = folder / "helps.json"
    own = json.loads(helps.read_text(encoding="utf-8"))
    keywords = {row["keyword"] for row in own}
    stock = json.loads((STOCK_GLOBALS / "helps.json").read_text(encoding="utf-8"))
    helps.write_text(
        json.dumps(own + [row for row in stock if row["keyword"] not in keywords], indent=1) + "\n", encoding="utf-8"
    )
    (folder / "socials.json").write_text((STOCK_GLOBALS / "socials.json").read_text(encoding="utf-8"), encoding="utf-8")


def main(argv: list[str] | None = None) -> int:
    """Command line: make a new pack from tools/pack_template, and print how to turn it on. Gives 2 if the name is
    not allowed.
    """
    parser = argparse.ArgumentParser(description="Make a new pack from tools/pack_template.")
    parser.add_argument("name", help="the pack's name, also its folder's: letters, digits and _")
    parser.add_argument("--world", action="store_true", help="replace stock's areas with a barebones world")
    parser.add_argument("--into", type=pathlib.Path, default=PACKS, help="the folder to make it in (src/packs)")
    args = parser.parse_args(argv)
    try:
        pack = make(args.name, args.into, args.world)
    except ValueError as exc:
        print("new_pack: %s" % exc, file=sys.stderr)
        return 2
    on = "core,%s" % args.name
    extra = "" if args.into.resolve() == PACKS.resolve() else "PYROM_EXTRA_PACKS_DIRS=%s " % args.into.resolve()
    print("Made %s." % pack)
    print("Turn it on:     %sPYROM_PACKS=%s uv run rom24" % (extra, on))
    print("Run its tests:  %sPYROM_PACKS=%s uv run pytest %s --no-cov" % (extra, on, pack / "tests"))
    print("Then read %s." % (pack / "README.md"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
