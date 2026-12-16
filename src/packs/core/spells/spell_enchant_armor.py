from __future__ import annotations

from typing import TYPE_CHECKING, cast

from rom24 import api, const, game_utils, handler_game, instance, merc
from rom24.flags import ExtraFlag

if TYPE_CHECKING:
    from rom24.handler_item import Items


@api.spell(
    "enchant armor",
    skill_level={"mage": 16, "cleric": 53, "thief": 53, "warrior": 53},
    rating={"mage": 2, "cleric": 2, "thief": 4, "warrior": 4},
    target=merc.TAR_OBJ_INV,
    min_pos=merc.POS_STANDING,
    slot=const.SLOT(510),
    min_mana=100,
    beats=24,
    noun_damage="",
    msg_off="!Enchant Armor!",
    msg_obj="",
)
def spell_enchant_armor(ctx: api.SpellCtx) -> None:
    """Stock magic.c spell_enchant_armor: try to give a carried armor -1 AC (-2 and a glow on a great
    roll). The chance of failure rises with the armor's existing bonuses; a bad roll destroys it or
    strips its enchants.
    """
    sn = ctx.sn
    level = ctx.level
    ch = ctx.ch
    victim = ctx.target
    obj = cast("Items", victim)  # Items: a TAR_OBJ_INV spell's target is an object (see SpellCtx.target)
    if obj.item_type != merc.ITEM_ARMOR:
        ch.send("That isn't an armor.\n")
        return

    if obj.equipped_to is not None:
        ch.send("The item must be carried to be enchanted.\n")
        return

    # this means they have no bonus */
    ac_bonus = 0
    ac_found = False
    fail = 25  # base 25% chance of failure */
    # find the bonuses */
    # Stock walks the index affects when the item is not enchanted, and
    # then always the object's own affects.
    affected = list(obj.affected)
    if not obj.enchanted:
        affected = list(instance.item_templates[obj.vnum].affected) + affected

    for paf in affected:
        if paf.location == merc.APPLY_AC:
            ac_bonus = paf.modifier
            ac_found = True
            fail += 5 * (ac_bonus * ac_bonus)

        else:  # things get a little harder */
            fail += 20

    # apply other modifiers */
    fail -= level

    if obj.extra_flags & ExtraFlag.BLESS:
        fail -= 15
    if obj.extra_flags & ExtraFlag.GLOW:
        fail -= 5

    fail = max(5, min(fail, 85))

    result = game_utils.number_percent()

    # the moment of truth */
    if result < game_utils.c_div(fail, 5):  # item destroyed */
        handler_game.act(
            "$p flares blindingly... and evaporates!", ch, obj, None, merc.TO_CHAR
        )
        handler_game.act(
            "$p flares blindingly... and evaporates!", ch, obj, None, merc.TO_ROOM
        )
        obj.extract()
        return

    if result < game_utils.c_div(fail, 3):  # item disenchanted */
        handler_game.act(
            "$p glows brightly, then fades...oops.", ch, obj, None, merc.TO_CHAR
        )
        handler_game.act("$p glows brightly, then fades.", ch, obj, None, merc.TO_ROOM)
        obj.enchanted = True

        # remove all affects */
        obj.affected[:] = []

        # clear all flags */
        obj.extra_flags = ExtraFlag(0)
        return

    if result <= fail:  # failed, no bad result */
        ch.send("Nothing seemed to happen.\n")
        return

    # okay, move all the old flags into new vectors if we have to */
    if not obj.enchanted:
        obj.enchanted = True
        for paf in instance.item_templates[obj.vnum].affected:
            af_new = handler_game.AFFECT_DATA()
            af_new.where = paf.where
            af_new.type = max(0, paf.type)
            af_new.level = paf.level
            af_new.duration = paf.duration
            af_new.location = paf.location
            af_new.modifier = paf.modifier
            af_new.bitvector = paf.bitvector
            # magic.c: `af_new->next = obj->affected; obj->affected = af_new;`
            obj.affected.insert(0, af_new)

    if result <= (90 - game_utils.c_div(level, 5)):  # success!  */
        handler_game.act("$p shimmers with a gold aura.", ch, obj, None, merc.TO_CHAR)
        handler_game.act("$p shimmers with a gold aura.", ch, obj, None, merc.TO_ROOM)
        obj.extra_flags |= ExtraFlag.MAGIC
        added = -1
    else:  # exceptional enchant */
        handler_game.act("$p glows a brillant gold!", ch, obj, None, merc.TO_CHAR)
        handler_game.act("$p glows a brillant gold!", ch, obj, None, merc.TO_ROOM)
        obj.extra_flags |= ExtraFlag.MAGIC
        obj.extra_flags |= ExtraFlag.GLOW
        added = -2

    # now add the enchantments */
    if obj.level < merc.LEVEL_HERO:
        obj.level = min(merc.LEVEL_HERO - 1, obj.level + 1)

    if ac_found:
        for paf in obj.affected:
            if paf.location == merc.APPLY_AC:
                paf.type = sn
                paf.modifier += added
                paf.level = max(paf.level, level)
    else:  # add a new affect */
        paf = handler_game.AFFECT_DATA()

        paf.where = merc.TO_OBJECT
        paf.type = sn
        paf.level = level
        paf.duration = -1
        paf.location = merc.APPLY_AC
        paf.modifier = added
        paf.bitvector = 0
        # magic.c: `paf->next = obj->affected; obj->affected = paf;`
        obj.affected.insert(0, paf)
