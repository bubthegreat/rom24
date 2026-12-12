from __future__ import annotations

from rom24 import hooks
from rom24 import api
from rom24 import const
from rom24 import handler_game
from rom24 import merc
from rom24 import object_creator
from rom24 import instance


@api.spell(
    "create spring",
    skill_level={"mage": 14, "cleric": 17, "thief": 23, "warrior": 20},
    rating={"mage": 1, "cleric": 1, "thief": 2, "warrior": 2},
    target=merc.TAR_IGNORE,
    min_pos=merc.POS_STANDING,
    slot=const.SLOT(80),
    min_mana=20,
    beats=12,
    noun_damage="",
    msg_off="!Create Spring!",
    msg_obj="",
)
def spell_create_spring(ctx: api.SpellCtx) -> None:
    sn = ctx.sn
    level = ctx.level
    ch = ctx.ch
    victim = ctx.target
    target = ctx.target_type
    spring = object_creator.create_item(
        instance.item_templates[merc.OBJ_VNUM_SPRING], 0
    )
    spring.timer = level
    ch.in_room.put(spring)  # ty: ignore[missing-union-attribute] a caster in no room raises AttributeError here, as before: stock spell_create_spring (magic.c 1509) passes the NULL in_room to obj_to_room, which reads it
    hooks.brought(ch, spring)
    handler_game.act("$p flows from the ground.", ch, spring, None, merc.TO_ROOM)
    handler_game.act("$p flows from the ground.", ch, spring, None, merc.TO_CHAR)
