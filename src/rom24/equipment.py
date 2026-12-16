from __future__ import annotations

__author__ = "syn"

import sys
import collections
import logging
from dataclasses import dataclass
from typing import TYPE_CHECKING, cast

logger = logging.getLogger(__name__)

from rom24 import instance, merc, registry

if TYPE_CHECKING:

    from rom24.handler_item import Items


@dataclass(frozen=True)
class WearSlot:
    """A place on the body that a pack adds (api.wear_slot). An object with
    its wear flag goes there when no stock place took it first."""

    flag: int  # the wear flag (api.flag(api.WearFlag, ...)) that opens it
    where: str  # what `equipment` shows before the object, padded as stock's are
    to_char: str  # what the wearer is told (act: $p is the object)
    to_room: str = ""  # what the room is told; "": nothing
    armor: int = 0  # how many times an armor's value counts there (hooks.armor_times)


def _shown(name: str, slot: WearSlot | None) -> None:
    """`equipment` lists a pack's places after stock's, while the pack is on."""
    if slot is None:
        merc.eq_slot_strings.pop(name, None)
    else:
        merc.eq_slot_strings[name] = slot.where


# A pack's places, by name, in the order its files add them. A character
# saves what it wears there by that name (player_files worn).
PLACES: registry.Kind[str, WearSlot] = registry.Kind("wear slot", {}, _shown)


def wear_slot(
    name: str, flag: int, where: str, to_char: str, to_room: str = "", armor: int = 0, *, override: bool = False
) -> WearSlot:
    """Add a place to wear things. Stock's places are tried first, then the
    packs' in the order they were added."""
    slot = WearSlot(flag, where, to_char, to_room, armor)
    PLACES.add(name, slot, override)
    return slot


# The words `equipment` and `look` show before what is worn at each of
# stock's places (act_info.c where_name); a pack's own place says its words
# itself (wear_slot). Stock's are under each pack's, and come back.
LABELS: registry.Kind[str, str] = registry.Kind("wear label", merc.eq_slot_strings)
_STOCK_PLACES = frozenset(merc.eq_slot_strings)


def wear_label(name: str, where: str) -> None:
    """Give one of stock's places other words: wear_label("waist",
    "<girt about waist>  "), padded as stock's are."""
    if name not in _STOCK_PLACES:
        raise ValueError("%r is no place of stock's (%s)" % (name, ", ".join(merc.eq_slot_strings)))
    LABELS.add(name, where, override=True)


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
        for name in PLACES.table:
            self._equipped[name] = None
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
