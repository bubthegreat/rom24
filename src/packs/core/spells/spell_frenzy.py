from __future__ import annotations

from typing import TYPE_CHECKING, cast

from rom24 import api, const, game_utils, handler_game, merc, state_checks
from rom24.flags import AffectFlag

if TYPE_CHECKING:
    from rom24.living import Living


@api.spell(
    "frenzy",
    skill_level={"mage": 53, "cleric": 24, "thief": 53, "warrior": 26},
    rating={"mage": 1, "cleric": 1, "thief": 2, "warrior": 2},
    target=merc.TAR_CHAR_DEFENSIVE,
    min_pos=merc.POS_STANDING,
    slot=const.SLOT(504),
    min_mana=30,
    beats=24,
    noun_damage="",
    msg_off="Your rage ebbs.",
    msg_obj="",
)
def spell_frenzy(ctx: api.SpellCtx) -> None:
    """Stock magic.c spell_frenzy: add hitroll and damroll (level/6) and worsen armor class for level/3 ticks.
    Refused if the target is calm or its alignment is not on the caster's side."""
    sn = ctx.sn
    level = ctx.level
    ch = ctx.ch
    victim = cast("Living", ctx.target)  # Living: a TAR_CHAR_DEFENSIVE spell's target is a character (see SpellCtx.target)
    # RT clerical berserking spell */
    if state_checks.is_affected(victim, sn) or victim.is_affected(AffectFlag.BERSERK):
        if victim == ch:
            ch.send("You are already in a frenzy.\n")
        else:
            handler_game.act(
                "$N is already in a frenzy.", ch, None, victim, merc.TO_CHAR
            )
        return

    if state_checks.is_affected(victim, "calm"):
        if victim == ch:
            ch.send("Why don't you just relax for a while?\n")
        else:
            handler_game.act(
                "$N doesn't look like $e wants to fight anymore.",
                ch,
                None,
                victim,
                merc.TO_CHAR,
            )
        return
    if (
        (ch.is_good() and not state_checks.IS_GOOD(victim))
        or (state_checks.IS_NEUTRAL(ch) and not state_checks.IS_NEUTRAL(victim))
        or (ch.is_evil() and not state_checks.IS_EVIL(victim))
    ):
        handler_game.act(
            "Your god doesn't seem to like $N", ch, None, victim, merc.TO_CHAR
        )
        return

    af = handler_game.AFFECT_DATA()
    af.where = merc.TO_AFFECTS
    af.type = sn
    af.level = level
    af.duration = game_utils.c_div(level, 3)
    af.modifier = game_utils.c_div(level, 6)
    af.bitvector = 0

    af.location = merc.APPLY_HITROLL
    ctx.put_affect(victim, af)

    af.location = merc.APPLY_DAMROLL
    ctx.put_affect(victim, af)

    af.modifier = 10 * game_utils.c_div(level, 12)
    af.location = merc.APPLY_AC
    ctx.put_affect(victim, af)

    victim.send("You are filled with holy wrath!\n")
    handler_game.act(
        "$n gets a wild look in $s eyes!", victim, None, None, merc.TO_ROOM
    )
