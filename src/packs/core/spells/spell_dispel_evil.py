from __future__ import annotations

from typing import TYPE_CHECKING, cast

from rom24 import api, const, fight, game_utils, handler_game, handler_magic, merc, state_checks

if TYPE_CHECKING:
    from rom24.living import Living


@api.spell(
    "dispel evil",
    skill_level={"mage": 53, "cleric": 15, "thief": 53, "warrior": 21},
    rating={"mage": 1, "cleric": 1, "thief": 2, "warrior": 2},
    target=merc.TAR_CHAR_OFFENSIVE,
    min_pos=merc.POS_FIGHTING,
    slot=const.SLOT(22),
    min_mana=15,
    beats=12,
    noun_damage="dispel evil",
    msg_off="!Dispel Evil!",
    msg_obj="",
)
def spell_dispel_evil(ctx: api.SpellCtx) -> None:
    """Stock magic.c spell_dispel_evil: holy damage to an evil target (save halves). Good targets are
    protected and neutral ones unaffected. An evil player caster hits himself.
    """
    sn = ctx.sn
    level = ctx.level
    ch = ctx.ch
    victim = cast("Living", ctx.target)  # Living: a TAR_CHAR_OFFENSIVE spell's target is a character (see SpellCtx.target)
    if not ch.is_npc() and ch.is_evil():
        victim = ch

    if state_checks.IS_GOOD(victim):
        handler_game.act("Mota protects $N.", ch, None, victim, merc.TO_ROOM)
        return

    if state_checks.IS_NEUTRAL(victim):
        handler_game.act(
            "$N does not seem to be affected.", ch, None, victim, merc.TO_CHAR
        )
        return

    if victim.hit > (ch.level * 4):
        dam = ctx.roll_damage(victim, level, lambda: game_utils.dice(level, 4))
    else:
        # Stock magic.c 1973: UMAX(victim->hit, dice(level,4)) is a macro,
        # so dice rolls again when its first roll is the larger.
        dam = ctx.roll_damage(
            victim, level, lambda: game_utils.c_umax(victim.hit, lambda: game_utils.dice(level, 4))
        )
    if handler_magic.saves_spell(level, victim, merc.DAM_HOLY):
        dam = game_utils.c_div(dam, 2)
    fight.damage(ch, victim, dam, sn, merc.DAM_HOLY, True)
