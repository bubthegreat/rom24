"""What a coin weighs in KBK (merc.h)."""

from __future__ import annotations

from typing import TYPE_CHECKING

from rom24 import api

if TYPE_CHECKING:
    from rom24.living import Living

GOLD_PER_POUND = 300  # KBK merc.h 208


@api.hook(api.hooks.carried_weight)
def carried_weight(ch: Living) -> int:
    """KBK merc.h 3287 get_carry_weight: what one carries, and a pound for
    each 300 gold coins. KBK has no silver in a purse."""
    return ch.carry_weight + ch.gold // GOLD_PER_POUND


@api.hook(api.hooks.money_weight)
def money_weight(gold: int, silver: int) -> int:
    """KBK handler.c create_money 2947-2975: one gold coin weighs nothing,
    and more weigh a pound for each 300. KBK has no silver."""
    del silver
    return 0 if gold == 1 else gold // GOLD_PER_POUND
