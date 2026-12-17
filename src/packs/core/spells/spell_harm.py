from __future__ import annotations

from typing import TYPE_CHECKING, cast

from rom24 import api, const, fight, game_utils, handler_magic, merc

if TYPE_CHECKING:
    from rom24.living import Living


@api.spell(
    "harm",
    skill_level={"mage": 53, "cleric": 23, "thief": 53, "warrior": 28},
    rating={"mage": 1, "cleric": 1, "thief": 2, "warrior": 2},
    target=merc.TAR_CHAR_OFFENSIVE,
    min_pos=merc.POS_FIGHTING,
    slot=const.SLOT(27),
    min_mana=35,
    beats=12,
    noun_damage="harm spell",
    # Stock const.c: "!Harm!,\t\t""" -- the comma and two tabs sit inside the
    # string, and the empty literal after it joins on.
    msg_off="!Harm!,\t\t",
    msg_obj="",
)
def spell_harm(ctx: api.SpellCtx) -> None:
    """Stock magic.c spell_harm: harm damage that takes nearly all of the target's hp (at least 20, at most
    100). A save cuts it to at most 50.
    """
    sn = ctx.sn
    level = ctx.level
    ch = ctx.ch
    victim = cast(
        "Living", ctx.target
    )  # Living: a TAR_CHAR_OFFENSIVE spell's target is a character (see SpellCtx.target)
    # Stock magic.c 2965: UMAX(20, victim->hit - dice(1,4)) is a macro, so
    # dice rolls again when victim->hit minus the first roll is the larger.
    dam = ctx.roll_damage(victim, level, lambda: game_utils.c_umax(20, lambda: victim.hit - game_utils.dice(1, 4)))
    if handler_magic.saves_spell(level, victim, merc.DAM_HARM):
        dam = min(50, game_utils.c_div(dam, 2))
    dam = min(100, dam)
    fight.damage(ch, victim, dam, sn, merc.DAM_HARM, True)
