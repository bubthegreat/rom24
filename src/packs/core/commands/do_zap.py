from __future__ import annotations

import logging
from typing import TYPE_CHECKING, cast

from rom24 import api, game_utils, handler_game, handler_magic, hooks, merc, state_checks

if TYPE_CHECKING:
    from rom24.handler_pc import Pc

logger = logging.getLogger(__name__)


def do_zap(ctx: api.CommandCtx) -> None:
    """Stock act_obj.c do_zap: use the held wand's spell on a character, or an object, in the room.
    With no argument it zaps the current opponent. Costs two violence pulses and a charge.
    A failed skill roll wastes the charge. A wand left with no charges explodes."""
    ch = ctx.ch
    argument = ctx.arg
    argument, arg = game_utils.read_word(argument)
    if not arg and not ch.fighting:
        ch.send("Zap whom or what?\n")
        return
    wand = ch.get_eq("held")
    if not wand:
        ch.send("You hold nothing in your hand.\n")
        return
    if wand.item_type != merc.ITEM_WAND:
        ch.send("You can zap only with a wand.\n")
        return
    if hooks.refused(ch, "zap", wand):
        return
    obj = None
    victim = None
    if not arg:
        if ch.fighting:
            victim = ch.fighting
        else:
            ch.send("Zap whom or what?\n")
            return
    else:
        # Stock act_obj.c do_zap 2081-2086: a character match leaves obj
        # NULL (get_obj_here is not called).
        victim = ch.get_char_room(arg)
        if victim is None:
            obj = ch.get_item_here(arg)
        if not victim and not obj:
            ch.send("You can't find it.\n")
            return
    # Stock act_obj.c do_zap 2089: the lag follows either target branch.
    state_checks.WAIT_STATE(ch, 2 * merc.PULSE_VIOLENCE, "zap")

    if cast("int", wand.value[2]) > 0:  # a wand (item type tested above): value[2] is its charges, a number
        if victim:
            handler_game.act("$n zaps $N with $p.", ch, wand, victim, merc.TO_NOTVICT)
            handler_game.act("You zap $N with $p.", ch, wand, victim, merc.TO_CHAR)
            handler_game.act("$n zaps you with $p.", ch, wand, victim, merc.TO_VICT)
        else:
            handler_game.act("$n zaps $P with $p.", ch, wand, obj, merc.TO_ROOM)
            handler_game.act("You zap $P with $p.", ch, wand, obj, merc.TO_CHAR)
        if (
            ch.level < wand.level
            or game_utils.number_percent() >= 20 + game_utils.c_div(ch.get_skill("wands") * 4, 5)
        ):
            handler_game.act(
                "Your efforts with $p produce only smoke and sparks.",
                ch,
                wand,
                None,
                merc.TO_CHAR,
            )
            handler_game.act(
                "$n's efforts with $p produce only smoke and sparks.",
                ch,
                wand,
                None,
                merc.TO_ROOM,
            )
            if ch.is_pc:
                cast("Pc", ch).check_improve("wands", False, 2)  # Pc: is_pc above (see Living.is_npc)
        else:
            handler_magic.obj_cast_spell(cast("str", wand.value[3]), cast("int", wand.value[0]), ch, victim, obj)  # a wand (item type tested above): value[3] is its spell's name, value[0] its level, a number
            if ch.is_pc:
                cast("Pc", ch).check_improve("wands", True, 2)  # Pc: is_pc above (see Living.is_npc)
    wand.value[2] -= 1  # ty: ignore[unsupported-operator] a wand (item type tested above): value[2] is its charges, a number; an augmented assignment cannot take a cast; a name raises TypeError, as before
    if cast("int", wand.value[2]) <= 0:  # a wand (item type tested above): value[2] is its charges, a number
        handler_game.act(
            "$n's $p explodes into fragments.", ch, wand, None, merc.TO_ROOM
        )
        handler_game.act(
            "Your $p explodes into fragments.", ch, wand, None, merc.TO_CHAR
        )
        wand.extract()


api.register("zap", do_zap, pos=merc.POS_RESTING, level=0, log=merc.LOG_NORMAL, show=1)
