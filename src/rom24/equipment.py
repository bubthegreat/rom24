from __future__ import annotations

__author__ = "syn"

import sys
import collections
import logging
from typing import TYPE_CHECKING, cast

logger = logging.getLogger(__name__)

from rom24 import instance

if TYPE_CHECKING:

    from rom24.handler_item import Items


class Equipment:
    # Always None: Living keeps its worn items in slots (Equipped), and an
    # Items finds its slot through equipped_to. They are still saved.
    _equipped: None
    _equips_to: None
    _equipped_to: None

    def __init__(self) -> None:
        super().__init__()
        self._equipped = None
        self._equips_to = None
        self._equipped_to = None

    def equip(
        self,
        item: Items,
        replace: bool = False,
        verbose: bool = True,
        verbose_all: bool = True,
        to_loc: str | None = None,
    ) -> None:
        pass

    # Living.unequip is the real one; the stub keeps its parameter name.
    def unequip(self, unequip_from: int | str | Items, forced: bool = True) -> bool | None:
        pass


class Equipped:
    # Slot name to the worn item's id, or None for an empty slot.
    _equipped: collections.OrderedDict[str, int | None]

    def __init__(self, equip_dict: dict[str, int | None] | None = None) -> None:
        self._equipped = collections.OrderedDict(
            [
                ("light", None),
                ("left_finger", None),
                ("right_finger", None),
                ("neck", None),
                ("collar", None),
                ("body", None),
                ("head", None),
                ("legs", None),
                ("feet", None),
                ("hands", None),
                ("arms", None),
                ("about_body", None),
                ("waist", None),
                ("left_wrist", None),
                ("right_wrist", None),
                ("main_hand", None),
                ("off_hand", None),
                ("held", None),
                ("float", None),
            ]
        )
        if equip_dict:
            for k, v in equip_dict.items():
                self._equipped[k] = v

    @property
    def available(self) -> set[str]:
        return {slot for slot in self._equipped.keys() if not self._equipped[slot]}

    @property
    def light(self) -> Items | None:
        func_name = sys._getframe().f_code.co_name
        return cast("Items | None", instance.global_instances.get(self._equipped[func_name], None))

    @property
    def head(self) -> Items | None:
        func_name = sys._getframe().f_code.co_name
        return cast("Items | None", instance.global_instances.get(self._equipped[func_name], None))

    @property
    def neck(self) -> Items | None:
        func_name = sys._getframe().f_code.co_name
        return cast("Items | None", instance.global_instances.get(self._equipped[func_name], None))

    @property
    def collar(self) -> Items | None:
        func_name = sys._getframe().f_code.co_name
        return cast("Items | None", instance.global_instances.get(self._equipped[func_name], None))

    @property
    def left_finger(self) -> Items | None:
        func_name = sys._getframe().f_code.co_name
        return cast("Items | None", instance.global_instances.get(self._equipped[func_name], None))

    @property
    def right_finger(self) -> Items | None:
        func_name = sys._getframe().f_code.co_name
        return cast("Items | None", instance.global_instances.get(self._equipped[func_name], None))

    @property
    def body(self) -> Items | None:
        func_name = sys._getframe().f_code.co_name
        return cast("Items | None", instance.global_instances.get(self._equipped[func_name], None))

    @property
    def waist(self) -> Items | None:
        func_name = sys._getframe().f_code.co_name
        return cast("Items | None", instance.global_instances.get(self._equipped[func_name], None))

    @property
    def arms(self) -> Items | None:
        func_name = sys._getframe().f_code.co_name
        return cast("Items | None", instance.global_instances.get(self._equipped[func_name], None))

    @property
    def legs(self) -> Items | None:
        func_name = sys._getframe().f_code.co_name
        return cast("Items | None", instance.global_instances.get(self._equipped[func_name], None))

    @property
    def left_wrist(self) -> Items | None:
        func_name = sys._getframe().f_code.co_name
        return cast("Items | None", instance.global_instances.get(self._equipped[func_name], None))

    @property
    def right_wrist(self) -> Items | None:
        func_name = sys._getframe().f_code.co_name
        return cast("Items | None", instance.global_instances.get(self._equipped[func_name], None))

    @property
    def hands(self) -> Items | None:
        func_name = sys._getframe().f_code.co_name
        return cast("Items | None", instance.global_instances.get(self._equipped[func_name], None))

    @property
    def feet(self) -> Items | None:
        func_name = sys._getframe().f_code.co_name
        return cast("Items | None", instance.global_instances.get(self._equipped[func_name], None))

    @property
    def about(self) -> Items | None:
        func_name = sys._getframe().f_code.co_name
        return cast("Items | None", instance.global_instances.get(self._equipped[func_name], None))

    @property
    def main_hand(self) -> Items | None:
        func_name = sys._getframe().f_code.co_name
        return cast("Items | None", instance.global_instances.get(self._equipped[func_name], None))

    @property
    def off_hand(self) -> Items | None:
        func_name = sys._getframe().f_code.co_name
        return cast("Items | None", instance.global_instances.get(self._equipped[func_name], None))

    @property
    def held(self) -> Items | None:
        func_name = sys._getframe().f_code.co_name
        return cast("Items | None", instance.global_instances.get(self._equipped[func_name], None))

    @property
    def float(self) -> Items | None:
        func_name = sys._getframe().f_code.co_name
        return cast("Items | None", instance.global_instances.get(self._equipped[func_name], None))
