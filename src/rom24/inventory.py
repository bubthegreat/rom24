"""What a room, character or container holds: the ids it carries, and a character's carry limits."""
from __future__ import annotations

import logging
from typing import TYPE_CHECKING

from rom24 import hooks, instance, merc
from rom24.flags import ActFlag

if TYPE_CHECKING:
    from rom24.living import Living

logger = logging.getLogger(__name__)


class Inventory:
    """The mixin that holds the instance ids of what a room, character or container carries, and the carry weight and
    count."""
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
        """The characters held here, as instance ids."""
        return tuple(
            char_id for char_id in self.inventory if char_id in instance.characters
        )

    @property
    def items(self) -> tuple[int, ...]:
        """The objects held here, as instance ids."""
        return tuple(item_id for item_id in self.inventory if item_id in instance.items)

    # Only a character carries (stock can_carry_n takes a CHAR_DATA).
    def can_carry_n(self: Living) -> int:
        """Stock handler.c can_carry_n: how many objects this character may carry. 1000 for an immortal, 0 for a pet,
        else the carry_count hook."""
        if not self.is_npc() and self.level >= merc.LEVEL_IMMORTAL:
            return 1000
        if self.is_npc() and self.act & ActFlag.PET:
            return 0
        return hooks.carry_count(self)

    # * Retrieve a character's carry capacity.
    def can_carry_w(self: Living) -> int:
        """Stock handler.c can_carry_w: how much weight this character may carry. A huge limit for an immortal, 0 for a
        pet, else the carry_weight hook."""
        if not self.is_npc() and self.level >= merc.LEVEL_IMMORTAL:
            return 10000000
        if self.is_npc() and self.act & ActFlag.PET:
            return 0
        return hooks.carry_weight(self)
