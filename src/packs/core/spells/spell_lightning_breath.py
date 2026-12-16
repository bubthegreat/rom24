from __future__ import annotations

from typing import TYPE_CHECKING, cast

from rom24 import api, const, effects, fight, game_utils, handler_game, handler_magic, merc

if TYPE_CHECKING:
    from rom24.living import Living


@api.spell(
    "lightning breath",
    skill_level={"mage": 37, "cleric": 40, "thief": 43, "warrior": 46},
    rating={"mage": 1, "cleric": 1, "thief": 2, "warrior": 2},
    target=merc.TAR_CHAR_OFFENSIVE,
    min_pos=merc.POS_FIGHTING,
    slot=const.SLOT(204),
    min_mana=150,
    beats=24,
    noun_damage="blast of lightning",
    msg_off="!Lightning Breath!",
    msg_obj="",
)
def spell_lightning_breath(ctx: api.SpellCtx) -> None:
    """Stock magic.c spell_lightning_breath: a bolt of lightning breathed at one target.
    A save cuts the damage. It can shock the target's gear."""
    sn = ctx.sn
    level = ctx.level
    ch = ctx.ch
    victim = cast("Living", ctx.target)  # Living: a TAR_CHAR_OFFENSIVE spell's target is a character (see SpellCtx.target)
    handler_game.act(
        "$n breathes a bolt of lightning at $N.", ch, None, victim, merc.TO_NOTVICT
    )
    handler_game.act(
        "$n breathes a bolt of lightning at you!", ch, None, victim, merc.TO_VICT
    )
    handler_game.act(
        "You breathe a bolt of lightning at $N.", ch, None, victim, merc.TO_CHAR
    )

    hpch = max(10, ch.hit)
    def breath() -> int:
        hp_dam = game_utils.number_range(game_utils.c_div(hpch, 9) + 1, game_utils.c_div(hpch, 5))
        dice_dam = game_utils.dice(level, 20)
        return max(hp_dam + game_utils.c_div(dice_dam, 10), dice_dam + game_utils.c_div(hp_dam, 10))

    dam = ctx.roll_damage(victim, level, breath)

    if handler_magic.saves_spell(level, victim, merc.DAM_LIGHTNING):
        effects.shock_effect(victim, game_utils.c_div(level, 2), game_utils.c_div(dam, 4), merc.TARGET_CHAR)
        fight.damage(ch, victim, game_utils.c_div(dam, 2), sn, merc.DAM_LIGHTNING, True)
    else:
        effects.shock_effect(victim, level, dam, merc.TARGET_CHAR)
        fight.damage(ch, victim, dam, sn, merc.DAM_LIGHTNING, True)

        #
        # * Spells for mega1.are from Glop//Erkenbrand.


# * Spells for mega1.are from Glop/Erkenbrand. */)
