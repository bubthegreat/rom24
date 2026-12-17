from __future__ import annotations

import logging
from typing import TYPE_CHECKING, cast

from rom24 import api, game_utils, handler_room, instance, merc, shop_utils
from rom24.flags import ActFlag, ExtraFlag, PlrFlag, RoomFlag
from rom24.miniboa import terminal

if TYPE_CHECKING:
    from rom24.handler_room import Room

logger = logging.getLogger(__name__)


def do_list(ctx: api.CommandCtx) -> None:
    """Stock act_obj.c do_list: in a pet shop list the pets with their price (10 x level squared). In a
    shop list its goods, with optional name filter.
    """
    ch = ctx.ch
    argument = ctx.arg
    if ch.in_room.room_flags & RoomFlag.PET_SHOP:  # ty: ignore[missing-union-attribute] a character in no room raises AttributeError here, as before: stock do_list (act_obj.c 2746) reads the NULL in_room's room_flags
        # hack to make new thalos pets work
        pRoomIndexNext = None
        if (
            cast("Room", ch.in_room).vnum == 9621
        ):  # Room: the room_flags test above read ch.in_room, which raises AttributeError for None
            if 9706 in instance.room_templates:
                pRoomIndexNext = handler_room.get_room_by_vnum(9706)
        else:
            if (
                cast("Room", ch.in_room).vnum + 1 in instance.room_templates
            ):  # Room: the room_flags test above read ch.in_room, which raises AttributeError for None
                pRoomIndexNext = handler_room.get_room_by_vnum(
                    cast("Room", ch.in_room).vnum + 1
                )  # Room: the room_flags test above read ch.in_room, which raises AttributeError for None
        if not pRoomIndexNext:
            logger.warning(
                "BUG: Do_list: bad pet shop at vnum %d.", cast("Room", ch.in_room).vnum
            )  # Room: the room_flags test above read ch.in_room, which raises AttributeError for None
            ch.send("You can't do that here.\n")
            return
        found = False
        for pet_id in pRoomIndexNext.people[:]:
            pet = instance.characters[pet_id]
            if pet.act & ActFlag.PET:
                if not found:
                    found = True
                    ch.send("Pets for sale:\n")
                ch.send(
                    # Stock act_obj.c 2775-2776: the short description as typed.
                    "[[%2d]] %8d - %s\n" % (pet.level, 10 * pet.level * pet.level, terminal.as_typed(pet.short_descr))
                )
        if not found:
            ch.send("Sorry, we're out of pets right now.\n")
        return
    else:
        keeper = shop_utils.find_keeper(ch)
        if not keeper:
            return
        argument, arg = game_utils.read_word(argument)
        # Stock act_obj.c do_list 2798-2836: walk the keeper's list. A
        # visible, unworn object with a price that passes the is_name
        # filter gets a line; unlimited stock shows "--", and otherwise the
        # twins that follow it are counted into its line (obj moves on to
        # the last twin, whose level the line shows; the price is the
        # first's).
        found = False
        carrying = [i for i in keeper.inventory if i in instance.items]
        index = 0
        while index < len(carrying):
            item = instance.items[carrying[index]]
            index += 1
            cost = shop_utils.get_cost(keeper, item, True)
            if (
                item.equipped_to
                or not ch.can_see_item(item)
                or cost <= 0
                or (arg and not game_utils.is_name(arg, item.name))
            ):
                continue
            if not found:
                found = True
                ch.send("[[Lv Price Qty]] Item\n")
            if item.extra_flags & ExtraFlag.INVENTORY:
                count = "--"
            else:
                count = 1
                while index < len(carrying) and shop_utils.is_twin(item, instance.items[carrying[index]]):
                    item = instance.items[carrying[index]]
                    index += 1
                    count += 1
            # Stock act_obj.c 2828-2829: the short description as typed.
            ch.send("[[%2d %5d %2s ]] %s" % (item.level, cost, count, terminal.as_typed(item.short_descr)))
            if not ch.is_npc() and ch.act & PlrFlag.OMNI:  # ACT_GAIN on a mob
                ch.send("(%d)" % item.vnum)
            ch.send("\n")
        if not found:
            ch.send("You can't buy anything here.\n")


api.register("list", do_list, pos=merc.POS_RESTING, level=0, log=merc.LOG_NORMAL, show=1)
