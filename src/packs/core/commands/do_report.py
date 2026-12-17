from __future__ import annotations

import logging

from rom24 import api, handler_game, merc

logger = logging.getLogger(__name__)


def do_report(ctx: api.CommandCtx) -> None:
    """Stock act_info.c do_report: say your hp, mana, move and xp to the room."""
    ch = ctx.ch
    ch.send(
        "You say 'I have %d/%d hp %d/%d mana %d/%d mv %d xp.'\n"
        % (ch.hit, ch.max_hit, ch.mana, ch.max_mana, ch.move, ch.max_move, ch.exp)
    )
    buf = "$n says 'I have %d/%d hp %d/%d mana %d/%d mv %d xp.'" % (
        ch.hit,
        ch.max_hit,
        ch.mana,
        ch.max_mana,
        ch.move,
        ch.max_move,
        ch.exp,
    )
    handler_game.act(buf, ch, None, None, merc.TO_ROOM)
    return


api.register("report", do_report, pos=merc.POS_RESTING, level=0, log=merc.LOG_NORMAL, show=1)
