import logging

logger = logging.getLogger(__name__)

from rom24.merc import *
from rom24 import const
from rom24 import game_utils
from rom24 import state_checks


def group_lookup(name):
    # Stock skills.c group_lookup: the first group, in group_table order,
    # whose name starts with `name` (str_prefix, so case-insensitive).
    return state_checks.prefix_lookup(const.group_table, name)


# The group functions (gn_add, gn_remove, group_add, group_remove,
# list_group_costs, list_group_chosen, parse_gen_groups) and stock's one
# check_improve live on Pc (handler_pc.py). This module keeps group_lookup.
