"""interp.py keeps its behavior without the typing star import (wave 7 Task 11).

It imported `from typing import *` after `from collections import
OrderedDict`, so interp's OrderedDict was typing's deprecated alias. Calling
the alias builds a collections.OrderedDict, so cmd_table was already a real
OrderedDict. Task 11 drops the star import, so interp's OrderedDict is
collections' again. typing_ast_diff strips typing imports, so it cannot see
this change; these tests pin the command table.
"""

import collections
import typing

from rom24 import interp

# The rows interp.py puts first, so they win a prefix match (stock order).
_FIRST_ROWS = [
    "north", "east", "south", "west", "up", "down", "at", "buy", "cast",
    "follow", "goto", "group", "hit", "inventory", "kill", "look", "who",
    "autolist",
]


def test_ordered_dict_is_the_collections_class():
    assert interp.OrderedDict is collections.OrderedDict


def test_cmd_table_is_a_collections_ordered_dict():
    assert type(interp.cmd_table) is collections.OrderedDict


def test_cmd_table_keeps_its_first_rows_in_order():
    assert list(interp.cmd_table)[: len(_FIRST_ROWS)] == _FIRST_ROWS


def test_typing_names_are_not_in_the_module():
    # Nothing in src, tools or tests read typing names through interp
    # (checked by script when the star import went).
    leaked = sorted(
        name
        for name in typing.__all__
        if name not in ("TYPE_CHECKING", "cast") and getattr(interp, name, None) is getattr(typing, name)
    )
    assert leaked == []
