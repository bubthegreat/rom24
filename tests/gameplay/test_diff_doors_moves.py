"""Parity wave 4, Task 15 (the doors_moves sweep): the move cost of a room
whose sector is outside stock's movement_loss table.

Stock move_char (act_move.c 168-169) adds
movement_loss[UMIN(SECT_MAX-1, sector)] for both rooms. UMIN clamps a
sector above the table to the last entry (desert), but it does not stop
sector -1 (immort.are 1221, sewer.are 7426): stock reads outside the
array there. Global Constraints, "Out-of-range sector": the port treats a
negative sector as SECT_INSIDE (move cost 1); a sector above the table
keeps stock's clamp to desert.
"""
import pytest
from helpers import _room, make_pc, run

from rom24 import instance, merc


def _gone(pc):
    if pc.instance_id in instance.characters:
        pc.extract(True)


# (start room, direction, end room, sector of the other room): each move
# joins a room of sector -1 with a city (1) or field (2) room, whose loss is
# 2. (2 + 1) / 2 = 1 move point.
SECTOR_MINUS_ONE = [
    (1220, "up", 1221, merc.SECT_CITY),  # On the Rainbow Bridge -> 1221 (sector -1)
    (1221, "down", 1220, merc.SECT_CITY),  # 1221 (sector -1) -> 1220
    (7427, "north", 7426, merc.SECT_FIELD),  # The L-shaped room -> 7426 (sector -1)
    (7426, "south", 7427, merc.SECT_FIELD),  # 7426 (sector -1) -> 7427
]


@pytest.mark.parametrize("start, direction, end, other_sector", SECTOR_MINUS_ONE)
def test_a_negative_sector_costs_as_inside(
    discord, booted_world, start, direction, end, other_sector
):
    """Before the fix the port's Python index -1 read the last entry
    (desert, 6): (2 + 6) / 2 = 4 move points, so 196 were left. Each case
    checks its own two rooms: one has sector -1, the other the city or
    field sector (wave 4 parked minor 2)."""
    assert _room(1221).sector_type == _room(7426).sector_type == -1
    minus_one, other = (end, start) if end in (1221, 7426) else (start, end)
    assert _room(minus_one).sector_type == -1
    assert _room(other).sector_type == other_sector
    pc = make_pc(name="Diffwalker", room_vnum=start, level=51)
    try:
        pc.max_move = pc.move = 200
        run(pc, direction)
        assert pc.in_room.vnum == end
        assert pc.move == 199
    finally:
        _gone(pc)


def test_a_sector_above_the_table_keeps_stocks_desert_clamp(monkeypatch, discord, booted_world):
    """A sector at or above SECT_MAX reads the last entry, desert (6):
    stock's UMIN clamp, which is defined behavior. City (2) to it costs
    (2 + 6) / 2 = 4."""
    target = _room(3014)  # Market Square, south of the Temple Square (3005)
    monkeypatch.setattr(target, "sector_type", merc.SECT_MAX + 1)
    pc = make_pc(name="Diffwalktwo", room_vnum=3005, level=51)
    try:
        pc.max_move = pc.move = 200
        run(pc, "south")
        assert pc.in_room is target
        assert pc.move == 196
    finally:
        _gone(pc)
