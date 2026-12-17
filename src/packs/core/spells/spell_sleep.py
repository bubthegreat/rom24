from __future__ import annotations

from typing import TYPE_CHECKING, cast

from rom24 import api, const, handler_game, handler_magic, merc, state_checks
from rom24.flags import ActFlag, AffectFlag

if TYPE_CHECKING:
    from rom24.living import Living


@api.spell(
    "sleep",
    skill_level={"mage": 10, "cleric": 53, "thief": 11, "warrior": 53},
    rating={"mage": 1, "cleric": 1, "thief": 2, "warrior": 2},
    target=merc.TAR_CHAR_OFFENSIVE,
    min_pos=merc.POS_STANDING,
    slot=const.SLOT(38),
    min_mana=15,
    beats=12,
    noun_damage="",
    msg_off="You feel less tired.",
    msg_obj="",
)
def spell_sleep(ctx: api.SpellCtx) -> None:
    """Stock magic.c spell_sleep: put the target to sleep for 4 + level hours. Fails on undead mobs,
    targets more than 2 levels above you, and a charm save at level - 4.
    """
    sn = ctx.sn
    level = ctx.level
    victim = cast(
        "Living", ctx.target
    )  # Living: a TAR_CHAR_OFFENSIVE spell's target is a character (see SpellCtx.target)
    if (
        victim.is_affected(AffectFlag.SLEEP)
        or (victim.is_npc() and victim.act & ActFlag.UNDEAD)
        or (level + 2) < victim.level
        or handler_magic.saves_spell(level - 4, victim, merc.DAM_CHARM)
    ):
        return
    af = handler_game.AFFECT_DATA()
    af.where = merc.TO_AFFECTS
    af.type = sn
    af.level = level
    af.duration = 4 + level
    af.location = merc.APPLY_NONE
    af.modifier = 0
    af.bitvector = AffectFlag.SLEEP
    ctx.put_affect(victim, af, join=True)

    if state_checks.IS_AWAKE(victim):
        victim.send("You feel very sleepy ..... zzzzzz.\n")
        handler_game.act("$n goes to sleep.", victim, None, None, merc.TO_ROOM)
        victim.position = merc.POS_SLEEPING
