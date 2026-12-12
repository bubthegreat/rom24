from __future__ import annotations

import logging
from typing import TYPE_CHECKING

logger = logging.getLogger(__name__)

from rom24 import const
from rom24 import merc
from rom24 import instance
from rom24.flags import ActFlag

if TYPE_CHECKING:
    from rom24.living import Living


class Inventory:
    # The instance ids held: characters and objects (a room), or objects
    # (a character, a container).
    inventory: list[int]
    carry_weight: int
    carry_number: int

    def __init__(self) -> None:
        super().__init__()
        self.inventory = []
        self.carry_weight = 0
        self.carry_number = 0

    @property
    def people(self) -> tuple[int, ...]:
        return tuple(
            char_id for char_id in self.inventory if char_id in instance.characters
        )

    @property
    def items(self) -> tuple[int, ...]:
        return tuple(item_id for item_id in self.inventory if item_id in instance.items)

    # Only a character carries (stock can_carry_n takes a CHAR_DATA).
    def can_carry_n(self: Living) -> int:
        if not self.is_npc() and self.level >= merc.LEVEL_IMMORTAL:
            return 1000
        if self.is_npc() and self.act & ActFlag.PET:
            return 0
        return merc.MAX_WEAR + 2 * self.stat(merc.STAT_DEX) + self.level

    # * Retrieve a character's carry capacity.
    def can_carry_w(self: Living) -> int:
        if not self.is_npc() and self.level >= merc.LEVEL_IMMORTAL:
            return 10000000
        if self.is_npc() and self.act & ActFlag.PET:
            return 0
        return const.str_app[self.stat(merc.STAT_STR)].carry * 10 + self.level * 25
