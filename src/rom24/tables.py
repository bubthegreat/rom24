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

# various flag tables */
if TYPE_CHECKING:

    class flag_type(NamedTuple):
        name: str
        bit: int
        settable: bool

else:
    flag_type = namedtuple("flag_type", "name, bit, settable")
act_flags: OrderedDict[str, flag_type] = OrderedDict()
plr_flags: OrderedDict[str, flag_type] = OrderedDict()
affect_flags: OrderedDict[str, flag_type] = OrderedDict()
off_flags: OrderedDict[str, flag_type] = OrderedDict()
imm_flags: OrderedDict[str, flag_type] = OrderedDict()
form_flags: OrderedDict[str, flag_type] = OrderedDict()
part_flags: OrderedDict[str, flag_type] = OrderedDict()
comm_flags: OrderedDict[str, flag_type] = OrderedDict()
exit_flags: OrderedDict[str, flag_type] = OrderedDict()
vuln_flags: OrderedDict[str, flag_type] = OrderedDict()

# Register the shared flag tables so bit.Bit can serialize a short name
# reference instead of embedding the whole table. read_tables fills these
# OrderedDicts in place, preserving identity, so the references stay valid.
from rom24 import flag_registry as _flag_registry

for _flag_name, _flag_table in (
    ("act_flags", act_flags),
    ("plr_flags", plr_flags),
    ("affect_flags", affect_flags),
    ("off_flags", off_flags),
    ("imm_flags", imm_flags),
    ("form_flags", form_flags),
    ("part_flags", part_flags),
    ("comm_flags", comm_flags),
    ("exit_flags", exit_flags),
    ("vuln_flags", vuln_flags),
):
    _flag_registry.register(_flag_name, _flag_table)
