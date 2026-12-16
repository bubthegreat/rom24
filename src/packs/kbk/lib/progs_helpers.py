"""What KBK's progs (iprog.c, mprog.c, rprog.c) call that the engine has in
another form. Shared code of the pack (README, "Shared code"): get it with
``api.pack_module("kbk/lib/progs_helpers.py")`` inside the function that uses
it. A named blow, a death and an affect are the same for a prog as for the
rest of the pack: lib/fight.py named_blow and raw_kill, lib/sys_handler.py
init_affect."""

from __future__ import annotations

import logging
from typing import TYPE_CHECKING

from rom24 import api, interp

if TYPE_CHECKING:
    from rom24.handler_item import Items
    from rom24.living import Living

logger = logging.getLogger(__name__)

# KBK merc.h WEAPON_*, by number. KBK has a staff class (9), which stock has not.
WEAPON_CLASSES = ("exotic", "sword", "dagger", "spear", "mace", "axe", "flail", "whip", "polearm", "staff")

# KBK's flags (flags/flags.py names them; the same name and bit again changes nothing).
NO_DISARM = api.flag(api.ExtraFlag, "no_disarm", 1 << 40)
LOOKING_GLASS = api.flag(api.AffectFlag, "looking_glass", 1 << 11)


def is_worn(obj: Items) -> bool:
    """KBK handler.c 4320 is_worn: it is on, not only carried."""
    return bool(obj.equipped_to)


def command(ch: Living, name: str, argument: str) -> None:
    """KBK do_<name>(ch, argument): run a command's code by its name, as the
    game has it (KBK's, once ported). A command that is not here does nothing."""
    found = interp.cmd_table.get(name)
    if found is None:
        logger.info("A prog runs %r, which is not here yet", name)
        return
    found.do_fun(ch, argument)


def weapon_class(obj: Items) -> int:
    """A weapon's class as KBK's number (WEAPON_CLASSES)."""
    value = obj.value[0]
    return WEAPON_CLASSES.index(value) if value in WEAPON_CLASSES else 0
