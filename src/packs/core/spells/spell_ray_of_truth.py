from __future__ import annotations

from typing import TYPE_CHECKING, cast

from rom24 import api, const, fight, game_utils, handler_game, handler_magic, merc, state_checks

if TYPE_CHECKING:
    from rom24.const import SpellFun
    from rom24.living import Living


@api.spell(
    "ray of truth",
    skill_level={"mage": 53, "cleric": 35, "thief": 53, "warrior": 47},
    rating={"mage": 1, "cleric": 1, "thief": 2, "warrior": 2},
    target=merc.TAR_CHAR_OFFENSIVE,
    min_pos=merc.POS_FIGHTING,
    slot=const.SLOT(518),
    min_mana=20,
    beats=12,
    noun_damage="ray of truth",
    msg_off="!Ray of Truth!",
    msg_obj="",
)
def spell_ray_of_truth(ctx: api.SpellCtx) -> None:
    """Stock magic.c spell_ray_of_truth: holy damage of level d10 (save halves), scaled by how evil the
    target is, then casts blindness. Good targets are unharmed. An evil caster hits himself.
    """
    sn = ctx.sn
    level = ctx.level
    ch = ctx.ch
    victim = cast(
        "Living", ctx.target
    )  # Living: a TAR_CHAR_OFFENSIVE spell's target is a character (see SpellCtx.target)
    if ch.is_evil():
        victim = ch
        ch.send("The energy explodes inside you!\n")
    if victim != ch:
        handler_game.act(
            "$n raises $s hand, and a blinding ray of light shoots forth!",
            ch,
            None,
            None,
            merc.TO_ROOM,
        )
        ch.send("You raise your hand and a blinding ray of light shoots forth!\n")

    if state_checks.IS_GOOD(victim):
        handler_game.act("$n seems unharmed by the light.", victim, None, victim, merc.TO_ROOM)
        victim.send("The light seems powerless to affect you.\n")
        return

    dam = ctx.roll_damage(victim, level, lambda: game_utils.dice(level, 10))
    if handler_magic.saves_spell(level, victim, merc.DAM_HOLY):
        dam = game_utils.c_div(dam, 2)

    align = victim.alignment
    align -= 350

    if align < -1000:
        # align + 1000 is negative here (align < -1000); c_div truncates
        # toward zero like stock's `/` instead of floor `//`.
        align = -1000 + game_utils.c_div(align + 1000, 3)

    dam = game_utils.c_div(dam * align * align, 1000000)

    fight.damage(ch, victim, dam, sn, merc.DAM_HOLY, True)
    cast(
        "SpellFun", const.skill_table["blindness"].spell_fun
    )(  # SpellFun: blindness is a core spell, so its spell_fun is its shim (never None or SPELL_FUN_NULL)
        "blindness", game_utils.c_div(3 * level, 4), ch, victim, merc.TARGET_CHAR
    )
