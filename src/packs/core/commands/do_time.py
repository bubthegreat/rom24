from __future__ import annotations

import logging
import time

from rom24 import api, handler_game, merc

logger = logging.getLogger(__name__)


day_name = [
    "the Moon",
    "the Bull",
    "Deception",
    "Thunder",
    "Freedom",
    "the Great Gods",
    "the Sun",
]
month_name = [
    "Winter",
    "the Winter Wolf",
    "the Frost Giant",
    "the Old Forces",
    "the Grand Struggle",
    "the Spring",
    "Nature",
    "Futility",
    "the Dragon",
    "the Sun",
    "the Heat",
    "the Battle",
    "the Dark Shades",
    "the Shadows",
    "the Long Shadows",
    "the Ancient Darkness",
    "the Great Evil",
]

def do_time(ctx: api.CommandCtx) -> None:
    """Stock act_info.c do_time: show the game hour, day and month, the server start time and the system time."""
    ch = ctx.ch
    day = handler_game.time_info.day + 1
    suf = ""
    if day > 4 and day < 20:
        suf = "th"
    elif day % 10 == 1:
        suf = "st"
    elif day % 10 == 2:
        suf = "nd"
    elif day % 10 == 3:
        suf = "rd"
    else:
        suf = "th"

    ch.send(
        "It is %d o'clock %s, Day of %s, %d%s the Month of %s.\n"
        % (
            12
            if (handler_game.time_info.hour % 12 == 0)
            else handler_game.time_info.hour % 12,
            "pm" if handler_game.time_info.hour >= 12 else "am",
            day_name[day % 7],
            day,
            suf,
            month_name[handler_game.time_info.month],
        )
    )
    # Stock act_info.c 1706-1709: str_boot_time and ctime() both end in a
    # newline, so stock prints a blank line after the boot time and the
    # closing period on a line of its own. The time is current_time; the
    # boot time is current_time as main() stamped it before boot
    # (merc.boot_time, set in comm.boot_game: the virtual epoch under the
    # harness clock). time.ctime has C ctime's format.
    ch.send(
        "ROM started up at %s\nThe system time is %s.\n"
        % (
            time.ctime(merc.boot_time) + "\n",
            time.ctime(merc.current_time) + "\n",
        )
    )
    return


api.register("time", do_time, pos=merc.POS_DEAD, level=0, log=merc.LOG_NORMAL, show=1)
