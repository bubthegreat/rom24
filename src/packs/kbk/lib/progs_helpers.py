"""What KBK's progs (iprog.c, mprog.c, rprog.c) call that the engine has in
another form. A plain module: a prog file imports it
(``from packs.kbk.lib import progs_helpers``). It registers nothing."""

from __future__ import annotations

import logging
from typing import TYPE_CHECKING

from rom24 import api, fight, handler_game, interp

if TYPE_CHECKING:
    from rom24.handler_item import Items
    from rom24.living import Living

logger = logging.getLogger(__name__)

HIT_NOMULT = 1  # KBK merc.h: damage_new's multiplier that multiplies nothing

# KBK merc.h WEAPON_*, by number. KBK has a staff class (9), which stock has not.
WEAPON_CLASSES = ("exotic", "sword", "dagger", "spear", "mace", "axe", "flail", "whip", "polearm", "staff")

# KBK's flags (flags/flags.py names them; the same name and bit again changes nothing).
NO_GATE = api.flag(api.RoomFlag, "no_gate", 1 << 20)
NO_DISARM = api.flag(api.ExtraFlag, "no_disarm", 1 << 40)
LOOKING_GLASS = api.flag(api.AffectFlag, "looking_glass", 1 << 11)


def is_worn(obj: Items) -> bool:
    """KBK handler.c 4320 is_worn: it is on, not only carried."""
    return bool(obj.equipped_to)


def find_affect(ch: Living, sn: str) -> handler_game.AFFECT_DATA | None:
    """KBK affect_find: the newest affect of that type."""
    return next((af for af in ch.affected if af.type == sn), None)


def damage_new(
    ch: Living, victim: Living, dam: int, dam_type: int, noun: str, multiplier: int = HIT_NOMULT, addition: int = 0
) -> bool:
    """KBK fight.c 1929 damage_new(..., HIT_UNBLOCKABLE, addition, multiplier,
    noun): the addition, then the multiplier (in hundredths, /100.1), as
    damage_newer 1502-1506 has them. The rest of KBK's damage is not here:
    it goes through the engine's damage, with the noun as its word."""
    dam += addition
    if multiplier != HIT_NOMULT:
        dam = int(dam * (multiplier / 100.1))
    return fight.damage(ch, victim, dam, noun, dam_type, True)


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
