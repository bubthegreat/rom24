"""What the progs of the later areas (KBK iprog.c, mprog.c) need that
lib/progs_helpers.py has not: the cabals' tables, a cabal's guardian and
its item, and a player's skills set by a prog. A plain module: a prog gets
it with ``api.pack_module("kbk/lib/progs2_helpers.py")`` at call time. It
registers nothing."""

from __future__ import annotations

import logging
from typing import TYPE_CHECKING, cast

from rom24 import api, const, handler_game, instance, merc

if TYPE_CHECKING:
    from rom24.handler_item import Items
    from rom24.handler_npc import Npc
    from rom24.handler_pc import Pc
    from rom24.living import Living

logger = logging.getLogger(__name__)

DAM_WIND = 22  # KBK merc.h 983: a damage type stock has not
EMPIRE_ANATH = -1  # KBK merc.h 758: an anathema of the Empire
# KBK const.c 717-747 str_app todam, by strength 0 to 25.
STR_TODAM = (-4, -4, -2, -1, -1, -1, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 2, 3, 3, 4, 5, 6, 6, 7, 8, 9)

# KBK merc.h 747-755 CABAL_*, by number: tables.c cabal_table's names.
CABALS = ("", "ancient", "knight", "arcana", "rager", "outlaw", "empire", "bounty", "sylvan", "enforcer")
# KBK tables.c 42-55 cabal_table item_vnum: each cabal's item.
CABAL_ITEMS = (0, 3801, 4502, 5801, 5701, 9902, 8101, 8800, 8900, 4521)
# KBK tables.c 122-134 cabal_messages: what an outer guardian says to one of its own.
ENTRY_GREETINGS = (
    "",
    "May the darkness conceal you.",
    "Greetings, brother Knight.",
    "Greetings, Master of Magic.",
    "Welcome, great warrior.",
    "Greetings, chaotic one.",
    "Greetings, citizen.",
    "Hail, Hunter.",
    "Nature welcomes you.",
    "Greetings, Enforcer of the Law.",
)


def cabal(ch: Living) -> str:
    """KBK ch->cabal, by its name ("": none)."""
    return cast("str", cast("Pc | Npc", ch).packs["kbk"].cabal)


def object_cabal(obj: Items) -> str:
    """KBK obj->pIndexData->cabal, by its name ("": none)."""
    number = cast("int", obj.packs["kbk"].cabal)
    return CABALS[number] if 0 <= number < len(CABALS) else ""


def is_cabal_item(obj: Items) -> bool:
    """KBK act_info.c 4433 isCabalItem: the item of some cabal."""
    return obj.vnum in CABAL_ITEMS[1:]


def cabal_guardian(name: str) -> Npc | None:
    """KBK tracerah.c 40 get_cabal_guardian: the first mob in char_list
    (newest first) of that cabal with the inner_guardian flag."""
    state = api.pack_module("kbk/lib/state.py")
    for ch in reversed(list(instance.characters.values())):
        if ch.is_npc() and cabal(ch) == name and state.cabal_guard(ch):
            return cast("Npc", ch)
    return None


def cabal_shudder(name: str) -> None:
    """KBK act_obj.c 3252 cabal_shudder: each one of the cabal feels it (KBK
    colours it red for a loss, green for a return; the colour is left out)."""
    for ch in reversed(list(instance.characters.values())):
        if cabal(ch) == name:
            ch.send("You feel a shudder in your Cabal power!\n")


def save_cabal_items() -> None:
    """KBK save_cabal_items writes where each cabal item is (citems.txt), so
    that a reboot keeps it there. Not here yet: the cabals are not ported."""
    logger.info("KBK's cabal items are not saved: the cabals are not here yet")


def spell_aftype(ch: Living) -> int:
    """KBK extra.c 1240 get_spell_aftype: a communer's spell is AFT_COMMUNE."""
    helpers = api.pack_module("kbk/lib/progs_helpers.py")
    guild = ch.guild
    if guild is not None and getattr(guild, "ctype", "") == "communer":
        return cast("int", helpers.AFT_COMMUNE)
    return cast("int", helpers.AFT_SPELL)


def learn(ch: Living, name: str, value: int) -> None:
    """KBK ``ch->pcdata->learned[skill_lookup(name)] = value``. A mob has no
    pcdata (KBK would crash); a name KBK has no skill of writes nowhere."""
    if ch.is_npc() or name not in const.skill_table:
        return
    cast("Pc", ch).learned[name] = value


def affect(
    ch: Living,
    sn: str,
    *,
    level: int = 0,
    duration: int = 0,
    location: int = merc.APPLY_NONE,
    modifier: int = 0,
    bitvector: int = 0,
    aftype: int = 0,
    name: str = "",
    shown: str = "",
) -> None:
    """KBK init_affect, the fields set, then affect_to_char. KBK's own fields
    go in the affect's KBK section (sections.py Affect), where `affects`
    reads them and a player's file keeps them."""
    af = handler_game.AFFECT_DATA(
        where=merc.TO_AFFECTS, type=sn, level=level, duration=duration, location=location, modifier=modifier,
        bitvector=bitvector,
    )
    held = af.packs["kbk"]
    held.aftype, held.name, held.affect_list_msg = aftype, name, shown
    ch.affect_add(af)
