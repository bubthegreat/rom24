"""Small helpers of KBK's C that the port of extra.c needs and that other
parts may use too. Shared code of the pack (README, "Shared code"): get it
with ``api.pack_module("kbk/lib/extra_helpers.py")`` inside the function that
uses it.

    helpers = api.pack_module("kbk/lib/extra_helpers.py")
    helpers.myell(victim, "Help! %s is hurting me!" % state_checks.PERS(ch, victim))
    if not helpers.is_wielded(ch, "axe", helpers.WIELD_ONE): ...
"""

from __future__ import annotations

import time
from typing import TYPE_CHECKING, cast

from rom24 import api, const, game_utils, handler_game, merc, nanny, state_checks
from rom24.flags import CommFlag

if TYPE_CHECKING:
    import types

    from rom24.handler_room import Room
    from rom24.living import Living

WIELD_ONE, WIELD_TWO, WIELD_PRIMARY = 1, 2, 3  # KBK merc.h 1732-1734
# KBK tables.c cabal_table: a cabal's name to its who entry (do_ccb, the cabal channel).
CABAL_WHO = {
    "ancient": "[ANCIENT] ", "knight": "[KNIGHT] ", "arcana": "[ARCANA] ", "rager": "[RAGER] ",
    "outlaw": "[OUTLAW] ", "empire": "[EMPIRE] ", "bounty": "[BOUNTY] ", "sylvan": "[SYLVAN] ",
    "enforcer": "[ENFORCER] ",
}


def _state() -> types.ModuleType:
    return api.pack_module("kbk/lib/state.py")


def prefix(word: str, whole: str) -> bool:
    """KBK ``!str_prefix(word, whole)``: ``word`` starts ``whole``, case
    aside. An empty word starts every text."""
    return whole.lower().startswith(word.lower())


def cabal_lookup(name: str) -> str:
    """KBK lookup.c cabal_lookup 97-108: the first cabal whose name ``name``
    starts; "" (KBK's 0) for none. KBK's row 0 has the empty name, which
    no first letter matches."""
    if not name:
        return ""
    return next((cabal for cabal in CABAL_WHO if prefix(name, cabal)), "")


def timestamp() -> str:
    """KBK act_wiz.c timestamp 8118-8123: strftime "%l:%M%P" of the game's time."""
    moment = time.localtime(merc.current_time)
    return "%2d:%02d%s" % ((moment.tm_hour % 12) or 12, moment.tm_min, "am" if moment.tm_hour < 12 else "pm")


def skill_level(ch: Living, name: str) -> int:
    """KBK ``skill_table[sn].skill_level[ch->class]``. A mob's class is KBK's
    0, the warrior."""
    guild = ch.guild if ch.guild is not None else const.guild_table["warrior"]
    return guild.level_of(const.skill_table[name])


def garble(ch: Living, text: str) -> str:
    """KBK act_comm.c garble 799-822: one under garble says random letters,
    one draw for each letter."""
    if not ch.is_affected("garble"):
        return text
    out = []
    for letter in text:
        if "A" <= letter <= "Z":
            out.append(chr(game_utils.number_range(65, 90)))
        elif "a" <= letter <= "z":
            out.append(chr(game_utils.number_range(97, 122)))
        else:
            out.append(letter)
    return "".join(out)


def myell(ch: Living, text: str) -> None:
    """KBK act_comm.c do_myell 1358-1413: a yell for help that the game makes
    (not typed), heard in the area. An enforcer hears it as a yell in panic,
    ungarbled."""
    if ch.invis_level >= merc.LEVEL_HERO:
        return
    if ch.comm & CommFlag.NOSHOUT:
        ch.send("You can't yell.\n")
        return
    if not text:
        ch.send("Yell what?\n")
        return
    if ch.is_affected("tigerclaw"):
        ch.send("Your throat constricts too painfully.\n")
        return
    if ch.is_affected("gag"):
        ch.send("You find difficultly talking.\n")
        return
    text = garble(ch, text)
    if ch.is_affected("deafen"):
        text = text.upper()
    handler_game.act("You yell '$t'", ch, text, None, merc.TO_CHAR)
    area = cast("Room", ch.in_room).area  # Room: one who yells stands somewhere
    for d in merc.descriptor_list:
        other = cast("Living", d.character)  # Living: a playing descriptor holds its character
        if (
            d.is_connected(nanny.con_playing)
            and other is not ch
            and other.in_room is not None
            and other.in_room.area == area
            and not other.comm & CommFlag.QUIET
        ):
            if _state().char(other).cabal != "enforcer":
                text = garble(ch, text)
                handler_game.act("$n yells '$t'", ch, text, other, merc.TO_VICT)
            else:
                handler_game.act("$n yells in panic '$t'", ch, text, other, merc.TO_VICT)


def is_wielded(ch: Living, kind: str, how: int) -> bool:
    """KBK morefight.c is_wielded 38-99: whether ``ch`` wields a weapon of
    ``kind`` ("axe", "dagger", "hand to hand"): WIELD_ONE in either hand,
    WIELD_PRIMARY in the main hand. WIELD_TWO is meant as both hands, but
    KBK's code asks only the second hand. A mob wields anything."""
    if ch.is_npc():
        return True
    wield = ch.get_eq("main_hand")
    second = _state().second_weapon(ch)
    if wield is None:
        return kind == "hand to hand" and second is None
    if wield.value[0] == kind:
        if how in (WIELD_ONE, WIELD_PRIMARY):
            return True
    elif how == WIELD_PRIMARY:
        return False
    # KBK 83-98: a second weapon of the kind is enough, for WIELD_TWO too,
    # whatever the main hand holds: KBK's own rule.
    return bool(second is not None and second.value[0] == kind)


def un_earthfade(ch: Living) -> None:
    """KBK act_move.c un_earthfade 2351-2363."""
    if ch.is_affected("earthfade"):
        ch.affect_strip("earthfade")
        handler_game.act("$n slowly emerges from the ground.", ch, None, None, merc.TO_ROOM)
        ch.send("You slowly emerge from the ground.\n")
        state_checks.WAIT_STATE(ch, 8)


def check_chargeset(ch: Living, victim: Living) -> bool:
    """KBK extra.c check_chargeset 3628-3667: ``victim``, standing awake out
    of a fight with a polearm, may stop ``ch``'s charge on its tip (a blow of
    350%). KBK reads the skill's level of ``ch``'s class, not ``victim``'s."""
    state = _state()
    chance = state.skill(victim, "charge set")
    if chance == 0 or victim.level < skill_level(ch, "charge set"):
        return False
    weapon = victim.get_eq("main_hand")
    if weapon is None or weapon.value[0] != "polearm":
        return False
    if not victim.can_see(ch):
        chance -= 30
    if victim.position != merc.POS_FIGHTING and state_checks.IS_AWAKE(victim):
        if game_utils.number_percent() < chance:
            handler_game.act("$n's attack is suddenly halted by the tip of $p!", ch, weapon, victim, merc.TO_VICT)
            handler_game.act("Your attack is suddenly halted by the tip of $p!", ch, weapon, victim, merc.TO_CHAR)
            handler_game.act("$n's attack is suddenly halted by the tip of $p!", ch, weapon, victim, merc.TO_NOTVICT)
            state.improve(victim, "charge set", True, 1)
            fight = api.pack_module("kbk/lib/fight.py")
            fight.one_hit_new(victim, ch, "charge set", fight.HIT_NOSPECIALS, fight.HIT_UNBLOCKABLE, fight.HIT_NOADD, 350, None)
            return True
        handler_game.act("Your $p fails to stop $n.", ch, weapon, victim, merc.TO_VICT)
        state.improve(victim, "charge set", False, 2)
    return False
