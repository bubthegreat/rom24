"""KBK magic.c commands of part spells_magicA: cast (KBK's, in place of
stock's), detect (detect hidden) and laying (laying hands)."""

from __future__ import annotations

import logging
from typing import TYPE_CHECKING, cast

from rom24 import (
    api,
    const,
    fight,
    game_utils,
    handler_game,
    handler_magic,
    instance,
    merc,
    state_checks,
)
from rom24.flags import AffectFlag, PlrFlag

if TYPE_CHECKING:
    from rom24.const import SpellFun, skill_type
    from rom24.handler_item import Items
    from rom24.handler_pc import Pc
    from rom24.living import Living

logger = logging.getLogger(__name__)

OBJ_VNUM_WIZARDRY_1, OBJ_VNUM_WIZARDRY_2 = 23236, 23238  # KBK merc.h 1431-1432
OBJ_VNUM_RUNE_DAGGER = 27500  # magic.c 836
OBJ_VNUM_BEHOLDER_EYE = 14003  # magic.c 136
# KBK magic.c do_cast 544-567: intelligence cuts the mana, as numerator and denominator.
INT_CUT = {25: (43, 50), 24: (22, 25), 23: (45, 50), 22: (23, 25), 21: (47, 50), 20: (24, 25), 19: (49, 50)}


def _say_spell(ch: Living, sn: skill_type) -> None:
    """KBK magic.c say_spell 148-251: power word kill and stun are silent; an
    immortal with holylight, or a player of one's class, hears the spell's
    name, the others its syllables (stock's table)."""
    if sn.name in ("power word kill", "power word stun"):
        return
    garbled = "$n utters the words, '%s'." % handler_magic._incantation(sn.name)
    plain = "$n utters the words, '%s'." % sn.name
    ch_class = const.first_guild() if ch.is_npc() else ch.guild
    room = ch.in_room
    for number in room.people[:] if room is not None else []:
        rch = instance.characters[number]
        if rch is ch:
            continue
        knows = (rch.is_immortal() and rch.act & PlrFlag.HOLYLIGHT) or (not rch.is_npc() and rch.guild == ch_class)
        handler_game.act(plain if knows else garbled, ch, None, rch, merc.TO_VICT)


def _beholder_eye(ch: Living) -> bool:
    """KBK magic.c eye_of_beholder_nullify 132-145: a beholder's eye held as
    a light may undo the spell."""
    eye = ch.get_eq("light")
    if eye is None or eye.vnum != OBJ_VNUM_BEHOLDER_EYE:
        return False
    if handler_magic.saves_spell(eye.level, ch, merc.DAM_OTHER):
        return False
    ch.send("The beholder eye in your hands nullifies your magic!\n")
    handler_game.act("$n's spell fizzles.", ch, None, None, merc.TO_ROOM)
    return True


def _counterspell(ch: Living, victim: Living) -> bool:
    """KBK tracerah.c check_counterspell 630-646: the victim turns the spell
    back on its caster."""
    state = api.pack_module("kbk/lib/state.py")
    skill = state.skill(victim, "counterspell")
    if not skill or victim.fighting or not state_checks.IS_AWAKE(victim) or victim is ch:
        return False
    if victim.trust == merc.MAX_LEVEL:
        return True
    chance = int(skill * 0.6)
    chance -= ch.stat(merc.STAT_INT)
    chance += victim.stat(merc.STAT_INT)
    return game_utils.number_percent() < chance


def _mana(ch: Living, sn: skill_type) -> int:
    """KBK magic.c do_cast 536-582: the price by level, less by intelligence
    and by a ring of wizardry on each hand."""
    magic = api.pack_module("kbk/lib/spells_magicA_helpers.py")
    level = magic.skill_level(ch, sn.name)
    if ch.level + 2 == level:
        mana = 50
    else:
        mana = max(sn.min_mana, game_utils.c_div(100, 2 + ch.level - level))
    cut = INT_CUT.get(ch.stat(merc.STAT_INT))
    if cut:
        mana = game_utils.c_div(cut[0] * mana, cut[1])
    for hand in ("right_finger", "left_finger"):
        ring = ch.get_eq(hand)
        if ring is not None and ring.vnum == OBJ_VNUM_WIZARDRY_1:
            mana -= game_utils.c_div(7 * mana, 100)
        elif ring is not None and ring.vnum == OBJ_VNUM_WIZARDRY_2:
            mana -= game_utils.c_div(15 * mana, 100)
    return mana


def _target(ch: Living, sn: skill_type, arg2: str) -> tuple[Living | None, Living | Items | None, int] | None:
    """KBK magic.c do_cast 583-711: the victim, what the spell is cast at and
    its kind; None when ``ch`` has been told why there is none."""
    name = handler_magic.target_name
    victim: Living | None = None
    if sn.target == merc.TAR_IGNORE:
        return None, None, merc.TARGET_NONE
    if sn.target == merc.TAR_CHAR_OFFENSIVE:
        victim = ch.fighting if not arg2 else ch.get_char_room(name)
        if victim is None:
            ch.send("Cast the spell on whom?\n" if not arg2 else "They aren't here.\n")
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
            ch.send("You cannot cast this spell on another.\n")
            return None
        return None, ch, merc.TARGET_CHAR
    if sn.target == merc.TAR_OBJ_INV:
        if not arg2:
            ch.send("What should the spell be cast upon?\n")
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
                ch.send("Cast the spell on whom or what?\n")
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


def _kept_from_casting(ch: Living) -> bool:
    """KBK magic.c do_cast 452-500: what stops a cast before its words."""
    state = api.pack_module("kbk/lib/state.py")
    fight_ = api.pack_module("kbk/lib/fight.py")
    magic = api.pack_module("kbk/lib/spells_magicA_helpers.py")
    if magic.class_kind(ch) != "caster" and not ch.is_immortal():
        ch.send("You must ask your deity for prayers instead of pulling it from the world.\n")
        return True
    if state.char(ch).cabal == "rager" and not ch.is_immortal():
        ch.send("You cannot cast spells as a Rager.\n")
        return True
    for curse in ("deafen", "garble"):
        if ch.is_affected(curse) and game_utils.number_percent() < 40:
            ch.send("You can't get the right intonations.\n")
            state_checks.WAIT_STATE(ch, merc.PULSE_VIOLENCE)
            return True
    if ch.is_affected("tigerclaw"):
        if game_utils.number_percent() > 65:
            ch.send("Blood bubbles from your throat as you fail to make sound.\n")
            fight_.damage(ch, ch, game_utils.number_range(50, 200), "tigerclaw", merc.DAM_NONE, True)
            return True
        ch.send("Your throat throbs with pain but you overcome it and continue.\n")
        fight_.damage(ch, ch, game_utils.number_range(20, 80), "tigerclaw", merc.DAM_NONE, True)
    if ch.is_affected("gag") and game_utils.number_percent() < 90:
        ch.send("You nearly choke as your try to speak with a gag in your mouth.\n")
        handler_game.act("$n makes a muffled noise from behind a gag.", ch, None, None, merc.TO_ROOM)
        return True
    return False


def _turned_back(ch: Living, victim: Living, sn: skill_type, target: int) -> bool:
    """KBK magic.c do_cast 790-822: counterspell, or a body of diamond, casts
    the spell back at its caster."""
    spell = cast("SpellFun", sn.spell_fun)  # SpellFun: do_cast refused a skill and an unwritten spell
    if _counterspell(ch, victim):
        handler_game.act("$N reflects your spell right back at you!", ch, None, victim, merc.TO_CHAR)
        handler_game.act("You reflect $n's spell right back at $m!", ch, None, victim, merc.TO_VICT)
        handler_game.act("$N reflects $n's spell right back at $m!", ch, None, victim, merc.TO_NOTVICT)
        spell(sn.name, ch.level * 2, victim, ch, target)
        return True
    if victim.is_affected("body of diamond") and game_utils.number_percent() < 50:
        handler_game.act("Your spell is reflected off $N's diamond skin!", ch, None, victim, merc.TO_CHAR)
        handler_game.act("Your diamond skin reflects $n's spell!", ch, None, victim, merc.TO_VICT)
        handler_game.act("$N's diamond skin reflects $n's spell!", ch, None, victim, merc.TO_NOTVICT)
        spell(sn.name, ch.level, victim, ch, target)
        return True
    return False


def _casts(
    ch: Living, sn: skill_type, victim: Living | None, vo: Living | Items | None, target: int, mana: int
) -> None:
    """KBK magic.c do_cast 761-844: the spell, once its words are said."""
    state = api.pack_module("kbk/lib/state.py")
    fight_ = api.pack_module("kbk/lib/fight.py")
    magic = api.pack_module("kbk/lib/spells_magicA_helpers.py")
    clear = state.skill(ch, "mental clarity") > 75
    ch.mana -= game_utils.c_div(mana, 2) if clear else mana
    room = ch.in_room
    if room is not None and room.room_flags & state.flag(api.RoomFlag, "no_magic") and not ch.level > merc.LEVEL_HERO:
        handler_game.act("$n's spell fizzles.", ch, None, None, merc.TO_ROOM)
        ch.send("Your spell fizzles and dies.\n")
        return
    if _beholder_eye(ch):
        return
    if sn.target == merc.TAR_CHAR_OFFENSIVE and fight.is_safe(
        ch, cast("Living", victim)
    ):  # Living: an offensive spell's victim was found
        return
    if sn.target == merc.TAR_CHAR_DEFENSIVE and cast("Living", victim).is_affected("timestop"):  # Living: as above
        handler_game.act("$N is stuck in time and is unaffected by your spell.", ch, None, victim, merc.TO_CHAR)
        handler_game.act("$N is untouched by $n's spell.", ch, None, victim, merc.TO_NOTVICT)
        handler_game.act(
            "$n tries to cast something on you but you are stuck in time and unaffected.",
            ch,
            None,
            victim,
            merc.TO_VICT,
        )
        return
    reflected = False
    if sn.target in (merc.TAR_CHAR_DEFENSIVE, merc.TAR_CHAR_OFFENSIVE):
        reflected = fight_.spellbaned(ch, cast("Living", victim), sn.name)  # Living: as above
    if sn.target == merc.TAR_CHAR_OFFENSIVE:
        hurt = cast("Living", victim)  # Living: as above
        # KBK: str_cmp(name, "incinerate") != 1, true only of incinerate:
        # of all spells, only incinerate makes its victim yell.
        if sn.name == "incinerate":
            magic.yell_at(ch, hurt)
        if _turned_back(ch, hurt, sn, target):
            return
    absorbed = victim is not None and fight_.check_absorb(ch, victim, sn.name)
    if reflected and sn.target == merc.TAR_CHAR_OFFENSIVE:
        vo = ch
    weapon = ch.get_eq("main_hand")
    hitroll = game_utils.c_div(state.hitroll(ch), 20)
    level = (
        int(ch.level * 1.4 + hitroll)
        if weapon is not None and weapon.vnum == OBJ_VNUM_RUNE_DAGGER
        else ch.level + hitroll
    )
    if not absorbed and not reflected:
        cast("SpellFun", sn.spell_fun)(sn.name, level, ch, vo, target)  # SpellFun: as above
    state.improve(ch, sn.name, True, 1)


def do_cast(ctx: api.CommandCtx) -> None:
    """KBK magic.c do_cast 438-860. Only a caster's class casts (a mob's is
    KBK's warrior: an immortal's switched mob may). The spell's level is
    one's own and a twentieth of one's hitroll (stock: a non-caster casts at
    3/4). Before the mana is taken, the engine's refusals ("cast") are asked,
    as stock's cast does here."""
    ch = ctx.ch
    state = api.pack_module("kbk/lib/state.py")
    magic = api.pack_module("kbk/lib/spells_magicA_helpers.py")
    if _kept_from_casting(ch):
        return
    rest, arg1 = game_utils.read_word(ctx.arg)
    handler_magic.target_name = rest
    _, arg2 = game_utils.read_word(rest)
    if not arg1:
        ch.send("Cast which what where?\n")
        return
    sn = handler_magic.find_spell(ch, arg1)
    if (
        sn is None
        or not sn.spell_fun
        or (ch.level < magic.skill_level(ch, sn.name) and not ch.is_immortal())
        or ch.is_npc()
        or cast("Pc", ch).learned.get(sn.name, 0) == 0  # Pc: is_npc() above
    ):
        ch.send("You don't know any spells of that name.\n")
        return
    if ch.position < sn.minimum_position:
        ch.send("You can't concentrate enough.\n")
        return
    if ch.is_affected("shadowstrike") and game_utils.number_percent() < 35:
        ch.send("The shadowy arms restrict your movements.\n")
        handler_game.act("$n tries to cast a spell but is held back by shadowy arms.", ch, None, None, merc.TO_ROOM)
        state_checks.WAIT_STATE(ch, 12)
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
    if sn.name != "ventriloquate":
        _say_spell(ch, sn)
    state_checks.WAIT_STATE(ch, sn.beats)
    if game_utils.number_percent() > ch.get_skill(sn.name):
        ch.send("You lost your concentration.\n")
        state.improve(ch, sn.name, False, 1)
        ch.mana -= game_utils.c_div(mana, 4 if state.skill(ch, "mental clarity") > 75 else 2)
    else:
        _casts(ch, sn, victim, vo, target, mana)
    if (
        (sn.target == merc.TAR_CHAR_OFFENSIVE or (sn.target == merc.TAR_OBJ_CHAR_OFF and target == merc.TARGET_CHAR))
        and victim is not None
        and victim is not ch
        and victim.master != ch.instance_id
        and victim.instance_id in instance.characters
        and victim.in_room is ch.in_room
        and victim.fighting is None
    ):
        fight.check_killer(victim, ch)
        fight.multi_hit(victim, ch, merc.TYPE_UNDEFINED)


def do_detect_hidden(ctx: api.CommandCtx) -> None:
    """KBK magic.c do_detect_hidden 2575-2613: the skill detect hidden."""
    handler = api.pack_module("kbk/lib/sys_handler.py")
    ch = ctx.ch
    state = api.pack_module("kbk/lib/state.py")
    magic = api.pack_module("kbk/lib/spells_magicA_helpers.py")
    if ch.is_affected(AffectFlag.DETECT_HIDDEN):
        ch.send("You are already as alert as you can be. \n")
        return
    if state.skill(ch, "detect hidden") == 0 or ch.level < magic.skill_level(ch, "detect hidden"):
        ch.send("Huh?\n")
        return
    if game_utils.number_percent() > state.skill(ch, "detect hidden"):
        ch.send("You peer into the shadows but your vision stays the same.\n")
        state.improve(ch, "detect hidden", False, 2)
        return
    af = handler.init_affect(
        "detect hidden",
        ch.level,
        ch.level,
        bitvector=AffectFlag.DETECT_HIDDEN,
        aftype=state.AFT_SPELL,
        msg="grants the ability to detect the hidden",
    )
    ch.affect_add(af)
    ch.send("Your awareness improves.\n")
    state.improve(ch, "detect hidden", True, 2)


# KBK magic.c do_laying_hands 373-417: what laying hands cures, how hard, and what the room sees.
CURES = (
    ("poison", 2, "$n looks less ill."),
    ("blindness", 2, "$n looks less ill."),
    ("weaken", 1, "$n looks stronger."),
    ("plague", 2, "$n looks less diseased."),
    ("curse", 2, "$n's curse wears off."),
)


def do_laying_hands(ctx: api.CommandCtx) -> None:
    """KBK magic.c do_laying_hands 324-430: a paladin's healing touch, once
    a day."""
    handler = api.pack_module("kbk/lib/sys_handler.py")
    ch = ctx.ch
    state = api.pack_module("kbk/lib/state.py")
    magic = api.pack_module("kbk/lib/spells_magicA_helpers.py")
    if state.skill(ch, "laying hands") == 0 or ch.level < magic.skill_level(ch, "laying hands"):
        ch.send("You do not have the ability to divinely heal.\n")
        return
    _rest, arg = game_utils.read_word(ctx.arg)
    if not arg:
        ch.send("Give your divine touch to whom?\n")
        return
    victim = ch.get_char_room(arg)
    if victim is None:
        ch.send("They aren't here.\n")
        return
    if victim is ch:
        ch.send("That wouldn't be very selfless.\n")
        return
    if ch.is_affected("laying hands"):
        ch.send("The gods have not granted you divine touch yet.\n")
        return
    if state.is_evil(victim):
        ch.send("Your deity would not approve of that.\n")
        return
    if ch.mana < 80:
        ch.send("You don't have the mana.\n")
        return
    skill = const.skill_table["laying hands"]
    ch.mana -= skill.min_mana
    state_checks.WAIT_STATE(ch, skill.beats)
    af = handler.init_affect(
        "laying hands", ch.level, 24, location=0, aftype=state.AFT_SKILL, msg="prevents usage of laying hands"
    )
    ch.affect_add(af)
    for sn, hard, seen in CURES:
        if victim.is_affected(sn) and magic.cleansed(ch, victim, hard, sn):
            handler_game.act(seen, victim, None, ch, merc.TO_ROOM)
            victim.send(const.skill_table[sn].msg_off + "\n")
            victim.affect_strip(sn)
    victim.hit = min(victim.hit + ch.level * 6, victim.max_hit)
    handler_game.act("$n lays $s hands upon $N and $N's wounds seem to heal.", ch, None, victim, merc.TO_NOTVICT)
    handler_game.act("You lay hands upon $N and $S wounds seem to heal.", ch, None, victim, merc.TO_CHAR)
    handler_game.act(
        "$n lays hands upon you in blessed communication and your wounds heal.", ch, None, victim, merc.TO_VICT
    )


api.register("cast", do_cast, pos=merc.POS_FIGHTING, level=0, log=merc.LOG_NORMAL, show=1, override=True)
api.register("detect", do_detect_hidden, pos=merc.POS_STANDING, level=0, log=merc.LOG_NORMAL, show=1)
api.register("laying", do_laying_hands, pos=merc.POS_STANDING, level=0, log=merc.LOG_NORMAL, show=1)
