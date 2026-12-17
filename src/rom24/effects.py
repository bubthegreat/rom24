"""
/***************************************************************************
 *  Original Diku Mud copyright (C) 1990, 1991 by Sebastian Hammer,        *
 *  Michael Seifert, Hans Henrik St{rfeldt, Tom Madsen, and Katja Nyboe.   *
 *                                                                         *
 *  Merc Diku Mud improvments copyright (C) 1992, 1993 by Michael          *
 *  Chastain, Michael Quan, and Mitchell Tse.                              *
 *                                                                         *
 *  In order to use any part of this Merc Diku Mud, you must comply with   *
 *  both the original Diku license in 'license.doc' as well the Merc       *
 *  license in 'license.txt'.  In particular, you may not remove either of *
 *  these copyright notices.                                               *
 *                                                                         *
 *  Much time and thought has gone into this software and you are          *
 *  benefitting.  We hope that you share your changes too.  What goes      *
 *  around, comes around.                                                  *
 ***************************************************************************/

/***************************************************************************
*   ROM 2.4 is copyright 1993-1998 Russ Taylor                             *
*   ROM has been brought to you by the ROM consortium                      *
*       Russ Taylor (rtaylor@hypercube.org)                                *
*       Gabrielle Taylor (gtaylor@hypercube.org)                           *
*       Brian Moore (zump@rom.org)                                         *
*   By using this code, you have agreed to follow the terms of the         *
*   ROM license, in the file Rom24/doc/rom.license                         *
***************************************************************************/
/************
 * Ported to Python by Davion of MudBytes.net
 * Using Miniboa https://code.google.com/p/miniboa/
 * Now using Python 3 version https://code.google.com/p/miniboa-py3/
 ************/
"""

from __future__ import annotations

import logging
from typing import TYPE_CHECKING, cast

from rom24 import game_utils, handler_game, handler_magic, instance, merc, state_checks, update
from rom24.flags import AffectFlag, ExtraFlag

if TYPE_CHECKING:
    from rom24.handler_item import Items
    from rom24.handler_room import Room
    from rom24.living import Living

    # What vo is, by target, as stock casts it (effects.c 45-48 and the
    # other four): a room (TARGET_ROOM), a character (TARGET_CHAR) or an
    # object (TARGET_ITEM).
    type Target = Room | Living | Items

logger = logging.getLogger(__name__)


def _act_item_effect(msg: str, item: Items) -> None:
    # Stock: act to obj->carried_by, else to obj->in_room->people (the
    # room's first occupant), with TO_ALL.
    if item.in_living:
        handler_game.act(msg, item.in_living, item, None, merc.TO_ALL)
    elif item.in_room and item.in_room.people:
        rch = instance.characters.get(item.in_room.people[0])
        if rch:
            handler_game.act(msg, rch, item, None, merc.TO_ALL)


def acid_effect(vo: Target, level: int, dam: int, target: int) -> None:
    """Stock effects.c acid_effect: acid hits ``vo``, a room, a character or an object (``target``).
    A room or character passes it on to the objects there. An object may resist (burn-proof, no-purge,
    one in five, or its level) or else: armor is etched (1 worse armor class), others dissolve or
    corrode, spilling what they hold, which is hit at half strength."""
    if target == merc.TARGET_ROOM:  # nail objects on the floor */
        for item_id in vo.items:
            item = instance.items[item_id]
            acid_effect(item, level, dam, merc.TARGET_ITEM)
        return
    if target == merc.TARGET_CHAR:  # do the effect on a victim */
        # let's toast some gear */
        for item_id in vo.items:
            item = instance.items[item_id]
            acid_effect(item, level, dam, merc.TARGET_ITEM)
        return
    if target == merc.TARGET_ITEM:  # toast an object */
        item = cast("Items", vo)  # TARGET_ITEM: an object, as stock casts it
        if (
            item.extra_flags & ExtraFlag.BURN_PROOF
            or item.extra_flags & ExtraFlag.NO_PURGE
            or game_utils.number_range(0, 4) == 0
        ):
            return
        chance = game_utils.c_div(level, 4) + game_utils.c_div(dam, 10)
        if chance > 25:
            chance = game_utils.c_div(chance - 25, 2) + 25
        if chance > 50:
            chance = game_utils.c_div(chance - 50, 2) + 50

        if item.extra_flags & ExtraFlag.BLESS:
            chance -= 5

        chance -= item.level * 2

        if (
            item.item_type == merc.ITEM_CONTAINER
            or item.item_type == merc.ITEM_CORPSE_PC
            or item.item_type == merc.ITEM_CORPSE_NPC
        ):
            msg = "$p fumes and dissolves."
        elif item.item_type == merc.ITEM_ARMOR:
            msg = "$p is pitted and etched."
        elif item.item_type == merc.ITEM_CLOTHING:
            msg = "$p is corroded into scrap."
        elif item.item_type == merc.ITEM_STAFF or item.item_type == merc.ITEM_WAND:
            chance -= 10
            msg = "$p corrodes and breaks."
        elif item.item_type == merc.ITEM_SCROLL:
            chance += 10
            msg = "$p is burned into waste."
        else:
            return

        chance = max(5, min(chance, 95))

        if game_utils.number_percent() > chance:
            return
        _act_item_effect(msg, item)
        if item.item_type == merc.ITEM_ARMOR:  # etch it */
            af_found = False
            item.affect_enchant()
            for paf in item.affected:
                if paf.location == merc.APPLY_AC:
                    af_found = True
                    paf.type = -1
                    paf.modifier += 1
                    paf.level = max(paf.level, level)
                    break

            if not af_found:
                # needs a new affect */
                paf = handler_game.AFFECT_DATA()
                paf.type = -1
                paf.level = level
                paf.duration = -1
                paf.location = merc.APPLY_AC
                paf.modifier = 1
                paf.bitvector = 0
                # effects.c acid_effect 160-161 prepends the new affect.
                item.affected.insert(0, paf)

            if item.in_living and item.equipped_to:
                item.in_living.armor = [a + 1 for a in item.in_living.armor]
            return

        # get rid of the object */
        if item.inventory:  # dump contents */
            for t_item_id in item.inventory[:]:
                t_item = instance.items[t_item_id]
                item.get(t_item)
                if item.in_room:
                    item.in_room.put(t_item)
                elif item.in_living:
                    item.in_living.in_room.put(t_item)  # ty: ignore[missing-union-attribute] a carrier in no room raises AttributeError, as before: stock acid_effect (effects.c 180) hands obj_to_room the NULL in_room, which it dereferences (handler.c 1775)
                else:
                    t_item.extract()
                    continue
                acid_effect(t_item, game_utils.c_div(level, 2), game_utils.c_div(dam, 2), merc.TARGET_ITEM)
        item.extract()
        return


def cold_effect(vo: Target, level: int, dam: int, target: int) -> None:
    """Stock effects.c cold_effect: cold hits a room, a character or an object (``target``).
    A character who fails the save is chilled (-1 strength for 6 ticks) and a player loses hunger.
    Their objects are hit in turn. A potion or drink container may shatter."""
    if target == merc.TARGET_ROOM:  # nail objects on the floor */
        room = cast("Room", vo)  # TARGET_ROOM: a room, as stock casts it
        for item_id in room.items:
            item = instance.items[item_id]
            cold_effect(item, level, dam, merc.TARGET_ITEM)
        return
    if target == merc.TARGET_CHAR:  # whack a character */
        victim = cast("Living", vo)  # TARGET_CHAR: a character, as stock casts it
        # chill touch effect */
        if not handler_magic.saves_spell(game_utils.c_div(level, 4) + game_utils.c_div(dam, 20), victim, merc.DAM_COLD):
            af = handler_game.AFFECT_DATA()
            handler_game.act("$n turns blue and shivers.", victim, None, None, merc.TO_ROOM)
            handler_game.act("A chill sinks deep into your bones.", victim, None, None, merc.TO_CHAR)
            af.where = merc.TO_AFFECTS
            af.type = "chill touch"
            af.level = level
            af.duration = 6
            af.location = merc.APPLY_STR
            af.modifier = -1
            af.bitvector = 0
            victim.affect_join(af)

        # hunger! (warmth sucked out */
        if not victim.is_npc():
            update.gain_condition(victim, merc.COND_HUNGER, game_utils.c_div(dam, 20))

        # let's toast some gear */
        for item_id in victim.items:
            item = instance.items[item_id]
            cold_effect(item, level, dam, merc.TARGET_ITEM)
        return
    if target == merc.TARGET_ITEM:  # toast an object */
        item = cast("Items", vo)  # TARGET_ITEM: an object, as stock casts it
        if (
            item.extra_flags & ExtraFlag.BURN_PROOF
            or item.extra_flags & ExtraFlag.NO_PURGE
            or game_utils.number_range(0, 4) == 0
        ):
            return
        chance = game_utils.c_div(level, 4) + game_utils.c_div(dam, 10)
        if chance > 25:
            chance = game_utils.c_div(chance - 25, 2) + 25
        if chance > 50:
            chance = game_utils.c_div(chance - 50, 2) + 50

        if item.extra_flags & ExtraFlag.BLESS:
            chance -= 5

        chance -= item.level * 2
        if item.item_type == merc.ITEM_POTION:
            msg = "$p freezes and shatters!"
            chance += 25
        elif item.item_type == merc.ITEM_DRINK_CON:
            msg = "$p freezes and shatters!"
            chance += 5
        else:
            return

        chance = max(5, min(chance, 95))

        if game_utils.number_percent() > chance:
            return

        _act_item_effect(msg, item)
        item.extract()
        return


def fire_effect(vo: Target, level: int, dam: int, target: int) -> None:
    """Stock effects.c fire_effect: fire hits a room, a character or an object (``target``).
    A character who fails the save may be blinded, and a player gains thirst. Their objects are hit
    in turn. A container, potion, scroll, staff, wand, food or pill may burn, and spill what it held."""
    if target == merc.TARGET_ROOM:  # nail objects on the floor */
        room = cast("Room", vo)  # TARGET_ROOM: a room, as stock casts it
        for item_id in room.items:
            item = instance.items[item_id]
            fire_effect(item, level, dam, merc.TARGET_ITEM)
        return
    if target == merc.TARGET_CHAR:  # do the effect on a victim */
        victim = cast("Living", vo)  # TARGET_CHAR: a character, as stock casts it
        # chance of blindness */
        if not victim.is_affected(AffectFlag.BLIND) and not handler_magic.saves_spell(
            game_utils.c_div(level, 4) + game_utils.c_div(dam, 20), victim, merc.DAM_FIRE
        ):
            handler_game.act("$n is blinded by smoke!", victim, None, None, merc.TO_ROOM)
            handler_game.act(
                "Your eyes tear up from smoke...you can't see a thing!",
                victim,
                None,
                None,
                merc.TO_CHAR,
            )
            af = handler_game.AFFECT_DATA()
            af.where = merc.TO_AFFECTS
            af.type = "fire breath"
            af.level = level
            af.duration = game_utils.number_range(0, game_utils.c_div(level, 10))
            af.location = merc.APPLY_HITROLL
            af.modifier = -4
            af.bitvector = AffectFlag.BLIND
            victim.affect_add(af)
        # getting thirsty */
        if not victim.is_npc():
            update.gain_condition(victim, merc.COND_THIRST, game_utils.c_div(dam, 20))

        # let's toast some gear! */
        for item_id in victim.items:
            item = instance.items[item_id]
            fire_effect(item, level, dam, merc.TARGET_ITEM)
        return

    if target == merc.TARGET_ITEM:  # toast an object */
        item = cast("Items", vo)  # TARGET_ITEM: an object, as stock casts it

        if (
            item.extra_flags & ExtraFlag.BURN_PROOF
            or item.extra_flags & ExtraFlag.NO_PURGE
            or game_utils.number_range(0, 4) == 0
        ):
            return

        chance = game_utils.c_div(level, 4) + game_utils.c_div(dam, 10)

        if chance > 25:
            chance = game_utils.c_div(chance - 25, 2) + 25
        if chance > 50:
            chance = game_utils.c_div(chance - 50, 2) + 50

        if item.extra_flags & ExtraFlag.BLESS:
            chance -= 5
        chance -= item.level * 2

        if item.item_type == merc.ITEM_CONTAINER:
            msg = "$p ignites and burns!"
        elif item.item_type == merc.ITEM_POTION:
            chance += 25
            msg = "$p bubbles and boils!"
        elif item.item_type == merc.ITEM_SCROLL:
            chance += 50
            msg = "$p crackles and burns!"
        elif item.item_type == merc.ITEM_STAFF:
            chance += 10
            msg = "$p smokes and chars!"
        elif item.item_type == merc.ITEM_WAND:
            msg = "$p sparks and sputters!"
        elif item.item_type == merc.ITEM_FOOD:
            msg = "$p blackens and crisps!"
        elif item.item_type == merc.ITEM_PILL:
            msg = "$p melts and drips!"
        else:
            return
        chance = max(5, min(chance, 95))

        if game_utils.number_percent() > chance:
            return

        _act_item_effect(msg, item)

        if item.inventory:
            # dump the contents */
            for t_item_id in item.inventory[:]:
                t_item = instance.items[t_item_id]
                item.get(t_item)
                if item.in_room:
                    item.in_room.put(t_item)
                elif item.in_living:
                    item.in_living.in_room.put(t_item)  # ty: ignore[missing-union-attribute] a carrier in no room raises AttributeError, as before: stock fire_effect (effects.c 429) hands obj_to_room the NULL in_room, which it dereferences (handler.c 1775)
                else:
                    t_item.extract()
                    continue
                fire_effect(t_item, game_utils.c_div(level, 2), game_utils.c_div(dam, 2), merc.TARGET_ITEM)
        item.extract()
        return


def poison_effect(vo: Target, level: int, dam: int, target: int) -> None:
    """Stock effects.c poison_effect: poison hits a room, a character or an object (``target``).
    A character who fails the save is poisoned (-1 strength) and their objects are hit in turn.
    Food or a drink container that is not empty may be poisoned (value 3 set); nothing else is."""
    if target == merc.TARGET_ROOM:  # nail objects on the floor */
        room = cast("Room", vo)  # TARGET_ROOM: a room, as stock casts it
        for item_id in room.items:
            item = instance.items[item_id]
            poison_effect(item, level, dam, merc.TARGET_ITEM)
        return

    if target == merc.TARGET_CHAR:  # do the effect on a victim */
        victim = cast("Living", vo)  # TARGET_CHAR: a character, as stock casts it
        # chance of poisoning */
        if not handler_magic.saves_spell(
            game_utils.c_div(level, 4) + game_utils.c_div(dam, 20), victim, merc.DAM_POISON
        ):
            af = handler_game.AFFECT_DATA()

            victim.send("You feel poison coursing through your veins.\n\r")
            handler_game.act("$n looks very ill.", victim, None, None, merc.TO_ROOM)

            af.where = merc.TO_AFFECTS
            af.type = "poison"
            af.level = level
            af.duration = game_utils.c_div(level, 2)
            af.location = merc.APPLY_STR
            af.modifier = -1
            af.bitvector = AffectFlag.POISON
            victim.affect_join(af)
            # equipment */
        for item_id in victim.items:
            item = instance.items[item_id]
            poison_effect(item, level, dam, merc.TARGET_ITEM)
        return
    if target == merc.TARGET_ITEM:  # do some poisoning */
        item = cast("Items", vo)  # TARGET_ITEM: an object, as stock casts it
        if (
            item.extra_flags & ExtraFlag.BURN_PROOF
            or item.extra_flags & ExtraFlag.BLESS
            or game_utils.number_range(0, 4) == 0
        ):
            return

        chance = game_utils.c_div(level, 4) + game_utils.c_div(dam, 10)
        if chance > 25:
            chance = game_utils.c_div(chance - 25, 2) + 25
        if chance > 50:
            chance = game_utils.c_div(chance - 50, 2) + 50

        chance -= item.level * 2

        if item.item_type == merc.ITEM_FOOD:
            pass
        elif item.item_type == merc.ITEM_DRINK_CON:
            if item.value[0] == item.value[1]:
                return
        else:
            return
        chance = max(5, min(chance, 95))

        if game_utils.number_percent() > chance:
            return

        item.value[3] = 1
        return


def shock_effect(vo: Target, level: int, dam: int, target: int) -> None:
    """Stock effects.c shock_effect: lightning hits a room, a character or an object (``target``).
    A character who fails the save is dazed ("Your muscles stop responding.") and their objects are
    hit in turn. A wand, staff or piece of jewelry may be destroyed."""
    if target == merc.TARGET_ROOM:
        room = cast("Room", vo)  # TARGET_ROOM: a room, as stock casts it
        for item_id in room.items:
            item = instance.items[item_id]
            shock_effect(item, level, dam, merc.TARGET_ITEM)
        return

    if target == merc.TARGET_CHAR:
        victim = cast("Living", vo)  # TARGET_CHAR: a character, as stock casts it
        # daze and confused? */
        if not handler_magic.saves_spell(
            game_utils.c_div(level, 4) + game_utils.c_div(dam, 20), victim, merc.DAM_LIGHTNING
        ):
            victim.send("Your muscles stop responding.\n\r")
            state_checks.DAZE_STATE(victim, max(12, game_utils.c_div(level, 4) + game_utils.c_div(dam, 20)), "shock")
        # toast some gear */
        for item_id in victim.items:
            item = instance.items[item_id]
            shock_effect(item, level, dam, merc.TARGET_ITEM)
        return
    if target == merc.TARGET_ITEM:
        item = cast("Items", vo)  # TARGET_ITEM: an object, as stock casts it
        if (
            item.extra_flags & ExtraFlag.BURN_PROOF
            or item.extra_flags & ExtraFlag.NO_PURGE
            or game_utils.number_range(0, 4) == 0
        ):
            return

        chance = game_utils.c_div(level, 4) + game_utils.c_div(dam, 10)

        if chance > 25:
            chance = game_utils.c_div(chance - 25, 2) + 25
        if chance > 50:
            chance = game_utils.c_div(chance - 50, 2) + 50

        if item.extra_flags & ExtraFlag.BLESS:
            chance -= 5

        chance -= item.level * 2

        if item.item_type == merc.ITEM_WAND or item.item_type == merc.ITEM_STAFF:
            chance += 10
            msg = "$p overloads and explodes!"
        elif item.item_type == merc.ITEM_JEWELRY:
            chance -= 10
            msg = "$p is fused into a worthless lump."
        else:
            return
        chance = max(5, min(chance, 95))

        if game_utils.number_percent() > chance:
            return

        _act_item_effect(msg, item)
        item.extract()
        return
