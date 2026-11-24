from __future__ import annotations

import logging
from typing import TYPE_CHECKING

logger = logging.getLogger(__name__)

from rom24.merc import *
from rom24 import const
from rom24 import game_utils
from rom24 import state_checks

if TYPE_CHECKING:
    from rom24.const import group_type


def group_lookup(name: str) -> group_type | None:
    # Stock skills.c group_lookup: the first group, in group_table order,
    # whose name starts with `name` (str_prefix, so case-insensitive).
    return state_checks.prefix_lookup(const.group_table, name)


# The group functions (gn_add, gn_remove, group_add, group_remove,
# list_group_costs, list_group_chosen, parse_gen_groups) and stock's one
# check_improve live on Pc (handler_pc.py). This module keeps group_lookup.
