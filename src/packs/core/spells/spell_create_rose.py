from __future__ import annotations

import logging

from rom24 import api, const, handler_game, instance, merc, object_creator

logger = logging.getLogger(__name__)


@api.spell(
    "create rose",
    skill_level={"mage": 16, "cleric": 11, "thief": 10, "warrior": 24},
    rating={"mage": 1, "cleric": 1, "thief": 2, "warrior": 2},
    target=merc.TAR_IGNORE,
    min_pos=merc.POS_STANDING,
    slot=const.SLOT(511),
    min_mana=30,
    beats=12,
    noun_damage="",
    msg_off="!Create Rose!",
    msg_obj="",
)
def spell_create_rose(ctx: api.SpellCtx) -> None:
    """Stock magic.c spell_create_rose: put a red rose in your inventory. If this world has no rose object,
    nothing happens.
    """
    ch = ctx.ch
    template = instance.item_templates.get(merc.OBJ_VNUM_ROSE)
    if template is None:
        # Stock's world always has the rose (limbo.are). A pack's world may
        # not: it may name 1001 and not load the area that holds it. C's
        # create_object(NULL) would end the game there.
        logger.warning("create rose: there is no object %d in this world", merc.OBJ_VNUM_ROSE)
        ch.send("You try to create a rose, but nothing happens.\n")
        return
    rose = object_creator.create_item(template, 0)
    handler_game.act(
        "$n has created a beautiful red rose.", ch, rose, None, merc.TO_ROOM
    )
    ch.send("You create a beautiful red rose.\n")
    ch.put(rose)
