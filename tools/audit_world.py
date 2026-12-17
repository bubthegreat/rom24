"""Audit a game's world: its exits, doors, keys and resets.

    uv run --no-sync python tools/audit_world.py [stock] [kbk] [--packs P,Q]
        [--json] [--notes]

Each game boots in a child process with its own temporary folders, as
tools/exercise.py boots one (``stock`` is PYROM_PACKS=core, ``kbk`` is
PYROM_PACKS=kbk; ``--packs`` names any other set). The child writes what the
audit needs as JSON; then ``audit`` reads it. Nothing here knows one pack from
another.

Errors, which a player meets as a broken world:

- an exit to a room vnum that does not exist;
- a locked door with no key (the exit's flags, or a 'D' reset, lock it):
  its other side takes a key and it does not, or nothing opens it at all (no
  key, no pick: stock do_pick will not pick a key of -1 or a pickproof
  lock, and no pass door: nopass);
- a key vnum that no object has, a door on one side but not the other;
- a reset that names a mob, an object, a room, an exit or a door that does
  not exist, and a 'G' or 'E' with no 'M' before it in its area.

Notes, which are often meant (mazes, slides, one-way portals):

- a one-way exit: A leads to B, and B has no way back to A in the reverse
  direction;
- an exit to vnum 0 or less (stock fix_exits: it leads nowhere, quietly);
- a locked door with no key on either side that a pick or pass door opens
  (a thief's door, or one a prog opens);
- a door whose two sides reset to different states (open, closed, locked);
- a room that no exit or portal reaches from the rooms where the engine puts
  characters (area_loader_json.NEEDED);
- two areas whose vnum ranges overlap.

The exit status is 1 when a game has an error.
"""

from __future__ import annotations

import argparse
import dataclasses
import json
import os
import subprocess
import sys
import tempfile
from collections import deque
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
GAMES = {"stock": "core", "kbk": "kbk"}  # as tools/play_check.py PACKS
DIRS = ("north", "east", "south", "west", "up", "down")  # merc.dir_name
REVERSE = {"north": "south", "east": "west", "south": "north", "west": "east", "up": "down", "down": "up"}

type Snapshot = dict[str, Any]


@dataclasses.dataclass(frozen=True)
class Finding:
    """One problem or note found in a world: its kind and the text that names the place."""

    kind: str  # "exit to missing room"
    text: str  # "3001 north -> 9999"

    @property
    def key(self) -> str:
        """The finding as one line, `kind: text`. Findings are compared and counted by it."""
        return "%s: %s" % (self.kind, self.text)


@dataclasses.dataclass
class Report:
    """What one game's audit found: the errors a player would meet, and the notes that are only worth a look."""

    errors: list[Finding] = dataclasses.field(default_factory=list)
    notes: list[Finding] = dataclasses.field(default_factory=list)


# --- the world, from a booted game ---------------------------------------------


def snapshot() -> Snapshot:
    """What the audit needs of the world that is booted, as plain data."""
    from rom24 import area_loader_json, instance  # noqa: PLC0415 (the game is booted first)
    from rom24.flags import ExitFlag, names  # noqa: PLC0415

    flag_names = {int(value): name for name, value in names(ExitFlag).items()}

    def exit_flags(value: int) -> list[str]:
        return [flag_names.get(1 << bit, "bit_%d" % bit) for bit in range(64) if value >> bit & 1]

    rooms: dict[int, Any] = {}
    for vnum, room in instance.room_templates.items():
        exits = {
            DIRS[door]: {"to": found.to_room_vnum, "key": found.key, "flags": exit_flags(int(found.exit_info))}
            for door, found in enumerate(room.exit)
            if found is not None
        }
        rooms[vnum] = {"area": room.area, "exits": exits}
    return {
        "start_rooms": list(area_loader_json.NEEDED),
        "areas": {
            name: {"min_vnum": area.min_vnum, "max_vnum": area.max_vnum}
            for name, area in instance.area_templates.items()
        },
        "rooms": rooms,
        "mobs": {vnum: mob.area for vnum, mob in instance.npc_templates.items()},
        "objects": {
            vnum: {"area": obj.area, "item_type": obj.item_type, "value": list(obj.value)}
            for vnum, obj in instance.item_templates.items()
        },
        "resets": [
            {
                "area": reset.area,
                "command": reset.command,
                "arg1": reset.arg1,
                "arg2": reset.arg2,
                "arg3": reset.arg3,
                "arg4": reset.arg4,
            }
            for area in instance.areas.values()
            for reset in area.reset_list
        ],
    }


# --- the audit -------------------------------------------------------------------


def _numbered(rows: dict[Any, Any]) -> dict[int, Any]:
    """JSON makes the vnums strings: make them numbers again."""
    return {int(vnum): row for vnum, row in rows.items()}


def audit(world: Snapshot) -> Report:
    """Check a snapshot of a booted world: its resets, exits and doors, rooms nobody can reach and areas that overlap.
    Gives the Report."""
    report = Report()
    rooms = _numbered(world["rooms"])
    mobs = _numbered(world["mobs"])
    objects = _numbered(world["objects"])
    reset_states = _check_resets(world["resets"], rooms, mobs, objects, report)
    _check_exits(rooms, objects, reset_states, report)
    report.notes += _unreachable(world, rooms, objects)
    report.notes += _overlaps(world["areas"])
    return report


_STATES = ("open", "closed", "locked")


def _check_exits(
    rooms: dict[int, Any], objects: dict[int, Any], reset_states: dict[tuple[int, str], int], report: Report
) -> None:
    errors: list[Finding] = []
    one_way: list[Finding] = []
    nowhere: list[Finding] = []
    differ: list[Finding] = []
    keyless: list[Finding] = []

    def state(vnum: int, door: str, flags: set[str]) -> int:
        """How a reset leaves the door: 0 open, 1 closed, 2 locked. A 'D'
        reset closes or locks it; KBK's exits may hold the bits themselves."""
        own = 2 if "locked" in flags else 1 if "closed" in flags else 0
        return max(own, reset_states.get((vnum, door), 0))

    for vnum in sorted(rooms):
        exits = rooms[vnum]["exits"]
        for door in DIRS:
            if door not in exits:
                continue
            found = exits[door]
            to, key, flags = found["to"], found["key"], set(found["flags"])
            where = "%d %s" % (vnum, door)
            if to is None or to <= 0:
                nowhere.append(Finding("exit to nowhere", "%s -> %s" % (where, to)))
                continue
            if to not in rooms:
                errors.append(Finding("exit to missing room", "%s -> %d" % (where, to)))
                continue
            back = rooms[to]["exits"].get(REVERSE[door])
            if state(vnum, door, flags) == 2 and key <= 0:
                other = back["key"] if back is not None and back["to"] == vnum else -1
                if other > 0:
                    errors.append(Finding("locked door with no key", "%s (the other side takes %d)" % (where, other)))
                elif (key < 0 or "pickproof" in flags) and "nopass" in flags:
                    errors.append(Finding("locked door with no key", where))
                else:
                    keyless.append(Finding("locked door only a pick or pass door opens", where))
            if key > 0 and key not in objects:
                errors.append(Finding("key is no object", "%s key %d" % (where, key)))
            if back is None:
                one_way.append(Finding("one-way exit", "%s -> %d (%d has no %s)" % (where, to, to, REVERSE[door])))
            elif back["to"] != vnum:
                one_way.append(
                    Finding("one-way exit", "%s -> %d (%d %s -> %s)" % (where, to, to, REVERSE[door], back["to"]))
                )
            elif "isdoor" in flags and "isdoor" not in back["flags"]:
                errors.append(Finding("door on one side only", "%s (%d %s is no door)" % (where, to, REVERSE[door])))
            elif "isdoor" in flags and (vnum, DIRS.index(door)) < (to, DIRS.index(REVERSE[door])):
                one, two = state(vnum, door, flags), state(to, REVERSE[door], set(back["flags"]))
                if one != two:
                    text = "%s %s, %d %s %s" % (where, _STATES[one], to, REVERSE[door], _STATES[two])
                    differ.append(Finding("door sides differ", text))
    # The resets' errors came first.
    report.errors[:0] = errors
    report.notes += one_way + nowhere + keyless + differ


def _check_resets(
    resets: list[dict[str, Any]],
    rooms: dict[int, Any],
    mobs: dict[int, Any],
    objects: dict[int, Any],
    report: Report,
) -> dict[tuple[int, str], int]:
    """Stock db.c reset_room's view of each reset. Returns how each 'D'
    reset leaves its door (0 open, 1 closed, 2 locked)."""
    states: dict[tuple[int, str], int] = {}
    numbers: dict[str, int] = {}
    has_mob: dict[str, bool] = {}
    for reset in resets:
        area, command = reset["area"], reset["command"]
        numbers[area] = numbers.get(area, 0) + 1
        where = "%s reset %d %s" % (area, numbers[area], command)
        arg1, arg2, arg3 = reset["arg1"], reset["arg2"], reset["arg3"]

        def missing(kind: str, text: str) -> None:
            report.errors.append(Finding("reset names missing " + kind, text))

        if command == "M":
            has_mob[area] = True
            if arg1 not in mobs:
                missing("mob", "%s %d" % (where, arg1))
            if arg3 not in rooms:
                missing("room", "%s room %d" % (where, arg3))
        elif command in ("O", "P", "G", "E"):
            if arg1 not in objects:
                missing("object", "%s %d" % (where, arg1))
            if command == "O" and arg3 not in rooms:
                missing("room", "%s room %d" % (where, arg3))
            if command == "P" and arg3 not in objects:
                missing("object", "%s container %d" % (where, arg3))
            if command in ("G", "E") and not has_mob.get(area):
                report.errors.append(Finding("reset gives to no mob", "%s %d" % (where, arg1)))
        elif command in ("D", "R"):
            if arg1 not in rooms:
                missing("room", "%s room %d" % (where, arg1))
            elif command == "D":
                door = DIRS[arg2]
                found = rooms[arg1]["exits"].get(door)
                if found is None:
                    missing("exit", "%s %d %s" % (where, arg1, door))
                elif "isdoor" not in found["flags"]:
                    report.errors.append(Finding("reset names no door", "%s %d %s" % (where, arg1, door)))
                else:
                    states[(arg1, door)] = arg3
    return states


def _unreachable(world: Snapshot, rooms: dict[int, Any], objects: dict[int, Any]) -> list[Finding]:
    """The rooms no exit or portal reaches from the start rooms. A portal is
    where its reset puts it: in a room ('O'), or with the mob or the object
    the last 'M' or 'O' put in a room."""
    ways: dict[int, set[int]] = {vnum: set() for vnum in rooms}
    for vnum, room in rooms.items():
        ways[vnum].update(found["to"] for found in room["exits"].values() if found["to"] in rooms)
    last_room: dict[str, int] = {}
    for reset in world["resets"]:
        if reset["command"] in ("M", "O"):
            last_room[reset["area"]] = reset["arg3"]
        obj = objects.get(reset["arg1"]) if reset["command"] in ("O", "P", "G", "E") else None
        room = last_room.get(reset["area"])
        if obj is not None and obj["item_type"] == "portal" and room in ways:
            to = obj["value"][3]
            if isinstance(to, int) and to in rooms:
                ways[room].add(to)
    seen = {vnum for vnum in world["start_rooms"] if vnum in rooms}
    todo = deque(seen)
    while todo:
        for to in ways[todo.popleft()] - seen:
            seen.add(to)
            todo.append(to)
    return [Finding("unreachable room", str(vnum)) for vnum in sorted(set(rooms) - seen)]


def _overlaps(areas: dict[str, Any]) -> list[Finding]:
    ranges = sorted(
        (name, row["min_vnum"], row["max_vnum"])
        for name, row in areas.items()
        if row["max_vnum"] >= row["min_vnum"] and row["max_vnum"] > 0
    )
    return [
        Finding("areas overlap", "%s %d-%d and %s %d-%d" % (*one, *two))
        for at, one in enumerate(ranges)
        for two in ranges[at + 1 :]
        if one[1] <= two[2] and two[1] <= one[2]
    ]


# --- the games ---------------------------------------------------------------------


def boot_snapshot(packs: str, work: Path) -> Snapshot:
    """Boot the packs in a child process, in folders of its own under ``work``."""
    env = {k: v for k, v in os.environ.items() if not k.startswith(("PYROM_", "ROM24_"))}
    for key in ("players", "system", "world", "docs", "home"):
        (work / key).mkdir(parents=True, exist_ok=True)
    env.update(
        PYROM_PACKS=packs,
        PYROM_PLAYER_DIR=str(work / "players"),
        PYROM_SYSTEM_DIR=str(work / "system"),
        PYROM_WORLD_DIR=str(work / "world"),
        PYROM_DOC_DIR=str(work / "docs"),
        HOME=str(work / "home"),
        ROM24_LOGGING_LEVEL="CRITICAL",
    )
    out = work / "snapshot.json"
    done = subprocess.run(
        [sys.executable, str(Path(__file__).resolve()), "--snapshot", str(out)],
        cwd=work,
        env=env,
        capture_output=True,
        text=True,
        check=False,
    )
    if done.returncode:
        raise RuntimeError("the game %s did not boot:\n%s" % (packs, done.stderr[-3000:]))
    with open(out, encoding="utf-8") as fp:
        found: Snapshot = json.load(fp)
    return found


def _write_snapshot(path: str) -> None:
    """In the child: boot, and write the snapshot."""
    import logging  # noqa: PLC0415

    logging.disable(logging.CRITICAL)
    sys.path.insert(0, str(ROOT / "src"))
    from rom24 import db  # noqa: PLC0415
    from rom24.packs import load_pack_code  # noqa: PLC0415

    load_pack_code()
    db.boot_db()
    with open(path, "w", encoding="utf-8") as fp:
        json.dump(snapshot(), fp)


def _summary(name: str, report: Report, all_notes: bool) -> str:
    lines = ["%s: %d errors, %d notes" % (name, len(report.errors), len(report.notes))]
    for title, findings, full in (("errors", report.errors, True), ("notes", report.notes, all_notes)):
        kinds: dict[str, int] = {}
        for finding in findings:
            kinds[finding.kind] = kinds.get(finding.kind, 0) + 1
        if kinds:
            lines.append("  %s: %s" % (title, ", ".join("%s %d" % one for one in kinds.items())))
        if full:
            lines += ["    " + finding.key for finding in findings]
    return "\n".join(lines)


def main(argv: list[str] | None = None) -> int:
    """Audit each game named (all by default) in a child process, and print the report or, with --json, JSON.
    Gives 1 if any game has an error, else 0."""
    parser = argparse.ArgumentParser(description=(__doc__ or "").split("\n\n")[0])
    parser.add_argument("games", nargs="*", help="the games: %s (default: all)" % ", ".join(GAMES))
    parser.add_argument("--packs", action="append", default=[], help="a PYROM_PACKS value to audit as a game")
    parser.add_argument("--json", action="store_true", help="print each game's errors and notes as JSON")
    parser.add_argument("--notes", action="store_true", help="list every note, not only how many")
    parser.add_argument("--snapshot", help=argparse.SUPPRESS)  # the child's part
    args = parser.parse_args(argv)
    if args.snapshot:
        _write_snapshot(args.snapshot)
        return 0
    unknown = [name for name in args.games if name not in GAMES]
    if unknown:
        parser.error("no game named %s" % ", ".join(unknown))
    games = {name: GAMES[name] for name in args.games} | {packs: packs for packs in args.packs}
    games = games or dict(GAMES)
    reports: dict[str, Report] = {}
    with tempfile.TemporaryDirectory(prefix="audit_world-") as work:
        for name, packs in games.items():
            reports[name] = audit(boot_snapshot(packs, Path(work) / name.replace(",", "_")))
    if args.json:
        data = {
            name: {"errors": [f.key for f in report.errors], "notes": [f.key for f in report.notes]}
            for name, report in reports.items()
        }
        print(json.dumps(data, indent=1))
    else:
        print("\n".join(_summary(name, report, args.notes) for name, report in reports.items()))
    return 1 if any(report.errors for report in reports.values()) else 0


if __name__ == "__main__":
    sys.exit(main())
