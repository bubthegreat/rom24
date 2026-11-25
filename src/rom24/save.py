from __future__ import annotations

import os
import json
from collections import OrderedDict
import logging
from typing import TYPE_CHECKING

logger = logging.getLogger(__name__)

from rom24 import const
from rom24 import instance
from rom24 import handler_pc

if TYPE_CHECKING:
    from rom24.handler_item import Items
    from rom24.living import Descriptor, Living


def area_pickler() -> None:
    pass


def legacy_load_char_obj(d: Descriptor, name: str) -> tuple[bool, handler_pc.Pc]:
    # New-character branch of stock save.c load_char_obj. nanny.con_get_name
    # only reaches this when handler_pc.Pc.load_stub found no modern pfile,
    # so stock's fread_char path (and the once-mirrored LEGACY_PLAYER_DIR
    # on-disk format it read) never runs here; there is no migration path
    # from it left in this port (see Wave 3 Task 4 report). Stock's new
    # character is a human (load_char_obj) of class 0, the mage (new_char
    # zeroes it); CON_GET_NEW_RACE / CON_GET_NEW_CLASS replace both.
    ch = handler_pc.Pc(name)
    ch.guild = const.guild_table["mage"]
    ch.desc = d
    d.character = ch
    ch.send = d.send  # ty: ignore[invalid-assignment] the character's output goes straight to its connection (nanny does the same); the two send methods differ only in their parameter's name
    return False, ch


# unused
def recursive_item_jsonify(
    item_to_json: Items,
    inv_dir: str | None = None,
    equip_dir: str | None = None,
    is_equipment: bool = False,
    is_in_inventory: bool = False,
) -> None:
    if is_equipment:
        to_equipped = json.dumps(
            item_to_json, default=instance.to_json, indent=4, sort_keys=True
        )
        if not equip_dir:
            raise ValueError("Must have an equip_dir.")
        equip_write = os.path.join(equip_dir, f"{item_to_json.instance_id}.json")
        with open(equip_write, "w") as eq:
            eq.write(to_equipped)
        if item_to_json.inventory:
            for item_id in item_to_json.inventory[:]:
                new_item = instance.items[item_id]
                recursive_item_jsonify(new_item, equip_dir=equip_dir, is_equipment=True)
        else:
            return
    if is_in_inventory:
        to_inventory = json.dumps(
            item_to_json, default=instance.to_json, indent=4, sort_keys=True
        )
        if not inv_dir:
            raise ValueError("Must have an inv_dir.")
        inventory_write = os.path.join(inv_dir, f"{item_to_json.instance_id}.json")
        with open(inventory_write, "w") as inv:
            inv.write(to_inventory)
        if item_to_json.inventory:
            for item_id in item_to_json.inventory[:]:
                new_item = instance.items[item_id]
                recursive_item_jsonify(new_item, inv_dir=inv_dir, is_in_inventory=True)
        else:
            return


# unused
def get_if_diff(s1: object, s2: object) -> object:
    return s1 if s1 != s2 else s2


# unused
def fwrite_item(
    ch: Living, item: Items, contained_by: Items | None = None, equip_loc: str | None = None
) -> OrderedDict[str, object]:
    # TODO make this eq-ified
    odict: OrderedDict[str, object] = OrderedDict()
    odict["instance_id"] = item.instance_id
    odict["Vnum"] = item.vnum
    odict["Enchanted"] = item.enchanted
    odict["Name"] = item.name
    odict["ShD"] = item.short_descr
    odict["Desc"] = item.description
    odict["EqpT"] = item.equips_to
    odict["IatR"] = item.item_attributes
    odict["IrsT"] = item.item_restrictions
    odict["WeaT"] = item.weapon_attributes
    odict["WeaF"] = item.equips_to
    odict["Ityp"] = item.item_type
    odict["Wt"] = item.weight
    odict["Cond"] = item.condition
    odict["Lev"] = item.level
    odict["timer"] = item.timer
    odict["cost"] = item.cost
    odict["Val"] = item.value

    odict["affected"] = [a for a in item.affected if a.type >= 0]  # ty: ignore[unsupported-operator] dead code (no caller): a spell-name type raises TypeError, as before (wave-7 backlog, dead code)
    odict["ExDe"] = {ed.keyword: ed.description for ed in item.extra_descr}
    if equip_loc:
        odict["to_loc"] = equip_loc
    if contained_by:
        odict["In"] = contained_by.instance_id
    if item.inventory:
        odict["inventory"] = [fwrite_item(ch, o, item) for o in item.inventory]  # ty: ignore[invalid-argument-type] dead code (no caller): it passes an object's id where it reads the object, so it raises AttributeError, as before (wave-7 backlog, dead code)
    return odict

