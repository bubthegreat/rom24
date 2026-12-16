from __future__ import annotations

from typing import TYPE_CHECKING, cast

from rom24 import api, const, game_utils, handler_game, handler_magic, merc, state_checks
from rom24.flags import AffectFlag, ExtraFlag

if TYPE_CHECKING:
    from rom24.handler_item import Items
    from rom24.living import Living


@api.spell(
    "curse",
    skill_level={"mage": 18, "cleric": 18, "thief": 26, "warrior": 22},
    rating={"mage": 1, "cleric": 1, "thief": 2, "warrior": 2},
    target=merc.TAR_OBJ_CHAR_OFF,
    min_pos=merc.POS_FIGHTING,
    slot=const.SLOT(17),
    min_mana=20,
    beats=12,
    noun_damage="curse",
    msg_off="The curse wears off.",
    msg_obj="$p is no longer impure.",
)
def spell_curse(ctx: api.SpellCtx) -> None:
    """Stock magic.c spell_curse: on an object, add the evil flag. On a character (save negates), lower hitroll
    and saving throw for 2 x level ticks. It can undo a bless on an object."""
    sn = ctx.sn
    level = ctx.level
    ch = ctx.ch
    victim = ctx.target
    target = ctx.target_type
    # deal with the object case first */
    if target == merc.TARGET_ITEM:
        obj = cast("Items", victim)  # Items: target is TARGET_ITEM, so the target is an object (see SpellCtx.target)
        if obj.extra_flags & ExtraFlag.EVIL:
            handler_game.act(
                "$p is already filled with evil.", ch, obj, None, merc.TO_CHAR
            )
            return

        if obj.extra_flags & ExtraFlag.BLESS:
            paf = state_checks.affect_find(obj.affected, "bless")
            if not handler_magic.saves_dispel(
                level, paf.level if paf is not None else obj.level, 0
            ):
                if paf:
                    obj.affect_remove(paf)
                handler_game.act(
                    "$p glows with a red aura.", ch, obj, None, merc.TO_ALL
                )
                obj.extra_flags &= ~ExtraFlag.BLESS
                return
            else:
                handler_game.act(
                    "The holy aura of $p is too powerful for you to overcome.",
                    ch,
                    obj,
                    None,
                    merc.TO_CHAR,
                )
                return
        af = handler_game.AFFECT_DATA()
        af.where = merc.TO_OBJECT
        af.type = sn
        af.level = level
        af.duration = 2 * level
        af.location = merc.APPLY_SAVES
        af.modifier = +1
        af.bitvector = ExtraFlag.EVIL
        ctx.put_affect(obj, af)

        handler_game.act("$p glows with a malevolent aura.", ch, obj, None, merc.TO_ALL)

        if obj.equipped_to is not None:
            ch.saving_throw += 1
        return

    # character curses */
    if cast("Living", victim).is_affected(AffectFlag.CURSE) or handler_magic.saves_spell(  # Living: the TARGET_ITEM branch above returned, so the target is a character (see SpellCtx.target)
        level, cast("Living", victim), merc.DAM_NEGATIVE  # Living: as above
    ):
        return
    af = handler_game.AFFECT_DATA()
    af.where = merc.TO_AFFECTS
    af.type = sn
    af.level = level
    af.duration = 2 * level
    af.location = merc.APPLY_HITROLL
    af.modifier = -1 * game_utils.c_div(level, 8)
    af.bitvector = AffectFlag.CURSE
    ctx.put_affect(cast("Living", victim), af)  # Living: as above

    af.location = merc.APPLY_SAVING_SPELL
    af.modifier = game_utils.c_div(level, 8)
    ctx.put_affect(cast("Living", victim), af)  # Living: as above

    cast("Living", victim).send("You feel unclean.\n")  # Living: as above
    if ch != victim:
        handler_game.act("$N looks very uncomfortable.", ch, None, victim, merc.TO_CHAR)
