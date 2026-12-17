from __future__ import annotations

from typing import TYPE_CHECKING, cast

from rom24 import api, const, fight, game_utils, handler_magic, merc, update

if TYPE_CHECKING:
    from rom24.living import Living


@api.spell(
    "energy drain",
    skill_level={"mage": 19, "cleric": 22, "thief": 26, "warrior": 23},
    rating={"mage": 1, "cleric": 1, "thief": 2, "warrior": 2},
    target=merc.TAR_CHAR_OFFENSIVE,
    min_pos=merc.POS_FIGHTING,
    slot=const.SLOT(25),
    min_mana=35,
    beats=12,
    noun_damage="energy drain",
    msg_off="!Energy Drain!",
    msg_obj="",
)
def spell_energy_drain(ctx: api.SpellCtx) -> None:
    """Stock magic.c spell_energy_drain: unless the target saves, drain its exp, half its mana and moves,
    and deal 1d(level) damage that heals the caster. The caster's alignment drops 50."""
    sn = ctx.sn
    level = ctx.level
    ch = ctx.ch
    victim = cast(
        "Living", ctx.target
    )  # Living: a TAR_CHAR_OFFENSIVE spell's target is a character (see SpellCtx.target)
    # Drain XP, MANA, HP.
    # Caster gains HP.
    if victim != ch:
        ch.alignment = max(-1000, ch.alignment - 50)

    if handler_magic.saves_spell(level, victim, merc.DAM_NEGATIVE):
        victim.send("You feel a momentary chill.\n")
        return
    if victim.level <= 2:
        dam = ch.hit + 1
    else:
        update.gain_exp(victim, 0 - game_utils.number_range(game_utils.c_div(level, 2), game_utils.c_div(3 * level, 2)))
        victim.mana = game_utils.c_div(victim.mana, 2)
        victim.move = game_utils.c_div(victim.move, 2)
        dam = ctx.roll_damage(victim, level, lambda: game_utils.dice(1, level))
        ch.hit += dam

    victim.send("You feel your life slipping away!\n")
    ch.send("Wow....what a rush!\n")
    fight.damage(ch, victim, dam, sn, merc.DAM_NEGATIVE, True)
