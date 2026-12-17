from __future__ import annotations

from typing import TYPE_CHECKING, cast

from rom24 import api, const, instance, merc

if TYPE_CHECKING:
    from rom24.const import SpellFun


@api.spell(
    "mass healing",
    skill_level={"mage": 53, "cleric": 38, "thief": 53, "warrior": 46},
    rating={"mage": 2, "cleric": 2, "thief": 4, "warrior": 4},
    target=merc.TAR_IGNORE,
    min_pos=merc.POS_STANDING,
    slot=const.SLOT(508),
    min_mana=100,
    beats=36,
    noun_damage="",
    msg_off="!Mass Healing!",
    msg_obj="",
)
def spell_mass_healing(ctx: api.SpellCtx) -> None:
    """Stock magic.c spell_mass_healing: cast heal and refresh on everyone in the room on the caster's side.
    Players help players. Mobs help mobs."""
    level = ctx.level
    ch = ctx.ch
    for gch_id in ch.in_room.people:  # ty: ignore[missing-union-attribute] a caster in no room raises AttributeError here, as before: stock spell_mass_healing (magic.c 3678) reads the NULL in_room's people
        gch = instance.characters[gch_id]
        if (ch.is_npc() and gch.is_npc()) or (not ch.is_npc() and not gch.is_npc()):
            cast(
                "SpellFun", const.skill_table["heal"].spell_fun
            )(  # SpellFun: heal is a core spell, so its spell_fun is its shim (never None or SPELL_FUN_NULL)
                "heal", level, ch, gch, merc.TARGET_CHAR
            )
            cast(
                "SpellFun", const.skill_table["refresh"].spell_fun
            )(  # SpellFun: refresh is a core spell, so its spell_fun is its shim (never None or SPELL_FUN_NULL)
                "refresh", level, ch, gch, merc.TARGET_CHAR
            )
