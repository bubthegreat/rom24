import logging

logger = logging.getLogger(__name__)

from rom24 import merc
from rom24 import game_utils
from rom24 import handler_ch
from rom24 import handler_game
from rom24 import handler_room
from rom24 import interp
from rom24 import api
from rom24 import object_creator
from rom24 import shop_utils
from rom24 import state_checks
from rom24 import instance


def do_buy(ctx):
    ch = ctx.ch
    argument = ctx.arg
    if not argument:
        ch.send("Buy what?\n")
        return
    if state_checks.IS_SET(ch.in_room.room_flags, merc.ROOM_PET_SHOP):
        # Stock act_obj.c do_buy 2521: smash_tilde(argument), so a "~" in
        # the pet's new name becomes "-".
        argument = game_utils.smash_tilde(argument)
        if ch.is_npc():
            return
        argument, arg = game_utils.read_word(argument)
        pRoomIndexNext = None
        # hack to make new thalos pets work
        if ch.in_room.vnum == 9621:
            if 9706 in instance.room_templates:
                pRoomIndexNext = handler_room.get_room_by_vnum(9706)
        else:
            if ch.in_room.vnum + 1 in instance.room_templates:
                pRoomIndexNext = handler_room.get_room_by_vnum(ch.in_room.vnum + 1)
        if not pRoomIndexNext:
            logger.warning("BUG: Do_buy: bad pet shop at vnum %d.", ch.in_room.vnum)
            ch.send("Sorry, you can't buy that here.\n")
            return
        old_environment = ch._environment
        try:
            ch.environment = pRoomIndexNext.instance_id
            pet = ch.get_char_room(arg)
        finally:
            ch.environment = old_environment

        if not pet or not state_checks.IS_SET(pet.act, merc.ACT_PET):
            ch.send("Sorry, you can't buy that here.\n")
            return
        if ch.pet:
            ch.send("You already own a pet.\n")
            return
        cost = 10 * pet.level * pet.level

        if (ch.silver + 100 * ch.gold) < cost:
            ch.send("You can't afford it.\n")
            return
        if ch.level < pet.level:
            ch.send("You're not powerful enough to master this pet.\n")
            return
        # haggle
        roll = game_utils.number_percent()
        if roll < ch.get_skill("haggle"):
            cost -= game_utils.c_div(game_utils.c_div(cost, 2) * roll, 100)
            ch.send("You haggle the price down to %d coins.\n" % cost)
            if ch.is_pc:
                ch.check_improve("haggle", True, 4)
        ch.deduct_cost(cost)
        pet = object_creator.create_mobile(instance.npc_templates[pet.vnum])
        pet.act.set_bit(merc.ACT_PET)
        pet.affected_by.set_bit(merc.AFF_CHARM)
        pet.comm.set_bit(merc.COMM_NOTELL | merc.COMM_NOSHOUT | merc.COMM_NOCHANNELS)

        argument, arg = game_utils.read_word(argument)
        if arg:
            pet.name = "%s %s" % (pet.name, arg)
        pet.description = "%sA neck tag says 'I belong to %s'.\n" % (
            pet.description,
            ch.name,
        )
        ch.in_room.put(pet)
        handler_ch.add_follower(pet, ch)
        pet.leader = ch.instance_id
        ch.pet = pet.instance_id
        ch.send("Enjoy your pet.\n")
        handler_game.act("$n bought $N as a pet.", ch, None, pet, merc.TO_ROOM)
        return
    else:
        keeper = shop_utils.find_keeper(ch)
        if not keeper:
            return
        number, arg = game_utils.mult_argument(argument)
        obj = shop_utils.get_obj_keeper(ch, keeper, arg)
        cost = shop_utils.get_cost(keeper, obj, True)
        if number < 1 or number > 99:
            handler_game.act("$n tells you 'Get real!", keeper, None, ch, merc.TO_VICT)
            return
        if cost <= 0 or not ch.can_see_item(obj):
            handler_game.act(
                "$n tells you 'I don't sell that -- try 'list''.",
                keeper,
                None,
                ch,
                merc.TO_VICT,
            )
            ch.reply = keeper
            return
        items = [obj]
        if not obj.flags.inventory:  # ty: ignore[missing-union-attribute] obj is an object here: shop_utils.get_cost gives 0 for None, so the cost test above returned when get_obj_keeper found none
            # Stock act_obj.c do_buy 2638-2658: count from obj along the
            # keeper's list while each next object is a twin (same index,
            # str_cmp short description); the first other object ends it.
            # The hand-over (2719-2728) takes obj and those twins.
            carrying = list(keeper.inventory)
            for t_obj_id in carrying[carrying.index(obj.instance_id) + 1 :]:  # ty: ignore[missing-union-attribute] obj is an object here: shop_utils.get_cost gives 0 for None, so the cost test above returned when get_obj_keeper found none
                if len(items) >= number:
                    break
                t_obj = instance.items[t_obj_id]
                if shop_utils.is_twin(t_obj, obj):
                    items.append(t_obj)
                else:
                    break
            if len(items) < number:
                handler_game.act(
                    "$n tells you 'I don't have that many in stock.",
                    keeper,
                    None,
                    ch,
                    merc.TO_VICT,
                )
                ch.reply = keeper
                return
        if (ch.silver + ch.gold * 100) < cost * number:
            if number > 1:
                handler_game.act(
                    "$n tells you 'You can't afford to buy that many.",
                    keeper,
                    obj,
                    ch,
                    merc.TO_VICT,
                )
            else:
                handler_game.act(
                    "$n tells you 'You can't afford to buy $p'.",
                    keeper,
                    obj,
                    ch,
                    merc.TO_VICT,
                )
            ch.reply = keeper
            return
        if obj.level > ch.level:  # ty: ignore[missing-union-attribute] obj is an object here: shop_utils.get_cost gives 0 for None, so the cost test above returned when get_obj_keeper found none
            handler_game.act(
                "$n tells you 'You can't use $p yet'.", keeper, obj, ch, merc.TO_VICT
            )
            ch.reply = keeper
            return
        if ch.carry_number + number * obj.get_number() > ch.can_carry_n():  # ty: ignore[missing-union-attribute] obj is an object here: shop_utils.get_cost gives 0 for None, so the cost test above returned when get_obj_keeper found none
            ch.send("You can't carry that many items.\n")
            return
        if ch.carry_weight + number * obj.get_weight() > ch.can_carry_w():  # ty: ignore[missing-union-attribute] obj is an object here: shop_utils.get_cost gives 0 for None, so the cost test above returned when get_obj_keeper found none
            ch.send("You can't carry that much weight.\n")
            return
        # haggle
        roll = game_utils.number_percent()
        if not obj.flags.sell_extract and roll < ch.get_skill("haggle"):  # ty: ignore[missing-union-attribute] obj is an object here: shop_utils.get_cost gives 0 for None, so the cost test above returned when get_obj_keeper found none
            cost -= game_utils.c_div(game_utils.c_div(obj.cost, 2) * roll, 100)  # ty: ignore[missing-union-attribute] obj is an object here: shop_utils.get_cost gives 0 for None, so the cost test above returned when get_obj_keeper found none
            handler_game.act("You haggle with $N.", ch, None, keeper, merc.TO_CHAR)
            if ch.is_pc:
                ch.check_improve("haggle", True, 4)

        if number > 1:
            handler_game.act("$n buys $p[[%d]]." % number, ch, obj, None, merc.TO_ROOM)
            handler_game.act(
                "You buy $p[[%d]] for %d silver." % (number, cost * number),
                ch,
                obj,
                None,
                merc.TO_CHAR,
            )
        else:
            handler_game.act("$n buys $p.", ch, obj, None, merc.TO_ROOM)
            handler_game.act(
                "You buy $p for %d silver." % cost, ch, obj, None, merc.TO_CHAR
            )

        ch.deduct_cost(cost * number)
        keeper.gold += game_utils.c_div(cost * number, 100)
        keeper.silver += cost * number - game_utils.c_div(cost * number, 100) * 100
        if obj.flags.inventory:  # ty: ignore[missing-union-attribute] obj is an object here: shop_utils.get_cost gives 0 for None, so the cost test above returned when get_obj_keeper found none
            # Stock act_obj.c do_buy 2721-2722: unlimited stock is never
            # handed over; each copy is a new object.
            items = [
                object_creator.create_item(instance.item_templates[obj.vnum], obj.level)  # ty: ignore[missing-union-attribute] obj is an object here: shop_utils.get_cost gives 0 for None, so the cost test above returned when get_obj_keeper found none
                for _ in range(number)
            ]
        for t_obj in items:
            if not obj.flags.inventory:  # ty: ignore[missing-union-attribute] obj is an object here: shop_utils.get_cost gives 0 for None, so the cost test above returned when get_obj_keeper found none
                keeper.get(t_obj)
            # Stock act_obj.c do_buy 2730-2732: a timer the shop gave (no
            # HAD_TIMER) is cleared, then HAD_TIMER is.
            if t_obj.timer > 0 and not t_obj.flags.had_timer:  # ty: ignore[missing-union-attribute] items holds obj and its twins, or new copies of obj; obj is an object here (shop_utils.get_cost gives 0 for None, so the cost test above returned)
                t_obj.timer = 0
            t_obj.flags.had_timer = False  # ty: ignore[missing-union-attribute] items holds obj and its twins, or new copies of obj; obj is an object here (shop_utils.get_cost gives 0 for None, so the cost test above returned)
            ch.put(t_obj)
            if cost < t_obj.cost:  # ty: ignore[missing-union-attribute] items holds obj and its twins, or new copies of obj; obj is an object here (shop_utils.get_cost gives 0 for None, so the cost test above returned)
                t_obj.cost = cost


api.register("buy", do_buy, pos=merc.POS_RESTING, level=0, log=merc.LOG_NORMAL, show=1)
