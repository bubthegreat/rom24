"""Parity wave 5 Task 2: a P reset skips a carried container after a
failed reset, as stock does.

db.c reset_room 1342-1350 (the 'P' case) gives up on

    (obj_to->in_room == NULL && !last)

Stock's obj->in_room is set only by obj_to_room (handler.c 1773-1781):
an object a character carries, or one inside another object, has none.
The port's ``in_room`` walks up through the carrier to its room. So after
a reset that failed (``last`` false), the port filled the newest copy of
a container that a mob carries, and stock did not. The RNG trace showed
it as an extra ``fuzzy`` (create_object's level, db.c 1355) or an extra
``range 0 4`` (the limit roll, db.c 1345) in the census_rooms_05 and
weather sweeps.
"""

import io
from types import SimpleNamespace

import pytest
from helpers import _room, spawn_item, spawn_mob

from rom24 import db, instance, merc, rng_trace, stock_rng

MOB_VNUM = 3068


def _unused_item_vnum(item_type=None):
    return next(
        vnum
        for vnum, tpl in instance.item_templates.items()
        if not instance.instances_by_item.get(vnum) and (item_type is None or tpl.item_type == item_type)
    )


def _reset(command, arg1, arg2=0, arg3=0, arg4=0):
    return SimpleNamespace(command=command, arg1=arg1, arg2=arg2, arg3=arg3, arg4=arg4)


@pytest.fixture
def trace(monkeypatch):
    buf = io.StringIO()
    monkeypatch.setattr(rng_trace, "out", buf)
    return buf


@pytest.fixture
def carried_box(booted_world):
    """The newest copy of a container, carried by a mob (no stock in_room)."""
    mob = spawn_mob(MOB_VNUM, _room(3014))
    box = spawn_item(_unused_item_vnum(merc.ITEM_CONTAINER), mob)
    yield box
    mob.extract(True)


@pytest.mark.parametrize("limit", [-1, 1])
def test_a_p_reset_after_a_failed_reset_skips_a_carried_container(carried_box, trace, limit):
    """limit -1: stock would fill it (a fuzzy draw); limit 1 with a copy in
    the world: stock would roll number_range(0, 4). Stock does neither."""
    item_vnum = _unused_item_vnum()
    elsewhere = spawn_item(item_vnum, _room(3001)) if limit == 1 else None
    area = SimpleNamespace(player_count=0)
    try:
        stock_rng.srandom(4)
        last, level, npc = db.p_reset(area, _reset("P", item_vnum, limit, carried_box.vnum, 1), False, 0, None)
        assert last is False
        assert carried_box.inventory == []
        assert trace.getvalue() == ""
    finally:
        if elsewhere is not None:
            elsewhere.extract()


def test_a_p_reset_after_a_good_reset_still_fills_a_carried_container(carried_box, trace):
    """With last TRUE (the G reset that gave the mob its box worked), stock
    fills the carried box: obj_to->in_room == NULL is checked only with
    !last."""
    item_vnum = _unused_item_vnum()
    area = SimpleNamespace(player_count=0)
    stock_rng.srandom(4)
    last, level, npc = db.p_reset(area, _reset("P", item_vnum, -1, carried_box.vnum, 1), True, 0, None)
    assert last is True
    assert len(carried_box.inventory) == 1
    assert [line.split()[:3] for line in trace.getvalue().splitlines() if line.split()[5] == "p_reset"] == [
        ["fuzzy", str(carried_box.level), "-"]
    ]
