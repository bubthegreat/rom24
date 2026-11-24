"""instance.py's codec keeps its OrderedDict behavior (wave 7 Task 9).

instance.py imported `from typing import *` after `from collections import
OrderedDict`, so its OrderedDict was typing's deprecated alias. Calling the
alias builds a collections.OrderedDict, and isinstance() with it matches
one, so the codec already saved and loaded real OrderedDicts. Task 9 drops
the star import (it typed the registries with the built-in generics), so
OrderedDict is collections' again. typing_ast_diff strips typing imports,
so it cannot see this change; these tests pin that the codec still sees
and builds the same objects.
"""

import collections
import typing

from rom24 import instance


def test_ordered_dict_is_the_collections_class():
    assert instance.OrderedDict is collections.OrderedDict


def test_to_json_still_tags_an_ordered_dict():
    data = collections.OrderedDict([("b", 2), ("a", 1)])
    assert instance.to_json(data) == {"__type__/OrderedDict": [["b", 2], ["a", 1]]}


def test_from_json_still_builds_a_collections_ordered_dict():
    loaded = instance.from_json({"__type__/OrderedDict": [["b", 2], ["a", 1]]})
    assert type(loaded) is collections.OrderedDict
    assert list(loaded.items()) == [("b", 2), ("a", 1)]


def test_typing_names_are_not_in_the_module():
    # Nothing in src, tools or tests read typing names through instance
    # (checked by script when the star import went).
    leaked = sorted(
        name
        for name in typing.__all__
        if name not in ("TYPE_CHECKING", "Any") and getattr(instance, name, None) is getattr(typing, name)
    )
    assert leaked == []
