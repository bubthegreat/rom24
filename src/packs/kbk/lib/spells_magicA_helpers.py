"""The small helpers of KBK's magic.c that its spells share (part spells_magicA).

Shared code of the pack (README, "Shared code"): get it with
``api.pack_module("kbk/lib/spells_magicA_helpers.py")`` inside the function
that uses it. It registers nothing and keeps no state.

    magic = api.pack_module("kbk/lib/spells_magicA_helpers.py")
    dam = magic.spellcraft_dam(level, 9) if magic.check_spellcraft(ch, sn) else game_utils.dice(level, 8)
    af = magic.affect(sn, level, 24, aftype=state.AFT_SPELL, msg="grants a chance to absorb spells")
"""

from __future__ import annotations

import json
import os
from typing import TYPE_CHECKING, cast

from rom24 import api, const, game_utils, handler_game, instance, merc, nanny, state_checks
from rom24.flags import CommFlag

if TYPE_CHECKING:
    import types

    from rom24.const import SpellFun
    from rom24.handler_game import AFFECT_DATA
    from rom24.handler_item import Items
    from rom24.handler_pc import Pc
    from rom24.handler_room import Room
    from rom24.living import Living


_PACK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def _state() -> types.ModuleType:
    return api.pack_module("kbk/lib/state.py")


def affect(
    sn: str,
    level: int,
    duration: int,
    location: int = merc.APPLY_NONE,
    modifier: int = 0,
    bitvector: int = 0,
    where: int = merc.TO_AFFECTS,
    aftype: int = 0,
    msg: str = "",
    owner: str = "",
) -> AFFECT_DATA:
    """KBK handler.c init_affect 1198-1217 and the fields a spell then sets:
    an affect of ``sn``, with KBK's aftype (AFT_SPELL 0 by default),
    affect_list_msg and owner_name."""
    af = handler_game.AFFECT_DATA(
        where=where, type=sn, level=level, duration=duration, location=location, modifier=modifier, bitvector=bitvector
    )
    kbk = _state().affect(af)
    kbk.aftype = aftype
    kbk.affect_list_msg = msg
    kbk.owner_name = owner
    return af


def skill_level(ch: Living, sn: str) -> int:
    """KBK skill_table[sn].skill_level[ch->class]: a mob's class is 0, the
    first (KBK's warrior)."""
    guild = const.first_guild() if ch.is_npc() else ch.guild
    return guild.level_of(const.skill_table[sn])  # ty: ignore[missing-union-attribute] a Pc has a guild once creation chose one


def skill_kind(sn: str) -> str:
    """KBK skill_table[sn].ctype: "none", "spell", "commune", "power" or
    "both" (kbk_skills.json, which the converter makes); "none" for a name
    KBK has not."""
    with open(os.path.join(_PACK, "kbk_skills.json"), encoding="utf-8") as fp:
        rows = cast("dict[str, dict[str, str]]", json.load(fp))  # the converter writes it so
    return rows[sn]["ctype"] if sn in rows else "none"


def class_kind(ch: Living) -> str:
    """KBK class_table[ch->class].ctype: "caster", "communer", "sing" or
    "fighter". A mob's class is 0, KBK's warrior."""
    guild = const.first_guild() if ch.is_npc() else ch.guild
    return cast("str", getattr(guild, "ctype", "fighter"))


def spell_aftype(ch: Living) -> int:
    """KBK extra.c get_spell_aftype 1240-1251: a communer's affect is a
    supplication's (AFT_COMMUNE), anyone else's a spell's."""
    state = _state()
    return cast("int", state.AFT_COMMUNE if class_kind(ch) == "communer" else state.AFT_SPELL)


def learned(ch: Living, sn: str) -> int:
    """KBK ch->pcdata->learned[sn]: a player's own percent. A mob has no
    pcdata (KBK's C would crash): it gets its skill."""
    if ch.is_npc():
        return cast("int", _state().skill(ch, sn))
    return cast("Pc", ch).learned.get(sn, 0)  # Pc: not is_npc() above


def cast_spell(name: str, level: int, ch: Living, vo: Living | Items | None, target: int = merc.TARGET_CHAR) -> None:
    """KBK's call of another spell's function (spell_curse(sn, level, ch,
    victim, TARGET_CHAR)): the spell of that name in the game, when it has
    code here."""
    skill = const.skill_table.get(name)
    if skill is not None and skill.spell_fun:
        cast("SpellFun", skill.spell_fun)(name, level, ch, vo, target)  # SpellFun: a truthy spell_fun is a spell


def check_spellcraft(ch: Living, sn: str) -> bool:
    """KBK magic.c check_spellcraft 8033-8078: a spellcrafter's spell may do
    more. "magic missle" and "color spray" are KBK's own misspellings: they
    find no spell, so those two get no bonus."""
    state = _state()
    if ch.is_npc():
        return False
    chance = state.skill(ch, "spellcraft")
    if chance == 0 or ch.level < skill_level(ch, "spellcraft"):
        return False
    chance = game_utils.c_div(chance, 5)
    if sn in ("windwall", "tsunami"):
        chance = 0
    if sn in ("fireball", "iceball", "cone of cold"):
        chance -= 12
    if sn in ("acid blast", "concatenate"):
        chance -= 10
    if sn in ("chill touch", "firestream"):
        chance += 10
    if sn == "fire and ice":
        chance -= 6
    if sn == "earthmaw":
        chance -= 11
    chance += game_utils.c_div(state.hitroll(ch), 5)
    if game_utils.number_percent() > chance:
        state.improve(ch, "spellcraft", False, 6)
        return False
    state.improve(ch, "spellcraft", True, 6)
    if ch.is_immortal():
        ch.send("Spellcraft boost now!\n")
    return True


def spellcraft_dam(num: int, die: int) -> int:
    """KBK magic.c spellcraft_dam 8080-8097: a spellcrafted spell's damage."""
    if num == 0 or die == 0:
        return 0
    if die == 1:
        return num
    if die == 2:
        return num * 2
    if die == 3:
        return num * game_utils.number_range(2, 3)
    dam = game_utils.c_div(num * die, 2)
    dam += game_utils.dice(game_utils.c_div(num, 2), die)
    return dam


def affect_level(ch: Living, sn: str) -> int:
    """KBK moremagic.c get_affect_level 962-970: the level of ``ch``'s first
    affect of ``sn``; -1 for none."""
    return next((paf.level for paf in ch.affected if paf.type == sn), -1)


def cleansed(ch: Living, victim: Living, diffmodifier: int, sn: str) -> bool:
    """KBK moremagic.c cleansed 950-961: whether ``ch`` cures ``victim`` of
    ``sn``; the harder (``diffmodifier``), the less likely."""
    chance = game_utils.c_div(100, diffmodifier)
    level = affect_level(victim, sn)
    if level < 0:
        return False
    chance -= (level - ch.level) * 2
    return game_utils.number_percent() <= chance


def saves_dispel(dis_level: int, spell_level: int, duration: int) -> bool:
    """KBK magic.c saves_dispel 304-315: a permanent affect always holds
    (stock: 5 levels more)."""
    save = 68 + (spell_level - dis_level) * 5
    if duration == -1:
        return True
    save = max(20, min(save, 80))
    return game_utils.number_percent() < save


def check_dispel(dis_level: int, victim: Living, sn: str) -> bool:
    """KBK magic.c check_dispel 10479-10503 (stock lowers the level of an
    affect that holds; KBK does not)."""
    if not victim.is_affected(sn):
        return False
    for af in victim.affected[:]:
        if af.type == sn and not saves_dispel(dis_level, af.level, af.duration):
            victim.affect_strip(sn)
            if sn in const.skill_table and const.skill_table[sn].msg_off:
                victim.send(const.skill_table[sn].msg_off + "\n")
            return True
    return False


def check_dispel_cancellation(dis_level: int, victim: Living, ch: Living, sn: str, commune: bool) -> bool:
    """KBK magic.c check_dispel_cancellation 10505-10560: only a spell's
    affect (and a supplication's, with ``commune``) unravels, and the room
    hears of it."""
    state = _state()
    if not victim.is_affected(sn):
        return False
    for af in victim.affected[:]:
        if af.type != sn or af not in victim.affected:
            continue
        aftype = state.affect(af).aftype
        if aftype == state.AFT_SPELL:
            what, kind = "magic", "spell"
        elif aftype == state.AFT_COMMUNE and commune:
            what, kind = "power", "supplication"
        else:
            continue
        if not saves_dispel(dis_level, af.level, af.duration):
            victim.affect_strip(sn)
            victim.send("The %s of your %s %s unravels.\n" % (what, sn, kind))
            handler_game.act("The %s of $n's %s %s unravels." % (what, sn, kind), victim, None, None, merc.TO_ROOM)
            return True
        victim.send("The %s of your %s %s is unaffected.\n" % (what, sn, kind))
        if victim.fighting:
            handler_game.act("The %s of $n's %s %s is unaffected." % (what, sn, kind), victim, None, None, merc.TO_ROOM)
    return False


def is_affected_obj(obj: Items, sn: str) -> bool:
    """KBK handler.c is_affected_obj 1730-1741."""
    return any(paf.type == sn for paf in obj.affected)


def garble(ch: Living, text: str) -> str:
    """KBK act_comm.c garble 799-823: one under garble says random letters."""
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


def myell(ch: Living, argument: str) -> None:
    """KBK act_comm.c do_myell 1358-1413: the yell of a victim, made by the
    game. KBK's enforcers hear "yells in panic"; nobody is in a cabal here
    yet, so all hear the plain yell."""
    if ch.invis_level >= merc.LEVEL_HERO:
        return
    if ch.comm & CommFlag.NOSHOUT:
        ch.send("You can't yell.\n")
        return
    if not argument:
        ch.send("Yell what?\n")
        return
    if ch.is_affected("tigerclaw"):
        ch.send("Your throat constricts too painfully.\n")
        return
    if ch.is_affected("gag"):
        ch.send("You find difficultly talking.\n")
        return
    argument = garble(ch, argument)
    if ch.is_affected("deafen"):
        argument = argument.upper()
    handler_game.act("You yell '$t'", ch, argument, None, merc.TO_CHAR)
    area = cast("Room", ch.in_room).area
    for d in merc.descriptor_list:
        other = cast("Living | None", d.character)
        if (
            d.is_connected(nanny.con_playing)
            and other is not None
            and other is not ch
            and other.in_room is not None
            and other.in_room.area == area
            and not other.comm & CommFlag.QUIET
        ):
            argument = garble(ch, argument)
            handler_game.act("$n yells '$t'", ch, argument, other, merc.TO_VICT)


def yell_at(ch: Living, victim: Living) -> None:
    """The cry of a player whom another player's spell strikes out of a fight
    (KBK magic.c, in do_cast 735-751 and each spell of a room):
    number_range(0, 2) picks the words."""
    if ch.is_npc() or victim.is_npc() or (ch.fighting is not None and victim.fighting is not None):
        return
    if game_utils.number_range(0, 2) < 2:
        buf = "Die, %s you sorcerous dog!" % state_checks.PERS(ch, victim)
    else:
        buf = "Help! %s is casting a spell on me!" % state_checks.PERS(ch, victim)
    if victim is not ch:
        myell(victim, buf)


def not_yet(ch: Living, sn: str, needs: str) -> None:
    """A stub's whole answer: the spell needs a part of KBK that is not here
    yet (``needs``: "KBK's room affects"), and does nothing."""
    ch.send("The %s spell does not work yet: it needs %s.\n" % (sn, needs))


def people(room: Room | None) -> list[Living]:
    """The characters in a room, as a list one may change the room under
    (C's ``vch_next``)."""
    if room is None:
        return []
    return [instance.characters[number] for number in room.people[:] if number in instance.characters]


def still_here(vch: Living, room: Room | None) -> bool:
    """Whether ``vch`` is still in the game and in ``room`` (a room spell's
    loop: one killed or fled is passed over)."""
    return vch.instance_id in instance.characters and vch.in_room is room
