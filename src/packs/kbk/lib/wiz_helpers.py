"""Small helpers of KBK's act_wiz.c that the immortals' commands share, and
that other parts may use too (a player's history). Shared code of the pack
(README, "Shared code"): get it with
``api.pack_module("kbk/lib/wiz_helpers.py")`` inside the function that uses
it.

    wiz = api.pack_module("kbk/lib/wiz_helpers.py")
    wiz.add_history(None, victim, "AUTO: Made cabal leader by Zeus.")
"""

from __future__ import annotations

import time
from typing import TYPE_CHECKING, cast

from rom24 import api, merc

if TYPE_CHECKING:
    from rom24.handler_pc import Pc
    from rom24.living import Living


def ctime(moment: int | float | None = None) -> str:
    """C's ``ctime(&t)`` with its newline cut (KBK's chomp): "Sun Dec 13
    10:00:00 2026". The game's time when none is given."""
    return time.ctime(merc.current_time if moment is None else moment)


def hours_played(ch: Living) -> int:
    """KBK ``(ch->played + current_time - ch->logon) / 3600``: the hours a
    player has played, this session too."""
    pc = cast("Pc", ch)  # Pc: only a player has played and logon
    return int((pc.played + merc.current_time - pc.logon) // 3600)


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
