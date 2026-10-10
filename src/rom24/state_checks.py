__author__ = "syn"
import logging

logger = logging.getLogger(__name__)

from rom24 import merc
from rom24 import game_utils


def IS_SET(flag, bit):
    return flag & bit


def SET_BIT(var, bit):
    return var | bit


def REMOVE_BIT(var, bit):
    return var & ~bit


# utility functions
def name_lookup(pdict, arg, key="name"):
    for i, n in pdict.items():
        if getattr(n, key) == arg:
            return i


def prefix_lookup(pdict, arg):
    # Stock lookups use str_prefix, which ignores case.
    if not arg:
        return None
    arg = arg.lower()
    results = [v for k, v in pdict.items() if k.lower().startswith(arg)]
    if results:
        return results[0]
    return None


def material_lookup(name):
    """Stock handler.c material_lookup 110-113: always 0. The port keeps
    materials as names, and nothing calls this (nor does stock)."""
    return 0


def value_lookup(pdict, arg):
    if not arg:
        return None
    for k, v in pdict.items():
        if v == arg:
            return k


def PERS(ch, looker):
    if not looker.can_see(ch):
        return "someone"
    if ch.is_npc():
        return ch.short_descr
    else:
        return ch.name


def OPERS(looker, item):
    if not looker.can_see_item(item.instance_id):
        return "something"
    return item.short_descr


def IS_NPC(ch):
    return ch.act.is_set(merc.ACT_IS_NPC)


def IS_IMMORTAL(ch):
    return ch.trust >= merc.LEVEL_IMMORTAL


def IS_HERO(ch):
    return ch.trust >= merc.LEVEL_HERO


def IS_TRUSTED(ch, level):
    return ch.trust >= level


def is_affected(ch, sn):
    return True if [paf for paf in ch.affected if paf.type == sn][:1] else False


def IS_AFFECTED(ch, bit):
    return IS_SET(ch.affected_by, bit)


def GET_AGE(ch):
    # Stock merc.h: (int) (17 + (ch->played + current_time - ch->logon) / 72000).
    # Read merc.current_time live (not time.time()): age tracks played time on
    # the game clock, not the wall clock. c_div matches C's truncating `/`.
    return 17 + game_utils.c_div(ch.played + merc.current_time - ch.logon, 72000)


def IS_GOOD(ch):
    return ch.alignment >= 350


def IS_EVIL(ch):
    return ch.alignment <= -350


def IS_NEUTRAL(ch):
    return not IS_GOOD(ch) and not IS_EVIL(ch)


def IS_AWAKE(ch):
    return ch.position > merc.POS_SLEEPING


def GET_AC(ch, ptype):
    from rom24.const import dex_app

    return ch.armor[ptype] + (
        dex_app[ch.stat(merc.STAT_DEX)].defensive if IS_AWAKE(ch) else 0
    )


def GET_HITROLL(ch):
    from rom24.const import str_app

    return ch.hitroll + str_app[ch.stat(merc.STAT_STR)].tohit


def GET_DAMROLL(ch):
    from rom24.const import str_app

    return ch.damroll + str_app[ch.stat(merc.STAT_STR)].todam


def IS_OUTSIDE(ch):
    return not IS_SET(ch.in_room.room_flags, merc.ROOM_INDOORS)


def WAIT_STATE(ch, npulse):
    ch.wait = max(ch.wait, npulse)


def DAZE_STATE(ch, npulse):
    ch.daze = max(ch.daze, npulse)


def get_carry_weight(ch):
    return ch.carry_weight + (game_utils.c_div(ch.silver, 10) + game_utils.c_div(ch.gold * 2, 5))


# Object macros.


def CAN_WEAR(item, part):
    return IS_SET(item.wear_flags, part)


def IS_WEAPON_STAT(item, stat):
    return IS_SET(item.value[4], stat)


def WEIGHT_MULT(item):
    # merc.h WEIGHT_MULT: a container's value[4], else 100. Compare the type
    # with ==: a type string read from an area file is not the same object
    # as merc.ITEM_CONTAINER, so `is` made every container 100.
    return item.value[4] if item.item_type == merc.ITEM_CONTAINER else 100


def check_blind(ch):
    if not IS_NPC(ch) and IS_SET(ch.act, merc.PLR_HOLYLIGHT):
        return True

    if IS_AFFECTED(ch, merc.AFF_BLIND):
        ch.send("You can't see a thing!\n\r")
        return False
    return True


# find an effect in an affect list */
def affect_find(paf, sn):
    found = [paf_find for paf_find in paf if paf_find.type == sn][:1]
    if found:
        return found[0]
    else:
        return None
