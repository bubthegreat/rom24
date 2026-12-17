"""Small helpers of KBK's act_wiz.c that the immortals' commands share, and
that other parts may use too (a player's history). Shared code of the pack
(README, "Shared code"): get it with
``api.pack_module("kbk/lib/wiz_helpers.py")`` inside the function that uses
it.

    wiz = api.pack_module("kbk/lib/wiz_helpers.py")
    wiz.add_history(None, victim, "AUTO: Made cabal leader by Zeus.")
    wiz.log_naughty(ch, argument, wiz.LOG_SET)
"""

from __future__ import annotations

import os
import time
from typing import TYPE_CHECKING, cast

from rom24 import api, instance, merc, settings

if TYPE_CHECKING:
    from rom24.handler_item import Items
    from rom24.living import Living
    from rom24.world_classes import Area

GOD_LOG = "glog.txt"  # KBK merc.h 3467 GOD_LOG_FILE, in the system folder
LOG_LOAD, LOG_SET, LOG_STRING = 1, 2, 3  # log_naughty's logtype


def areas() -> list[Area]:
    """KBK area_first's list: the areas in the order they load."""
    return sorted(instance.areas.values(), key=lambda area: area.index)


def item_type(obj: Items) -> str:
    """An object's type as KBK names it: the pack's own (skeleton,
    instrument), kept in its kbk section, where the engine has none."""
    return cast("str", obj.packs["kbk"].item_type) or str(obj.item_type)


def ctime(moment: int | float | None = None) -> str:
    """C's ``ctime(&t)`` with its newline cut (KBK's chomp): "Sun Dec 13
    10:00:00 2026". The game's time when none is given."""
    return time.ctime(merc.current_time if moment is None else moment)


def hours_played(ch: Living) -> int:
    """KBK ``(ch->played + current_time - ch->logon) / 3600``: the hours a
    player has played, this session too."""
    return cast("int", api.pack_module("kbk/lib/state.py").played(ch)) // 3600


def add_history(ch: Living | None, victim: Living, text: str) -> None:
    """KBK act_wiz.c add_history 6376-6402: a line on a player's history,
    after a header that names who wrote it (``AUTO`` when no one did). A
    mob has no history. KBK ends each line with "\\n\\r"; here with "\\n"."""
    if victim.is_npc():
        return
    held = api.pack_module("kbk/lib/state.py").char(victim)
    held.history = "%sAdded by %s (%s at %d hours)\n%s\n" % (
        held.history,
        ch.name if ch is not None else "AUTO",
        ctime(),
        hours_played(victim),
        text,
    )


def log_naughty(ch: Living, argument: str, logtype: int) -> None:
    """KBK act_wiz.c log_naughty 6213-6227: a line in the gods' log for each
    load (1), set (2) and string (3). KBK's file is /kbk/sys/glog.txt; here
    glog.txt in the system folder. KBK crashes when it cannot open it; here
    nothing is written."""
    what = {
        LOG_LOAD: "LOAD: %s is loading %s.\n",
        LOG_SET: "SET: %s is setting %s.\n",
        LOG_STRING: "STRING: %s is stringing %s.\n",
    }
    if logtype not in what:
        return
    try:
        with open(os.path.join(settings.SYSTEM_DIR, GOD_LOG), "a", encoding="utf-8") as fp:
            fp.write(what[logtype] % (ch.name, argument))
    except OSError:
        pass
