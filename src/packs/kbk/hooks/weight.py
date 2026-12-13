"""What one may carry and wield in KBK (handler.c, act_obj.c, const.c)."""

from __future__ import annotations

from typing import TYPE_CHECKING

from rom24 import api, merc

if TYPE_CHECKING:
    from rom24.living import Living

MAX_WEAR = 21  # KBK merc.h
# KBK const.c str_app (carry, wield) and dex_app (carry), strength or dexterity 0 to 25.
STR_CARRY = [0, 3, 3, 10, 25, 55, 80, 100, 150, 180, 200, 215, 230, 230, 240, 250, 265, 280, 300, 325, 350, 400, 450, 500, 550, 600]
STR_WIELD = [0, 0, 1, 4, 5, 6, 7, 9, 14, 19, 22, 26, 30, 34, 38, 42, 46, 50, 54, 58, 62, 66, 70, 75, 80, 85]
DEX_CARRY = [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 2, 2, 2, 3, 3, 4, 4, 5, 6, 7, 8, 9]


@api.hook(api.hooks.carry_count)
def carry_count(ch: Living) -> int:
    """KBK handler.c can_carry_n 1071."""
    return MAX_WEAR + ch.level // 8 + DEX_CARRY[ch.stat(merc.STAT_DEX)]


@api.hook(api.hooks.carry_weight)
def carry_weight(ch: Living) -> int:
    """KBK handler.c can_carry_w 1085."""
    return MAX_WEAR + ch.level * 8 + STR_CARRY[ch.stat(merc.STAT_STR)]


@api.hook(api.hooks.wield_weight)
def wield_weight(ch: Living) -> int:
    """KBK act_obj.c wear_obj 4535: the strength's limit as it is."""
    return STR_WIELD[ch.stat(merc.STAT_STR)]
