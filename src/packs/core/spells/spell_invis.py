from __future__ import annotations

from typing import TYPE_CHECKING, cast

from rom24 import api, const, handler_game, merc
from rom24.flags import AffectFlag, ExtraFlag

if TYPE_CHECKING:
    from rom24.handler_item import Items
    from rom24.living import Living


@api.spell(
    "invisibility",
    skill_level={"mage": 5, "cleric": 53, "thief": 9, "warrior": 53},
    rating={"mage": 1, "cleric": 1, "thief": 2, "warrior": 2},
    target=merc.TAR_OBJ_CHAR_DEF,
    min_pos=merc.POS_STANDING,
    slot=const.SLOT(29),
    min_mana=5,
    beats=12,
    noun_damage="",
    msg_off="You are no longer invisible.",
    msg_obj="$p fades into view.",
)
def spell_invis(ctx: api.SpellCtx) -> None:
    """Stock magic.c spell_invis: make an object or a character invisible for level + 12 ticks."""
    sn = ctx.sn
    level = ctx.level
    ch = ctx.ch
    victim = ctx.target
    target = ctx.target_type
    # object invisibility */
    if target == merc.TARGET_ITEM:
        obj = cast("Items", victim)  # Items: target is TARGET_ITEM, so the target is an object (see SpellCtx.target)
        if obj.extra_flags & ExtraFlag.INVIS:
            handler_game.act("$p is already invisible.", ch, obj, None, merc.TO_CHAR)
            return

        af = handler_game.AFFECT_DATA()
        af.where = merc.TO_OBJECT
        af.type = sn
        af.level = level
        af.duration = level + 12
        af.location = merc.APPLY_NONE
        af.modifier = 0
        af.bitvector = ExtraFlag.INVIS
        ctx.put_affect(obj, af)
        handler_game.act("$p fades out of sight.", ch, obj, None, merc.TO_ALL)
        return
    # character invisibility */
    if cast("Living", victim).is_affected(
        AffectFlag.INVISIBLE
    ):  # Living: the TARGET_ITEM branch above returned, so the target is a character (see SpellCtx.target)
        return

    handler_game.act("$n fades out of existence.", cast("Living", victim), None, None, merc.TO_ROOM)  # Living: as above
    af = handler_game.AFFECT_DATA()
    af.where = merc.TO_AFFECTS
    af.type = sn
    af.level = level
    af.duration = level + 12
    af.location = merc.APPLY_NONE
    af.modifier = 0
    af.bitvector = AffectFlag.INVISIBLE
    ctx.put_affect(cast("Living", victim), af)  # Living: as above
    cast("Living", victim).send("You fade out of existence.\n")  # Living: as above
    return
