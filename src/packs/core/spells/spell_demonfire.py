from __future__ import annotations

from typing import TYPE_CHECKING, cast

from rom24 import api, const, fight, game_utils, handler_game, handler_magic, merc

if TYPE_CHECKING:
    from rom24.const import SpellFun
    from rom24.living import Living


@api.spell(
    "demonfire",
    skill_level={"mage": 53, "cleric": 34, "thief": 53, "warrior": 45},
    rating={"mage": 1, "cleric": 1, "thief": 2, "warrior": 2},
    target=merc.TAR_CHAR_OFFENSIVE,
    min_pos=merc.POS_FIGHTING,
    slot=const.SLOT(505),
    min_mana=20,
    beats=12,
    noun_damage="torments",
    msg_off="!Demonfire!",
    msg_obj="",
)
def spell_demonfire(ctx: api.SpellCtx) -> None:
    """Stock magic.c spell_demonfire: negative damage of level d10 (save halves), costs the caster 50
    alignment, then casts curse at 3/4 level. A caster who is not evil hits himself.
    """
    sn = ctx.sn
    level = ctx.level
    ch = ctx.ch
    victim = cast(
        "Living", ctx.target
    )  # Living: a TAR_CHAR_OFFENSIVE spell's target is a character (see SpellCtx.target)
    # RT replacement demonfire spell */
    if not ch.is_npc() and not ch.is_evil():
        victim = ch
        ch.send("The demons turn upon you!\n")

    ch.alignment = max(-1000, ch.alignment - 50)

    if victim != ch:
        handler_game.act(
            "$n calls forth the demons of Hell upon $N!",
            ch,
            None,
            victim,
            merc.TO_ROOM,
        )
        handler_game.act(
            "$n has assailed you with the demons of Hell!",
            ch,
            None,
            victim,
            merc.TO_VICT,
        )
        ch.send("You conjure forth the demons of hell!\n")
    dam = ctx.roll_damage(victim, level, lambda: game_utils.dice(level, 10))
    if handler_magic.saves_spell(level, victim, merc.DAM_NEGATIVE):
        dam = game_utils.c_div(dam, 2)
    fight.damage(ch, victim, dam, sn, merc.DAM_NEGATIVE, True)
    cast(
        "SpellFun", const.skill_table["curse"].spell_fun
    )(  # SpellFun: curse is a core spell, so its spell_fun is its shim (never None or SPELL_FUN_NULL)
        "curse", game_utils.c_div(3 * level, 4), ch, victim, merc.TARGET_CHAR
    )
