from __future__ import annotations

import logging

from rom24 import api, game_utils, handler_game, merc

logger = logging.getLogger(__name__)


def do_pose(ctx: api.CommandCtx) -> None:
    """A player's class pose: pick one at random up to the player's level and show it to the player and the room."""
    ch = ctx.ch
    if ch.is_npc():
        return
    # Stock act_comm.c do_pose: level = UMIN(ch->level, pose_table_size-1);
    # pose = number_range(0, level). The "band" math below did not match
    # stock's indexing at all (and divided LEVEL_HERO by len(poses), not
    # the pose table's own size minus one).
    poses = ch.guild.poses  # ty: ignore[missing-union-attribute] only a Pc gets here, and a Pc has a guild once creation chose one (nanny CON_GET_NEW_CLASS; a pfile with none loads as a mage); None raises AttributeError, as before
    if not poses:  # a class may have none
        return
    level = min(ch.level, len(poses) - 1)
    to_char, to_room = poses[game_utils.number_range(0, level)]
    handler_game.act(to_char, ch, None, None, merc.TO_CHAR)
    handler_game.act(to_room, ch, None, None, merc.TO_ROOM)


api.register("pose", do_pose, pos=merc.POS_RESTING, level=0, log=merc.LOG_NORMAL, show=1)
