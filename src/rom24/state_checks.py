from __future__ import annotations

__author__ = "syn"
import logging
from typing import TYPE_CHECKING, TypeVar, cast

logger = logging.getLogger(__name__)

from rom24 import merc
from rom24 import game_utils
from rom24 import hooks
from rom24.flags import ActFlag, AffectFlag, PlrFlag, RoomFlag

if TYPE_CHECKING:
    from collections.abc import Hashable, Mapping

    from rom24.handler_game import AFFECT_DATA
    from rom24.handler_item import Items
    from rom24.handler_pc import Pc
    from rom24.living import Living


_K = TypeVar("_K", bound="Hashable")
_V = TypeVar("_V")

# utility functions
def name_lookup(pdict: Mapping[_K, object], arg: str, key: str = "name") -> _K | None:
    for i, n in pdict.items():
        if getattr(n, key) == arg:
            return i


def prefix_lookup(pdict: Mapping[str, _V], arg: str) -> _V | None:
    # Stock lookups use str_prefix, which ignores case.
    if not arg:
        return None
    arg = arg.lower()
    results = [v for k, v in pdict.items() if k.lower().startswith(arg)]
    if results:
        return results[0]
    return None


def material_lookup(name: str) -> int:
    """Stock handler.c material_lookup 110-113: always 0. The port keeps
    materials as names, and nothing calls this (nor does stock)."""
    return 0


def PERS(ch: Living, looker: Living) -> str:
    """What ``looker`` calls ``ch`` (hooks.name_seen)."""
    return hooks.name_seen(ch, looker)


def stock_pers(ch: Living, looker: Living) -> str:
    """Stock merc.h PERS."""
    if not looker.can_see(ch):
        return "someone"
    if ch.is_npc():
        return ch.short_descr
    else:
        return ch.name


def OPERS(looker: Living, item: Items) -> str:
    if not looker.can_see_item(item.instance_id):
        return "something"
    return item.short_descr


def IS_NPC(ch: Living) -> int:
    return ch.act & ActFlag.NPC


def IS_IMMORTAL(ch: Living) -> bool:
    return ch.trust >= merc.LEVEL_IMMORTAL


def IS_HERO(ch: Living) -> bool:
    return ch.trust >= merc.LEVEL_HERO


def IS_TRUSTED(ch: Living, level: int) -> bool:
    return ch.trust >= level


def is_affected(ch: Living, sn: str) -> bool:
    return True if [paf for paf in ch.affected if paf.type == sn][:1] else False


def GET_AGE(ch: Pc) -> int:
    # Stock merc.h: (int) (17 + (ch->played + current_time - ch->logon) / 72000).
    # Read merc.current_time live (not time.time()): age tracks played time on
    # the game clock, not the wall clock. c_div matches C's truncating `/`.
    return 17 + game_utils.c_div(ch.played + merc.current_time - ch.logon, 72000)


def IS_GOOD(ch: Living) -> bool:
    return ch.alignment >= 350


def IS_EVIL(ch: Living) -> bool:
    return ch.alignment <= -350


def IS_NEUTRAL(ch: Living) -> bool:
    return not IS_GOOD(ch) and not IS_EVIL(ch)


def IS_AWAKE(ch: Living) -> bool:
    return ch.position > merc.POS_SLEEPING


def GET_AC(ch: Living, ptype: int) -> int:
    from rom24.const import dex_app

    return ch.armor[ptype] + (
        dex_app[ch.stat(merc.STAT_DEX)].defensive if IS_AWAKE(ch) else 0
    )


def GET_HITROLL(ch: Living) -> int:
    from rom24.const import str_app

    return ch.hitroll + str_app[ch.stat(merc.STAT_STR)].tohit


def GET_DAMROLL(ch: Living) -> int:
    from rom24.const import str_app

    return ch.damroll + str_app[ch.stat(merc.STAT_STR)].todam


def IS_OUTSIDE(ch: Living) -> bool:
    return not ch.in_room.room_flags & RoomFlag.INDOORS  # ty: ignore[missing-union-attribute] a character in no room raises AttributeError here, as before: stock IS_OUTSIDE (merc.h 1837) reads the NULL in_room's room_flags


def WAIT_STATE(ch: Living, npulse: int, what: str = "") -> None:
    """merc.h WAIT_STATE; a pack may change how long, by ``what`` made ``ch``
    wait (hooks.wait_pulses)."""
    from rom24 import hooks

    ch.wait = max(ch.wait, hooks.wait_pulses(ch, npulse, what))


def DAZE_STATE(ch: Living, npulse: int, what: str = "") -> None:
    """merc.h DAZE_STATE; a pack may change how long (hooks.daze_pulses)."""
    from rom24 import hooks

    ch.daze = max(ch.daze, hooks.daze_pulses(ch, npulse, what))


def get_carry_weight(ch: Living) -> int:
    """merc.h get_carry_weight; a pack may weigh coins its own way."""
    from rom24 import hooks

    return hooks.carried_weight(ch)


# Object macros.


def WEIGHT_MULT(item: Items) -> int:
    # merc.h WEIGHT_MULT: a container's value[4], else 100. Compare the type
    # with ==: a type string read from an area file is not the same object
    # as merc.ITEM_CONTAINER, so `is` made every container 100.
    # A container's value[4] is a number (only a weapon's class, a spell or
    # a liquid is a name: handler_item._SPELL_VALUES, _LIQUID_TYPES).
    return cast(int, item.value[4]) if item.item_type == merc.ITEM_CONTAINER else 100


def check_blind(ch: Living) -> bool:
    if not IS_NPC(ch) and ch.act & PlrFlag.HOLYLIGHT:
        return True

    if ch.affected_by & AffectFlag.BLIND:
        ch.send("You can't see a thing!\n\r")
        return False
    return True


# find an effect in an affect list */
def affect_find(paf: list[AFFECT_DATA], sn: str) -> AFFECT_DATA | None:
    found = [paf_find for paf_find in paf if paf_find.type == sn][:1]
    if found:
        return found[0]
    else:
        return None
