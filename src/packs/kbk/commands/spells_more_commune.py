"""KBK commune.c commands (part spells_more): commune, how a priest (a class
of KBK's kind "communer") calls a supplication, and supplications, the
list of them. A supplication is a skill whose ctype is "commune" or "both"
(kbk_skills.json); cast takes those of "spell" and "both"."""

from __future__ import annotations

import functools
import json
import logging
import os
from typing import TYPE_CHECKING, cast

from rom24 import api, comm, const, fight, game_utils, handler_game, handler_magic, merc, state_checks
from rom24.flags import AffectFlag, PlrFlag

if TYPE_CHECKING:
    from rom24.const import SpellFun, skill_type
    from rom24.handler_item import Items
    from rom24.handler_pc import Pc
    from rom24.living import Living

logger = logging.getLogger(__name__)
_PACK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
# KBK do_commune and do_supps: intelligence cuts the mana, as numerator and denominator.
INT_CUT = {25: (43, 50), 24: (22, 25), 23: (45, 50), 22: (23, 25), 21: (47, 50), 20: (24, 25), 19: (49, 50)}


@functools.cache
def _skill_kinds() -> dict[str, str]:
    """Each KBK skill's ctype: "none", "spell", "commune", "power" or "both"
    (kbk_skills.json, made by the converter)."""
    with open(os.path.join(_PACK, "kbk_skills.json"), encoding="utf-8") as fp:
        rows = cast("dict[str, dict[str, str]]", json.load(fp))  # the converter writes it so
    return {name: row["ctype"] for name, row in rows.items()}


def _int_cut(ch: Living, mana: int) -> int:
    """KBK commune.c 129-151 and 249-298: the cut of the mana by intelligence."""
    cut = INT_CUT.get(ch.stat(merc.STAT_INT))
    return game_utils.c_div(cut[0] * mana, cut[1]) if cut else mana


def _mana(ch: Living, sn: skill_type) -> int:
    """KBK commune.c do_commune 241-300: the price by level; under garble
    twice the least; then less by intelligence (not at 2 levels below)."""
    magic = api.pack_module("kbk/lib/spells_magicA_helpers.py")
    level = magic.skill_level(ch, sn.name)
    if ch.level + 2 == level:
        return 50
    least = sn.min_mana * 2 if ch.is_affected("garble") else sn.min_mana
    return _int_cut(ch, max(least, game_utils.c_div(100, 2 + ch.level - level)))


def _target(ch: Living, sn: skill_type, arg2: str) -> tuple[Living | None, Living | Items | None, int] | None:
    """KBK commune.c do_commune 301-424: the victim, what the supplication
    is called upon and its kind; None when ``ch`` has been told why there
    is none."""
    name = handler_magic.target_name
    victim: Living | None = None
    if sn.target == merc.TAR_IGNORE:
        return None, None, merc.TARGET_NONE
    if sn.target == merc.TAR_CHAR_OFFENSIVE:
        victim = ch.fighting if not arg2 else ch.get_char_room(name)
        if victim is None:
            ch.send("Commune the prayer on whom?\n" if not arg2 else "They aren't here.\n")
            return None
        if not ch.is_npc():
            fight.check_killer(ch, victim)
        if ch.is_affected(AffectFlag.CHARM) and ch.master == victim.instance_id:
            ch.send("You can't do that on your own master.\n")
            return None
        return victim, victim, merc.TARGET_CHAR
    if sn.target == merc.TAR_CHAR_DEFENSIVE:
        victim = ch if not arg2 else ch.get_char_room(name)
        if victim is None:
            ch.send("They aren't here.\n")
            return None
        return victim, victim, merc.TARGET_CHAR
    if sn.target == merc.TAR_CHAR_SELF:
        if arg2 and not game_utils.is_name(name, ch.name):
            ch.send("You cannot commune this prayer on another.\n")
            return None
        return None, ch, merc.TARGET_CHAR
    if sn.target == merc.TAR_OBJ_INV:
        if not arg2:
            ch.send("What should the prayer be communed upon?\n")
            return None
        obj = ch.get_item_carry(name, ch)
        if obj is None:
            ch.send("You are not carrying that.\n")
            return None
        return None, obj, merc.TARGET_ITEM
    if sn.target == merc.TAR_OBJ_CHAR_OFF:
        if not arg2:
            victim = ch.fighting
            if victim is None:
                ch.send("Commune the prayer on whom or what?\n")
                return None
        else:
            victim = ch.get_char_room(name)
        if victim is not None:
            if ch.is_affected(AffectFlag.CHARM) and ch.master == victim.instance_id:
                ch.send("You can't do that on your own follower.\n")
                return None
            if not ch.is_npc():
                fight.check_killer(ch, victim)
            return victim, victim, merc.TARGET_CHAR
        obj = ch.get_item_here(name)
        if obj is None:
            ch.send("You don't see that here.\n")
            return None
        return None, obj, merc.TARGET_ITEM
    if sn.target == merc.TAR_OBJ_CHAR_DEF:
        if not arg2:
            return None, ch, merc.TARGET_CHAR
        victim = ch.get_char_room(name)
        if victim is not None:
            return victim, victim, merc.TARGET_CHAR
        obj = ch.get_item_carry(name, ch)
        if obj is None:
            ch.send("You don't see that here.\n")
            return None
        return None, obj, merc.TARGET_ITEM
    logger.error("BUG: Do_cast: bad target for sn %s.", sn.name)
    return None


def _forsaken(ch: Living) -> bool:
    """KBK commune.c 196-209: who may not commune now, told why."""
    state = api.pack_module("kbk/lib/state.py")
    magic = api.pack_module("kbk/lib/spells_magicA_helpers.py")
    if magic.class_kind(ch) != "communer" and not ch.is_immortal():
        ch.send("You aren't in touch well enough with the gods to commune prayers.\n")
        return True
    if ch.act & state.flag(PlrFlag, "betrayer"):
        ch.send("Your god has forsaken you!\n")
        return True
    if not ch.is_npc() and state.char(ch).oalign == 3 and ch.alignment == -1000:
        ch.send("Your god has forsaken you!\n")
        return True
    if ch.is_affected("worldbind"):
        ch.send("Your prayers go unanswered.\n")
        return True
    return False


def _seen(ch: Living, sn: skill_type, victim: Living | None) -> None:
    """KBK commune.c 456-485: what the room sees of a supplication."""
    if sn.target == merc.TAR_CHAR_OFFENSIVE and victim is not ch:
        handler_game.act("You narrow your eyes and glare in $N's direction.", ch, None, victim, merc.TO_CHAR)
        handler_game.act("$n narrows $s eyes and glares in $N's direction.", ch, None, victim, merc.TO_NOTVICT)
        handler_game.act("$n narrows $s eyes and glares in your direction.", ch, None, victim, merc.TO_VICT)
    if sn.target in (merc.TAR_CHAR_SELF, merc.TAR_IGNORE, merc.TAR_OBJ_CHAR_DEF, merc.TAR_OBJ_CHAR_OFF) or (
        sn.target == merc.TAR_CHAR_DEFENSIVE and victim is ch
    ):
        handler_game.act("You close your eyes and concentrate for a moment.", ch, None, None, merc.TO_CHAR)
        handler_game.act("$n closes $s eyes with a look of concentration for a moment.", ch, None, None, merc.TO_ROOM)
    if sn.target == merc.TAR_CHAR_DEFENSIVE and victim is not ch:
        handler_game.act("You close your eyes for a moment and nod at $N.", ch, None, victim, merc.TO_CHAR)
        handler_game.act("$n closes $s eyes for a moment and nods at $N.", ch, None, victim, merc.TO_NOTVICT)
        handler_game.act("$n closes $s eyes for a moment and nods at you.", ch, None, victim, merc.TO_VICT)
    if sn.target == merc.TAR_OBJ_INV:
        handler_game.act("You furrow your brow as you look through your possessions.", ch, None, None, merc.TO_CHAR)
        handler_game.act("$n furrows $s brow as $e looks through $s possessions.", ch, None, None, merc.TO_ROOM)


def do_commune(ctx: api.CommandCtx) -> None:
    """KBK commune.c do_commune 183-513: call a supplication, as cast calls a
    spell: no words are spoken, the room sees the priest pray, and the
    level is one's own and a twentieth of one's hitroll. An immortal may
    commune a spell or a power too. A row with no code (KBK's NULL
    spell_fun) is refused: KBK would call through the NULL and crash. Before the mana is taken, the engine's
    refusals ("cast") are asked, as KBK's cast does here."""
    ch = ctx.ch
    state = api.pack_module("kbk/lib/state.py")
    magic = api.pack_module("kbk/lib/spells_magicA_helpers.py")
    if ch.is_npc() and not ch.desc:
        return
    rest, arg1 = game_utils.read_word(ctx.arg)
    handler_magic.target_name = rest
    _, arg2 = game_utils.read_word(rest)
    if _forsaken(ch):
        return
    if not arg1:
        ch.send("Commune which what where?\n")
        return
    sn = handler_magic.find_spell(ch, arg1)
    if (
        sn is None
        or sn.name == "reserved"  # KBK's sn 0: `sn < 1`
        or sn.spell_fun is None
        or (not ch.is_npc() and ch.get_skill(sn.name) < 5)
        or (not ch.is_npc() and cast("Pc", ch).learned.get(sn.name, 0) == 0)  # Pc: not is_npc()
    ):
        ch.send("You don't know any prayers of that name.\n")
        return
    if ch.position < sn.minimum_position:
        ch.send("You can't concentrate enough.\n")
        return
    if _skill_kinds().get(sn.name) in ("spell", "power") and not ch.is_immortal():
        ch.send("You can't commune that.\n")
        return
    if sn.spell_fun is const.SPELL_FUN_NULL:
        ch.send("That prayer does not work here yet.\n")  # KBK: a NULL spell_fun, which crashes
        return
    mana = _mana(ch, sn)
    found = _target(ch, sn, arg2)
    if found is None:
        return
    victim, vo, target = found
    if handler_magic.cast_refused(ch, vo):
        return
    if not ch.is_npc() and ch.mana < mana:
        ch.send("You don't have enough mana.\n")
        return
    state_checks.WAIT_STATE(ch, sn.beats)
    if not ch.is_npc() and game_utils.number_percent() > ch.get_skill(sn.name):
        ch.send("You lost your concentration.\n")
        state.improve(ch, sn.name, False, 1)
        ch.mana -= game_utils.c_div(mana, 2)
    else:
        ch.mana -= mana
        if sn.target == merc.TAR_CHAR_OFFENSIVE and fight.is_safe(ch, cast("Living", victim)):  # Living: an offensive one has its victim
            return
        if sn.target == merc.TAR_CHAR_OFFENSIVE:
            hurt = cast("Living", victim)  # Living: as above
            if not ch.is_npc() and not hurt.is_npc() and (ch.fighting is None or hurt.fighting is None):
                if game_utils.number_range(0, 2) < 2:
                    buf = "Die, %s you filthy dog!" % state_checks.PERS(ch, hurt)
                else:
                    buf = "Help! %s is communing a supplication on me!" % state_checks.PERS(ch, hurt)
                if hurt is not ch and not ch.is_npc():
                    magic.myell(hurt, buf)
        _seen(ch, sn, victim)
        level = ch.level + game_utils.c_div(state.hitroll(ch), 20)
        cast("SpellFun", sn.spell_fun)(sn.name, level, ch, vo, target)  # SpellFun: neither None nor SPELL_FUN_NULL (above)
        state.improve(ch, sn.name, True, 1)
    if (
        (sn.target == merc.TAR_CHAR_OFFENSIVE or (sn.target == merc.TAR_OBJ_CHAR_OFF and target == merc.TARGET_CHAR))
        and victim is not None
        and victim is not ch
        and victim.master != ch.instance_id
        and victim.in_room is ch.in_room
        and victim.fighting is None
    ):
        fight.check_killer(victim, ch)
        fight.multi_hit(victim, ch, merc.TYPE_UNDEFINED)


api.register("commune", do_commune, pos=merc.POS_FIGHTING)


def _level_range(ch: Living, argument: str) -> tuple[int, int] | None:
    """KBK commune.c do_supps 55-102: the levels asked for; None when ``ch``
    has been told why not."""
    min_lev, max_lev = 1, merc.LEVEL_HERO
    if not argument or "all".startswith(argument.lower()):  # str_prefix(argument, "all") is false
        return min_lev, max_lev
    argument, arg = game_utils.read_word(argument)
    if not game_utils.is_number(arg):
        ch.send("Arguments must be numerical or all.\n")
        return None
    max_lev = game_utils.atoi(arg)
    if max_lev < 1 or max_lev > merc.LEVEL_HERO:
        ch.send("Levels must be between 1 and %d.\n" % merc.LEVEL_HERO)
        return None
    if argument:
        argument, arg = game_utils.read_word(argument)
        if not game_utils.is_number(arg):
            ch.send("Arguments must be numerical or all.\n")
            return None
        min_lev, max_lev = max_lev, game_utils.atoi(arg)
        if max_lev < 1 or max_lev > merc.LEVEL_HERO:
            ch.send("Levels must be between 1 and %d.\n" % merc.LEVEL_HERO)
            return None
        if min_lev > max_lev:
            ch.send("That would be silly.\n")
            return None
    return min_lev, max_lev


def do_supps(ctx: api.CommandCtx) -> None:
    """KBK commune.c do_supps 38-181: a priest's supplications, with their
    mana, of every level (or of the levels asked for)."""
    ch = ctx.ch
    magic = api.pack_module("kbk/lib/spells_magicA_helpers.py")
    if ch.is_npc():
        return
    pc = cast("Pc", ch)  # Pc: the is_npc() test above
    if magic.class_kind(ch) != "communer" and not ch.is_immortal():
        ch.send("Your class knows no prayers.\n")
        return
    found = _level_range(ch, ctx.arg)
    if found is None:
        return
    min_lev, max_lev = found
    kinds = _skill_kinds()
    lists: dict[int, str] = {}
    columns: dict[int, int] = {}
    for sn, skill in const.skill_table.items():
        level = magic.skill_level(ch, sn)
        if not (
            level < merc.LEVEL_HERO + 1
            and min_lev <= level <= max_lev
            and skill.spell_fun is not None
            and pc.learned.get(sn, 0) > 0
            and kinds.get(sn) in ("commune", "both")
        ):
            continue
        if pc.level < level:
            buf = "%-18s n/a      " % skill.name
        else:
            mana = _int_cut(ch, max(skill.min_mana, game_utils.c_div(100, 2 + pc.level - level)))
            buf = "%-18s  %3d mana  " % (skill.name, mana)
        if level not in lists:
            lists[level], columns[level] = "\nLevel %2d: %s" % (level, buf), 0
        else:
            columns[level] += 1
            if columns[level] % 2 == 0:
                lists[level] += "\n          "
            lists[level] += buf
    if not lists:
        ch.send("No supplications found.\n")
        return
    output = game_utils.Buffer()
    for level in sorted(lists):
        output.add(lists[level])
    output.add("\n")
    comm.page_to_char(output.string, ch)


api.register("supplications", do_supps, pos=merc.POS_DEAD)
