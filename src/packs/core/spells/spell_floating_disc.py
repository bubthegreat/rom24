from __future__ import annotations

from rom24 import api, const, game_utils, handler_game, instance, merc, object_creator
from rom24.flags import ExtraFlag


@api.spell(
    "floating disc",
    skill_level={"mage": 4, "cleric": 10, "thief": 7, "warrior": 16},
    rating={"mage": 1, "cleric": 1, "thief": 2, "warrior": 2},
    target=merc.TAR_IGNORE,
    min_pos=merc.POS_STANDING,
    slot=const.SLOT(522),
    min_mana=40,
    beats=24,
    noun_damage="",
    msg_off="!Floating disc!",
    msg_obj="",
)
def spell_floating_disc(ctx: api.SpellCtx) -> None:
    """Stock magic.c spell_floating_disc: make a floating disc you wear in the float slot. It holds 10
    pounds per caster level and lasts about 2 x level ticks. Refused if the float item cannot be
    removed.
    """
    level = ctx.level
    ch = ctx.ch
    floating = ch.slots.float
    if floating and floating.extra_flags & ExtraFlag.NO_REMOVE:
        handler_game.act("You can't remove $p.", ch, floating, None, merc.TO_CHAR)
        return

    disc = object_creator.create_item(instance.item_templates[merc.OBJ_VNUM_DISC], 0)
    disc.value[0] = ch.level * 10  # 10 pounds per level capacity */
    disc.value[3] = ch.level * 5  # 5 pounds per level max per item */
    disc.timer = ch.level * 2 - game_utils.number_range(0, game_utils.c_div(level, 2))

    handler_game.act(
        "$n has created a floating black disc.", ch, None, None, merc.TO_ROOM
    )
    ch.send("You create a floating disc.\n")
    ch.put(disc)
    # Stock: wear_obj(ch, disc, TRUE), which prints the float wear lines
    # ("You release $p and it floats next to you."), as do_wear does.
    ch.equip(disc, True, verbose=True, verbose_all=True)
