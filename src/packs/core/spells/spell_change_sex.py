from __future__ import annotations

from typing import TYPE_CHECKING, cast

from rom24 import api, const, game_utils, handler_game, handler_magic, merc, state_checks

if TYPE_CHECKING:
    from rom24.living import Living


@api.spell(
    "change sex",
    skill_level={"mage": 53, "cleric": 53, "thief": 53, "warrior": 53},
    rating={"mage": 1, "cleric": 1, "thief": 2, "warrior": 2},
    target=merc.TAR_CHAR_DEFENSIVE,
    min_pos=merc.POS_FIGHTING,
    slot=const.SLOT(82),
    min_mana=15,
    beats=12,
    noun_damage="",
    msg_off="Your body feels familiar again.",
    msg_obj="",
)
def spell_change_sex(ctx: api.SpellCtx) -> None:
    """Stock magic.c spell_change_sex: give the target a different sex for 2 x level hours. A save, or an
    earlier change still running, stops it.
    """
    sn = ctx.sn
    level = ctx.level
    ch = ctx.ch
    victim = cast("Living", ctx.target)  # Living: a TAR_CHAR_DEFENSIVE spell's target is a character (see SpellCtx.target)
    if state_checks.is_affected(victim, sn):
        if victim == ch:
            ch.send("You've already been changed.\n")
        else:
            handler_game.act(
                "$N has already had $s(?) sex changed.", ch, None, victim, merc.TO_CHAR
            )
        return

    if handler_magic.saves_spell(level, victim, merc.DAM_OTHER):
        return
    af = handler_game.AFFECT_DATA()
    af.where = merc.TO_AFFECTS
    af.type = sn
    af.level = level
    af.duration = 2 * level
    af.location = merc.APPLY_SEX

    while af.modifier == 0:
        af.modifier = game_utils.number_range(0, 2) - victim.sex

    af.bitvector = 0
    ctx.put_affect(victim, af)
    victim.send("You feel different.\n")
    handler_game.act(
        "$n doesn't look like $mself anymore...", victim, None, None, merc.TO_ROOM
    )
