"""interp.py and hotfix.py keep their behavior without the typing star import (wave 7 Task 11).

Both files imported `from typing import *`. In interp.py it ran after
`from collections import OrderedDict`, so interp's OrderedDict was typing's
deprecated alias. Calling the alias builds a collections.OrderedDict, so
cmd_table was already a real OrderedDict. Task 11 drops both star imports
(the annotations now use the built-in generics), so interp's OrderedDict is
collections' again. typing_ast_diff strips typing imports, so it cannot see
this change; these tests pin that the command table and the hotfix
registries are the same objects as before.
"""

import collections
import typing

from rom24 import hotfix, interp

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


def test_hotfix_registries_are_plain_dicts():
    assert type(hotfix.tracked_files) is dict
    assert type(hotfix.modified_files) is dict


def test_typing_names_are_not_in_the_modules():
    # Nothing in src, tools or tests read typing names through interp or
    # hotfix (checked by script when the star imports went).
    for module in (interp, hotfix):
        leaked = sorted(
            name
            for name in typing.__all__
            if name not in ("TYPE_CHECKING", "cast") and getattr(module, name, None) is getattr(typing, name)
        )
        assert leaked == [], module.__name__
