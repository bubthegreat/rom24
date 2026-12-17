"""Vampiric touch: a negative-damage hit that feeds the caster with what it deals."""

from __future__ import annotations

from typing import TYPE_CHECKING, cast

from rom24 import api, fight, game_utils, handler_game, handler_magic, merc

if TYPE_CHECKING:
    from rom24.living import Living


@api.spell(
    "vampiric touch",
    skill_level={},
    rating={},
    target=merc.TAR_CHAR_OFFENSIVE,
    min_pos=merc.POS_FIGHTING,
    slot=0,
    min_mana=60,
    beats=24,
    noun_damage="deathly touch",
    msg_off="",
    msg_obj="",
)
def spell_vampiric_touch(ctx: api.SpellCtx) -> None:
    """KBK moremagic.c 2044-2075."""
    ch = ctx.ch
    victim = cast(
        "Living", ctx.target
    )  # Living: a TAR_CHAR_OFFENSIVE spell's target is a character (see SpellCtx.target)
    if victim is ch:
        return
    dam = game_utils.number_range(ctx.level * 3, ctx.level * 6)
    if handler_magic.saves_spell(ctx.level, victim, merc.DAM_NEGATIVE):
        dam = int(dam * 0.6)
    if not victim.imm_flags & api.ImmFlag.NEGATIVE:
        if ch.race.name == "lich":
            handler_game.act("Your unholy power feeds on $N's lifeforce.", ch, None, victim, merc.TO_CHAR)
            ch.hit += dam
            ch.mana += dam
        else:
            handler_game.act("You strengthen your life force at $N's expense.", ch, None, victim, merc.TO_CHAR)
            ch.hit += dam * 2
    fight.damage(ch, victim, dam, ctx.sn, merc.DAM_NEGATIVE, True)
