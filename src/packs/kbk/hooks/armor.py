"""Armor in KBK: it cuts damage, and a blow does not miss by a roll (fight.c)."""

from __future__ import annotations

import struct
from typing import TYPE_CHECKING

from rom24 import api, game_utils, merc, state_checks

if TYPE_CHECKING:
    from rom24.living import Living

PER_PERCENT = -75.0  # KBK merc.h AC_PER_ONE_PERCENT_DECREASE_DAMAGE


def _f(x: float) -> float:
    """``x`` as a C float: KBK reckons the cut in single precision."""
    return struct.unpack("f", struct.pack("f", x))[0]


def redux(ac: int) -> float:
    """KBK fight.c calculate_ac_redux 1414-1431: the share of damage that
    armor takes, 1% for each 75 points, and toward 100% past 75%."""
    if ac > PER_PERCENT * 75:
        return _f(_f(_f(ac) / _f(PER_PERCENT)) / _f(100))
    widening = int(-1 * PER_PERCENT * 75 * 25)  # a C long
    return _f(_f(game_utils.c_div(widening, ac) + 100) / _f(100))


def cut(dam: int, ac: int) -> int:
    """KBK fight.c damage 1463: `dam -= dam * calculate_ac_redux(ac)`."""
    return int(_f(_f(dam) - _f(_f(dam) * redux(ac))))


@api.hook(api.hooks.armor_cut)
def armor_cut(victim: Living, dam: int, dam_type: int) -> int:
    """KBK fight.c damage_newer 1446-1463. Its switch is on dt, the attack,
    and only skills 1 to 3 would match DAM_PIERCE, DAM_BASH and DAM_SLASH: a
    blow's dt is TYPE_HIT and more, and here a skill's is its name. So every
    hit and spell meets the armor against magic."""
    return cut(dam, state_checks.GET_AC(victim, merc.AC_EXOTIC))


@api.hook(api.hooks.swing_missed)
def swing_missed(ch: Living, victim: Living, dt: int | str, dam_type: int, skill: int) -> bool:
    """KBK fight.c one_hit_new rolls no blow against armor."""
    return False


@api.hook(api.hooks.armor_times)
def armor_times(slot: str) -> int | None:
    """KBK handler.c apply_ac 2076-2117: a ring counts once; the rest as stock."""
    return 1 if slot in ("left_finger", "right_finger") else None
