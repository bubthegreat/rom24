from __future__ import annotations

import functools
from typing import TYPE_CHECKING, cast

from rom24 import api, const, fight, game_utils, handler_game, handler_magic, instance, merc

if TYPE_CHECKING:
    from rom24.living import Living


@api.spell(
    "chain lightning",
    skill_level={"mage": 33, "cleric": 53, "thief": 39, "warrior": 36},
    rating={"mage": 1, "cleric": 1, "thief": 2, "warrior": 2},
    target=merc.TAR_CHAR_OFFENSIVE,
    min_pos=merc.POS_FIGHTING,
    slot=const.SLOT(500),
    min_mana=25,
    beats=12,
    noun_damage="lightning",
    msg_off="!Chain Lightning!",
    msg_obj="",
)
def spell_chain_lightning(ctx: api.SpellCtx) -> None:
    """Stock magic.c spell_chain_lightning: level d6 lightning damage to the target (a save cuts it to a third).
    The bolt then arcs to other people in the room, each time 4 levels weaker, and may hit the caster."""
    sn = ctx.sn
    level = ctx.level
    ch = ctx.ch
    victim = cast("Living", ctx.target)  # Living: a TAR_CHAR_OFFENSIVE spell's target is a character (see SpellCtx.target)
    # H first strike */
    handler_game.act(
        "A lightning bolt leaps from $n's hand and arcs to $N.",
        ch,
        None,
        victim,
        merc.TO_ROOM,
    )
    handler_game.act(
        "A lightning bolt leaps from your hand and arcs to $N.",
        ch,
        None,
        victim,
        merc.TO_CHAR,
    )
    handler_game.act(
        "A lightning bolt leaps from $n's hand and hits you!",
        ch,
        None,
        victim,
        merc.TO_VICT,
    )

    dam = ctx.roll_damage(victim, level, lambda: game_utils.dice(level, 6))
    if handler_magic.saves_spell(level, victim, merc.DAM_LIGHTNING):
        dam = game_utils.c_div(dam, 3)
    fight.damage(ch, victim, dam, sn, merc.DAM_LIGHTNING, True)
    last_vict = victim
    level = level - 4  # decrement damage */

    # new targets */
    while level > 0:
        found = False
        for tmp_vict_id in ch.in_room.people:  # ty: ignore[missing-union-attribute] a caster in no room raises AttributeError here, as before: stock spell_chain_lightning (magic.c 1231) reads the NULL in_room's people
            tmp_vict = instance.characters.get(tmp_vict_id)
            if tmp_vict is None:  # extracted by an earlier arc in this loop
                continue
            if (
                not fight.is_safe_spell(ch, tmp_vict, True)
                and tmp_vict is not last_vict
            ):
                found = True
                last_vict = tmp_vict
                handler_game.act(
                    "The bolt arcs to $n!", tmp_vict, None, None, merc.TO_ROOM
                )
                handler_game.act(
                    "The bolt hits you!", tmp_vict, None, None, merc.TO_CHAR
                )
                dam = ctx.roll_damage(tmp_vict, level, functools.partial(game_utils.dice, level, 6))
                if handler_magic.saves_spell(level, tmp_vict, merc.DAM_LIGHTNING):
                    dam = game_utils.c_div(dam, 3)
                fight.damage(ch, tmp_vict, dam, sn, merc.DAM_LIGHTNING, True)
                level = level - 4  # decrement damage */

        if not found:  # no target found, hit the caster */
            if ch is None:
                return

            if last_vict == ch:  # no double hits */
                handler_game.act(
                    "The bolt seems to have fizzled out.", ch, None, None, merc.TO_ROOM
                )
                handler_game.act(
                    "The bolt grounds out through your body.",
                    ch,
                    None,
                    None,
                    merc.TO_CHAR,
                )
                return

            last_vict = ch
            handler_game.act(
                "The bolt arcs to $n...whoops!", ch, None, None, merc.TO_ROOM
            )
            ch.send("You are struck by your own lightning!\n")
            dam = ctx.roll_damage(ch, level, functools.partial(game_utils.dice, level, 6))
            if handler_magic.saves_spell(level, ch, merc.DAM_LIGHTNING):
                dam = game_utils.c_div(dam, 3)
            fight.damage(ch, ch, dam, sn, merc.DAM_LIGHTNING, True)
            level = level - 4  # decrement damage */
            if ch is None:
                return
