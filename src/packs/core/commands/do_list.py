import logging

logger = logging.getLogger(__name__)

from rom24 import game_utils
from rom24 import shop_utils
from rom24 import state_checks
import collections
from rom24 import merc
from rom24 import handler_room
from rom24 import interp
from rom24 import api
from rom24 import instance


def do_list(ctx):
    ch = ctx.ch
    argument = ctx.arg
    if state_checks.IS_SET(ch.in_room.room_flags, merc.ROOM_PET_SHOP):
        # hack to make new thalos pets work
        pRoomIndexNext = None
        if ch.in_room.vnum == 9621:
            if 9706 in instance.room_templates:
                pRoomIndexNext = handler_room.get_room_by_vnum(9706)
        else:
            if ch.in_room.vnum + 1 in instance.room_templates:
                pRoomIndexNext = handler_room.get_room_by_vnum(ch.in_room.vnum + 1)
        if not pRoomIndexNext:
            logger.warn("BUG: Do_list: bad pet shop at vnum %d.", ch.in_room.vnum)
            ch.send("You can't do that here.\n")
            return
        found = False
        for pet_id in pRoomIndexNext.people[:]:
            pet = instance.characters[pet_id]
            if pet.act.is_set(merc.ACT_PET):
                if not found:
                    found = True
                    ch.send("Pets for sale:\n")
                ch.send(
                    "[[%2d]] %8d - %s\n"
                    % (pet.level, 10 * pet.level * pet.level, pet.short_descr)
                )
        if not found:
            ch.send("Sorry, we're out of pets right now.\n")
        return
    else:
        keeper = shop_utils.find_keeper(ch)
        if not keeper:
            return
        argument, arg = game_utils.read_word(argument)
        items = collections.OrderedDict()
        for item_id in keeper.inventory[:]:
            item = instance.items[item_id]
            cost = shop_utils.get_cost(keeper, item, True)
            if (
                not item.equipped_to
                and ch.can_see_item(item)
                and cost > 0
                and (not arg or arg in item.name.lower())
            ):
                if item.flags.shop_inventory:
                    # Unlimited stock: stock lists each one on its own line,
                    # never merged with another item's count. Key on the
                    # instance so it cannot collide with the counted-item
                    # bucket below, and keep the actual item (not its vnum)
                    # so rendering below works.
                    items[("inventory", item.instance_id)] = (item, -1)
                else:
                    k = (item.vnum, item.short_descr)
                    if k not in items:
                        items[k] = [item, 1]
                    else:
                        items[k][1] += 1
        if not items:
            ch.send("You can't buy anything here.\n")
            return
        ch.send("[[Lv Price Qty]] Item\n")
        for k, p in items.items():
            item, count = p
            cost = shop_utils.get_cost(keeper, item, True)
            ch.send(
                "[[%2d %5d %2s ]] %s"
                % (
                    item.level,
                    cost,
                    ("--" if item.flags.shop_inventory else count),
                    item.short_descr,
                )
            )
            if ch.act.is_set(merc.PLR_OMNI):
                ch.send("(%d)" % item.vnum)
            ch.send("\n")


api.register("list", do_list, pos=merc.POS_RESTING, level=0, log=merc.LOG_NORMAL, show=1)
