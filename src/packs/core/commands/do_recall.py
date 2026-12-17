from __future__ import annotations

import logging
from typing import TYPE_CHECKING, cast

from rom24 import api, fight, game_utils, handler_game, hooks, instance, merc, state_checks, update
from rom24.flags import ActFlag, AffectFlag, RoomFlag

if TYPE_CHECKING:
    from rom24.handler_pc import Pc
    from rom24.handler_room import Room

logger = logging.getLogger(__name__)


def do_recall(ctx: api.CommandCtx) -> None:
    """Stock act_move.c do_recall: pray to go to the recall room. Players and pets only.
    Fails in a no-recall room or when cursed. In a fight it may fail, and it costs exp.
    Halves the move points."""
    ch = ctx.ch
    if ch.is_npc() and not ch.act & ActFlag.PET:
        ch.send("Only players can recall.\n")
        return
    handler_game.act("$n prays for transportation!", ch, None, None, merc.TO_ROOM)
    location = ctx.room_at(hooks.recall_room(ch))
    if not location:
        ch.send("You are completely lost.\n")
        return
    if ch.in_room == location:
        return
    if ch.in_room.room_flags & RoomFlag.NO_RECALL or ch.is_affected(AffectFlag.CURSE):  # ty: ignore[missing-union-attribute] a recaller in no room raises AttributeError here, as before: stock do_recall (act_move.c 1425) reads the NULL in_room's room_flags
        ch.send("Mota has forsaken you.\n")
        return
    victim = ch.fighting
    if victim:
        skill = ch.get_skill("recall")
        if game_utils.number_percent() < game_utils.c_div(80 * skill, 100):
            if ch.is_pc:
                cast("Pc", ch).check_improve("recall", False, 6)  # Pc: is_pc above (see Living.is_npc)
            state_checks.WAIT_STATE(ch, 4, "recall")
            ch.send("You failed!.\n")
            return
        lose = 25 if ch.desc else 50
        update.gain_exp(ch, 0 - lose)
        if ch.is_pc:
            cast("Pc", ch).check_improve("recall", True, 4)  # Pc: is_pc above (see Living.is_npc)
        ch.send("You recall from combat!  You lose %d exps.\n" % lose)
        fight.stop_fighting(ch, True)
    ch.move = game_utils.c_div(ch.move, 2)
    handler_game.act("$n disappears.", ch, None, None, merc.TO_ROOM)
    cast("Room", ch.in_room).get(
        ch
    )  # Room: the room_flags test above read ch.in_room, which raises AttributeError for None
    location.put(ch)
    handler_game.act("$n appears in the room.", ch, None, None, merc.TO_ROOM)
    ch.do_look("auto")

    if ch.pet is not None:
        instance.characters[ch.pet].do_recall("")
    return


api.register("recall", do_recall, pos=merc.POS_FIGHTING, level=0, log=merc.LOG_NORMAL, show=1)
api.register("/", do_recall, pos=merc.POS_FIGHTING, level=0, log=merc.LOG_NORMAL, show=0)
