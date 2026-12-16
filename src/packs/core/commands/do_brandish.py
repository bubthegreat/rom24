from __future__ import annotations

import logging
from typing import TYPE_CHECKING, cast

from rom24 import (
    api,
    const,
    game_utils,
    handler_game,
    handler_magic,
    hooks,
    instance,
    merc,
    prog_triggers,
    state_checks,
)

if TYPE_CHECKING:
    from rom24.handler_pc import Pc

logger = logging.getLogger(__name__)


def do_brandish(ctx: api.CommandCtx) -> None:
    """Stock act_obj.c do_brandish: use the held staff's spell on every fitting character in the room.
    Costs two violence pulses. Each use takes one charge, and an empty staff is destroyed.
    A failed skill roll uses a charge without casting."""
    ch = ctx.ch
    staff = ch.get_eq("held")
    if not staff:
        ch.send("You hold nothing in your hand.\n")
        return
    if hooks.refused(ch, "brandish", staff) or prog_triggers.fire_object("brandish", staff, ch):
        return
    if staff.item_type != merc.ITEM_STAFF:
        ch.send("You can brandish only with a staff.\n")
        return
    # Stock act_obj.c do_brandish 1970-1976: a bad sn is < 0, >= MAX_SKILL
    # or a spell_fun of 0 ("reserved"; the port's SPELL_FUN_NULL). A skill's
    # spell_fun is spell_null (None here), which is not bad: it runs and
    # says "That's not a spell!".
    sn = staff.value[3]
    if (
        not sn
        or sn not in const.skill_table
        or const.skill_table[sn].spell_fun is const.SPELL_FUN_NULL
    ):
        logger.error("BUG: Do_brandish: bad sn %s.", sn)
        return
    state_checks.WAIT_STATE(ch, 2 * merc.PULSE_VIOLENCE, "brandish")
    if cast("int", staff.value[2]) > 0:  # a staff (item type tested above): value[2] is its charges, a number
        handler_game.act("$n brandishes $p.", ch, staff, None, merc.TO_ROOM)
        handler_game.act("You brandish $p.", ch, staff, None, merc.TO_CHAR)
        if (
            ch.level < staff.level
            or game_utils.number_percent() >= 20 + game_utils.c_div(ch.get_skill("staves") * 4, 5)
        ):
            handler_game.act("You fail to invoke $p.", ch, staff, None, merc.TO_CHAR)
            handler_game.act("...and nothing happens.", ch, None, None, merc.TO_ROOM)
            if ch.is_pc:
                cast("Pc", ch).check_improve("staves", False, 2)  # Pc: is_pc above (see Living.is_npc)
        else:
            for vch_id in ch.in_room.people[:]:  # ty: ignore[missing-union-attribute] a brandisher in no room raises AttributeError here, as before: stock do_brandish (act_obj.c 1992) walks the NULL in_room's people
                vch = instance.characters.get(vch_id)
                if vch is None:  # extracted by an earlier invoke in this loop
                    continue
                target = const.skill_table[sn].target
                if target == merc.TAR_IGNORE:
                    if vch != ch:
                        continue
                elif target == merc.TAR_CHAR_OFFENSIVE:
                    if vch.is_npc() if ch.is_npc() else not vch.is_npc():
                        continue
                elif target == merc.TAR_CHAR_DEFENSIVE:
                    if not vch.is_npc() if ch.is_npc() else vch.is_npc():
                        continue
                elif target == merc.TAR_CHAR_SELF:
                    if vch != ch:
                        continue
                else:
                    logger.error("BUG: Do_brandish: bad target for sn %s.", sn)
                    return
                handler_magic.obj_cast_spell(
                    cast("str", staff.value[3]), cast("int", staff.value[0]), ch, vch, None  # a staff: value[3] is its spell, a skill_table name (tested above); value[0] is its level, a number
                )
                if ch.is_pc:
                    cast("Pc", ch).check_improve("staves", True, 2)  # Pc: is_pc above (see Living.is_npc)
    staff.value[2] -= 1  # ty: ignore[unsupported-operator] a staff (item type tested above): value[2] is its charges, a number; an augmented assignment cannot take a cast; a name raises TypeError, as before
    if cast("int", staff.value[2]) <= 0:  # a staff (item type tested above): value[2] is its charges, a number
        handler_game.act(
            "$n's $p blazes bright and is gone.", ch, staff, None, merc.TO_ROOM
        )
        handler_game.act(
            "Your $p blazes bright and is gone.", ch, staff, None, merc.TO_CHAR
        )
        staff.extract()

api.register("brandish", do_brandish, pos=merc.POS_RESTING, level=0, log=merc.LOG_NORMAL, show=1)
