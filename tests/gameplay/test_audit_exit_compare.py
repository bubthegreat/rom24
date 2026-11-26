"""tools/stock_audit/audit_areas.py compare() on exits.

Typing wave 7, Task 20: the exit loop skips a door when stock's side is None.
It now also skips when the port's side is None, which the test just above it
already sends to "exit-missing". These tests pin the three outcomes. The stock
area files are git-ignored; without them each test skips.
"""

import os

import pytest

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


@pytest.fixture
def audit(booted_world, monkeypatch):
    if not os.path.isdir(os.path.join(ROOT, ".superpowers", "ref", "rom24b6", "area")):
        pytest.skip("the stock area files are not here")
    monkeypatch.syspath_prepend(os.path.join(ROOT, "tools", "stock_audit"))
    import audit_areas

    stock = audit_areas.StockWorld(audit_areas.Tables())
    stock.load_all()
    return audit_areas, stock


def _room_with_exit(stock):
    for vnum, room in sorted(stock.rooms.items()):
        for door, ex in enumerate(room["exit"]):
            if ex is not None:
                return vnum, door
    raise AssertionError("no stock room has an exit")


def _classes(audit_areas, stock):
    rep = audit_areas.Report()
    audit_areas.compare(stock, rep)
    return rep.classes


def test_a_matching_exit_and_a_door_with_no_exit_on_either_side_are_not_flagged(audit):
    audit_areas, stock = audit
    classes = _classes(audit_areas, stock)
    assert "exit-missing" not in classes and "exit-key" not in classes


def test_a_stock_exit_the_port_lacks_is_flagged_missing(audit):
    audit_areas, stock = audit
    vnum, door = _room_with_exit(stock)
    stock.rooms[vnum]["exit"][door] = None
    rows = _classes(audit_areas, stock)["exit-missing"]
    assert ("room %d door %d" % (vnum, door), False, True) in rows


def test_a_differing_exit_key_is_flagged(audit):
    audit_areas, stock = audit
    vnum, door = _room_with_exit(stock)
    stock.rooms[vnum]["exit"][door]["key"] += 12345
    rows = _classes(audit_areas, stock)["exit-key"]
    assert [row[0] for row in rows] == ["room %d door %d" % (vnum, door)]
