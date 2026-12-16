from __future__ import annotations

from typing import TYPE_CHECKING, cast

from rom24 import api, const, game_utils, handler_game, handler_magic, merc
from rom24.flags import ActFlag, AffectFlag

if TYPE_CHECKING:
    from rom24.living import Living


@api.spell(
    "plague",
    skill_level={"mage": 23, "cleric": 17, "thief": 36, "warrior": 26},
    rating={"mage": 1, "cleric": 1, "thief": 2, "warrior": 2},
    target=merc.TAR_CHAR_OFFENSIVE,
    min_pos=merc.POS_FIGHTING,
    slot=const.SLOT(503),
    min_mana=20,
    beats=12,
    noun_damage="sickness",
    msg_off="Your sores vanish.",
    msg_obj="",
)
def spell_plague(ctx: api.SpellCtx) -> None:
    """Stock magic.c spell_plague: give the target the plague for level hours, with -5 strength. A disease
    save, or an undead mob, stops it.
    """
    sn = ctx.sn
    level = ctx.level
    ch = ctx.ch
    victim = cast("Living", ctx.target)  # Living: a TAR_CHAR_OFFENSIVE spell's target is a character (see SpellCtx.target)
    # RT plague spell, very nasty */
    if handler_magic.saves_spell(level, victim, merc.DAM_DISEASE) or (
        victim.is_npc() and victim.act & ActFlag.UNDEAD
    ):
        if ch == victim:
            ch.send("You feel momentarily ill, but it passes.\n")
        else:
            handler_game.act(
                "$N seems to be unaffected.", ch, None, victim, merc.TO_CHAR
            )
        return

    af = handler_game.AFFECT_DATA()
    af.where = merc.TO_AFFECTS
    af.type = sn
    af.level = game_utils.c_div(level * 3, 4)
    af.duration = level
    af.location = merc.APPLY_STR
    af.modifier = -5
    af.bitvector = AffectFlag.PLAGUE
    ctx.put_affect(victim, af, join=True)

    victim.send("You scream in agony as plague sores erupt from your skin.\n")
    handler_game.act(
        "$n screams in agony as plague sores erupt from $s skin.",
        victim,
        None,
        None,
        merc.TO_ROOM,
    )
