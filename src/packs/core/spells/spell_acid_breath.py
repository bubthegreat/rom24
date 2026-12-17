from __future__ import annotations

from typing import TYPE_CHECKING, cast

from rom24 import api, const, effects, fight, game_utils, handler_game, handler_magic, merc

if TYPE_CHECKING:
    from rom24.living import Living


@api.spell(
    "acid breath",
    skill_level={"mage": 31, "cleric": 32, "thief": 33, "warrior": 34},
    rating={"mage": 1, "cleric": 1, "thief": 2, "warrior": 2},
    target=merc.TAR_CHAR_OFFENSIVE,
    min_pos=merc.POS_FIGHTING,
    slot=const.SLOT(200),
    min_mana=100,
    beats=24,
    noun_damage="blast of acid",
    msg_off="!Acid Breath!",
    msg_obj="",
)
def spell_acid_breath(ctx: api.SpellCtx) -> None:
    """Stock magic.c spell_acid_breath: acid breath at one target. Damage grows with the caster's hp and
    level; a save halves it, and acid may corrode the target's gear.
    """
    sn = ctx.sn
    level = ctx.level
    ch = ctx.ch
    victim = cast(
        "Living", ctx.target
    )  # Living: a TAR_CHAR_OFFENSIVE spell's target is a character (see SpellCtx.target)
    # NPC spells.
    handler_game.act("$n spits acid at $N.", ch, None, victim, merc.TO_NOTVICT)
    handler_game.act("$n spits a stream of corrosive acid at you.", ch, None, victim, merc.TO_VICT)
    handler_game.act("You spit acid at $N.", ch, None, victim, merc.TO_CHAR)

    hpch = max(12, ch.hit)

    def breath() -> int:
        hp_dam = game_utils.number_range(game_utils.c_div(hpch, 11) + 1, game_utils.c_div(hpch, 6))
        dice_dam = game_utils.dice(level, 16)
        return max(hp_dam + game_utils.c_div(dice_dam, 10), dice_dam + game_utils.c_div(hp_dam, 10))

    dam = ctx.roll_damage(victim, level, breath)

    if handler_magic.saves_spell(level, victim, merc.DAM_ACID):
        effects.acid_effect(victim, game_utils.c_div(level, 2), game_utils.c_div(dam, 4), merc.TARGET_CHAR)
        fight.damage(ch, victim, game_utils.c_div(dam, 2), sn, merc.DAM_ACID, True)
    else:
        effects.acid_effect(victim, level, dam, merc.TARGET_CHAR)
        fight.damage(ch, victim, dam, sn, merc.DAM_ACID, True)
