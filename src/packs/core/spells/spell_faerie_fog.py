from __future__ import annotations

from typing import cast

from rom24 import api
from rom24 import const
from rom24 import handler_game
from rom24 import handler_magic
from rom24 import merc
from rom24 import state_checks
from rom24 import instance
from rom24 import hooks
from rom24.flags import AffectFlag


@api.spell(
    "faerie fog",
    skill_level={"mage": 14, "cleric": 21, "thief": 16, "warrior": 24},
    rating={"mage": 1, "cleric": 1, "thief": 2, "warrior": 2},
    target=merc.TAR_IGNORE,
    min_pos=merc.POS_STANDING,
    slot=const.SLOT(73),
    min_mana=12,
    beats=12,
    noun_damage="faerie fog",
    msg_off="!Faerie Fog!",
    msg_obj="",
)
def spell_faerie_fog(ctx: api.SpellCtx) -> None:
    sn = ctx.sn
    level = ctx.level
    ch = ctx.ch
    victim = ctx.target
    target = ctx.target_type
    handler_game.act(
        "$n conjures a cloud of purple smoke.", ch, None, None, merc.TO_ROOM
    )
    ch.send("You conjure a cloud of purple smoke.\n")

    for ich_id in ch.in_room.people:  # ty: ignore[missing-union-attribute] a caster in no room raises AttributeError here, as before: stock spell_faerie_fog (magic.c 2753) reads the NULL in_room's people

        ich = instance.characters[ich_id]
        if ich.invis_level > 0:
            continue

        if ich == ch or hooks.refusal(ch, "cast", ich) or handler_magic.saves_spell(level, ich, merc.DAM_OTHER):
            continue

        ich.affect_strip(cast("str", handler_magic.skill_lookup("invis")))  # str: invis is a core spell, so skill_lookup finds it
        ich.affect_strip(cast("str", handler_magic.skill_lookup("mass invis")))  # str: mass invis is a core spell, so skill_lookup finds it
        ich.affect_strip("sneak")
        ich.affected_by &= ~AffectFlag.HIDE
        ich.affected_by &= ~AffectFlag.INVISIBLE
        ich.affected_by &= ~AffectFlag.SNEAK
        handler_game.act("$n is revealed!", ich, None, None, merc.TO_ROOM)
        ich.send("You are revealed!\n")
