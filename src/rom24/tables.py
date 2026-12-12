from __future__ import annotations

from collections import OrderedDict, namedtuple
import logging
from typing import TYPE_CHECKING, NamedTuple

logger = logging.getLogger(__name__)

# The tables below start empty. database.read.read_tables fills them in
# place from each pack's <name>.json at boot. A key that is all digits is
# read as an int (read_tables), so tables keyed by number have int keys.
#
# Each entry type is a collections.namedtuple at run time (the `else`
# branch). For the type checker it is the NamedTuple class above it, with
# the same name and fields, so each field has its type (those of the core
# pack's <name>.json).

if TYPE_CHECKING:

    class clan_type(NamedTuple):
        name: str
        who_name: str
        hall: int  # the clan hall's room vnum
        independent: bool

else:
    clan_type = namedtuple("clan_type", "name, who_name, hall, independent")
clan_table: OrderedDict[str, clan_type] = OrderedDict()

if TYPE_CHECKING:

    class position_type(NamedTuple):
        name: str
        short_name: str

else:
    position_type = namedtuple("position_type", "name, short_name")
position_table: OrderedDict[int, position_type] = OrderedDict()

sex_table: OrderedDict[int, str] = OrderedDict()

# for sizes */
size_table: list[str] = []
