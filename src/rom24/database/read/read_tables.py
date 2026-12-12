from __future__ import annotations

import json
import logging
import os
from typing import TYPE_CHECKING

from pydantic import ValidationError

from rom24 import const, interp, loading, sections, settings
from rom24.database.tracker import tables

if TYPE_CHECKING:
    from rom24.database.tracker import SaveToken
    from rom24.living import Living

logger = logging.getLogger(__name__)


# A table as it will be: rows by key, or (size_table) a list.
type _Rows = dict[str | int, object] | list[object]


def _stage(locs: list[str], extn: str, live: bool, replaces: dict[str, set[str]]) -> list[tuple[SaveToken, _Rows]]:
    """Read and check every table file, and return the tables to be.
    ``replaces``: the tables that each folder's pack replaces whole.

    No table is touched here, so an error leaves every table as it was.
    At boot (``live`` False) a file that is not JSON is logged and skipped;
    in a live reload it raises, so the reload keeps the old tables. A bad
    row raises in both: ValueError names the file, the row and the field of
    each mistake. Only the row that is left after every override is checked
    against its class: an earlier pack's row may not know a field of it.
    """
    staged: list[tuple[SaveToken, _Rows]] = []
    overrides: list[str] = []
    for tok in tables:
        items: list[object] = []
        rows: dict[str | int, object] = {}
        paths: dict[str | int, str] = {}  # each row's file
        mistakes: dict[str, list[str]] = {}  # of each file
        for loc in locs:
            if tok.name in replaces.get(loc, ()):
                items.clear()
                rows.clear()
                paths.clear()
                mistakes.clear()
            path = "%s%s" % (os.path.join(loc, tok.name), extn)
            if not os.path.isfile(path):
                continue
            try:
                with open(path, "r") as fp:
                    data = json.load(fp)
            except (ValueError, OSError) as exc:
                if live:
                    raise ValueError("bad table file %s: %s" % (path, exc)) from exc
                logger.error("Skipping bad table file %s: %s", path, exc)
                continue
            if tok.row is not None and not isinstance(data, dict):
                raise ValueError("bad table file %s: expected one object, each row under its key" % path)
            if isinstance(data, list):
                items.extend(data)
                continue
            wrong = mistakes.setdefault(path, [])
            for k, v in data.items():
                if isinstance(k, str) and k.isdigit():
                    k = int(k)
                override = isinstance(v, dict) and v.pop("__override__", False)
                if not isinstance(override, bool):
                    wrong.append("row %r: __override__ must be true or false, not %r" % (k, override))
                elif override and k not in rows:
                    wrong.append("row %r: __override__ is true, but no earlier pack has this row" % k)
                elif k in rows and not override:
                    raise ValueError("Table '%s' key %r defined by both %s and %s" % (tok.name, k, paths[k], path))
                elif override:
                    overrides.append("%s %r: %s over %s" % (tok.name, k, path, paths[k]))
                rows[k], paths[k] = v, path
        for k, path in paths.items():
            told = _check(tok, k, rows, path)
            if told:
                mistakes[path] += told
        if any(mistakes.values()):
            raise ValueError(
                "\n".join("bad table file %s: %s" % (path, "\n".join(wrong)) for path, wrong in mistakes.items() if wrong)
            )
        staged.append((tok, items if isinstance(tok.table, list) else rows))
    loading.report.overrides = overrides
    return staged


def _check(tok: SaveToken, key: str | int, rows: dict[str | int, object], path: str) -> list[str]:
    """Turn a row into its class, in place. Returns what is wrong with it."""
    row = rows[key]
    if tok.row is None:
        return []
    if not isinstance(row, dict):
        return ["row %r: expected one object" % key]
    if isinstance(key, str) and row.get("name", key) != key:
        return ["row %r: its name is %r" % (key, row["name"])]
    spell = const.SPELLS.source(key) if tok.table is const.skill_table and isinstance(key, str) else None
    if spell and key in const.skill_table and const.skill_table[key].spell_fun:
        return ["row %r: %s registers a spell of that name" % (key, spell)]
    try:
        rows[key] = (tok.pick(str(key), row) if tok.pick else tok.row).model_validate(row)
    except ValidationError as exc:
        told = ["row %r%s" % (key, sections.mistake(error)) for error in exc.errors()]
        folder = os.path.dirname(path) + os.sep
        if tok.pick and any(file.startswith(folder) for file, _error in loading.report.failed.values()):
            # The file with this row's class did not load, so nothing knows
            # its extra fields. That is reported; the game goes on without it.
            logger.error("%s: row %r left out, because a file of its pack failed: %s", path, key, "\n".join(told))
            del rows[key]
            return []
        return told
    return []


def read_tables(listener: Living | None = None, locs: list[str] | None = None, extn: str = settings.DATA_EXTN) -> None:
    from rom24 import packs

    replaces: dict[str, set[str]] = {}
    if locs is None:
        replaces = {pack.data_dir: pack.replaces for pack in packs.active()}
        locs = list(replaces)

    logger.info("    Loading Tables from %d location(s).", len(locs))
    if listener:
        # The game is running (tableload). Read and check every file before
        # any table is cleared, so a bad file or a key conflict keeps the
        # old tables instead of leaving the live game with empty ones.
        try:
            staged = _stage(locs, extn, True, replaces)
        except ValueError as exc:
            logger.error("Tables not reloaded; the old tables are kept: %s", exc)
            listener.send("Tables not reloaded; the old tables are kept: %s\n" % exc)
            return
        logger.debug("Clearing all tables.")
        for tok in tables:
            if not tok.filter:
                tok.table.clear()
            else:
                affected = tok.filter(tok.table)
                for k in list(tok.table.keys()):
                    if k in affected:
                        del tok.table[k]
        listener.send("Tables cleared. Rebuilding...\n")
    else:
        staged = _stage(locs, extn, False, replaces)

    for tok, rows in staged:
        if isinstance(rows, list):
            tok.table.extend(rows)
        else:
            tok.table.update(rows)

    _set_order(interp.command_order, packs.read_order("commands", locs))
    _set_order(const.skill_order, packs.read_order("skills", locs))
    interp.order_is_all = any("commands" in replaced for replaced in replaces.values())
    const.SPELLS.restore()  # an earlier read may have left some out, as below
    if any("skills" in replaced for replaced in replaces.values()):
        for name in const.skill_table.keys() - const.skill_order:
            del const.skill_table[name]
    const.sort_skill_table()
    const.link_pc_races()
    for kind, table in ((const.RACES, const.race_table), (const.GUILDS, const.guild_table)):
        for name in kind.table:
            if name not in table:
                loading.missing("%s has a class for %s %r, but no table has that row" % (kind.source(name), kind.name, name))
    for order, there, what in (
        (interp.command_order, interp.cmd_table, "command"), (const.skill_order, const.skill_table, "skill"),
    ):
        for name in order:
            if name not in there:
                loading.missing("the %s order names %r, but no pack has it" % (what, name))


def _set_order(order: dict[str, int], new: dict[str, int] | None) -> None:
    if new is not None:
        order.clear()
        order.update(new)
