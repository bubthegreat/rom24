"""An example spell: a soft light that makes its target a little harder to
hit. Its levels and costs per class are here; a class of another pack may
list it in its own row (guild_table.json, "skills") instead."""

from __future__ import annotations

from typing import TYPE_CHECKING, cast

from rom24 import api

if TYPE_CHECKING:
    from rom24.living import Living


@api.spell(
    "glimmer",
    skill_level={"druid": 1},
    rating={"druid": 1},
    target=api.TAR_CHAR_DEFENSIVE,
    min_pos=api.POS_STANDING,
    slot=0,
    min_mana=5,
    beats=12,
    msg_off="Your glimmer fades.",
)
def spell_glimmer(ctx: api.SpellCtx) -> None:
    """The glimmer spell: a character already under it is told so. Otherwise it gets -10 armor class for 4 turns
    plus a quarter of the caster's level. Change this body to make your own spell.
    """
    victim = cast("Living", ctx.target)  # a TAR_CHAR_DEFENSIVE spell's target is a character
    if ctx.engine.state_checks.is_affected(victim, ctx.sn):
        ctx.send("That one already glimmers.")
        return
    af = ctx.engine.handler_game.AFFECT_DATA()
    af.where = api.TO_AFFECTS
    af.type = ctx.sn
    af.level = ctx.level
    af.duration = 4 + ctx.level // 4
    af.modifier = -10
    af.location = api.APPLY_AC
    af.bitvector = 0
    victim.affect_add(af)
    victim.send("A soft glimmer surrounds you.\n")
    if ctx.ch is not victim:
        ctx.act("$N begins to glimmer.", None, victim, to=api.TO_CHAR)
