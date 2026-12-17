from __future__ import annotations

import functools
from typing import TYPE_CHECKING, cast

from rom24 import api, const, fight, game_utils, handler_game, instance, merc, state_checks

if TYPE_CHECKING:
    from rom24.const import SpellFun


@api.spell(
    "holy word",
    skill_level={"mage": 53, "cleric": 36, "thief": 53, "warrior": 42},
    rating={"mage": 2, "cleric": 2, "thief": 4, "warrior": 4},
    target=merc.TAR_IGNORE,
    min_pos=merc.POS_FIGHTING,
    slot=const.SLOT(506),
    min_mana=200,
    beats=24,
    noun_damage="divine wrath",
    msg_off="!Holy Word!",
    msg_obj="",
)
def spell_holy_word(ctx: api.SpellCtx) -> None:
    """Stock magic.c spell_holy_word: frenzy and bless people of the caster's alignment in the room.
    Hit those of the opposite side with curse and energy damage.
    The caster is drained: moves to 0, hit points halved."""
    sn = ctx.sn
    level = ctx.level
    ch = ctx.ch
    # RT really nasty high-level attack spell */
    handler_game.act("$n utters a word of divine power!", ch, None, None, merc.TO_ROOM)
    ch.send("You utter a word of divine power.\n")

    for vch_id in ch.in_room.people:  # ty: ignore[missing-union-attribute] a caster in no room raises AttributeError here, as before: stock spell_holy_word (magic.c 3186) reads the NULL in_room's people
        vch = instance.characters.get(vch_id)
        if vch is None:  # extracted by an earlier strike in this loop
            continue
        if (
            (ch.is_good() and vch.is_good())
            or (ch.is_evil() and vch.is_evil())
            or (ch.is_neutral() and vch.is_neutral())
        ):
            vch.send("You feel full more powerful.\n")
            cast(
                "SpellFun", const.skill_table["frenzy"].spell_fun
            )(  # SpellFun: frenzy is a core spell, so its spell_fun is its shim (never None or SPELL_FUN_NULL)
                "frenzy", level, ch, vch, merc.TARGET_CHAR
            )
            cast(
                "SpellFun", const.skill_table["bless"].spell_fun
            )(  # SpellFun: bless is a core spell, so its spell_fun is its shim (never None or SPELL_FUN_NULL)
                "bless", level, ch, vch, merc.TARGET_CHAR
            )
        elif (ch.is_good() and state_checks.IS_EVIL(vch)) or (ch.is_evil() and state_checks.IS_GOOD(vch)):
            if not fight.is_safe_spell(ch, vch, True):
                cast(
                    "SpellFun", const.skill_table["curse"].spell_fun
                )(  # SpellFun: curse is a core spell, so its spell_fun is its shim (never None or SPELL_FUN_NULL)
                    "curse", level, ch, vch, merc.TARGET_CHAR
                )
                vch.send("You are struck down!\n")
                dam = ctx.roll_damage(vch, level, functools.partial(game_utils.dice, level, 6))
                fight.damage(ch, vch, dam, sn, merc.DAM_ENERGY, True)
        elif state_checks.IS_NEUTRAL(ch):
            if not fight.is_safe_spell(ch, vch, True):
                cast(
                    "SpellFun", const.skill_table["curse"].spell_fun
                )(  # SpellFun: curse is a core spell, so its spell_fun is its shim (never None or SPELL_FUN_NULL)
                    "curse", game_utils.c_div(level, 2), ch, vch, merc.TARGET_CHAR
                )
                vch.send("You are struck down!\n")
                dam = ctx.roll_damage(vch, level, functools.partial(game_utils.dice, level, 4))
                fight.damage(ch, vch, dam, sn, merc.DAM_ENERGY, True)
    ch.send("You feel drained.\n")
    ch.move = 0
    # ch.hit is not provably non-negative at this point (position checks
    # don't guarantee hit > 0); c_div matches stock's truncating `/`.
    ch.hit = game_utils.c_div(ch.hit, 2)
