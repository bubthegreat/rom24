"""KBK handler.c check_immune 262-393 (part spells_more): how one takes
damage of a kind. Beside the flags it reads the elemental shields
(moremagic.c), the maelstrom, protection heat cold and grounding; wind and
earth (KBK's damage types 22 and 21) count as bash.

Unlike stock, the first flag that fits gives the answer: one immune to
weapons is immune to a slash, whatever else it is."""

from __future__ import annotations

from typing import TYPE_CHECKING

from rom24 import api, merc
from rom24.flags import ImmFlag

if TYPE_CHECKING:
    from rom24.living import Living

DAM_EARTH, DAM_WIND = 21, 22  # KBK merc.h 982-983
ELEMENTS = (merc.DAM_COLD, merc.DAM_FIRE, merc.DAM_LIGHTNING, merc.DAM_DROWNING, DAM_EARTH, DAM_WIND)
# KBK handler.c 280-291: the shield that makes one immune to each element.
SHIELDS = {
    merc.DAM_COLD: "shield of frost",
    merc.DAM_FIRE: "shield of flames",
    merc.DAM_DROWNING: "shield of bubbles",
    merc.DAM_LIGHTNING: "shield of lightning",
    DAM_EARTH: "shield of dust",
    DAM_WIND: "shield of wind",
}
# KBK handler.c 316-369: the flag of each kind of damage.
BITS = {
    merc.DAM_BASH: ImmFlag.BASH,
    merc.DAM_PIERCE: ImmFlag.PIERCE,
    merc.DAM_SLASH: ImmFlag.SLASH,
    merc.DAM_FIRE: ImmFlag.FIRE,
    merc.DAM_COLD: ImmFlag.COLD,
    merc.DAM_LIGHTNING: ImmFlag.LIGHTNING,
    merc.DAM_ACID: ImmFlag.ACID,
    merc.DAM_POISON: ImmFlag.POISON,
    merc.DAM_NEGATIVE: ImmFlag.NEGATIVE,
    merc.DAM_HOLY: ImmFlag.HOLY,
    merc.DAM_ENERGY: ImmFlag.ENERGY,
    merc.DAM_MENTAL: ImmFlag.MENTAL,
    merc.DAM_DISEASE: ImmFlag.DISEASE,
    merc.DAM_DROWNING: ImmFlag.DROWNING,
    merc.DAM_LIGHT: ImmFlag.LIGHT,
    merc.DAM_CHARM: ImmFlag.CHARM,
    merc.DAM_SOUND: ImmFlag.SOUND,
}


def _by_flags(ch: Living, bit: ImmFlag) -> int | None:
    """KBK's three tests of one flag: immune, resistant, vulnerable."""
    if ch.imm_flags & bit:
        return merc.IS_IMMUNE
    if ch.res_flags & bit:
        return merc.IS_RESISTANT
    if ch.vuln_flags & bit:
        return merc.IS_VULNERABLE
    return None


@api.hook(api.hooks.immunity)
def check_immune(ch: Living, dam_type: int) -> int:
    """KBK handler.c check_immune 262-393."""
    if dam_type == merc.DAM_NONE:
        return -1
    if ch.is_affected("maelstrom") and dam_type in ELEMENTS:
        return merc.IS_VULNERABLE
    shield = SHIELDS.get(dam_type)
    if shield is not None and ch.is_affected(shield):
        return merc.IS_IMMUNE
    if dam_type in (DAM_WIND, DAM_EARTH):
        dam_type = merc.DAM_BASH
    found = _by_flags(ch, ImmFlag.WEAPON if dam_type <= 3 else ImmFlag.MAGIC)
    if found is not None:
        return found
    bit = BITS.get(dam_type)
    if bit is None:
        return merc.IS_NORMAL
    if ch.is_affected("protection heat cold") and dam_type in (merc.DAM_FIRE, merc.DAM_COLD):
        return merc.IS_RESISTANT
    found = _by_flags(ch, bit)
    if found is not None:
        return found
    if dam_type == merc.DAM_LIGHTNING and ch.is_affected("grounding"):
        return merc.IS_IMMUNE
    return merc.IS_NORMAL
