from __future__ import annotations

__author__ = "syn"
import logging
from typing import TYPE_CHECKING, TypeVar, cast, overload

logger = logging.getLogger(__name__)

from rom24 import merc
from rom24 import game_utils

if TYPE_CHECKING:
    from collections.abc import Hashable, Mapping
    from typing import Protocol

    from rom24.bit import Bit
    from rom24.handler_game import AFFECT_DATA
    from rom24.handler_item import Items
    from rom24.handler_pc import Pc
    from rom24.living import Living

    class _HasWearFlags(Protocol):
        """An object with stock's wear-flag bits. Only the deleted legacy
        .are loader (uait.legacy_loads) set ``wear_flags`` on an object."""

        wear_flags: int


_K = TypeVar("_K", bound="Hashable")
_V = TypeVar("_V")

# A flag value is a plain int, or a Bit (the port's ch->act, ch->comm, ...).
# The bit operations give back the same kind they are given.
if TYPE_CHECKING:

    @overload
    def IS_SET(flag: int, bit: int) -> int: ...
    @overload
    def IS_SET(flag: Bit, bit: int) -> Bit: ...
    @overload
    def SET_BIT(var: int, bit: int) -> int: ...
    @overload
    def SET_BIT(var: Bit, bit: int) -> Bit: ...
    @overload
    def REMOVE_BIT(var: int, bit: int) -> int: ...
    @overload
    def REMOVE_BIT(var: Bit, bit: int) -> Bit: ...


def IS_SET(flag: int | Bit, bit: int) -> int | Bit:
    return flag & bit


def SET_BIT(var: int | Bit, bit: int) -> int | Bit:
    return var | bit


def REMOVE_BIT(var: int | Bit, bit: int) -> int | Bit:
    return var & ~bit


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


def value_lookup(pdict: Mapping[_K, object], arg: object) -> _K | None:
    if not arg:
        return None
    for k, v in pdict.items():
        if v == arg:
            return k


def PERS(ch: Living, looker: Living) -> str:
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
    return ch.act.is_set(merc.ACT_IS_NPC)


def IS_IMMORTAL(ch: Living) -> bool:
    return ch.trust >= merc.LEVEL_IMMORTAL


def IS_HERO(ch: Living) -> bool:
    return ch.trust >= merc.LEVEL_HERO


def IS_TRUSTED(ch: Living, level: int) -> bool:
    return ch.trust >= level


def is_affected(ch: Living, sn: str) -> bool:
    return True if [paf for paf in ch.affected if paf.type == sn][:1] else False


def IS_AFFECTED(ch: Living, bit: int) -> Bit:
    return IS_SET(ch.affected_by, bit)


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
    return not IS_SET(ch.in_room.room_flags, merc.ROOM_INDOORS)  # ty: ignore[missing-union-attribute] a character in no room raises AttributeError here, as before: stock IS_OUTSIDE (merc.h 1837) reads the NULL in_room's room_flags


def WAIT_STATE(ch: Living, npulse: int) -> None:
    ch.wait = max(ch.wait, npulse)


def DAZE_STATE(ch: Living, npulse: int) -> None:
    ch.daze = max(ch.daze, npulse)


def get_carry_weight(ch: Living) -> int:
    return ch.carry_weight + (game_utils.c_div(ch.silver, 10) + game_utils.c_div(ch.gold * 2, 5))


# Object macros.


def CAN_WEAR(item: _HasWearFlags, part: int) -> int:
    return IS_SET(item.wear_flags, part)


def IS_WEAPON_STAT(item: Items, stat: int) -> int:
    return IS_SET(item.value[4], stat)  # ty: ignore[no-matching-overload, unsound-return] a weapon's value[4] is its flag bits (handler_item.ItemValue), but ty reads any value[4] as int | str, so no IS_SET overload matches and the result reads as Unknown; another object's spell name there raises TypeError, as before (nothing calls this today)


def WEIGHT_MULT(item: Items) -> int:
    # merc.h WEIGHT_MULT: a container's value[4], else 100. Compare the type
    # with ==: a type string read from an area file is not the same object
    # as merc.ITEM_CONTAINER, so `is` made every container 100.
    # A container's value[4] is a number (only a weapon's class, a spell or
    # a liquid is a name: handler_item._SPELL_VALUES, _LIQUID_TYPES).
    return cast(int, item.value[4]) if item.item_type == merc.ITEM_CONTAINER else 100


def check_blind(ch: Living) -> bool:
    if not IS_NPC(ch) and IS_SET(ch.act, merc.PLR_HOLYLIGHT):
        return True

    if IS_AFFECTED(ch, merc.AFF_BLIND):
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
