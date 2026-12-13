"""KBK's saving throws and dispels (magic.c): the one copy of each.
Shared code of the pack (README, "Shared code"): get it with
``api.pack_module("kbk/lib/sys_handler.py")`` inside the function that uses
it. It registers nothing and keeps no state. hooks/sys_handler.py makes the
engine's own (handler_magic.saves_spell, saves_dispel, check_dispel) these.
"""

from __future__ import annotations

from typing import TYPE_CHECKING

from rom24 import const, game_utils, merc, registry
from rom24.flags import AffectFlag

if TYPE_CHECKING:
    from rom24.living import Living

STRENGTH_OF_FAITH = "strength of faith"
ELEMENTAL_AFFINITY = "elemental affinity"


def saves_spell(level: int, victim: Living, dam_type: int) -> bool:
    """KBK magic.c saves_spell 253-301. Stock: 50 and twice the saving
    throw, 5% to 95%. KBK: 35 and two thirds of it, a mob's level adds a
    third, resistance and vulnerability multiply, 5% to 85%. One who fights
    a player of the highest trust never saves. Strength of faith saves half
    the time, and always against holy damage; elemental affinity past 75
    raises the save against magic damage by up to 90%. KBK's log line of
    each player's save is left out."""
    state = registry.module_of("kbk/lib/state.py")
    foe = victim.fighting
    if foe and foe.trust == merc.MAX_LEVEL:
        return False
    # An int minus a double, truncated to an int: C's conversion, Python's int().
    save = int(35 + (victim.level - level) * 5 - victim.saving_throw * 0.66)
    if victim.is_affected(AffectFlag.BERSERK):
        save += game_utils.c_div(state.char(victim).drain_level + victim.level, 5)
    if victim.is_npc():
        save += game_utils.c_div(victim.level, 3)
    immunity = victim.check_immune(dam_type)
    if immunity == merc.IS_IMMUNE:
        return True
    if immunity == merc.IS_RESISTANT:
        save = int(save * 1.3)
    elif immunity == merc.IS_VULNERABLE:
        save = int(save * 0.7)
    # The draw comes first, then the damage type (C's ||).
    if victim.is_affected(STRENGTH_OF_FAITH) and (game_utils.number_percent() < 50 or dam_type == merc.DAM_HOLY):
        return True
    if state.skill(victim, ELEMENTAL_AFFINITY) > 75 and dam_type > merc.DAM_SLASH:
        chance = game_utils.number_percent()
        save = game_utils.c_div((10 + chance // 10) * save, 10)
    save = game_utils.c_div(9 * save, 10)
    save = max(5, min(save, 85))
    return game_utils.number_percent() < save


def saves_dispel(dis_level: int, spell_level: int, duration: int) -> bool:
    """KBK magic.c saves_dispel 304-314. Stock: 50, 5% to 95%, and a
    permanent affect counts 5 levels more. KBK: 68, 20% to 80%, and a
    permanent affect always holds, with no draw."""
    if duration == -1:
        return True
    save = max(20, min(68 + (spell_level - dis_level) * 5, 80))
    return game_utils.number_percent() < save


def check_dispel(dis_level: int, victim: Living, sn: str) -> bool:
    """KBK magic.c check_dispel 10479-10503: the first affect of ``sn`` that
    fails its save goes, with all of that spell. One that holds keeps its
    level (stock's loses one)."""
    for af in victim.affected[:]:
        if af.type == sn and not saves_dispel(dis_level, af.level, af.duration):
            victim.affect_strip(sn)
            if sn in const.skill_table and const.skill_table[sn].msg_off:
                victim.send(const.skill_table[sn].msg_off + "\n")
            return True
    return False
