from __future__ import annotations

import json
import logging
import os
from typing import TYPE_CHECKING

from pydantic import ValidationError

from rom24 import const, sections, settings
from rom24.database.tracker import tables

if TYPE_CHECKING:
    from rom24.database.tracker import SaveToken
    from rom24.living import Living

logger = logging.getLogger(__name__)


def _default_locs() -> list[str]:
    from rom24 import packs

    ordered = packs.resolve_load_order(packs.discover_packs())
    return [p.data_dir for p in ordered]


# One staged write: (key, value) sets table[key]; (None, value) appends to a list table.
type _Op = tuple[str | int | None, object]


def _stage(locs: list[str], extn: str, live: bool) -> list[tuple[SaveToken, list[_Op]]]:
    """Read and check every table file, and return the writes to make.

    No table is touched here, so an error leaves every table as it was.
    At boot (``live`` False) a file that is not JSON is logged and skipped;
    in a live reload it raises, so the reload keeps the old tables. A bad
    row raises in both: ValueError names the file, the row and the field of
    each mistake in the file.
    """
    staged: list[tuple[SaveToken, list[_Op]]] = []
    for tok in tables:
        ops: list[_Op] = []
        seen_source: dict[str | int, str] = {}  # key -> loc that first supplied it
        for loc in locs:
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
                ops.extend((None, v) for v in data)
                continue
            mistakes: list[str] = []
            for k, v in data.items():
                if isinstance(k, str) and k.isdigit():
                    k = int(k)
                override = isinstance(v, dict) and v.pop("__override__", False)
                if not isinstance(override, bool):
                    mistakes.append("row %r: __override__ must be true or false, not %r" % (k, override))
                elif override and k not in seen_source:
                    mistakes.append("row %r: __override__ is true, but no earlier pack has this row" % k)
                if k in seen_source and not override:
                    raise ValueError(
                        "Table '%s' key %r defined by both %s and %s"
                        % (tok.name, k, seen_source[k], loc)
                    )
                if k in seen_source and override:
                    logger.info("Table '%s' key %r overridden by %s", tok.name, k, loc)
                if tok.row is not None:
                    cls = tok.pick(str(k), v) if tok.pick and isinstance(v, dict) else tok.row
                    try:
                        v = cls.model_validate(v)
                    except ValidationError as exc:
                        mistakes += ["row %r%s" % (k, sections.mistake(error)) for error in exc.errors()]
                ops.append((k, v))
                seen_source[k] = loc
            if mistakes:
                raise ValueError("bad table file %s: %s" % (path, "\n".join(mistakes)))
        staged.append((tok, ops))
    return staged


def read_tables(listener: Living | None = None, locs: list[str] | None = None, extn: str = settings.DATA_EXTN) -> None:
    if locs is None:
        locs = _default_locs()

    logger.info("    Loading Tables from %d location(s).", len(locs))
    if listener:
        # The game is running (tableload). Read and check every file before
        # any table is cleared, so a bad file or a key conflict keeps the
        # old tables instead of leaving the live game with empty ones.
        try:
            staged = _stage(locs, extn, live=True)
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
        staged = _stage(locs, extn, live=False)

    for tok, ops in staged:
        for k, v in ops:
            if k is None:
                tok.table.append(v)
            else:
                tok.table[k] = v

    # Spells registered at import; table skills were just (re)added after
    # them. Put skill_table back into stock const.c order for prefix lookups.
    const.sort_skill_table()
    const.link_pc_races()
    for kind, table in ((const.RACES, const.race_table), (const.GUILDS, const.guild_table)):
        for name in kind.table:
            if name not in table:
                logger.error("%s has a class for %s %r, but no table has that row.", kind.source(name), kind.name, name)
