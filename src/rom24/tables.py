"""The engine's lookup tables. They start empty and are filled at boot from the packs' JSON files."""

from __future__ import annotations

import logging
from collections import OrderedDict

from rom24.const import Row

logger = logging.getLogger(__name__)

# The tables below start empty. database.read.read_tables fills them in
# place from each pack's <name>.json at boot. A key that is all digits is
# read as an int (read_tables), so tables keyed by number have int keys.


class clan_type(Row):
    """One clan: its name, who-list name, hall room and whether it is independent."""

    name: str
    who_name: str
    hall: int  # the clan hall's room vnum
    independent: bool


clan_table: OrderedDict[str, clan_type] = OrderedDict()


class position_type(Row):
    """One position: its full name and short name."""

    name: str
    short_name: str


position_table: OrderedDict[int, position_type] = OrderedDict()

sex_table: OrderedDict[int, str] = OrderedDict()

# for sizes */
size_table: list[str] = []
