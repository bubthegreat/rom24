from __future__ import annotations

from typing import TYPE_CHECKING, cast

from rom24 import api, const, game_utils, handler_game, handler_magic, merc, state_checks
from rom24.flags import ExtraFlag

if TYPE_CHECKING:
    from rom24.handler_item import Items
    from rom24.living import Living


@api.spell(
    "bless",
    skill_level={"mage": 53, "cleric": 7, "thief": 53, "warrior": 8},
    rating={"mage": 1, "cleric": 1, "thief": 2, "warrior": 2},
    target=merc.TAR_OBJ_CHAR_DEF,
    min_pos=merc.POS_STANDING,
    slot=const.SLOT(3),
    min_mana=5,
    beats=12,
    noun_damage="",
    msg_off="You feel less righteous.",
    msg_obj="$p's holy aura fades.",
)
def spell_bless(ctx: api.SpellCtx) -> None:
    """Stock magic.c spell_bless: on an object, remove evil or add a bless flag (-1 saves). On a character, add
    hitroll and a better saving throw for 6 + level ticks. A character in a fight cannot be blessed."""
    sn = ctx.sn
    level = ctx.level
    ch = ctx.ch
    victim = ctx.target
    target = ctx.target_type
    # deal with the object case first */
    if target == merc.TARGET_ITEM:
        obj = cast("Items", victim)  # Items: target is TARGET_ITEM, so the target is an object (see SpellCtx.target)
        if obj.extra_flags & ExtraFlag.BLESS:
            handler_game.act("$p is already blessed.", ch, obj, send_to=merc.TO_CHAR)
            return
        if obj.extra_flags & ExtraFlag.EVIL:
            paf = state_checks.affect_find(obj.affected, "curse")
            if not handler_magic.saves_dispel(
                level, paf.level if paf is not None else obj.level, 0
            ):
                if paf:
                    obj.affect_remove(paf)
                handler_game.act(
                    "$p glows a pale blue.", ch, obj, None, merc.TO_ALL
                )
                obj.extra_flags &= ~ExtraFlag.EVIL
                return
            else:
                handler_game.act(
                    "The evil of $p is too powerful for you to overcome.",
                    ch,
                    obj,
                    send_to=merc.TO_CHAR,
                )
                return
        af = handler_game.AFFECT_DATA()
        af.where = merc.TO_OBJECT
        af.type = sn
        af.level = level
        af.duration = 6 + level
        af.location = merc.APPLY_SAVES
        af.modifier = -1
        af.bitvector = ExtraFlag.BLESS
        ctx.put_affect(obj, af)
        handler_game.act("$p glows with a holy aura.", ch, obj, send_to=merc.TO_ALL)
        if obj.equipped_to is not None:
            ch.saving_throw = ch.saving_throw - 1
        return

    # character target */
    if cast("Living", victim).position == merc.POS_FIGHTING or state_checks.is_affected(cast("Living", victim), sn):  # Living: the TARGET_ITEM branch above returned, so the target is a character (see SpellCtx.target)
        if victim == ch:
            ch.send("You are already blessed.\n")
        else:
            handler_game.act(
                "$N already has divine favor.", ch, None, victim, merc.TO_CHAR
            )
        return

    af = handler_game.AFFECT_DATA()
    af.where = merc.TO_AFFECTS
    af.type = sn
    af.level = level
    af.duration = 6 + level
    af.location = merc.APPLY_HITROLL
    af.modifier = game_utils.c_div(level, 8)
    af.bitvector = 0
    ctx.put_affect(cast("Living", victim), af)  # Living: as above

    af.location = merc.APPLY_SAVING_SPELL
    af.modifier = 0 - game_utils.c_div(level, 8)
    ctx.put_affect(cast("Living", victim), af)  # Living: as above
    cast("Living", victim).send("You feel righteous.\n")  # Living: as above
    if ch is not victim:
        handler_game.act(
            "You grant $N the favor of your god.", ch, None, victim, merc.TO_CHAR
        )
