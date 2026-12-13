"""Small parts of KBK's class code (tracerah.c, necro.c) that several files
use: the necromancer's undead, and a corpse's name. (KBK's affects on rooms
are lib/room_affects_helpers.py.) Shared code of the pack (README, "Shared
code"): get it with ``api.pack_module("kbk/lib/classes_helpers.py")`` inside
the function that uses it. It registers nothing and keeps no state.
"""

from __future__ import annotations

from typing import TYPE_CHECKING, Any, cast

from rom24 import api, instance

if TYPE_CHECKING:
    from rom24.living import Living

TO_WPN_V3 = 6  # KBK merc.h 733: an object's affect that sets a weapon's value[3] (its attack)
# KBK merc.h 837-858, 1301, 1379-1385: the necromancer's mobs and objects.
MOB_VNUM_ZOMBIE, MOB_VNUM_L_GOLEM, MOB_VNUM_G_GOLEM, MOB_VNUM_SKELETON, MOB_VNUM_MUMMY = 2901, 2911, 2915, 2921, 2922
OBJ_VNUM_SKELETON = 2925
OBJ_VNUM_CORPSE_PC = 11
BODY_PARTS = (12, 13, 14, 15, 16, 17)  # severed head, torn heart, sliced arm, sliced leg, guts, brains


def _state() -> Any:  # noqa: ANN401 the module lib/state.py
    return api.pack_module("kbk/lib/state.py")


# --- the necromancer's undead -----------------------------------------------------------------


def mob_vnum(ch: Living) -> int:
    """A mob's index vnum; a player's 0."""
    return cast("int", getattr(ch, "vnum", 0)) if ch.is_npc() else 0


def is_master(mob: Living, ch: Living) -> bool:
    """KBK mob->master == ch."""
    return mob.master is not None and mob.master == ch.instance_id


def undead_control(ch: Living) -> tuple[int, int]:
    """KBK necro.c 1123-1134 and 1267-1281: what the undead that serve
    ``ch`` weigh (a zombie 6, a skeleton 4, a mummy 12), with 4 for the next
    one; and how many skeletons they are."""
    control, skeletons = 0, 0
    for mob in list(instance.characters.values()):
        if not mob.is_npc() or not is_master(mob, ch):
            continue
        vnum = mob_vnum(mob)
        if vnum == MOB_VNUM_ZOMBIE:
            control += 6
        elif vnum == MOB_VNUM_SKELETON:
            control += 4
            skeletons += 1
        elif vnum == MOB_VNUM_MUMMY:
            control += 12
    return control + 4, skeletons


def too_many_undead(ch: Living, control: int) -> bool:
    """KBK necro.c 1136 and 1283: past the most ``ch``'s level lets it hold."""
    return (
        (ch.level < 30 and control > 12)
        or (ch.level < 35 and control > 18)
        or (ch.level < 40 and control > 24)
        or (ch.level < 52 and control > 30)
        or control >= 36
    )


def whose(short_descr: str) -> str:
    """KBK's three one_argument calls on "the corpse of X": what follows the
    third word."""
    words = short_descr.split(maxsplit=3)
    return words[3] if len(words) > 3 else ""
