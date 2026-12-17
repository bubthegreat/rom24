"""Skill groups (stock skills.c): finding a group by name. The other group functions are on Pc."""

from __future__ import annotations

import logging
from typing import TYPE_CHECKING

from rom24 import const, state_checks

if TYPE_CHECKING:
    from rom24.const import group_type

logger = logging.getLogger(__name__)


def group_lookup(name: str) -> group_type | None:
    """Stock skills.c group_lookup: the first group in group_table whose name starts with ``name``, ignoring case,
    or None."""
    # Stock skills.c group_lookup: the first group, in group_table order,
    # whose name starts with `name` (str_prefix, so case-insensitive).
    return state_checks.prefix_lookup(const.group_table, name)


# The group functions (gn_add, gn_remove, group_add, group_remove,
# list_group_costs, list_group_chosen, parse_gen_groups) and stock's one
# check_improve live on Pc (handler_pc.py). This module keeps group_lookup.
