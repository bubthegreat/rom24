"""Write the game's tables to JSON files."""

from __future__ import annotations

import json
import logging
import os
from typing import TYPE_CHECKING

from rom24 import settings
from rom24.database.tracker import tables
from rom24.settings import DATA_EXTN

if TYPE_CHECKING:
    from rom24.database.tracker import SaveToken
    from rom24.living import Living

logger = logging.getLogger(__name__)


def write_tables(listener: Living | None = None, loc: str | None = None, extn: str = DATA_EXTN) -> None:
    """Write every table of tracker.tables to its own file in ``loc`` (settings.DATA_DIR if None), with ``extn`` as the
    file's ending. Makes the folder, and tells ``listener`` each table's name as it goes."""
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


def write_table(path: str, tok: SaveToken) -> None:
    """Write a table as read_tables reads it: its rows in order, each field
    by name. tracker.skill_filter drops every skill with a real spell
    function, which a file cannot hold."""
    table = tok.filter(tok.table) if tok.filter else tok.table
    if tok.row is not None:
        table = {key: row.model_dump(mode="json", exclude_defaults=True) for key, row in table.items()}
    # Before the file is opened: an error leaves the old file whole.
    text = json.dumps(table, indent=4) + "\n"
    with open(path, "w") as fp:
        fp.write(text)
