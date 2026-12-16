"""Shop helpers (stock act_obj.c): find the shopkeeper, price what is bought and sold, and the keeper's stock."""
from __future__ import annotations

import logging
from typing import TYPE_CHECKING, cast

from rom24 import game_utils, handler_game, instance, merc
from rom24.flags import ExtraFlag

if TYPE_CHECKING:
    from rom24.handler_item import Items
    from rom24.handler_npc import Npc
    from rom24.living import Living
    from rom24.world_classes import Shop


__author__ = "syn"

logger = logging.getLogger(__name__)

def is_twin(a: Items, b: Items) -> bool:
    """Stock's test for two copies of one stock item: the same index
    (pIndexData, here the vnum) and `!str_cmp(short_descr)` (any case)."""
    return a.vnum == b.vnum and a.short_descr.lower() == b.short_descr.lower()


# get an object from a shopkeeper's list */
def get_obj_keeper(ch: Living, keeper: Living, argument: str) -> Items | None:
    """Stock act_obj.c get_obj_keeper: the item in the keeper's stock that ``argument`` names ("2.sword" is
    the second), or None. Only items that are not worn and both ``ch`` and the keeper can see count, and a run
    of twins counts once."""
    # Stock act_obj.c get_obj_keeper (2420-2448): count visible, unworn
    # name matches in the keeper's list; after each match, skip the twins
    # that follow it, so "2.x" is the next different x.
    number, arg = game_utils.number_argument(argument)
    count = 0
    carrying = [i for i in keeper.inventory if i in instance.items]
    index = 0
    while index < len(carrying):
        obj = instance.items[carrying[index]]
        if (
            not obj.equipped_to
            and keeper.can_see_item(obj)
            and ch.can_see_item(obj)
            and game_utils.is_name(arg, obj.name)
        ):
            count += 1
            if count == number:
                return obj
            while index + 1 < len(carrying) and is_twin(
                obj, instance.items[carrying[index + 1]]
            ):
                index += 1
        index += 1

    return None


# insert an object at the right spot for the keeper */
def obj_to_keeper(item: Items, ch: Living) -> None:
    """Stock act_obj.c obj_to_keeper: put ``item``, just sold, in the keeper ``ch``'s stock after its first twin,
    at the cost that twin has. If that twin is an unlimited (inventory) item, the sold one is destroyed."""
    # Stock act_obj.c obj_to_keeper (2378-2417): ``item`` has already left
    # the seller. The first twin the keeper carries sets its cost, and the
    # item is linked in right after that twin (at the head of the list if
    # there is none); an unlimited (ITEM_INVENTORY) twin means the item is
    # destroyed instead.
    twin = None
    for t_item_id in ch.inventory:
        t_item = instance.items[t_item_id]
        if is_twin(item, t_item):
            if t_item.extra_flags & ExtraFlag.INVENTORY:
                item.extract()
                return
            item.cost = t_item.cost  # keep it standard
            twin = t_item
            break
    ch.put(item)
    if twin is not None:
        ch.inventory.remove(item.instance_id)  # ty: ignore[invalid-argument-type] a live object has an id; only a template has None, and no template is sold
        ch.inventory.insert(ch.inventory.index(twin.instance_id) + 1, item.instance_id)  # ty: ignore[invalid-argument-type] live objects have ids; only a template has None, and no template is sold or carried


def get_cost(keeper: Npc, item: Items | None, fBuy: bool) -> int:
    """Stock act_obj.c get_cost: the price of ``item`` at ``keeper``'s shop, or 0 if it has no shop. ``fBuy``:
    what the player pays (the cost times the buy profit). Otherwise what the keeper pays, which is 0 for a type
    he
    does not buy, less for each twin he has, and by charges left for a staff or wand."""
    if not item or not instance.npc_templates[keeper.vnum].pShop:
        return 0
    pShop = cast("Shop", instance.npc_templates[keeper.vnum].pShop)  # the test above returned 0 for None
    if fBuy:
        cost = game_utils.c_div(item.cost * pShop.profit_buy, 100)
    else:
        cost = 0
        # buy_type holds legacy numeric item-type codes; item_type is a string.
        # Translate each code before comparing (pass strings through unchanged
        # in case an area already stored them that way).
        for itype in pShop.buy_type.values():
            wanted = merc.item_type_number.get(itype, itype)
            if item.item_type == wanted:
                cost = game_utils.c_div(item.cost * pShop.profit_sell, 100)
                break

        if not item.extra_flags & ExtraFlag.SELL_EXTRACT:
            for item2_id in keeper.inventory[:]:
                item2 = instance.items[item2_id]
                # Stock act_obj.c get_cost 2477-2486: each twin halves the
                # price if it is ITEM_INVENTORY, else takes a quarter off.
                if is_twin(item, item2):
                    if item2.extra_flags & ExtraFlag.INVENTORY:
                        cost = game_utils.c_div(cost, 2)
                    else:
                        cost = game_utils.c_div(cost * 3, 4)
    if item.item_type == merc.ITEM_STAFF or item.item_type == merc.ITEM_WAND:
        # A staff's or wand's value[1] and value[2] are its charges, numbers
        # (only value[3], the spell, is a name).
        if item.value[1] == 0:
            cost = game_utils.c_div(cost, 4)
        else:
            cost = game_utils.c_div(cost * cast("int", item.value[2]), cast("int", item.value[1]))
    return cost


# * Shopping commands.
def find_keeper(ch: Living) -> Npc | None:
    """Stock act_obj.c find_keeper: the shopkeeper in the room of ``ch``, or None. Tells ``ch`` if there is
    none ("You can't do that here."), and the keeper speaks if the shop is closed or he cannot see ``ch``."""
    pShop = None
    for keeper_id in ch.in_room.people[:]:  # ty: ignore[missing-union-attribute] a shopper in no room raises AttributeError here, as before: stock find_keeper (act_obj.c 2319) walks the NULL in_room's people
        keeper = instance.characters[keeper_id]
        if not keeper.is_npc():
            continue  # players have no vnum / pShop
        keeperTemplate = instance.npc_templates[cast("Npc", keeper).vnum]  # Npc: the is_npc() test above skipped a player (see Living.is_npc)
        if keeperTemplate.pShop:
            pShop = keeperTemplate.pShop
            break
    if not pShop:
        ch.send("You can't do that here.\n")
        return None
    # * Undesirables.
    # if not IS_NPC(ch) and IS_SET(ch.act, PLR_KILLER):
    #    keeper.do_say("Killers are not welcome!")
    #    keeper.do_yell("%s the KILLER is over here!\n" % ch.name)
    #    return None
    # if not IS_NPC(ch) and IS_SET(ch.act, PLR_THIEF):
    #    keeper.do_say("Thieves are not welcome!")
    #    keeper.do_yell("%s the THIEF is over here!\n" % ch.name)
    #    return None
    # * Shop hours.
    if handler_game.time_info.hour < pShop.open_hour:
        keeper.do_say("Sorry, I am closed. Come back later.")  # ty: ignore[possibly-unresolved-reference] the loop above sets pShop only with keeper (then breaks), and the test above returned when pShop is unset
        return None
    if handler_game.time_info.hour > pShop.close_hour:
        keeper.do_say("Sorry, I am closed. Come back tomorrow.")  # ty: ignore[possibly-unresolved-reference] the loop above sets pShop only with keeper (then breaks), and the test above returned when pShop is unset
        return None
    # * Invisible or hidden people.
    if not keeper.can_see(ch):  # ty: ignore[possibly-unresolved-reference] the loop above sets pShop only with keeper (then breaks), and the test above returned when pShop is unset
        keeper.do_say("I don't trade with folks I can't see.")  # ty: ignore[possibly-unresolved-reference] the loop above sets pShop only with keeper (then breaks), and the test above returned when pShop is unset
        return None
    # Npc: the loop's is_npc() test (see Living.is_npc).
    return cast("Npc", keeper)  # ty: ignore[possibly-unresolved-reference] the loop above sets pShop only with keeper (then breaks), and the test above returned when pShop is unset
