from __future__ import annotations

import json
import logging
import os
from typing import TYPE_CHECKING

from rom24 import const, settings
from rom24.database.tracker import tables

if TYPE_CHECKING:
    from rom24.living import Living

logger = logging.getLogger(__name__)

# skill_table.json spells stock's NULL spell_fun (only "reserved", const.c's
# sn-0 placeholder) as "NULL" (write_tables._encode writes it so).
_SPELL_FUN = const.skill_type._fields.index("spell_fun")


def _default_locs() -> list[str]:
    from rom24 import packs

    ordered = packs.resolve_load_order(packs.discover_packs())
    return [p.data_dir for p in ordered]


def read_tables(listener: Living | None = None, locs: list[str] | None = None, extn: str = settings.DATA_EXTN) -> None:
    if locs is None:
        locs = _default_locs()

    if listener:
        # This means the game is running. Wipe the current data.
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

    logger.info("    Loading Tables from %d location(s).", len(locs))
    for tok in tables:
        seen_source: dict[str | int, str] = {}  # key -> loc that first supplied it
        for loc in locs:
            path = "%s%s" % (os.path.join(loc, tok.name), extn)
            if not os.path.isfile(path):
                continue
            try:
                with open(path, "r") as fp:
                    data = json.load(fp)
            except (ValueError, OSError) as exc:
                logger.error("Skipping bad table file %s: %s", path, exc)
                continue
            if isinstance(data, list):
                for v in data:
                    tok.table.append(v)
                continue
            for k, v in data.items():
                if isinstance(k, str) and k.isdigit():
                    k = int(k)
                override = isinstance(v, dict) and v.pop("__override__", False)
                if k in seen_source and not override:
                    raise ValueError(
                        "Table '%s' key %r defined by both %s and %s"
                        % (tok.name, k, seen_source[k], loc)
                    )
                if k in seen_source and override:
                    logger.info("Table '%s' key %r overridden by %s", tok.name, k, loc)
                if (
                    tok.tupletype is const.skill_type
                    and isinstance(v, list)
                    and len(v) > _SPELL_FUN
                    and v[_SPELL_FUN] == "NULL"
                ):
                    # Put the one SPELL_FUN_NULL in place before the skill is
                    # built, so no skill ever holds the text: it is truthy,
                    # and stock's NULL is not a spell. (A short entry still
                    # fails in _make, as before.)
                    v = v[:_SPELL_FUN] + [const.SPELL_FUN_NULL] + v[_SPELL_FUN + 1 :]
                tok.table[k] = tok.tupletype._make(v) if tok.tupletype else v
                seen_source[k] = loc

    # Spells registered at import; table skills were just (re)added after
    # them. Put skill_table back into stock const.c order for prefix lookups.
    const.sort_skill_table()
