from __future__ import annotations

import logging
from typing import TYPE_CHECKING, cast

logger = logging.getLogger(__name__)

from rom24 import object_creator
from rom24 import handler_game
from rom24 import merc
from rom24 import interp
from rom24 import game_utils
from rom24 import instance
from rom24 import api
from rom24 import hooks
from rom24 import prog_triggers
from rom24.flags import ExtraFlag

if TYPE_CHECKING:
    from rom24.handler_room import Room


def do_drop(ctx: api.CommandCtx) -> None:
    ch = ctx.ch
    argument = ctx.arg
    found = False
    argument, arg = game_utils.read_word(argument)

    if not arg:
        ch.send("Drop what?\n")
        return
    # Stock act_obj.c do_drop 504-509: is_number (an optional sign) and atoi.
    if game_utils.is_number(arg):
        # 'drop NNNN coins'
        gold = 0
        silver = 0
        amount = game_utils.atoi(arg)
        argument, arg = game_utils.read_word(argument)
        if amount <= 0 or (
            arg != "coins" and arg != "coin" and arg != "gold" and arg != "silver"
        ):
            ch.send("Sorry, you can't do that.\n")
            return
        if hooks.refused(ch, "drop coins", None):
            return
        if arg == "coins" or arg == "coin" or arg == "silver":
            if ch.silver < amount:
                ch.send("You don't have that much silver.\n")
                return
            ch.silver -= amount
            silver = amount
        else:
            if ch.gold < amount:
                ch.send("You don't have that much gold.\n")
                return
            ch.gold -= amount
            gold = amount
        for item_id in ch.in_room.items:  # ty: ignore[missing-union-attribute] a dropper in no room raises AttributeError here, as before: stock do_drop (act_obj.c 544) walks the NULL in_room's contents
            item = instance.items[item_id]
            if item.vnum == merc.OBJ_VNUM_SILVER_ONE:
                silver += 1
                item.extract()
            elif item.vnum == merc.OBJ_VNUM_GOLD_ONE:
                gold += 1
                item.extract()
            elif item.vnum == merc.OBJ_VNUM_SILVER_SOME:
                silver += cast("int", item.value[0])  # money (the vnum test above names a money object): value[0] is its silver, a number
                item.extract()
            elif item.vnum == merc.OBJ_VNUM_GOLD_SOME:
                gold += cast("int", item.value[1])  # money (the vnum test above names a money object): value[1] is its gold, a number
                item.extract()
            elif item.vnum == merc.OBJ_VNUM_COINS:
                silver += cast("int", item.value[0])  # money (the vnum test above names a money object): value[0] is its silver, a number
                gold += cast("int", item.value[1])  # money (the vnum test above names a money object): value[1] is its gold, a number
                item.extract()
        # Stock act_obj.c do_drop 578: obj_to_room(create_money(...)).
        cast("Room", ch.in_room).put(object_creator.create_money(gold, silver))  # Room: the loop above read ch.in_room's items, which raises AttributeError for None
        handler_game.act("$n drops some coins.", ch, None, None, merc.TO_ROOM)
        ch.send("OK.\n")
        return
    # Stock act_obj.c do_drop 584: only "all" or "all.<x>" is the all form.
    if arg != "all" and not arg.startswith("all."):
        # 'drop obj'
        item = ch.get_item_carry(arg, ch)
        if not item:
            ch.send("You do not have that item.\n")
            return
        if not ch.can_drop_item(item):
            ch.send("You can't let go of it.\n")
            return
        if hooks.refused(ch, "drop", item):
            return
        ch.get(item)
        ch.in_room.put(item)  # ty: ignore[missing-union-attribute] a dropper in no room raises AttributeError here, as before: stock do_drop (act_obj.c 600) hands obj_to_room the NULL in_room, which it dereferences (handler.c 1775)
        handler_game.act("$n drops $p.", ch, item, None, merc.TO_ROOM)
        handler_game.act("You drop $p.", ch, item, None, merc.TO_CHAR)
        if prog_triggers.fire_object("drop", item, ch):
            return
        if item.extra_flags & ExtraFlag.MELT_DROP:
            handler_game.act("$p dissolves into smoke.", ch, item, None, merc.TO_ROOM)
            handler_game.act("$p dissolves into smoke.", ch, item, None, merc.TO_CHAR)
            item.extract()
    else:
        # 'drop all' or 'drop all.obj'
        found = False
        for item_id in ch.inventory[:]:
            item = instance.items[item_id]
            if (
                # Stock act_obj.c do_drop 618: is_name, not a substring.
                (len(arg) == 3 or game_utils.is_name(arg[4:], item.name))
                and ch.can_see_item(item)
                and not item.equipped_to
                and ch.can_drop_item(item)
            ):
                found = True
                if hooks.refused(ch, "drop", item):
                    continue
                ch.get(item)
                ch.in_room.put(item)  # ty: ignore[missing-union-attribute] a dropper in no room raises AttributeError here, as before: stock do_drop (act_obj.c 625) hands obj_to_room the NULL in_room, which it dereferences (handler.c 1775)
                handler_game.act("$n drops $p.", ch, item, None, merc.TO_ROOM)
                handler_game.act("You drop $p.", ch, item, None, merc.TO_CHAR)
                if prog_triggers.fire_object("drop", item, ch):
                    continue
                if item.extra_flags & ExtraFlag.MELT_DROP:
                    handler_game.act(
                        "$p dissolves into smoke.", ch, item, None, merc.TO_ROOM
                    )
                    handler_game.act(
                        "$p dissolves into smoke.", ch, item, None, merc.TO_CHAR
                    )
                    item.extract()
        if not found:
            if arg == "all":
                handler_game.act(
                    "You are not carrying anything.", ch, None, arg, merc.TO_CHAR
                )
            else:
                handler_game.act(
                    "You are not carrying any $T.", ch, None, arg[4:], merc.TO_CHAR
                )


api.register("drop", do_drop, pos=merc.POS_RESTING, level=0, log=merc.LOG_NORMAL, show=1)
