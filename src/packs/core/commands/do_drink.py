from __future__ import annotations

import logging
from typing import TYPE_CHECKING, cast

from rom24 import api, const, game_utils, handler_game, hooks, instance, merc, update
from rom24.flags import AffectFlag

if TYPE_CHECKING:
    from rom24.handler_pc import Pc

logger = logging.getLogger(__name__)


def do_drink(ctx: api.CommandCtx) -> None:
    """Stock act_obj.c do_drink: drink from a drink container or fountain you can reach, or a fountain in
    the room if no name. Fails when you are very drunk, not thirsty or the container is empty.
    """
    ch = ctx.ch
    argument = ctx.arg
    argument, arg = game_utils.read_word(argument)
    obj = None
    if not arg:
        for f_id in ch.in_room.items:  # ty: ignore[missing-union-attribute] a drinker in no room raises AttributeError here, as before: stock do_drink (act_obj.c 1146) walks the NULL in_room's contents
            f = instance.items[f_id]
            if f.item_type == merc.ITEM_FOUNTAIN:
                obj = f
                break
        if not obj:
            ch.send("Drink what?\n")
            return
    else:
        obj = ch.get_item_here(arg)
        if not obj:
            ch.send("You can't find it.\n")
            return
    if hooks.refused(ch, "use", obj):
        return

    if (
        not ch.is_npc() and cast("Pc", ch).condition[merc.COND_DRUNK] > 10
    ):  # Pc: not is_npc() on the line (see Living.is_npc)
        ch.send("You fail to reach your mouth.  *Hic*\n")
        return
    amount = 0
    liquid = -1
    # Stock act_obj.c do_drink: value[2] is a liq_table index, a negative
    # one is a bug reset to 0 (water), and the serving size is
    # liq_affect[4]. The port keeps the liquid NAME in value[2] and names
    # the serving size liq_type.ssize, so an unknown name is the bad case.
    if obj.item_type == merc.ITEM_FOUNTAIN:
        liquid = obj.value[2]
        if liquid not in const.liq_table:
            logger.warning("BUG: Do_drink: bad liquid number %s.", liquid)
            liquid = obj.value[2] = "water"
        amount = const.liq_table[liquid].ssize * 3
    elif obj.item_type == merc.ITEM_DRINK_CON:
        if (
            cast("int", obj.value[1]) <= 0
        ):  # a drink container (item type tested above): value[1] is its amount, a number
            ch.send("It is already empty.\n")
            return
        liquid = obj.value[2]
        if liquid not in const.liq_table:
            logger.warning("BUG: Do_drink: bad liquid number %s.", liquid)
            liquid = obj.value[2] = "water"
        amount = const.liq_table[liquid].ssize
        amount = min(
            amount, cast("int", obj.value[1])
        )  # a drink container (item type tested above): value[1] is its amount, a number
    else:
        ch.send("You can't drink from that.\n")
        return
    if (
        not ch.is_npc() and not ch.is_immortal() and cast("Pc", ch).condition[merc.COND_FULL] > 45
    ):  # Pc: not is_npc() on the line (see Living.is_npc)
        ch.send("You're too full to drink more.\n")
        return
    handler_game.act("$n drinks $T from $p.", ch, obj, const.liq_table[liquid].name, merc.TO_ROOM)
    handler_game.act("You drink $T from $p.", ch, obj, const.liq_table[liquid].name, merc.TO_CHAR)
    update.gain_condition(ch, merc.COND_DRUNK, game_utils.c_div(amount * const.liq_table[liquid].proof, 36))
    update.gain_condition(ch, merc.COND_FULL, game_utils.c_div(amount * const.liq_table[liquid].full, 4))
    # thirst can be negative (e.g. "slime mold juice", "blood", "salt
    # water"), so this dividend is not provably non-negative; use c_div to
    # stay bit-for-bit faithful to stock's truncating `/`.
    update.gain_condition(
        ch,
        merc.COND_THIRST,
        game_utils.c_div(amount * const.liq_table[liquid].thirst, 10),
    )
    update.gain_condition(ch, merc.COND_HUNGER, game_utils.c_div(amount * const.liq_table[liquid].food, 2))
    if (
        not ch.is_npc() and cast("Pc", ch).condition[merc.COND_DRUNK] > 10
    ):  # Pc: not is_npc() on the line (see Living.is_npc)
        ch.send("You feel drunk.\n")
    if (
        not ch.is_npc() and cast("Pc", ch).condition[merc.COND_FULL] > 40
    ):  # Pc: not is_npc() on the line (see Living.is_npc)
        ch.send("You are full.\n")
    if (
        not ch.is_npc() and cast("Pc", ch).condition[merc.COND_THIRST] > 40
    ):  # Pc: not is_npc() on the line (see Living.is_npc)
        ch.send("Your thirst is quenched.\n")
    if obj.value[3] != 0:
        # The drink was poisoned !
        af = handler_game.AFFECT_DATA()
        handler_game.act("$n chokes and gags.", ch, None, None, merc.TO_ROOM)
        ch.send("You choke and gag.\n")
        af.where = merc.TO_AFFECTS
        af.type = "poison"
        af.level = game_utils.number_fuzzy(amount)
        af.duration = 3 * amount
        af.location = merc.APPLY_NONE
        af.modifier = 0
        af.bitvector = AffectFlag.POISON
        ch.affect_join(af)
    if (
        cast("int", obj.value[0]) > 0
    ):  # a fountain or drink container (item types tested above): value[0] is its capacity, a number
        obj.value[1] -= amount  # ty: ignore[unsupported-operator] a fountain or drink container (item types tested above): value[1] is its amount, a number; an augmented assignment cannot take a cast; a name raises TypeError, as before
    return


api.register("drink", do_drink, pos=merc.POS_RESTING, level=0, log=merc.LOG_NORMAL, show=1)
