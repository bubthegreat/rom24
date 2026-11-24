"""rom24.sys_utils.flatten: a generator that yields each leaf of nested
iterables (strings count as leaves).

Its loop read the next item with a bare next(). Since Python 3.7 (PEP 479)
a StopIteration raised inside a generator turns into RuntimeError, so the
generator raised RuntimeError at its end instead of stopping. Found while
typing sys_utils.py (wave 7 Task 8). Nothing calls flatten today. No stock
counterpart: it is a port utility.
"""

from rom24 import sys_utils


def test_flatten_yields_every_leaf_and_stops():
    assert list(sys_utils.flatten([1, [2, [3, "ab"]], (), ["c"]])) == [1, 2, 3, "ab", "c"]


def test_flatten_of_nothing_is_empty():
    assert list(sys_utils.flatten([])) == []


def test_flatten_keeps_other_types_whole():
    assert list(sys_utils.flatten([[1, (2, 3)]], ltypes=list)) == [1, (2, 3)]
