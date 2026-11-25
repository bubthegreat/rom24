from __future__ import annotations

import logging
import os
import json
from typing import TYPE_CHECKING

logger = logging.getLogger(__name__)

from rom24 import const, settings
from rom24.database.tracker import tables
from rom24.settings import DATA_EXTN

if TYPE_CHECKING:
    from rom24.database.tracker import SaveToken
    from rom24.living import Living


def write_tables(listener: Living | None = None, loc: str | None = None, extn: str = DATA_EXTN) -> None:
    # settings.DATA_DIR is read when called, not bound at import, so a
    # test can point tabledump at a temporary folder.
    if loc is None:
        loc = settings.DATA_DIR
    logger.info("    Writing Tables")

    if listener:
        listener.send("Writing tables\n")
    os.makedirs(loc, 0o755, True)
    for tok in tables:
        path = "%s%s" % (os.path.join(loc, tok.name), extn)
        logger.debug("        Writing %s(%s)", tok.name, path)
        if listener:
            listener.send("\t%s\n" % tok.name)
        write_table(path, tok)


def _encode(obj: object) -> str:
    # Stock's NULL spell_fun ("reserved"); read_tables turns it back.
    # This round trip relies on tracker.skill_filter dropping every skill
    # with a real spell function: only a falsy spell_fun (None, the port's
    # spell_null, or SPELL_FUN_NULL) reaches this encoder. A real spell
    # function would raise the TypeError below.
    if obj is const.SPELL_FUN_NULL:
        return "NULL"
    raise TypeError("%r is not JSON serializable" % (obj,))


def write_table(path: str, tok: SaveToken) -> None:
    with open(path, "w") as fp:
        if tok.filter:
            fp.write(json.dumps(tok.filter(tok.table), indent=4, sort_keys=True, default=_encode))
        else:
            fp.write(json.dumps(tok.table, indent=4, sort_keys=True, default=_encode))
