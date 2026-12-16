"""Esiraen's falls (KBK rprog.c 90-106)."""

from __future__ import annotations

from types import ModuleType
from typing import TYPE_CHECKING, cast

from rom24 import api


def _kbk() -> ModuleType:
    """KBK's prog helpers (lib/progs_helpers.py), as loaded now."""
    return api.pack_module("kbk/lib/progs_helpers.py")


if TYPE_CHECKING:
    from rom24.living import Living
    from rom24.prog_context import Ctx


def is_newbie(ch: Living) -> bool:
    """KBK act_info.c 4442 isNewbie: KBK's newbie flag. The pack has no
    newbies yet, so nobody is one."""
    return False


@api.on_entry(room=27517)
def rprog_entry_esiraen_fall(ctx: Ctx) -> None:
    """KBK rprog.c 90-106: whoever comes under the falls has fallen to death,
    but a newbie, an immortal and a ghost."""
    ch = cast("Living", ctx.actor)
    if is_newbie(ch) or ch.is_immortal() or api.pack_module("kbk/lib/state.py").is_ghost(ch):
        return
    ch.send("You scream in absolute terror as you realize that you've fallen from impossible heights.\n")
    ch.send("The last thing you hear is the sound of your body being slammed against the icy water.\n")
    _kbk().kill(ch, ch)
