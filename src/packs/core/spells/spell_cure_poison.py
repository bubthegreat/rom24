from __future__ import annotations

from typing import TYPE_CHECKING, cast

from rom24 import api, const, handler_game, handler_magic, merc, state_checks

if TYPE_CHECKING:
    from rom24.living import Living


@api.spell(
    "cure poison",
    skill_level={"mage": 53, "cleric": 14, "thief": 53, "warrior": 16},
    rating={"mage": 1, "cleric": 1, "thief": 2, "warrior": 2},
    target=merc.TAR_CHAR_DEFENSIVE,
    min_pos=merc.POS_STANDING,
    slot=const.SLOT(43),
    min_mana=5,
    beats=12,
    noun_damage="",
    msg_off="!Cure Poison!",
    msg_obj="",
)
def spell_cure_poison(ctx: api.SpellCtx) -> None:
    """Stock magic.c spell_cure_poison: try to dispel poison on the target. Says so if the target is not
    poisoned; "Spell failed." if the dispel check fails.
    """
    level = ctx.level
    ch = ctx.ch
    victim = cast("Living", ctx.target)  # Living: a TAR_CHAR_DEFENSIVE spell's target is a character (see SpellCtx.target)
    if not state_checks.is_affected(victim, "poison"):
        if victim == ch:
            ch.send("You aren't poisoned.\n")
        else:
            handler_game.act(
                "$N doesn't appear to be poisoned.", ch, None, victim, merc.TO_CHAR
            )
        return

    if handler_magic.check_dispel(level, victim, "poison"):
        victim.send("A warm feeling runs through your body.\n")
        handler_game.act("$n looks much better.", victim, None, None, merc.TO_ROOM)
        return

    ch.send("Spell failed.\n")
