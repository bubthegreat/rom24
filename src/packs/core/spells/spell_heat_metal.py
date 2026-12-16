from __future__ import annotations

from typing import TYPE_CHECKING, cast

from rom24 import api, const, fight, game_utils, handler_game, handler_magic, hooks, instance, merc
from rom24.flags import ExtraFlag, ImmFlag, WeaponFlag

if TYPE_CHECKING:
    from rom24.living import Living


@api.spell(
    "heat metal",
    skill_level={"mage": 53, "cleric": 16, "thief": 53, "warrior": 23},
    rating={"mage": 1, "cleric": 1, "thief": 2, "warrior": 2},
    target=merc.TAR_CHAR_OFFENSIVE,
    min_pos=merc.POS_FIGHTING,
    slot=const.SLOT(516),
    min_mana=25,
    beats=18,
    noun_damage="spell",
    msg_off="!Heat Metal!",
    msg_obj="",
)
def spell_heat_metal(ctx: api.SpellCtx) -> None:
    """Stock magic.c spell_heat_metal: heat the target's metal armor and weapons. The target may drop the item
    or be burned. If nothing happens, the target only feels warm. A save cuts the burn to two thirds."""
    sn = ctx.sn
    level = ctx.level
    ch = ctx.ch
    victim = cast("Living", ctx.target)  # Living: a TAR_CHAR_OFFENSIVE spell's target is a character (see SpellCtx.target)
    fail = True
    dam = 0

    if not handler_magic.saves_spell(
        level + 2, victim, merc.DAM_FIRE
    ) and not victim.imm_flags & ImmFlag.FIRE:
        # Stock iterates victim->carrying: one list holding both worn and
        # carried objects. This port's equivalent is ch.inventory (a worn
        # item lives there too; see Task 20's equipment model).
        for item_id in list(victim.inventory):
            item = instance.items[item_id]
            # Every number_range(1, item.level) below is stock's
            # number_range(1, item->level). For a level-0 item it returns 1
            # without a draw; Python's random.randint(1, 0) would raise.
            if (
                game_utils.number_range(1, 2 * level) > item.level
                and not handler_magic.saves_spell(level, victim, merc.DAM_FIRE)
                and not item.extra_flags & ExtraFlag.NON_METAL
                and not item.extra_flags & ExtraFlag.BURN_PROOF
            ):
                if item.item_type == merc.ITEM_ARMOR:
                    if item.equipped_to:  # remove the item */
                        if (
                            victim.can_drop_item(item)
                            and game_utils.c_div(item.weight, 10)
                            < game_utils.number_range(1, 2 * victim.stat(merc.STAT_DEX))
                            and victim.unequip(item.equipped_to, True)
                        ):
                            handler_game.act(
                                "$n yelps and throws $p to the ground!",
                                victim,
                                item,
                                None,
                                merc.TO_ROOM,
                            )
                            handler_game.act(
                                "You remove and drop $p before it burns you.",
                                victim,
                                item,
                                None,
                                merc.TO_CHAR,
                            )
                            dam += game_utils.c_div(game_utils.number_range(1, item.level), 3)
                            victim.get(item)
                            victim.in_room.put(item)  # ty: ignore[missing-union-attribute] a victim in no room raises AttributeError here, as before: stock spell_heat_metal (magic.c 3071) passes the NULL in_room to obj_to_room, which reads it
                            hooks.brought(ch, item)
                            fail = False
                        else:  # stuck on the body!  ouch!  */
                            handler_game.act(
                                "Your skin is seared by $p!",
                                victim,
                                item,
                                None,
                                merc.TO_CHAR,
                            )
                            dam += game_utils.number_range(1, item.level)
                            fail = False
                    else:  # drop it if we can */
                        if victim.can_drop_item(item):
                            handler_game.act(
                                "$n yelps and throws $p to the ground!",
                                victim,
                                item,
                                None,
                                merc.TO_ROOM,
                            )
                            handler_game.act(
                                "You and drop $p before it burns you.",
                                victim,
                                item,
                                None,
                                merc.TO_CHAR,
                            )
                            dam += game_utils.c_div(game_utils.number_range(1, item.level), 6)
                            victim.get(item)
                            victim.in_room.put(item)  # ty: ignore[missing-union-attribute] a victim in no room raises AttributeError here, as before: stock spell_heat_metal (magic.c 3093) passes the NULL in_room to obj_to_room, which reads it
                            hooks.brought(ch, item)
                            fail = False
                        else:  # can! drop */
                            handler_game.act(
                                "Your skin is seared by $p!",
                                victim,
                                item,
                                None,
                                merc.TO_CHAR,
                            )
                            dam += game_utils.c_div(game_utils.number_range(1, item.level), 2)
                            fail = False
                if item.item_type == merc.ITEM_WEAPON:
                    if item.equipped_to:  # try to drop it */
                        if item.weapon_flags & WeaponFlag.FLAMING:
                            continue
                        if victim.can_drop_item(item) and victim.unequip(
                            item.equipped_to, True
                        ):
                            handler_game.act(
                                "$n is burned by $p, and throws it to the ground.",
                                victim,
                                item,
                                None,
                                merc.TO_ROOM,
                            )
                            victim.send(
                                "You throw your red-hot weapon to the ground!\n"
                            )
                            dam += 1
                            victim.get(item)
                            victim.in_room.put(item)  # ty: ignore[missing-union-attribute] a victim in no room raises AttributeError here, as before: stock spell_heat_metal (magic.c 3121) passes the NULL in_room to obj_to_room, which reads it
                            hooks.brought(ch, item)
                            fail = False
                        else:  # YOWCH!  */
                            victim.send("Your weapon sears your flesh!\n")
                            dam += game_utils.number_range(1, item.level)
                            fail = False
                    else:  # drop it if we can */
                        if victim.can_drop_item(item):
                            handler_game.act(
                                "$n throws a burning hot $p to the ground!",
                                victim,
                                item,
                                None,
                                merc.TO_ROOM,
                            )
                            handler_game.act(
                                "You and drop $p before it burns you.",
                                victim,
                                item,
                                None,
                                merc.TO_CHAR,
                            )
                            dam += game_utils.c_div(game_utils.number_range(1, item.level), 6)
                            victim.get(item)
                            victim.in_room.put(item)  # ty: ignore[missing-union-attribute] a victim in no room raises AttributeError here, as before: stock spell_heat_metal (magic.c 3142) passes the NULL in_room to obj_to_room, which reads it
                            hooks.brought(ch, item)
                            fail = False
                        else:  # can! drop */
                            handler_game.act(
                                "Your skin is seared by $p!",
                                victim,
                                item,
                                None,
                                merc.TO_CHAR,
                            )
                            dam += game_utils.c_div(game_utils.number_range(1, item.level), 2)
                            fail = False
    if fail:
        ch.send("Your spell had no effect.\n")
        victim.send("You feel momentarily warmer.\n")
    else:  # damage!  */
        heat = dam
        dam = ctx.roll_damage(victim, level, lambda: heat)
        if handler_magic.saves_spell(level, victim, merc.DAM_FIRE):
            dam = game_utils.c_div(2 * dam, 3)
        fight.damage(ch, victim, dam, sn, merc.DAM_FIRE, True)
