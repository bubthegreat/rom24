from __future__ import annotations

from rom24 import api, const, game_utils, handler_game, instance, merc
from rom24.flags import AffectFlag


@api.spell(
    "mass invis",
    skill_level={"mage": 22, "cleric": 25, "thief": 31, "warrior": 53},
    rating={"mage": 1, "cleric": 1, "thief": 2, "warrior": 2},
    target=merc.TAR_IGNORE,
    min_pos=merc.POS_STANDING,
    slot=const.SLOT(69),
    min_mana=20,
    beats=24,
    noun_damage="",
    msg_off="You are no longer invisible.",
    msg_obj="",
)
def spell_mass_invis(ctx: api.SpellCtx) -> None:
    """Stock magic.c spell_mass_invis: make everyone in your group in the room invisible for 24 hours, at
    half your level.
    """
    sn = ctx.sn
    level = ctx.level
    ch = ctx.ch
    for gch_id in ch.in_room.people:  # ty: ignore[missing-union-attribute] a caster in no room raises AttributeError here, as before: stock spell_mass_invis (magic.c 3695) reads the NULL in_room's people
        gch = instance.characters[gch_id]
        if not gch.is_same_group(ch) or gch.is_affected(AffectFlag.INVISIBLE):
            continue
        handler_game.act(
            "$n slowly fades out of existence.", gch, None, None, merc.TO_ROOM
        )
        gch.send("You slowly fade out of existence.\n")
        af = handler_game.AFFECT_DATA()
        af.where = merc.TO_AFFECTS
        af.type = sn
        af.level = game_utils.c_div(level, 2)
        af.duration = 24
        af.location = merc.APPLY_NONE
        af.modifier = 0
        af.bitvector = AffectFlag.INVISIBLE
        ctx.put_affect(gch, af)
    ch.send("Ok.\n")
