from __future__ import annotations

__author__ = "syn"

import sys
import logging
from typing import TYPE_CHECKING, Any, Literal, Self

if TYPE_CHECKING:
    from collections.abc import Callable, Iterable

logger = logging.getLogger(__name__)


class ItemFlags:
    # Each a set of flag names: the wear slots, the item attributes, the
    # item restrictions and the weapon attributes.
    _equips_to: set[str]
    _item_attributes: set[str]
    _item_restrictions: set[str]
    _weapon_attributes: set[str]

    def __init__(
        self,
        et_data: Iterable[str] | None = None,
        iaf_data: Iterable[str] | None = None,
        ir_data: Iterable[str] | None = None,
        wa_data: Iterable[str] | None = None,
    ) -> None:
        self._equips_to = set({})
        if et_data:
            self._equips_to |= set(et_data)

        self._item_attributes = set({})
        if iaf_data:
            self._item_attributes |= set(iaf_data)
        # The reset used to store ITEM_INVENTORY as "shop_inventory". Read
        # an object saved under that name as "inventory", the one name now.
        if "shop_inventory" in self._item_attributes:
            self._item_attributes -= {"shop_inventory"}
            self._item_attributes |= {"inventory"}

        self._item_restrictions = set({})
        if ir_data:
            self._item_restrictions |= set(ir_data)

        self._weapon_attributes = set({})
        if wa_data:
            self._weapon_attributes |= set(wa_data)

    @property
    def head(self) -> str | Literal[False]:
        """
        TODO: write documentation
        """
        func_name = sys._getframe().f_code.co_name
        return func_name if func_name in self._equips_to else False

    @head.setter
    def head(self, is_equippable: object) -> None:
        """
        TODO: write documentation
        """
        func_name = sys._getframe().f_code.co_name
        if is_equippable:
            self._equips_to |= {func_name}
        else:
            self._equips_to -= {func_name}

    @property
    def legs(self) -> str | Literal[False]:
        """
        TODO: write documentation
        """
        func_name = sys._getframe().f_code.co_name
        return func_name if func_name in self._equips_to else False

    @legs.setter
    def legs(self, is_equippable: object) -> None:
        """
        TODO: write documentation
        """
        func_name = sys._getframe().f_code.co_name
        if is_equippable:
            self._equips_to |= {func_name}
        else:
            self._equips_to -= {func_name}

    @property
    def feet(self) -> str | Literal[False]:
        """
        TODO: write documentation
        """
        func_name = sys._getframe().f_code.co_name
        return func_name if func_name in self._equips_to else False

    @feet.setter
    def feet(self, is_equippable: object) -> None:
        """
        TODO: write documentation
        """
        func_name = sys._getframe().f_code.co_name
        if is_equippable:
            self._equips_to |= {func_name}
        else:
            self._equips_to -= {func_name}

    @property
    def hands(self) -> str | Literal[False]:
        """
        TODO: write documentation
        """
        func_name = sys._getframe().f_code.co_name
        return func_name if func_name in self._equips_to else False

    @hands.setter
    def hands(self, is_equippable: object) -> None:
        """
        TODO: write documentation
        """
        func_name = sys._getframe().f_code.co_name
        if is_equippable:
            self._equips_to |= {func_name}
        else:
            self._equips_to -= {func_name}

    @property
    def float(self) -> str | Literal[False]:
        """
        TODO: write documentation
        """
        func_name = sys._getframe().f_code.co_name
        return func_name if func_name in self._equips_to else False

    @float.setter
    def float(self, is_equippable: object) -> None:
        """
        TODO: write documentation
        """
        func_name = sys._getframe().f_code.co_name
        if is_equippable:
            self._equips_to |= {func_name}
        else:
            self._equips_to -= {func_name}

    @property
    def left_finger(self) -> str | Literal[False]:
        """
        TODO: write documentation
        """
        func_name = sys._getframe().f_code.co_name
        return func_name if func_name in self._equips_to else False

    @left_finger.setter
    def left_finger(self, is_equippable: object) -> None:
        """
        TODO: write documentation
        """
        func_name = sys._getframe().f_code.co_name
        if is_equippable:
            self._equips_to |= {func_name}
        else:
            self._equips_to -= {func_name}

    @property
    def right_finger(self) -> str | Literal[False]:
        """
        TODO: write documentation
        """
        func_name = sys._getframe().f_code.co_name
        return func_name if func_name in self._equips_to else False

    @right_finger.setter
    def right_finger(self, is_equippable: object) -> None:
        """
        TODO: write documentation
        """
        func_name = sys._getframe().f_code.co_name
        if is_equippable:
            self._equips_to |= {func_name}
        else:
            self._equips_to -= {func_name}

    @property
    def right_wrist(self) -> str | Literal[False]:
        """
        TODO: write documentation
        """
        func_name = sys._getframe().f_code.co_name
        return func_name if func_name in self._equips_to else False

    @right_wrist.setter
    def right_wrist(self, is_equippable: object) -> None:
        """
        TODO: write documentation
        """
        func_name = sys._getframe().f_code.co_name
        if is_equippable:
            self._equips_to |= {func_name}
        else:
            self._equips_to -= {func_name}

    @property
    def left_wrist(self) -> str | Literal[False]:
        """
        TODO: write documentation
        """
        func_name = sys._getframe().f_code.co_name
        return func_name if func_name in self._equips_to else False

    @left_wrist.setter
    def left_wrist(self, is_equippable: object) -> None:
        """
        TODO: write documentation
        """
        func_name = sys._getframe().f_code.co_name
        if is_equippable:
            self._equips_to |= {func_name}
        else:
            self._equips_to -= {func_name}

    @property
    def waist(self) -> str | Literal[False]:
        """
        TODO: write documentation
        """
        func_name = sys._getframe().f_code.co_name
        return func_name if func_name in self._equips_to else False

    @waist.setter
    def waist(self, is_equippable: object) -> None:
        """
        TODO: write documentation
        """
        func_name = sys._getframe().f_code.co_name
        if is_equippable:
            self._equips_to |= {func_name}
        else:
            self._equips_to -= {func_name}

    @property
    def about_body(self) -> str | Literal[False]:
        """
        TODO: write documentation
        """
        func_name = sys._getframe().f_code.co_name
        return func_name if func_name in self._equips_to else False

    @about_body.setter
    def about_body(self, is_equippable: object) -> None:
        """
        TODO: write documentation
        """
        func_name = sys._getframe().f_code.co_name
        if is_equippable:
            self._equips_to |= {func_name}
        else:
            self._equips_to -= {func_name}

    @property
    def light(self) -> str | Literal[False]:
        """
        TODO: write documentation
        """
        func_name = sys._getframe().f_code.co_name
        return func_name if func_name in self._equips_to else False

    @light.setter
    def light(self, is_equippable: object) -> None:
        """
        TODO: write documentation
        """
        func_name = sys._getframe().f_code.co_name
        if is_equippable:
            self._equips_to |= {func_name}
        else:
            self._equips_to -= {func_name}

    @property
    def body(self) -> str | Literal[False]:
        """
        TODO: write documentation
        """
        func_name = sys._getframe().f_code.co_name
        return func_name if func_name in self._equips_to else False

    @body.setter
    def body(self, is_equippable: object) -> None:
        """
        TODO: write documentation
        """
        func_name = sys._getframe().f_code.co_name
        if is_equippable:
            self._equips_to |= {func_name}
        else:
            self._equips_to -= {func_name}

    @property
    def neck(self) -> str | Literal[False]:
        """
        TODO: write documentation
        """
        func_name = sys._getframe().f_code.co_name
        return func_name if func_name in self._equips_to else False

    @neck.setter
    def neck(self, is_equippable: object) -> None:
        """
        TODO: write documentation
        """
        func_name = sys._getframe().f_code.co_name
        if is_equippable:
            self._equips_to |= {func_name}
        else:
            self._equips_to -= {func_name}

    @property
    def collar(self) -> str | Literal[False]:
        """
        TODO: write documentation
        """
        func_name = sys._getframe().f_code.co_name
        return func_name if func_name in self._equips_to else False

    @collar.setter
    def collar(self, is_equippable: object) -> None:
        """
        TODO: write documentation
        """
        func_name = sys._getframe().f_code.co_name
        if is_equippable:
            self._equips_to |= {func_name}
        else:
            self._equips_to -= {func_name}

    @property
    def arms(self) -> str | Literal[False]:
        """
        TODO: write documentation
        """
        func_name = sys._getframe().f_code.co_name
        return func_name if func_name in self._equips_to else False

    @arms.setter
    def arms(self, is_equippable: object) -> None:
        """
        TODO: write documentation
        """
        func_name = sys._getframe().f_code.co_name
        if is_equippable:
            self._equips_to |= {func_name}
        else:
            self._equips_to -= {func_name}

    @property
    def off_hand(self) -> str | Literal[False]:
        """
        TODO: write documentation
        """
        func_name = sys._getframe().f_code.co_name
        return func_name if func_name in self._equips_to else False

    @off_hand.setter
    def off_hand(self, is_equippable: object) -> None:
        """
        TODO: write documentation
        """
        func_name = sys._getframe().f_code.co_name
        if is_equippable:
            self._equips_to |= {func_name}
        else:
            self._equips_to -= {func_name}

    @property
    def main_hand(self) -> str | Literal[False]:
        """
        TODO: write documentation
        """
        func_name = sys._getframe().f_code.co_name
        return func_name if func_name in self._equips_to else False

    @main_hand.setter
    def main_hand(self, is_equippable: object) -> None:
        """
        TODO: write documentation
        """
        func_name = sys._getframe().f_code.co_name
        if is_equippable:
            self._equips_to |= {func_name}
        else:
            self._equips_to -= {func_name}

    @property
    def held(self) -> str | Literal[False]:
        """
        TODO: write documentation
        """
        func_name = sys._getframe().f_code.co_name
        return func_name if func_name in self._equips_to else False

    @held.setter
    def held(self, is_equippable: object) -> None:
        """
        TODO: write documentation
        """
        func_name = sys._getframe().f_code.co_name
        if is_equippable:
            self._equips_to |= {func_name}
        else:
            self._equips_to -= {func_name}

    # Item Attribute Flags
    @property
    def melt_drop(self) -> str | Literal[False]:
        """
        TODO: write documentation
        """
        func_name = sys._getframe().f_code.co_name
        return func_name if func_name in self._item_attributes else False

    @melt_drop.setter
    def melt_drop(self, has_attr: object) -> None:
        """
        TODO: write documentation
        """
        func_name = sys._getframe().f_code.co_name
        if has_attr:
            self._item_attributes |= {func_name}
        else:
            self._item_attributes -= {func_name}

    @property
    def rot_death(self) -> str | Literal[False]:
        """
        TODO: write documentation
        """
        func_name = sys._getframe().f_code.co_name
        return func_name if func_name in self._item_attributes else False

    @rot_death.setter
    def rot_death(self, has_attr: object) -> None:
        """
        TODO: write documentation
        """
        func_name = sys._getframe().f_code.co_name
        if has_attr:
            self._item_attributes |= {func_name}
        else:
            self._item_attributes -= {func_name}

    @property
    def vis_death(self) -> str | Literal[False]:
        """
        TODO: write documentation
        """
        func_name = sys._getframe().f_code.co_name
        return func_name if func_name in self._item_attributes else False

    @vis_death.setter
    def vis_death(self, has_attr: object) -> None:
        """
        TODO: write documentation
        """
        func_name = sys._getframe().f_code.co_name
        if has_attr:
            self._item_attributes |= {func_name}
        else:
            self._item_attributes -= {func_name}

    @property
    def sell_extract(self) -> str | Literal[False]:
        """
        TODO: write documentation
        """
        func_name = sys._getframe().f_code.co_name
        return func_name if func_name in self._item_attributes else False

    @sell_extract.setter
    def sell_extract(self, has_attr: object) -> None:
        """
        TODO: write documentation
        """
        func_name = sys._getframe().f_code.co_name
        if has_attr:
            self._item_attributes |= {func_name}
        else:
            self._item_attributes -= {func_name}

    @property
    def magic(self) -> str | Literal[False]:
        """
        TODO: write documentation
        """
        func_name = sys._getframe().f_code.co_name
        return func_name if func_name in self._item_attributes else False

    @magic.setter
    def magic(self, has_attr: object) -> None:
        """
        TODO: write documentation
        """
        func_name = sys._getframe().f_code.co_name
        if has_attr:
            self._item_attributes |= {func_name}
        else:
            self._item_attributes -= {func_name}

    @property
    def glow(self) -> str | Literal[False]:
        """
        TODO: write documentation
        """
        func_name = sys._getframe().f_code.co_name
        return func_name if func_name in self._item_attributes else False

    @glow.setter
    def glow(self, has_attr: object) -> None:
        """
        TODO: write documentation
        """
        func_name = sys._getframe().f_code.co_name
        if has_attr:
            self._item_attributes |= {func_name}
        else:
            self._item_attributes -= {func_name}

    @property
    def hum(self) -> str | Literal[False]:
        """
        TODO: write documentation
        """
        func_name = sys._getframe().f_code.co_name
        return func_name if func_name in self._item_attributes else False

    @hum.setter
    def hum(self, has_attr: object) -> None:
        """
        TODO: write documentation
        """
        func_name = sys._getframe().f_code.co_name
        if has_attr:
            self._item_attributes |= {func_name}
        else:
            self._item_attributes -= {func_name}

    @property
    def dark(self) -> str | Literal[False]:
        """
        TODO: write documentation
        """
        func_name = sys._getframe().f_code.co_name
        return func_name if func_name in self._item_attributes else False

    @dark.setter
    def dark(self, has_attr: object) -> None:
        """
        TODO: write documentation
        """
        func_name = sys._getframe().f_code.co_name
        if has_attr:
            self._item_attributes |= {func_name}
        else:
            self._item_attributes -= {func_name}

    @property
    def lock(self) -> str | Literal[False]:
        """
        TODO: write documentation
        """
        func_name = sys._getframe().f_code.co_name
        return func_name if func_name in self._item_attributes else False

    @lock.setter
    def lock(self, has_attr: object) -> None:
        """
        TODO: write documentation
        """
        func_name = sys._getframe().f_code.co_name
        if has_attr:
            self._item_attributes |= {func_name}
        else:
            self._item_attributes -= {func_name}

    @property
    def evil(self) -> str | Literal[False]:
        """
        TODO: write documentation
        """
        func_name = sys._getframe().f_code.co_name
        return func_name if func_name in self._item_attributes else False

    @evil.setter
    def evil(self, has_attr: object) -> None:
        """
        TODO: write documentation
        """
        func_name = sys._getframe().f_code.co_name
        if has_attr:
            self._item_attributes |= {func_name}
        else:
            self._item_attributes -= {func_name}

    @property
    def invis(self) -> str | Literal[False]:
        """
        TODO: write documentation
        """
        func_name = sys._getframe().f_code.co_name
        return func_name if func_name in self._item_attributes else False

    @invis.setter
    def invis(self, has_attr: object) -> None:
        """
        TODO: write documentation
        """
        func_name = sys._getframe().f_code.co_name
        if has_attr:
            self._item_attributes |= {func_name}
        else:
            self._item_attributes -= {func_name}

    @property
    def bless(self) -> str | Literal[False]:
        """
        TODO: write documentation
        """
        func_name = sys._getframe().f_code.co_name
        return func_name if func_name in self._item_attributes else False

    @bless.setter
    def bless(self, has_attr: object) -> None:
        """
        TODO: write documentation
        """
        func_name = sys._getframe().f_code.co_name
        if has_attr:
            self._item_attributes |= {func_name}
        else:
            self._item_attributes -= {func_name}

    @property
    def non_metal(self) -> str | Literal[False]:
        """
        TODO: write documentation
        """
        func_name = sys._getframe().f_code.co_name
        return func_name if func_name in self._item_attributes else False

    @non_metal.setter
    def non_metal(self, has_attr: object) -> None:
        """
        TODO: write documentation
        """
        func_name = sys._getframe().f_code.co_name
        if has_attr:
            self._item_attributes |= {func_name}
        else:
            self._item_attributes -= {func_name}

    @property
    def had_timer(self) -> str | Literal[False]:
        """
        TODO: write documentation
        """
        func_name = sys._getframe().f_code.co_name
        return func_name if func_name in self._item_attributes else False

    @had_timer.setter
    def had_timer(self, has_attr: object) -> None:
        """
        TODO: write documentation
        """
        func_name = sys._getframe().f_code.co_name
        if has_attr:
            self._item_attributes |= {func_name}
        else:
            self._item_attributes -= {func_name}

    @property
    def burn_proof(self) -> str | Literal[False]:
        """
        TODO: write documentation
        """
        func_name = sys._getframe().f_code.co_name
        return func_name if func_name in self._item_attributes else False

    @burn_proof.setter
    def burn_proof(self, has_attr: object) -> None:
        """
        TODO: write documentation
        """
        func_name = sys._getframe().f_code.co_name
        if has_attr:
            self._item_attributes |= {func_name}
        else:
            self._item_attributes -= {func_name}

    @property
    def take(self) -> str | Literal[False]:
        """
        TODO: write documentation
        """
        func_name = sys._getframe().f_code.co_name
        return func_name if func_name in self._item_attributes else False

    @take.setter
    def take(self, has_attr: object) -> None:
        """
        TODO: write documentation
        """
        func_name = sys._getframe().f_code.co_name
        if has_attr:
            self._item_attributes |= {func_name}
        else:
            self._item_attributes -= {func_name}

    @property
    def inventory(self) -> str | Literal[False]:
        """Stock ITEM_INVENTORY (tables.c extra_flags names it "inventory"):
        a shopkeeper's unlimited stock (db.c reset_area 1419), or an index
        that has the flag (object 2384). One name for the area loader, the
        reset and every reader."""
        func_name = sys._getframe().f_code.co_name
        return func_name if func_name in self._item_attributes else False

    @inventory.setter
    def inventory(self, has_restr: object) -> None:
        func_name = sys._getframe().f_code.co_name
        if has_restr:
            self._item_attributes |= {func_name}
        else:
            self._item_attributes -= {func_name}

    # Item Restriction Flags
    @property
    def no_drop(self) -> str | Literal[False]:
        func_name = sys._getframe().f_code.co_name
        return func_name if func_name in self._item_restrictions else False

    @no_drop.setter
    def no_drop(self, has_restr: object) -> None:
        func_name = sys._getframe().f_code.co_name
        if has_restr:
            self._item_restrictions |= {func_name}
        else:
            self._item_restrictions -= {func_name}

    @property
    def no_sac(self) -> str | Literal[False]:
        func_name = sys._getframe().f_code.co_name
        return func_name if func_name in self._item_restrictions else False

    @no_sac.setter
    def no_sac(self, has_restr: object) -> None:
        func_name = sys._getframe().f_code.co_name
        if has_restr:
            self._item_restrictions |= {func_name}
        else:
            self._item_restrictions -= {func_name}

    @property
    def no_remove(self) -> str | Literal[False]:
        """
        TODO: write documentation
        """
        func_name = sys._getframe().f_code.co_name
        return func_name if func_name in self._item_restrictions else False

    @no_remove.setter
    def no_remove(self, has_restr: object) -> None:
        """
        TODO: write documentation
        """
        func_name = sys._getframe().f_code.co_name
        if has_restr:
            self._item_restrictions |= {func_name}
        else:
            self._item_restrictions -= {func_name}

    @property
    def no_uncurse(self) -> str | Literal[False]:
        """
        TODO: write documentation
        """
        func_name = sys._getframe().f_code.co_name
        return func_name if func_name in self._item_restrictions else False

    @no_uncurse.setter
    def no_uncurse(self, has_restr: object) -> None:
        """
        TODO: write documentation
        """
        func_name = sys._getframe().f_code.co_name
        if has_restr:
            self._item_restrictions |= {func_name}
        else:
            self._item_restrictions -= {func_name}

    @property
    def no_purge(self) -> str | Literal[False]:
        """
        TODO: write documentation
        """
        func_name = sys._getframe().f_code.co_name
        return func_name if func_name in self._item_restrictions else False

    @no_purge.setter
    def no_purge(self, has_restr: object) -> None:
        """
        TODO: write documentation
        """
        func_name = sys._getframe().f_code.co_name
        if has_restr:
            self._item_restrictions |= {func_name}
        else:
            self._item_restrictions -= {func_name}

    @property
    def anti_good(self) -> str | Literal[False]:
        """
        TODO: write documentation
        """
        func_name = sys._getframe().f_code.co_name
        return func_name if func_name in self._item_restrictions else False

    @anti_good.setter
    def anti_good(self, has_restr: object) -> None:
        """
        TODO: write documentation
        """
        func_name = sys._getframe().f_code.co_name
        if has_restr:
            self._item_restrictions |= {func_name}
        else:
            self._item_restrictions -= {func_name}

    @property
    def anti_evil(self) -> str | Literal[False]:
        """
        TODO: write documentation
        """
        func_name = sys._getframe().f_code.co_name
        return func_name if func_name in self._item_restrictions else False

    @anti_evil.setter
    def anti_evil(self, has_restr: object) -> None:
        """
        TODO: write documentation
        """
        func_name = sys._getframe().f_code.co_name
        if has_restr:
            self._item_restrictions |= {func_name}
        else:
            self._item_restrictions -= {func_name}

    @property
    def anti_neutral(self) -> str | Literal[False]:
        """
        TODO: write documentation
        """
        func_name = sys._getframe().f_code.co_name
        return func_name if func_name in self._item_restrictions else False

    @anti_neutral.setter
    def anti_neutral(self, has_restr: object) -> None:
        """
        TODO: write documentation
        """
        func_name = sys._getframe().f_code.co_name
        if has_restr:
            self._item_restrictions |= {func_name}
        else:
            self._item_restrictions -= {func_name}

    @property
    def no_locate(self) -> str | Literal[False]:
        """
        TODO: write documentation
        """
        func_name = sys._getframe().f_code.co_name
        return func_name if func_name in self._item_restrictions else False

    @no_locate.setter
    def no_locate(self, has_restr: object) -> None:
        """
        TODO: write documentation
        """
        func_name = sys._getframe().f_code.co_name
        if has_restr:
            self._item_restrictions |= {func_name}
        else:
            self._item_restrictions -= {func_name}

    # Weapon Attributes

    @property
    def two_handed(self) -> str | Literal[False]:
        """
        TODO: write documentation
        """
        func_name = sys._getframe().f_code.co_name
        return func_name if func_name in self._weapon_attributes else False

    @two_handed.setter
    def two_handed(self, weap_attr: object) -> None:
        """
        TODO: write documentation
        """
        func_name = sys._getframe().f_code.co_name
        if weap_attr:
            self._weapon_attributes |= {func_name}
        else:
            self._weapon_attributes -= {func_name}

    @property
    def flaming(self) -> str | Literal[False]:
        """
        TODO: write documentation
        """
        func_name = sys._getframe().f_code.co_name
        return func_name if func_name in self._weapon_attributes else False

    @flaming.setter
    def flaming(self, weap_attr: object) -> None:
        """
        TODO: write documentation
        """
        func_name = sys._getframe().f_code.co_name
        if weap_attr:
            self._weapon_attributes |= {func_name}
        else:
            self._weapon_attributes -= {func_name}

    @property
    def sharp(self) -> str | Literal[False]:
        """
        TODO: write documentation
        """
        func_name = sys._getframe().f_code.co_name
        return func_name if func_name in self._weapon_attributes else False

    @sharp.setter
    def sharp(self, weap_attr: object) -> None:
        """
        TODO: write documentation
        """
        func_name = sys._getframe().f_code.co_name
        if weap_attr:
            self._weapon_attributes |= {func_name}
        else:
            self._weapon_attributes -= {func_name}

    @property
    def frost(self) -> str | Literal[False]:
        """
        TODO: write documentation
        """
        func_name = sys._getframe().f_code.co_name
        return func_name if func_name in self._weapon_attributes else False

    @frost.setter
    def frost(self, weap_attr: object) -> None:
        """
        TODO: write documentation
        """
        func_name = sys._getframe().f_code.co_name
        if weap_attr:
            self._weapon_attributes |= {func_name}
        else:
            self._weapon_attributes -= {func_name}

    @property
    def vampiric(self) -> str | Literal[False]:
        """
        TODO: write documentation
        """
        func_name = sys._getframe().f_code.co_name
        return func_name if func_name in self._weapon_attributes else False

    @vampiric.setter
    def vampiric(self, weap_attr: object) -> None:
        """
        TODO: write documentation
        """
        func_name = sys._getframe().f_code.co_name
        if weap_attr:
            self._weapon_attributes |= {func_name}
        else:
            self._weapon_attributes -= {func_name}

    @property
    def vorpal(self) -> str | Literal[False]:
        """
        TODO: write documentation
        """
        func_name = sys._getframe().f_code.co_name
        return func_name if func_name in self._weapon_attributes else False

    @vorpal.setter
    def vorpal(self, weap_attr: object) -> None:
        """
        TODO: write documentation
        """
        func_name = sys._getframe().f_code.co_name
        if weap_attr:
            self._weapon_attributes |= {func_name}
        else:
            self._weapon_attributes -= {func_name}

    @property
    def shocking(self) -> str | Literal[False]:
        """
        TODO: write documentation
        """
        func_name = sys._getframe().f_code.co_name
        return func_name if func_name in self._weapon_attributes else False

    @shocking.setter
    def shocking(self, weap_attr: object) -> None:
        """
        TODO: write documentation
        """
        func_name = sys._getframe().f_code.co_name
        if weap_attr:
            self._weapon_attributes |= {func_name}
        else:
            self._weapon_attributes -= {func_name}

    @property
    def poison(self) -> str | Literal[False]:
        """
        TODO: write documentation
        """
        func_name = sys._getframe().f_code.co_name
        return func_name if func_name in self._weapon_attributes else False

    @poison.setter
    def poison(self, weap_attr: object) -> None:
        """
        TODO: write documentation
        """
        func_name = sys._getframe().f_code.co_name
        if weap_attr:
            self._weapon_attributes |= {func_name}
        else:
            self._weapon_attributes -= {func_name}

    # Serialization
    def to_json(
        self, outer_encoder: Callable[[Any], object] | None = None
    ) -> dict[str, dict[str, object]]:
        if outer_encoder is None:
            # The codec instance.to_json passes in. json.JSONEncoder.default,
            # taken unbound, raised TypeError (wave 7 Task 10).
            from rom24 import instance

            outer_encoder = instance.to_json

        cls_name = "__class__/" + __name__ + "." + self.__class__.__name__
        return {
            cls_name: {
                "equips_to": outer_encoder(self._equips_to),
                "item_attributes": outer_encoder(self._item_attributes),
                "item_restrictions": outer_encoder(self._item_restrictions),
                "weapon_attributes": outer_encoder(self._weapon_attributes),
            }
        }

    @classmethod
    def from_json(
        cls, data: dict[str, Any], outer_decoder: Callable[[Any], Any] | None = None
    ) -> Self | dict[str, Any]:
        if outer_decoder is None:
            # The codec instance.from_json passes in. json.JSONDecoder.decode,
            # taken unbound, raised TypeError (wave 7 Task 10).
            from rom24 import instance

            outer_decoder = instance.from_json

        cls_name = "__class__/" + __name__ + "." + cls.__name__
        if cls_name in data:
            return cls(
                et_data=outer_decoder(data[cls_name]["equips_to"]),
                iaf_data=outer_decoder(data[cls_name]["item_attributes"]),
                ir_data=outer_decoder(data[cls_name]["item_restrictions"]),
                wa_data=outer_decoder(data[cls_name]["weapon_attributes"]),
            )
        return data
