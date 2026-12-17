"""Reads each pack's table JSON files at boot and fills the engine's tables from them."""

from __future__ import annotations

import json
import logging
import os
from dataclasses import dataclass
from typing import TYPE_CHECKING, cast

from pydantic import ValidationError

from rom24 import const, interp, loading, packs, registry, sections, settings
from rom24.database.tracker import tables

if TYPE_CHECKING:
    from collections.abc import Callable, Iterable

    from rom24.database.tracker import SaveToken

logger = logging.getLogger(__name__)

# A table as it will be: rows by key, or (size_table) a list.
type _Rows = dict[str | int, object] | list[object]


@dataclass
class Staged:
    """Tables that are read and checked."""

    rows: dict[str, _Rows]  # each table's name to what it will hold
    swap: Callable[[], None]  # puts them in the live ones' place; cannot fail


def stage(chosen: list[packs.Pack]) -> Staged:
    """Read and check the tables and the orders of those packs. ValueError
    names the file, the row and the field of each mistake, and nothing is
    changed.

    Only the row that is left after every override is checked against its
    class: an earlier pack's row may not know a field of it."""
    orders = {
        word: [(pack, order) for pack in chosen if (order := _order(pack, word)) is not None]
        for word in packs.ORDER_FILES
    }
    # For commands and skills: the names that stay of the packs before the one
    # that replaces them, and those packs.
    kept: dict[str, dict[str, int]] = {}
    before: dict[str, set[str]] = {}
    for word, found in orders.items():
        for pack, order in found:
            if word in pack.replaces:
                kept[word] = order
                before[word] = {earlier.name for earlier in chosen[: chosen.index(pack)]}

    staged: list[tuple[SaveToken, _Rows]] = []
    spell_data: dict[str, dict[str, object]] = {}
    told: list[str] = []  # for the load report
    counts: dict[str, int] = {}
    for tok in tables:
        rows, owners = _merge(tok, chosen, told)
        if tok.name == "skill_table":
            spell_data = _spell_data(tok, rows, owners)
        if tok.name == "skill_table" and "skills" in kept:
            for name in [n for n, pack in owners.items() if pack.name in before["skills"] and n not in kept["skills"]]:
                del rows[name], owners[name]
        for pack in owners.values():
            counts[pack.name] = counts.get(pack.name, 0) + 1
        if isinstance(tok.table, list):
            staged.append((tok, list(rows.values())))
            continue
        _check(tok, rows, owners)
        staged.append((tok, rows))

    def swap() -> None:
        for tok, rows in staged:
            if isinstance(rows, list):
                tok.table[:] = rows
                continue
            for key in list(tok.filter(tok.table) if tok.filter else tok.table):
                del tok.table[key]
            tok.table.update(rows)
        for order, word in ((interp.command_order, "commands"), (const.skill_order, "skills")):
            if orders[word]:
                order.clear()
                order.update(orders[word][-1][1])
        interp.hidden.clear()
        const.spell_data.clear()
        const.spell_data.update(spell_data)
        const.SPELLS.restore()  # an earlier read may have left some out, or changed some
        for name in spell_data:
            const.spell_shown(name, const.SPELLS.layers(name)[-1].thing)
        for kind, word in ((interp.COMMANDS, "commands"), (const.SPELLS, "skills")):
            gone = {
                name
                for name in kind.table
                if word in kept
                and name not in kept[word]
                and (kind.source(name) or registry.ENGINE).split("/")[0] in before[word]
            }
            if word == "commands":
                interp.hidden |= gone
            else:
                for name in gone & const.skill_table.keys():
                    if const.skill_table[name].spell_fun:
                        del const.skill_table[name]
            if word in kept:
                told.append(
                    "%s: %s replaces those of %s; %d hidden"
                    % (word, orders[word][-1][0].name, ", ".join(sorted(before[word])), len(gone))
                )
        # Spells register before the rows: put them all in order for prefixes.
        const.sort_skill_table()
        const.link_pc_races()
        loading.report.overrides = told
        loading.report.rows = counts
        loading.missing("tables", _missing())

    return Staged({tok.name: rows for tok, rows in staged}, swap)


def _order(pack: packs.Pack, word: str) -> dict[str, int] | None:
    """Each name's place in a pack's order file, if it has one."""
    path = os.path.join(pack.data_dir, packs.ORDER_FILES[word])
    if not os.path.isfile(path):
        return None
    names = _read(path)
    if not isinstance(names, list) or not all(isinstance(name, str) for name in names) or len(set(names)) != len(names):
        raise ValueError("%s: expected a list of different names" % path)
    return {name: place for place, name in enumerate(names)}


def _read(path: str) -> object:
    try:
        with open(path, encoding="utf-8") as fp:
            return json.load(fp)
    except (ValueError, OSError) as exc:
        raise ValueError("bad table file %s: %s" % (path, exc)) from exc


def _path(tok: SaveToken, pack: packs.Pack) -> str:
    return os.path.join(pack.data_dir, tok.name + settings.DATA_EXTN)


def _merge(
    tok: SaveToken, chosen: list[packs.Pack], told: list[str]
) -> tuple[dict[str | int, object], dict[str | int, packs.Pack]]:
    """One table's rows from every pack's file, and the pack each is from. A
    list's entries count as rows 0, 1, ..."""
    rows: dict[str | int, object] = {}
    owners: dict[str | int, packs.Pack] = {}
    lines: list[str] = []
    for pack in chosen:
        if tok.name in pack.replaces:
            rows.clear()
            owners.clear()
            lines = ["%s: %s replaces all before it" % (tok.name, pack.name)]
        path = _path(tok, pack)
        if not os.path.isfile(path):
            continue
        data = _read(path)
        if isinstance(tok.table, list) and isinstance(data, list):
            for value in data:
                owners[len(rows)], rows[len(rows)] = pack, value
            continue
        if not isinstance(data, dict):
            raise ValueError("bad table file %s: expected one object, each row under its key" % path)
        wrong: list[str] = []
        for name, value in data.items():
            key = int(name) if isinstance(name, str) and name.isdigit() else name
            override = isinstance(value, dict) and value.pop("__override__", False)
            if not isinstance(override, bool):
                wrong.append("row %r: __override__ must be true or false, not %r" % (key, override))
            elif override and _spells_of_code(tok, key, pack, chosen):
                # An earlier pack's code has the spell: the row changes its numbers (_spell_data).
                lines.append("%s %r: %s over %s" % (tok.name, key, pack.name, const.SPELLS.source(str(key))))
                value = {**cast("dict[str, object]", rows.get(key, {})), **value, "__override__": True}
            elif override and key not in rows:
                wrong.append("row %r: __override__ is true, but no earlier pack has this row" % key)
            elif key in rows and not override:
                raise ValueError(
                    "Table '%s' key %r defined by both %s and %s" % (tok.name, key, _path(tok, owners[key]), path)
                )
            elif override:
                lines.append("%s %r: %s over %s" % (tok.name, key, pack.name, owners[key].name))
            rows[key], owners[key] = value, pack
        if wrong:
            raise ValueError("bad table file %s: %s" % (path, "\n".join(wrong)))
    told += lines
    return rows, owners


def _spells_of_code(tok: SaveToken, key: str | int, pack: packs.Pack, chosen: list[packs.Pack]) -> bool:
    """Whether the live spell of that name is from the code of a pack before
    ``pack``."""
    if tok.name != "skill_table" or not isinstance(key, str) or key not in const.SPELLS.registered():
        return False
    return (const.SPELLS.source(key) or registry.ENGINE).split("/")[0] in {
        one.name for one in chosen[: chosen.index(pack)]
    }


def _spell_data(
    tok: SaveToken, rows: dict[str | int, object], owners: dict[str | int, packs.Pack]
) -> dict[str, dict[str, object]]:
    """Take the rows that change a spell of code out of ``rows``, checked."""
    found: dict[str, dict[str, object]] = {}
    mistakes: list[str] = []
    for key in [key for key, row in rows.items() if isinstance(row, dict) and row.get("__override__")]:
        row = {
            name: value for name, value in cast("dict[str, object]", rows.pop(key)).items() if name != "__override__"
        }
        path = _path(tok, owners.pop(key))
        try:
            found[str(key)] = const.SpellData.model_validate(row).model_dump(exclude_none=True)
        except ValidationError as exc:
            mistakes += ["bad table file %s: row %r%s" % (path, key, sections.mistake(error)) for error in exc.errors()]
    if mistakes:
        raise ValueError("\n".join(mistakes))
    return found


def _check(tok: SaveToken, rows: dict[str | int, object], owners: dict[str | int, packs.Pack]) -> None:
    """Turn each row into its class, in place."""
    mistakes: dict[str, list[str]] = {}  # of each file
    for key, pack in owners.items():
        wrong = _check_row(tok, key, rows)
        if not wrong:
            continue
        if (
            tok.pick
            and key not in tok.table
            and any(source.startswith(pack.name + "/") and source.endswith(".py") for source in loading.report.failed)
        ):
            # The file with this row's class did not load at this boot, so
            # nothing knows its extra fields. That is reported; the game
            # starts without the row.
            logger.error(
                "%s: row %r left out, because a file of its pack failed: %s", _path(tok, pack), key, "\n".join(wrong)
            )
            del rows[key]
            continue
        mistakes.setdefault(_path(tok, pack), []).extend(wrong)
    if mistakes:
        raise ValueError(
            "\n".join("bad table file %s: %s" % (path, "\n".join(wrong)) for path, wrong in mistakes.items())
        )


def _check_row(tok: SaveToken, key: str | int, rows: dict[str | int, object]) -> list[str]:
    row = rows[key]
    if tok.row is None:
        return []
    if not isinstance(row, dict):
        return ["row %r: expected one object" % key]
    if isinstance(key, str) and row.get("name", key) != key:
        return ["row %r: its name is %r" % (key, row["name"])]
    if tok.name == "skill_table" and isinstance(key, str) and key in const.SPELLS.registered():
        return ["row %r: %s registers a spell of that name" % (key, const.SPELLS.source(key))]
    try:
        rows[key] = (tok.pick(str(key), row) if tok.pick else tok.row).model_validate(row)
    except ValidationError as exc:
        return ["row %r%s" % (key, sections.mistake(error)) for error in exc.errors()]
    return []


def _missing() -> Iterable[str]:
    for kind, rows in ((const.RACES, const.race_table), (const.GUILDS, const.guild_table)):
        for name in kind.table:
            if name not in rows:
                yield "%s has a class for %s %r, but no table has that row" % (kind.source(name), kind.name, name)
    for order, there, what in (
        (interp.command_order, interp.cmd_table, "command"),
        (const.skill_order, const.skill_table, "skill"),
    ):
        for name in order:
            if name not in there:
                yield "the %s order names %r, but no pack has it" % (what, name)


def read_tables(locs: list[str] | None = None) -> None:
    """Fill the tables from the packs that are on, or from the folders
    ``locs``, each as a pack of its own. ValueError changes nothing."""
    chosen = (
        packs.active()
        if locs is None
        else [packs.Pack(name=os.path.basename(loc), version="0", path=loc) for loc in locs]
    )
    logger.info("    Loading Tables from %d location(s).", len(chosen))
    stage(chosen).swap()
