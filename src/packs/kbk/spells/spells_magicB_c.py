"""KBK magic.c spells that stock also has, whose KBK body differs (fly to
poison). Each takes the place of core's (override=True); with the pack off,
core's is back."""

from __future__ import annotations

from typing import TYPE_CHECKING, cast

from rom24 import api, handler_game, merc
from rom24.flags import AffectFlag

if TYPE_CHECKING:
    from rom24.living import Living


@api.spell(
    "fly",
    skill_level={},
    rating={},
    target=merc.TAR_CHAR_DEFENSIVE,
    min_pos=merc.POS_STANDING,
    slot=56,
    min_mana=10,
    beats=18,
    noun_damage="",
    msg_off="You slowly float to the ground.",
    msg_obj="",
    override=True,  # KBK: a bolo stops it, and the affect is KBK's (aftype, its line in `affects`)
)
def spell_fly(ctx: api.SpellCtx) -> None:
    """KBK magic.c spell_fly 3413-3445."""
    helpers = api.pack_module("kbk/lib/spells_magicB_helpers.py")
    ch = ctx.ch
    victim = cast("Living", ctx.target)  # Living: a TAR_CHAR_DEFENSIVE spell's target is a character
    if victim.is_affected(AffectFlag.FLYING):
        if victim is ch:
            ch.send("You are already airborne.\n")
        else:
            handler_game.act("$N doesn't need your help to fly.", ch, None, victim, merc.TO_CHAR)
        return
    if ch.is_affected("bolo toss"):
        ch.send("Your magic cannot overcome the weight of the bolo twisted around your torso.\n")
        return
    af = helpers.affect(
        ctx.sn, ctx.level, ctx.level + 3, bitvector=AffectFlag.FLYING, aftype=helpers.spell_aftype(ch), msg="grants flight"
    )
    victim.affect_add(af)
    victim.send("Your feet rise off the ground.\n")
    handler_game.act("$n's feet rise off the ground.", victim, None, None, merc.TO_ROOM)
