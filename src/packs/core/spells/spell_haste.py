from __future__ import annotations

from typing import TYPE_CHECKING, cast

from rom24 import api, const, game_utils, handler_game, handler_magic, merc, state_checks
from rom24.flags import AffectFlag, OffFlag

if TYPE_CHECKING:
    from rom24.handler_npc import Npc
    from rom24.living import Living


@api.spell(
    "haste",
    skill_level={"mage": 21, "cleric": 53, "thief": 26, "warrior": 29},
    rating={"mage": 1, "cleric": 1, "thief": 2, "warrior": 2},
    target=merc.TAR_CHAR_DEFENSIVE,
    min_pos=merc.POS_FIGHTING,
    slot=const.SLOT(502),
    min_mana=30,
    beats=12,
    noun_damage="",
    msg_off="You feel yourself slow down.",
    msg_obj="",
)
def spell_haste(ctx: api.SpellCtx) -> None:
    """Stock magic.c spell_haste: speed up the target, with dexterity +1 (+2 at level 18, +3 at 25, +4 at
    32). It lasts level / 2 hours on yourself and level / 4 on others. On a slowed target it tries to
    dispel slow instead.
    """
    sn = ctx.sn
    level = ctx.level
    ch = ctx.ch
    victim = cast(
        "Living", ctx.target
    )  # Living: a TAR_CHAR_DEFENSIVE spell's target is a character (see SpellCtx.target)
    # RT haste spell */
    if (
        state_checks.is_affected(victim, sn)
        or victim.is_affected(AffectFlag.HASTE)
        or (
            victim.is_npc() and cast("Npc", victim).off_flags & OffFlag.FAST
        )  # Npc: is_npc() on the line (see Living.is_npc)
    ):
        if victim == ch:
            ch.send("You can't move any faster!\n")
        else:
            handler_game.act(
                "$N is already moving as fast as $E can.",
                ch,
                None,
                victim,
                merc.TO_CHAR,
            )
        return
    if victim.is_affected(AffectFlag.SLOW):
        if not handler_magic.check_dispel(level, victim, "slow"):
            if victim != ch:
                ch.send("Spell failed.\n")
            victim.send("You feel momentarily faster.\n")
            return
        handler_game.act("$n is moving less slowly.", victim, None, None, merc.TO_ROOM)
        return
    af = handler_game.AFFECT_DATA()
    af.where = merc.TO_AFFECTS
    af.type = sn
    af.level = level
    if victim == ch:
        af.duration = game_utils.c_div(level, 2)
    else:
        af.duration = game_utils.c_div(level, 4)
    af.location = merc.APPLY_DEX
    af.modifier = 1 + (level >= 18) + (level >= 25) + (level >= 32)
    af.bitvector = AffectFlag.HASTE
    ctx.put_affect(victim, af)
    victim.send("You feel yourself moving more quickly.\n")
    handler_game.act("$n is moving more quickly.", victim, None, None, merc.TO_ROOM)
    if ch != victim:
        ch.send("Ok.\n")
