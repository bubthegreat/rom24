from __future__ import annotations

import logging
from typing import cast

from rom24 import api, instance, merc
from rom24.flags import ExitFlag, PlrFlag

logger = logging.getLogger(__name__)


# Thanks to Zrin for auto-exit part.
def do_exits(ctx: api.CommandCtx) -> None:
    """Stock act_info.c do_exits: list the exits you can see. "auto" gives the one-line form used on room
    entry; immortals also see room vnums.
    """
    ch = ctx.ch
    argument = ctx.arg
    fAuto = argument.lower() == "auto"
    buf = ""
    if not ch.check_blind():
        return
    if fAuto:
        buf += "[[Exits:"
    elif ch.is_immortal():
        buf += "Obvious exits from room %d:\n" % ch.in_room.vnum  # ty: ignore[missing-union-attribute] a character in no room raises AttributeError here, as before: stock do_exits (act_info.c 1334) reads the NULL in_room's vnum
    else:
        buf += "Obvious exits:\n"
    found = False
    for door, pexit in enumerate(ch.in_room.exit):  # ty: ignore[missing-union-attribute] a character in no room raises AttributeError here, as before: stock do_exits (act_info.c 1341) reads the NULL in_room's exits
        # Stock act_info.c 1341-1344 skips an exit that leads nowhere
        # (to_room NULL). Port-only omni mode shows every exit (a player
        # only: PLR_OMNI is ACT_GAIN's bit).
        if pexit and (
            (not ch.is_npc() and ch.act & PlrFlag.OMNI)
            or (
                pexit.to_room
                and ch.can_see_room(pexit.to_room)
                and not pexit.exit_info & ExitFlag.CLOSED
            )
        ):
            found = True
            if pexit.is_broken:
                # Port-only omni: an exit to nowhere. In the list it ends
                # its line, as stock ends every exit line (act_info.c
                # 1360-1364); in "exits auto" the exits share one line.
                buf += " #%s#" % (merc.dir_name[door])
                if not fAuto:
                    buf += "\n"
                continue
            pto_room = instance.rooms[cast("int", pexit.to_room)]  # an exit that is not broken leads to a room (Exit.__init__ marks it broken when its vnum has none)
            if fAuto:
                if pexit.exit_info & ExitFlag.CLOSED:
                    buf += " [[%s]]" % (merc.dir_name[door])
                else:
                    buf += " %s" % merc.dir_name[door]
                if not ch.is_npc() and ch.act & PlrFlag.OMNI:
                    buf += "(%d)" % pto_room.vnum
            elif pto_room:
                buf += "%-5s - %s" % (
                    merc.dir_name[door].capitalize(),
                    "Too dark to tell" if pto_room.is_dark() else pto_room.name,
                )
                if ch.is_immortal():
                    buf += " (room %d)\n" % pto_room.vnum
                else:
                    buf += "\n"
    if not found:
        buf += " none" if fAuto else "None.\n"
    if fAuto:
        buf += "]]\n"
    ch.send(buf)
    return


api.register("exits", do_exits, pos=merc.POS_RESTING, level=0, log=merc.LOG_NORMAL, show=1)
