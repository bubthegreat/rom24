"""KBK's update.c: what happens at each tick, pulse and level, where it is
not stock's. hooks/sys_update.py answers the engine's decisions with these.

KBK's short ghost (char_data ghost, the hours after a death) is
Player.ghost_timer (lib/sys_fight.py ghost_timer); ``_ghost`` reads it."""

from __future__ import annotations

import logging
import types
from typing import TYPE_CHECKING, cast

from rom24 import (
    api,
    boundary,
    const,
    fight,
    game_utils,
    handler_ch,
    handler_game,
    handler_magic,
    hooks,
    instance,
    interp,
    merc,
    prog_triggers,
    special,
    state_checks,
    update,
)
from rom24.flags import ActFlag, AffectFlag, ExitFlag, OffFlag, RoomFlag, WearFlag

if TYPE_CHECKING:
    from collections.abc import Callable

    from rom24.handler_game import AFFECT_DATA
    from rom24.handler_item import Items
    from rom24.handler_npc import Npc
    from rom24.handler_pc import Pc
    from rom24.handler_room import Room
    from rom24.living import Living

logger = logging.getLogger(__name__)

ROOM_VNUM_NIGHTWALK = 2900  # KBK merc.h 1760
OBJ_VNUM_THIEF_PLANT_EXPLOSIVE = 218  # KBK merc.h 1310
OBJ_VNUM_PIT = 3010  # KBK merc.h 1397
MOB_VNUM_STALKER = 2925  # KBK merc.h 861
MOB_VNUM_APRAT = 2949  # KBK merc.h 857
SECT_UNDERWATER = 12  # KBK merc.h 1866
IMM_FIRE = 1 << 7  # KBK merc.h 1052, (H): KBK tests it among the off_flags
EMPIRE_BLOOD = 2  # KBK merc.h 761
DARKSHOUT_BAAL = 8  # KBK merc.h 1982
# KBK tables.c 136-146 hometown_table: each hometown's pit (obj->value[4] of a corpse is the index).
HOMETOWN_PIT = (0, 3010, 9603, 700, 20425, 1200)
# KBK update.c aggr_update 1783: mobs that bloodthirst leaves alone.
BLOODTHIRST_SPARED = (5701, 5702, 2906, 2907, 2908, 2909)
# KBK merc.h 1016-1032 OFF_*_SPEC to its group (const.c group_table, by number). KBK's
# GROUP_WHIP is 21, "ws flail", whose list has 3 names, not 5.
MOB_SPEC_GROUPS = (
    ("sword_spec", 25),
    ("axe_spec", 26),
    ("hth_spec", 27),
    ("dagger_spec", 28),
    ("spear_spec", 29),
    ("mace_spec", 30),
    ("polearm_spec", 32),
    ("whip_spec", 21),
)
# tools/convert_areas.py _SPECS: a mob's extended_flags, by bit (A is bit 0).
SPEC_BITS = (
    "cheap_shot parting_blow assassin sword_spec axe_spec hth_spec dagger_spec spear_spec mace_spec whip_spec polearm_spec"
).split()
# KBK update.c healing_sleep_wakeup 2252-2357: the maladies a healing sleep ends, in order.
HEALING_SLEEP_CURES = (
    "blindness", "hex", "rot", "poison", "plague", "deafen", "curse", "wither", "atrophy", "weaken", "impale",
    "boneshatter", "gouge",
)


def _state() -> types.ModuleType:
    return api.pack_module("kbk/lib/state.py")


def _fight() -> types.ModuleType:
    return api.pack_module("kbk/lib/fight.py")


def _ghost(ch: Living) -> bool:
    """KBK ch->ghost > 0: a short ghost, the hours after a death (a mob is none)."""
    return cast("int", api.pack_module("kbk/lib/sys_fight.py").ghost_timer(ch)) > 0


def gone(ch: Living) -> bool:
    """Out of the game (a mob that died is extracted), or in no room."""
    return ch.instance_id not in instance.characters or ch.in_room is None


def urange(low: int, value: int, high: int) -> int:
    """C's URANGE."""
    return low if value < low else high if value > high else value


def _learned(ch: Living, name: str) -> int:
    """KBK ch->pcdata->learned[sn]: a player's own percent; a mob has none."""
    return cast("Pc", ch).learned.get(name, 0) if ch.is_pc else 0


def _furniture(ch: Living) -> bool:
    on = instance.items.get(ch.on) if ch.on else None
    return on is not None and on.item_type == merc.ITEM_FURNITURE


def _dark_dream(ch: Living, multiplier: int, gain: int) -> int:
    """KBK update.c 186-194 (and 308, 395): asleep, the dark dream heals half again."""
    state = _state()
    if ch.position == merc.POS_SLEEPING and state.skill(ch, "dark dream") > 5:
        if game_utils.number_percent() < state.skill(ch, "dark dream"):
            state.improve(ch, "dark dream", True, multiplier)
            gain = game_utils.c_div(gain * 3, 2)
    return gain


def _camp(ch: Living, gain: int) -> int:
    """KBK update.c 203-207 (and 340, 418): a camp doubles it, by the skill learned."""
    if ch.is_affected("camp") and game_utils.number_percent() < _learned(ch, "camp"):
        gain *= 2
    return gain


def _by_position(ch: Living, gain: int, npc: bool) -> int:
    """KBK update.c 143-158 and 172-186: a mob, and a player, by position."""
    if npc:
        if ch.position == merc.POS_SLEEPING:
            return game_utils.c_div(3 * gain, 2)
        if ch.position == merc.POS_RESTING:
            return gain
        return game_utils.c_div(gain, 3 if ch.position == merc.POS_FIGHTING else 2)
    if ch.position == merc.POS_SLEEPING:
        return gain
    if ch.position == merc.POS_RESTING:
        return game_utils.c_div(gain, 2)
    return game_utils.c_div(gain, 6 if ch.position == merc.POS_FIGHTING else 4)


# --- regeneration ------------------------------------------------------------------------------


def hit_gain(ch: Living) -> int:
    """KBK update.c hit_gain 124-225: no room rate and no hunger; the
    nightwalkers' plane burns; prevent healing stops it. A player's base is
    its constitution and 95% of its level (C's double) and its class's
    hp_max; at the end, four times."""
    state = _state()
    room = ch.in_room
    if room is None:
        return 0
    if room.vnum in (ROOM_VNUM_NIGHTWALK, 2901):
        _fight().damage(ch, ch, 40, "shadowplane", merc.DAM_NEGATIVE, True)
        return 0
    if ch.is_affected("prevent healing"):
        return 0
    if ch.is_npc():
        gain = 5 + ch.level
        if ch.is_affected(AffectFlag.REGENERATION):
            gain *= 2
        gain = _by_position(ch, gain, True)
    else:
        gain = int(max(3.0, ch.stat(merc.STAT_CON) - 3 + ch.level * (9.5 / 10)))
        gain += cast("Pc", ch).guild.hp_max  # ty: ignore[missing-union-attribute] a player has a class, as in update.hit_gain
        number = game_utils.number_percent()
        if number < state.skill(ch, "fast healing"):
            gain += game_utils.c_div(number * gain, 100)
            if ch.hit < ch.max_hit:
                state.improve(ch, "fast healing", True, 8)
        gain = _by_position(ch, gain, False)
    if _furniture(ch):
        gain = game_utils.c_div(gain * 7, 5)
    if ch.is_affected(AffectFlag.PLAGUE):
        gain = game_utils.c_div(gain, 2)
    gain = _dark_dream(ch, 7, gain)
    if ch.is_affected(AffectFlag.HASTE):
        gain = game_utils.c_div(gain, 2)
    if ch.is_affected(AffectFlag.SLOW):
        gain = game_utils.c_div(gain * 17, 10)
    gain = _camp(ch, gain)
    gain *= 4
    return min(gain, ch.max_hit - ch.hit)


# KBK update.c mana_gain 243-266: a mob's wisdom adds so many twentieths.
_NPC_WIS = {25: 7, 24: 6, 23: 5, 22: 4, 21: 3, 20: 2, 19: 1}


def mana_gain(ch: Living) -> int:
    """KBK update.c mana_gain 227-357: intelligence counts four times as much
    as wisdom; meditation, then trance; the mana conduit; the room's rate,
    and twice at the end."""
    state = _state()
    room = ch.in_room
    if room is None:
        return 0
    if ch.is_affected("prevent healing"):
        return 0
    if ch.is_npc():
        gain = 5 + ch.level
        gain += game_utils.c_div(_NPC_WIS.get(ch.stat(merc.STAT_WIS), 0) * gain, 20)
        gain = _by_position(ch, gain, True)
    else:
        gain = game_utils.c_div(ch.stat(merc.STAT_WIS), 2) - 9 + ch.stat(merc.STAT_INT) * 2 + ch.level
        for skill in ("meditation", "trance"):
            number = game_utils.number_percent()
            if number < state.skill(ch, skill):
                gain += game_utils.c_div(number * gain, 100)
                if ch.mana < ch.max_mana:
                    state.improve(ch, skill, True, 4)
        gain = _by_position(ch, gain, False)
    if _furniture(ch):
        gain = game_utils.c_div(gain * 7, 5)
    if ch.is_affected(AffectFlag.POISON):
        gain = game_utils.c_div(gain, 2)
    gain = _dark_dream(ch, 5, gain)
    if ch.is_affected(AffectFlag.PLAGUE):
        gain = game_utils.c_div(gain, 2)
    if ch.is_affected(AffectFlag.HASTE):
        gain = game_utils.c_div(gain, 2)
    if ch.is_affected(AffectFlag.SLOW):
        gain += game_utils.c_div(7 * gain, 10)
    gain = _camp(ch, gain)
    gain *= 2
    if state.skill(ch, "mana conduit") > 75:
        gain = int(gain * 1.75)
    gain = game_utils.c_div(gain * room.mana_rate, 100)
    gain *= 2
    return min(gain, ch.max_mana - ch.mana)


def move_gain(ch: Living) -> int:
    """KBK update.c move_gain 359-425: atrophy and prevent healing stop it;
    haste and slow double it; four times at the end."""
    room = ch.in_room
    if room is None:
        return 0
    if ch.is_affected("atrophy") or ch.is_affected("prevent healing"):
        return 0
    if ch.is_npc():
        gain = ch.level
    else:
        gain = max(15, ch.level)
        if ch.position == merc.POS_SLEEPING:
            gain += ch.stat(merc.STAT_DEX)
        elif ch.position == merc.POS_RESTING:
            gain += game_utils.c_div(ch.stat(merc.STAT_DEX), 2)
    gain = game_utils.c_div(gain * room.heal_rate, 100)
    if _furniture(ch):
        gain = game_utils.c_div(gain * 6, 5)
    gain = _dark_dream(ch, 8, gain)
    if ch.is_affected(AffectFlag.POISON):
        gain = game_utils.c_div(gain, 2)
    if ch.is_affected(AffectFlag.PLAGUE):
        gain = game_utils.c_div(gain, 2)
    if ch.is_affected(AffectFlag.HASTE) or ch.is_affected(AffectFlag.SLOW):
        gain *= 2
    gain = _camp(ch, gain)
    gain *= 4
    return min(gain, ch.max_move - ch.move)


# --- small ones ------------------------------------------------------------------------------


def gain_quest_credits(ch: Living, gain: int) -> None:
    """KBK update.c gain_quest_credits 79-90: never below 0, and a save."""
    if ch.is_npc():
        return
    held = _state().char(ch)
    held.quest_credits = max(0, held.quest_credits + gain)
    cast("Pc", ch).save(force=True)


def advance_level(ch: Pc, hide: bool) -> None:
    """KBK update.c advance_level 66-77: the hour of the level and the title
    of the class. A level gives no hit points, mana, moves, practices or
    trains in KBK."""
    ch.last_level = game_utils.c_div(ch.played + int(merc.current_time - ch.logon), 3600)
    titles = ch.guild.titles  # ty: ignore[missing-union-attribute] a player has a class, as in update.advance_level
    game_utils.set_title(ch, "the %s" % titles[ch.level][1 if ch.sex == merc.SEX_FEMALE else 0])


def update_race_aff(ch: Living) -> None:
    """KBK update.c updateRaceAff 2410-2432: what a race always has, set
    again each tick."""
    race = ch.race.name
    if race == "svirfnebli":
        ch.affected_by |= AffectFlag.DETECT_INVIS
    if race in ("cloud", "draconian", "ethereal", "arial", "illithid") and not ch.is_affected("earthbind"):
        ch.affected_by |= AffectFlag.FLYING
    if race == "ethereal":
        ch.affected_by |= AffectFlag.PASS_DOOR
    if race == "storm":
        ch.affected_by |= _state().flag(api.AffectFlag, "waterbreathing")


def _msg_off(name: str) -> str:
    spell = const.skill_table.get(name)
    return spell.msg_off if spell is not None else ""


def healing_sleep_wakeup(ch: Living) -> None:
    """KBK update.c healing_sleep_wakeup 2252-2358: one who wakes from a
    healing sleep is rid of its maladies and whole. KBK sends each
    malady's message with no line's end after it; hellfire it takes away
    whether one has it or not, and tells only one who had it."""
    if ch.position != merc.POS_SLEEPING:
        return
    for name in HEALING_SLEEP_CURES:
        if ch.is_affected(name):
            ch.send(_msg_off(name))
            ch.affect_strip(name)
    if ch.is_affected("hellfire"):
        ch.send(_msg_off("hellfire"))
    ch.affect_strip("hellfire")
    for name in ("confuse", "crossslice"):
        if ch.is_affected(name):
            ch.send(_msg_off(name))
            ch.affect_strip(name)
    ch.hit, ch.mana, ch.move = ch.max_hit, ch.max_mana, ch.max_move
    ch.position = merc.POS_STANDING
    fight.update_pos(ch)


def resurrect(ch: Living, paf: AFFECT_DATA) -> None:
    """KBK update.c resurrect 2434-2511: the end of the ritual
    (spells_more_3.py spell_resurrect). The priest must stand, free, by
    the corpse of the one it named, who is still a short ghost (char_data
    ghost). That one comes to the priest, alive, with what the corpse held
    and a quarter of its points; the affects it got since its death go
    (the strippable ones: KBK strips them all), and the corpse is gone."""
    state = _state()
    if ch.position < const.skill_table[cast("str", paf.type)].minimum_position:
        ch.send("Your resurrection has been interrupted!\n")
        return
    if any(ch.is_affected(name) for name in ("power word stun", "timestop", "hold person")):
        ch.send("You are in no position to complete the resurrection ritual!\n")
        return
    owner = state.affect(paf).owner_name
    room = cast("Room", ch.in_room)
    corpse = next(
        (
            item
            for item in (instance.items[number] for number in room.items if number in instance.items)
            if item.vnum == merc.OBJ_VNUM_CORPSE_PC and (item.owner or "").lower() == owner.lower()
        ),
        None,
    )
    if corpse is None:
        ch.send("The corpse is no longer here. You cannot resurrect it.\n")
        return
    # KBK lookup.c find_char_by_name: a player whose own name is that, exactly.
    victim = next(
        (one for one in instance.players.values() if state.original_name(one) == corpse.owner), None
    )
    if victim is None:
        ch.send("They no longer seem to exist.\n")
        return
    held = state.char(victim)
    if held.ghost_timer == 0:
        ch.send("They are already living, it seems.\n")
        return
    if victim.fighting is not None:
        fight.stop_fighting(victim, True)
    handler_game.act("The ghost of $n slowly fades away into nothing.", victim, None, None, merc.TO_ROOM)
    for line in (
        "You see the world fade around you. You are left standing alone in a black void.",
        "You feel sudden sharp pains as the void around you grows brighter and more familiar.",
        "As it blurs into view, you float above a familiar scene... your death. Your body, on the ground, calls longingly for your soul to return.",
        "Suddenly, you are violently pulled into your lifeless corpse. Pain fills every orifice of your existence as your body and soul are rejoined.",
    ):
        handler_game.act(line, victim, None, None, merc.TO_CHAR)
    handler_game.act(
        "In a final burst of pain, you open your eyes and gasp deeply for air. You have been resurrected by $N!",
        victim, None, ch, merc.TO_CHAR,
    )
    handler_game.act("You throw your arms to the sky and plead for divine assistance!", ch, None, None, merc.TO_CHAR)
    handler_game.act("$n throws $s arms to the sky and pleads for divine assistance!", ch, None, None, merc.TO_ROOM)
    api.pack_module("kbk/lib/progs_helpers.py").command(
        ch, "yell", "Gods, I beseech you, hear my plea! Return to us the life of %s!" % state.original_name(victim)
    )
    handler_game.act("Color returns to the corpse of $n as $e returns to life!", victim, None, None, merc.TO_ROOM)
    if victim.in_room is not None:
        victim.in_room.get(victim)
    room.put(victim)
    held.ghost_timer = 0
    for af in victim.affected[:]:
        if state.affect(af).strippable:
            victim.affect_remove(af)
    for number in corpse.inventory[:]:
        content = instance.items.get(number)
        if content is not None:
            corpse.get(content)
            victim.put(content)
    victim.hit = victim.max_hit // 4
    victim.mana = victim.max_mana // 4
    victim.move = victim.max_move // 4
    corpse.extract()
    victim.do_look("auto")


# --- the harm an affect does each tick ------------------------------------------------------


def _owner(paf: AFFECT_DATA | None) -> Living | None:
    if paf is None:
        return None
    return cast("Living | None", _state().by_name(_state().affect(paf).owner_name))  # state.by_name's answer


def _hurt(ch: Living, paf: AFFECT_DATA | None, dam: int, dt: int | str, dam_type: int, noun: str, plural: bool, possessive: bool) -> None:
    """KBK's way of each tick's harm: by the affect's owner when it is in the
    game (a kill counts for it), else by the bearer itself."""
    fight_lib = _fight()
    owner = _owner(paf)
    by, affect = (owner, paf) if owner is not None else (ch, None)
    fight_lib.damage_newer(
        by, ch, dam, dt, dam_type, True, fight_lib.HIT_UNBLOCKABLE, fight_lib.HIT_NOADD, fight_lib.HIT_NOMULT,
        noun, plural, possessive, affect, False,
    )


def _act(text: str, ch: Living, to: int) -> None:
    handler_game.act(text, ch, None, None, to)


def plague(ch: Living) -> bool:
    """KBK update.c 1043-1102. False: KBK returns from char_update here (no
    room, no plague, or a plague of level 1). KBK's tick then goes no further
    for anyone; here only this one's tick ends (char_update)."""
    fight_lib = _fight()
    if ch.race.name == "lich":
        _act("You ignore the plague completely.", ch, merc.TO_CHAR)
        return True
    room = ch.in_room
    if room is None:
        return False
    _act("$n writhes in agony as plague sores erupt from $s skin.", ch, merc.TO_ROOM)
    ch.send("You writhe in agony from the plague.\n")
    af = state_checks.affect_find(ch.affected, "plague")
    if af is None:
        ch.affected_by &= ~AffectFlag.PLAGUE
        return False
    if af.level == 1:
        return False
    state = _state()
    spread = handler_game.AFFECT_DATA(
        where=merc.TO_AFFECTS,
        type="plague",
        level=af.level - 1,
        duration=game_utils.number_range(1, 2 * (af.level - 1)),
        location=merc.APPLY_STR,
        modifier=-3,
        bitvector=AffectFlag.PLAGUE,
    )
    state.affect(spread).aftype = state.AFT_MALADY
    state.affect(spread).owner_name = state.affect(af).owner_name
    for vch_id in room.people[:]:
        vch = instance.characters.get(vch_id)
        if vch is None:
            continue
        if (
            not handler_magic.saves_spell(spread.level - 2, vch, merc.DAM_DISEASE)
            and not vch.is_immortal()
            and not vch.is_affected(AffectFlag.PLAGUE)
            and game_utils.number_bits(4) == 0
        ):
            vch.send("You feel hot and feverish.\n")
            _act("$n shivers and looks very ill.", vch, merc.TO_ROOM)
            vch.affect_join(spread)
    dam = min(ch.level, af.level)
    _hurt(ch, af, dam, "plague", merc.DAM_DISEASE, "sickness", fight_lib.PLURAL, fight_lib.DAM_POSSESSIVE)
    ch.mana -= game_utils.dice(af.level, 1)
    ch.move -= game_utils.dice(af.level, 1)
    return True


def tick_harms(ch: Living) -> str:
    """KBK update.c char_update 1043-1360: the harm each affect does at a
    tick, in KBK's order. "stop": KBK returns from char_update (see
    plague); "next": go on to the next character; "": go on with this one."""
    fight_lib = _fight()
    state = _state()
    plural, singular = fight_lib.PLURAL, fight_lib.SINGULAR
    mine, not_mine = fight_lib.DAM_POSSESSIVE, fight_lib.DAM_NOT_POSSESSIVE
    if ch.is_affected("plague") and not plague(ch):
        return "stop"
    if gone(ch):
        return "next"
    if ch.is_affected(AffectFlag.POISON) and not ch.is_affected(AffectFlag.SLOW):
        poison = state_checks.affect_find(ch.affected, "poison")
        if poison is not None and ch.race.name != "lich":
            _act("$n shivers and suffers.", ch, merc.TO_ROOM)
            ch.send("You shiver and suffer.\n")
            _hurt(ch, poison, poison.level, "poison", merc.DAM_POISON, "poison", plural, mine)
        elif poison is not None:
            ch.send("Your undead body ignores the poison.\n")
    if gone(ch):
        return "next"
    if ch.is_affected("haunting"):
        haunting = state_checks.affect_find(ch.affected, "haunting")
        _act("$n flinches as haunting images flash through their mind!", ch, merc.TO_ROOM)
        ch.send("You flinch as haunting images flash through your mind!\n")
        _hurt(ch, haunting, game_utils.number_range(50, 150), "haunting", merc.DAM_MENTAL, "haunting thoughts", singular, mine)
        ch.mana -= 50
    if gone(ch):
        return "next"
    critical = state_checks.affect_find(ch.affected, "critical strike")
    if critical is not None and critical.level > 1:
        _act("You cough as blood pours from your gaping wound.", ch, merc.TO_CHAR)
        _act("$n coughs as blood pours from $s gaping wound.", ch, merc.TO_ROOM)
        dam = critical.level * game_utils.number_range(17, 23)
        _hurt(ch, critical, dam, merc.TYPE_UNDEFINED, merc.DAM_OTHER, "the uncontrollable bleeding", plural, not_mine)
    if gone(ch):
        return "next"
    assassinate = state_checks.affect_find(ch.affected, "assassinate")
    if assassinate is not None:
        _act("You cough as blood pours from your assassination wounds.", ch, merc.TO_CHAR)
        _act("$n coughs as blood pours from $s assassination wounds.", ch, merc.TO_ROOM)
        dam = 2 * game_utils.number_range(17, 23)
        _hurt(ch, assassinate, dam, merc.TYPE_UNDEFINED, merc.DAM_OTHER, "assassination wounds", singular, mine)
    if gone(ch):
        return "next"
    dicing = state_checks.affect_find(ch.affected, "dicing wounds")
    if dicing is not None:
        _act("Blood continues to ooze from your diced flesh.", ch, merc.TO_CHAR)
        _act("Blood continues to ooze from $n's diced flesh.", ch, merc.TO_ROOM)
        dam = dicing.level + game_utils.number_range(1, 6)
        _hurt(ch, dicing, dam, merc.TYPE_UNDEFINED, merc.DAM_OTHER, "diced, bleeding flesh", plural, mine)
    if gone(ch):
        return "next"
    icelance = state_checks.affect_find(ch.affected, "icelance wound")
    if icelance is not None and ch.check_immune(merc.DAM_COLD) != merc.IS_IMMUNE:
        _act("$n shivers as the melting icelance mingles with his blood.", ch, merc.TO_ROOM)
        ch.send("A chill runs through your body as the icelance freezes your blood.\n")
        dam = ch.level * game_utils.c_div(game_utils.number_range(3, 5), 3)
        _hurt(ch, icelance, dam, merc.TYPE_UNDEFINED, merc.DAM_COLD, "icelance wound", plural, mine)
    if gone(ch):
        return "next"
    bobbit = state_checks.affect_find(ch.affected, "bobbit")
    if bobbit is not None:
        _act("$n screams in agony as $s wound continues to bleed!", ch, merc.TO_ROOM)
        ch.send("You scream in agony as your wound continues to bleed!\n")
        _hurt(ch, bobbit, 51, merc.TYPE_UNDEFINED, merc.DAM_OTHER, "wound", plural, not_mine)
    if gone(ch):
        return "next"
    vorpal = state_checks.affect_find(ch.affected, "vorpal bolt chest")
    if vorpal is not None:
        _act("The burns on $n's chest pulse painfully.", ch, merc.TO_ROOM)
        ch.send("The electrical burns on your chest pulse painfully.\n")
        dam = ch.level + game_utils.number_range(5, 15)
        _hurt(ch, vorpal, dam, merc.TYPE_UNDEFINED, merc.DAM_FIRE, "severe burns", singular, mine)
    if gone(ch):
        return "next"
    impale = state_checks.affect_find(ch.affected, "impale")
    if impale is not None:
        _act("$n chokes out blood as $s wound continues to bleed.", ch, merc.TO_ROOM)
        ch.send("You choke blood as your wound continues to bleed.\n")
        dam = ch.level * game_utils.number_range(1, 3)
        _hurt(ch, impale, dam, "impale", merc.DAM_OTHER, "impalement wound", plural, mine)
    if gone(ch):
        return "next"
    bleed = state_checks.affect_find(ch.affected, "crossslice")
    if bleed is not None:
        ch.send("Your gashed stomach continues to bleed.\n")
        dam = game_utils.number_range(bleed.level * 2, bleed.level)
        _hurt(ch, bleed, dam, "bleed", merc.DAM_OTHER, "bleeding", plural, mine)
    if gone(ch):
        return "next"
    if ch.is_affected("pathfinding"):
        state.improve(ch, "pathfinding", True, 4)
    if ch.is_affected("bloodthirst"):
        _bloodthirst_ends(ch)
    rot = state_checks.affect_find(ch.affected, "rot")
    if rot is not None:
        if not handler_magic.saves_spell(urange(52, rot.level + 2, 56), ch, merc.DAM_DISEASE):
            rot.modifier -= 1
            ch.mod_stat[merc.STAT_CON] -= 1
        dam = urange(1, -rot.modifier * 10, 110)
        _hurt(ch, rot, dam, "rot", merc.DAM_DISEASE, "decomposition", plural, mine)
        if gone(ch):
            return "next"
        if ch.stat(merc.STAT_CON) <= 3:
            _act("$n's decomposing body gives out on $m.", ch, merc.TO_ROOM)
            ch.send("Your decomposing body gives out on you.\n")
            fight_lib.raw_kill(_owner(rot) or ch, ch)
            return "next"
    swarm = state_checks.affect_find(ch.affected, "insectswarm")
    if swarm is not None:
        _act("$n waves his arms trying to swat away insects.", ch, merc.TO_ROOM)
        ch.send("You wave your arms frantically trying to kill all the stinging insects.\n")
        dam = game_utils.number_range(25, 70)
        _hurt(ch, swarm, dam, "insectswarm", merc.DAM_PIERCE, "the insect swarm", plural, not_mine)
    if gone(ch):
        return "next"
    immolation = state_checks.affect_find(ch.affected, "self immolation")
    if immolation is not None and not (ch.is_npc() and cast("Npc", ch).off_flags & IMM_FIRE):
        _act("$n screams in agony as he continues to burn.", ch, merc.TO_ROOM)
        ch.send("You scream in agony as you continue to burn.\n")
        dam = game_utils.number_range(50, 150)
        _hurt(ch, immolation, dam, "self immolation", merc.DAM_FIRE, "self-immolation", plural, mine)
    if gone(ch):
        return "next"
    hellfire = state_checks.affect_find(ch.affected, "hellfire")
    if hellfire is not None:
        _act("$n screams in agony as flames consumes $s body!", ch, merc.TO_ROOM)
        ch.send("You scream in agony as the hellfire continues to burn you!\n")
        dam = game_utils.number_range(25, 75)
        _hurt(ch, hellfire, dam, "hellfire", merc.DAM_FIRE, "the hellfire", plural, not_mine)
    elif ch.position == merc.POS_INCAP and game_utils.number_range(0, 1) == 0:
        fight_lib.damage(ch, ch, 5, merc.TYPE_UNDEFINED, merc.DAM_NONE, False)
    elif ch.position == merc.POS_MORTAL:
        fight_lib.damage(ch, ch, 5, merc.TYPE_UNDEFINED, merc.DAM_NONE, False)
    return "next" if gone(ch) else ""


def _bloodthirst_ends(ch: Living) -> None:
    """KBK update.c 1252-1281: a bloodthirst at its last hour ends in fatigue."""
    for paf in ch.affected[:]:
        if paf.type == "bloodthirst" and paf.duration == 0 and not ch.is_affected("fatigue"):
            ch.send("Your thirst for blood has ended. You feel extremely tired.\n")
            ch.affect_strip("bloodthirst")
            state = _state()
            af = handler_game.AFFECT_DATA(
                where=merc.TO_AFFECTS, type="fatigue", level=51, duration=5, location=merc.APPLY_DEX, modifier=-4,
                bitvector=AffectFlag.SLOW,
            )
            state.affect(af).aftype = state.AFT_SKILL
            ch.affect_add(af)


def drowning(ch: Living) -> bool:
    """KBK update.c char_update 838-912: under water, one who cannot breathe
    it drowns, an hour at a time (an invisible affect counts them); at the
    tenth it dies. Out of the water the count ends. False: it is out of the
    game. One who drowned goes on with the rest of its hour, as in KBK."""
    state = _state()
    room = cast("Room", ch.in_room)  # Room: char_update reads ch->in_room
    if room.sector_type != SECT_UNDERWATER and ch.is_affected("drowning"):
        ch.affect_strip("drowning")
    if (
        room.sector_type != SECT_UNDERWATER
        or ch.affected_by & state.flag(api.AffectFlag, "waterbreathing")
        or ch.is_immortal()
        or _ghost(ch)
        or ch.is_npc()
    ):
        return True
    lines = {
        3: ("$n finds $mself lacking air!", "You find yourself lacking air!"),
        4: ("$n struggles to keep $s air under the water!", "You struggle to keep your air under the water!"),
        5: ("$n clutches $s chest as $s lungs begin filling with water!", "Your lungs begin filling with water!"),
        9: ("$n appears severely weakened as the water floods $s lungs!", "Your heartbeat slows as your remaining oxygen is used up."),
        10: ("$n's body floats limply in the water, devoid of life.", "Peace fills your mind as the struggle to breathe ends..."),
    }
    level = 0
    for paf in ch.affected[:]:
        if paf.type != "drowning":
            continue
        level = paf.level
        line = lines.get(level) or (
            ("$n chokes and coughs as $s lungs fill with water!", "You choke as your lungs fill with water!")
            if 5 < level < 9
            else None
        )
        if line is not None:
            _act(line[0], ch, merc.TO_ROOM)
            ch.send(line[1] + "\n")
        if level == 10:
            _fight().raw_kill(ch, ch)  # KBK raw_kill_new(ch, ch, no death cry, a look): the pack's has the cry
            ch.affect_strip("drowning")
    if gone(ch):
        return False
    if level != 0 and level < 11 and ch.is_affected("drowning"):
        if level > 3:
            fight_lib = _fight()
            fight_lib.damage_new(
                ch, ch, level * 40, merc.TYPE_UNDEFINED, merc.DAM_DROWNING, True, fight_lib.HIT_UNBLOCKABLE,
                fight_lib.HIT_NOADD, fight_lib.HIT_NOMULT, "drowning",
            )
            if gone(ch):
                return False
        ch.affect_strip("drowning")
        _drown(ch, level + 1)
    if level == 0:
        _drown(ch, 1)
    return True


def _drown(ch: Living, level: int) -> None:
    state = _state()
    af = handler_game.AFFECT_DATA(where=merc.TO_AFFECTS, type="drowning", level=level, duration=-1)
    state.affect(af).aftype = state.AFT_INVIS
    ch.affect_add(af)


# --- char_update -----------------------------------------------------------------------------


def _affects_pass(ch: Living) -> None:
    """KBK update.c char_update 987-1035: each affect's hour; one at its end
    goes, with its message. Unlike stock, an affect does not weaken with
    time. A charm that ends may turn the mob on its master; a healing sleep
    that ends wakes; a resurrection that ends raises."""
    master = None
    affected = ch.affected[:]
    for i, paf in enumerate(affected):
        charm_gone = False
        if paf.duration > 0:
            paf.duration -= 1
        elif paf.duration == 0:
            if update._tells_wear_off(affected, i):
                spell = const.skill_table.get(cast("str", paf.type))
                if spell is not None and spell.msg_off:
                    ch.send(spell.msg_off + "\n")
            if paf.type == "charm person" and ch.is_npc():  # KBK skill_lookup("charm"): the first by that prefix
                charm_gone = True
            if paf.type == "healing sleep":
                healing_sleep_wakeup(ch)
            if paf.type == "resurrect":
                resurrect(ch, paf)
            if paf in ch.affected:
                ch.affect_remove(paf)
        if charm_gone:
            master = instance.characters.get(ch.master) if ch.master else None
        if master is None:
            continue
        if (
            charm_gone
            and ch.position != merc.POS_FIGHTING
            and game_utils.number_percent() >= master.level
            and ch.in_room is master.in_room
        ):
            name = ch.short_descr if ch.is_npc() else ch.name
            api.pack_module("kbk/lib/skills_fight_helpers.py").myell(master, "Help! I'm being attacked by %s!" % name)
            fight.multi_hit(ch, master, merc.TYPE_UNDEFINED)


def _regenerate(ch: Living) -> None:
    """KBK update.c char_update 912-944. KBK's bloodlust (918) is never true:
    its gsn is not in KBK's skill table."""
    held = _state().char(ch)
    if ch.hit < ch.max_hit:
        noregen = held.noregen_dam
        gain = hit_gain(ch)
        ch.hit += gain
        held.noregen_dam = noregen - gain if noregen > gain else 0
    else:
        ch.hit = ch.max_hit
    if ch.mana < ch.max_mana:
        ch.mana += mana_gain(ch)
    else:
        ch.mana = ch.max_mana
    if ch.move < ch.max_move:
        ch.move += move_gain(ch)
    else:
        ch.move = ch.max_move


def _player_hour(ch: Living) -> None:
    """KBK update.c char_update 949-985: a light burns down; one idle for 12
    hours leaves the game (KBK quits it; stock sends it to limbo)."""
    light = ch.get_eq("light")
    if light is not None and light.item_type == merc.ITEM_LIGHT and cast("int", light.value[2]) > 0:
        light.value[2] = cast("int", light.value[2]) - 1
        if light.value[2] == 0 and ch.in_room is not None:
            ch.in_room.available_light -= 1  # the engine's light counts one a light (KBK's three)
            handler_game.act("$p goes out.", ch, light, None, merc.TO_ROOM)
            handler_game.act("$p flickers and goes out.", ch, light, None, merc.TO_CHAR)
            light.extract()
        elif light.value[2] <= 5 and ch.in_room is not None:
            handler_game.act("$p flickers.", ch, light, None, merc.TO_CHAR)
    if ch.is_immortal():
        ch.timer = 0
    ch.timer += 1
    if ch.timer >= 12 and ch.was_in_room is None and ch.in_room is not None:
        ch.was_in_room = ch.in_room
        if ch.fighting is not None:
            fight.stop_fighting(ch, True)
        _act("$n disappears into the void.", ch, merc.TO_ROOM)
        ch.send("You disappear into the void.\n")
        if ch.level > 1:
            cast("Pc", ch).save(force=True)
        _state().char(ch).pause = 0
        ch.do_quit("")


def character_tick(ch: Living) -> str:
    """KBK update.c char_update 811-1376, for one character. "stop": the
    tick ends here for all (KBK's return); "next": on to the next one."""
    held = _state().char(ch)
    if held.pause > 0:
        held.pause -= 1
    update_race_aff(ch)
    if ch.in_room is None:
        return "next"
    if not drowning(ch):
        return "next"
    if ch.position >= merc.POS_STUNNED:
        _regenerate(ch)
    if ch.position == merc.POS_STUNNED:
        fight.update_pos(ch)
    if ch.is_pc:
        _player_hour(ch)
        if gone(ch):
            return "next"
    _affects_pass(ch)
    if gone(ch):
        return "next"
    harm = tick_harms(ch)
    if harm:
        return harm
    if ch.is_pc and held.newbie:
        hours = game_utils.c_div(cast("Pc", ch).played + int(merc.current_time - cast("Pc", ch).logon), 3600)
        if hours > 2 or held.cabal or held.empire >= EMPIRE_BLOOD:
            held.newbie = False
            ch.send("You are no longer a newbie.\n")
            held.ghost_timer = 0
    ch.mana = max(ch.mana, -400)
    ch.move = max(ch.move, -400)
    return ""


def char_update() -> None:
    """KBK update.c char_update 795-1398: each character's hour, newest
    first; then the autosave and the one idle past 30 hours quits. KBK has
    no hunger or thirst at a tick, and its mobs do not wander home."""
    update.save_number += 1
    if update.save_number > 29:
        update.save_number = 0
    ch_quit = None
    # KBK returns from char_update at a "stop" (a plague of level 1, or one
    # with no room: update.c 1081-1085), so no later character has its tick
    # and nobody is saved. Ruling 2026-12-13: that ends this one's tick only,
    # as stock's loop does; a plague must not stop the autosave of all.
    for number in list(reversed(instance.characters.keys())):
        ch = instance.characters.get(number)
        if ch is None:
            continue
        if ch.timer > 30:
            ch_quit = ch
        with boundary.guard("kbk char_update", entity=ch, trips=False):
            character_tick(ch)
    for number in list(reversed(instance.characters.keys())):
        ch = instance.characters.get(number)
        if ch is None:
            continue
        with boundary.guard("kbk autosave", entity=ch, trips=False):
            if not ch.is_npc() and ch.desc and ch.desc.fileno % 30 == update.save_number:
                cast("Pc", ch).save(force=True)
        if ch is ch_quit:
            with boundary.guard("kbk autoquit", entity=ch, trips=False):
                ch.do_quit("")


# --- obj_update ------------------------------------------------------------------------------


def _carried_by(obj: Items) -> Living | None:
    """C's obj->carried_by: the one who holds it itself, not in a bag."""
    env = obj.environment
    return cast("Living", env) if env is not None and env.is_living else None


def _lies_in(obj: Items) -> Room | None:
    """C's obj->in_room: the room it lies in itself."""
    env = obj.environment
    return cast("Room", env) if env is not None and env.is_room else None


def _in_obj(obj: Items) -> Items | None:
    env = obj.environment
    return cast("Items", env) if env is not None and env.is_item else None


def _first(room: Room) -> Living | None:
    return next((instance.characters[number] for number in room.people if number in instance.characters), None)


def _object_affects(obj: Items) -> None:
    """KBK update.c obj_update 1414-1449: as stock's, but the message goes to
    the holder and to the room, both when both are so."""
    affected = obj.affected[:]
    for i, paf in enumerate(affected):
        if paf.duration > 0:
            paf.duration -= 1
            if game_utils.number_range(0, 4) == 0 and paf.level > 0:
                paf.level -= 1
        elif paf.duration == 0:
            spell = const.skill_table.get(cast("str", paf.type))
            if update._tells_wear_off(affected, i) and spell is not None and spell.msg_obj:
                holder = _carried_by(obj)
                if holder is not None:
                    handler_game.act(spell.msg_obj, holder, obj, None, merc.TO_CHAR)
                room = _lies_in(obj)
                if room is not None and (rch := _first(room)) is not None:
                    handler_game.act(spell.msg_obj, rch, obj, None, merc.TO_ALL)
            obj.affect_remove(paf)


def _explodes(obj: Items, holder: Living) -> None:
    """KBK update.c obj_update 1459-1505: a planted explosive goes off."""
    fight_lib = _fight()
    state = _state()
    holder.send("%s suddenly ignites and explodes into a million fragments!\n" % obj.short_descr)
    handler_game.act("$n's $p suddenly ignites and explodes into a million fragments!", holder, obj, None, merc.TO_ROOM)
    if holder.is_pc and state.char(holder).newbie or _ghost(holder):
        holder.send("The gods protect you from harm.\n")
        return
    if game_utils.number_percent() <= 20:
        af = handler_game.AFFECT_DATA(type="critical strike", duration=5, level=5)
        held = state.affect(af)
        held.name, held.affect_list_msg, held.aftype = "fragmentation wounds", "induces uncontrollable bleeding", state.AFT_SKILL
        holder.affect_add(af)
        holder.send("Fragments of the explosive pierce deep into your flesh!\n")
    if game_utils.number_percent() <= 20:
        af = handler_game.AFFECT_DATA(type="deafen", duration=2, level=50)
        held = state.affect(af)
        held.name = "explosive deafening"
        held.affect_list_msg = "prevents casting and induces a deafened state"
        held.aftype = state.AFT_SKILL
        holder.affect_add(af)
        holder.send("Everything goes silent as the loud explosion consumes your hearing.\n")
    dam = (obj.level * game_utils.c_div(obj.level, 2) + 3) * 19
    owner = state.by_name(obj.owner or "")
    fight_lib.damage_newer(
        owner or holder, holder, dam, merc.TYPE_UNDEFINED, merc.DAM_NONE, True, fight_lib.HIT_UNBLOCKABLE,
        fight_lib.HIT_NOADD, fight_lib.HIT_NOMULT, "A sudden explosion", fight_lib.PLURAL, fight_lib.DAM_NOT_POSSESSIVE,
        None, owner is not None,
    )


_DECAY = {
    merc.ITEM_FOUNTAIN: "$p dries up.",
    merc.ITEM_CORPSE_NPC: "$p decays into dust.",
    merc.ITEM_CORPSE_PC: "$p decays into dust.",
    merc.ITEM_FOOD: "$p decomposes.",
    merc.ITEM_POTION: "$p has evaporated from disuse.",
    merc.ITEM_PORTAL: "$p fades out of existence.",
}


def _cabal_item(obj: Items, message: str) -> bool:
    """KBK update.c obj_update 1536-1556: a cabal's item does not decay; it
    goes back to its guardian. True: done with it."""
    cabals = api.pack_module("kbk/lib/progs2_helpers.py")
    if not cabals.is_cabal_item(obj):
        return False
    holder = _carried_by(obj)
    if holder is not None and holder.is_npc():
        obj.timer = 0
        return True
    guardian = cabals.cabal_guardian(cabals.object_cabal(obj))
    if guardian is None:
        obj.timer = 15
        return True
    if holder is not None:
        handler_game.act(message, holder, obj, None, merc.TO_CHAR)
    env = obj.environment
    if env is not None:
        cast("Living | Room | Items", env).get(obj)
    guardian.put(obj)
    obj.timer = 0
    return True


def _pc_corpse(obj: Items) -> bool:
    """KBK update.c obj_update 1603-1650: what a player's corpse holds goes
    to the pit of its hometown; in an area for exploring, back to its owner.
    True: done with it (KBK goes on to the next object)."""
    room = _lies_in(obj)
    area = room.in_area if room is not None else None
    if area is not None and area.packs["kbk"].explore:
        for owner in reversed(list(instance.characters.values())):
            if owner.is_npc():
                continue
            if not (
                owner.name.lower() == (obj.owner or "").lower()
                or (owner.is_affected("cloak form") and _state().original_name(owner).lower() == (obj.owner or "").lower())
            ):
                continue
            if obj.inventory:
                owner.send("Your corpse decays.\n")
                for number in obj.inventory[:]:
                    thing = instance.items[number]
                    handler_game.act("$p returns to you.", owner, thing, None, merc.TO_CHAR, merc.POS_DEAD)
                    if thing.item_type == merc.ITEM_MONEY:
                        owner.gold += cast("int", thing.value[0])
                        thing.extract()
                        continue
                    obj.get(thing)
                    owner.put(thing)
            obj.extract()
            break
        return True
    hometown = obj.value[4] if isinstance(obj.value[4], int) else 0
    vnum = HOMETOWN_PIT[hometown] if 0 < hometown < len(HOMETOWN_PIT) else OBJ_VNUM_PIT
    pit = next((item for item in reversed(list(instance.items.values())) if item.vnum == vnum), None)
    for number in obj.inventory[:]:
        thing = instance.items[number]
        obj.get(thing)
        if pit is not None:
            pit.put(thing)
        elif room is not None:
            room.put(thing)  # KBK has no pit then and crashes; here it falls where the corpse lay
        else:
            thing.extract()
    return False


def object_tick(obj: Items) -> None:
    """KBK update.c obj_update 1407-1657, for one object."""
    _object_affects(obj)
    holder = _carried_by(obj)
    if obj.vnum == 77 and holder is not None and holder.fighting is None:
        obj.timer = 0
    if obj.timer <= 0:
        return
    obj.timer -= 1
    if obj.timer > 0:
        return
    if obj.vnum == OBJ_VNUM_THIEF_PLANT_EXPLOSIVE and holder is not None:
        _explodes(obj, holder)
    # KBK 1503-1506: one on the floor "ruptures and explodes, but harms no one"; its act has no
    # actor, so KBK's act shows it to nobody.
    if obj.instance_id not in instance.items:
        return
    message = _DECAY.get(obj.item_type, "$p crumbles into dust.")
    if _cabal_item(obj, message):
        return
    holder = _carried_by(obj)
    room = _lies_in(obj)
    if holder is not None:
        if holder.is_npc() and cast("Npc", holder).pShop:
            holder.gold += game_utils.c_div(obj.cost, 5)
        else:
            handler_game.act(message, holder, obj, None, merc.TO_CHAR)
    elif room is not None and (rch := _first(room)) is not None:
        handler_game.act(message, rch, obj, None, merc.TO_ROOM)
        handler_game.act(message, rch, obj, None, merc.TO_CHAR)
    if obj.item_type == merc.ITEM_CORPSE_NPC and obj.inventory:
        _spill(obj, holder, room)
    if obj.item_type == merc.ITEM_CORPSE_PC and obj.inventory and _pc_corpse(obj):
        return
    if obj.instance_id in instance.items:
        obj.extract()


def _spill(obj: Items, holder: Living | None, room: Room | None) -> None:
    """KBK update.c obj_update 1574-1601: a mob's corpse spills what it holds."""
    if room is not None:
        for number in room.people[:]:
            rch = instance.characters.get(number)
            if rch is not None:
                handler_game.act("The contents of $p spill onto the ground as it decays.", rch, obj, None, merc.TO_CHAR)
    elif holder is not None:
        handler_game.act("The contents of $p spill from your hands onto the ground as it decays.", holder, obj, None, merc.TO_CHAR)
    where = room or (holder.in_room if holder is not None else None)
    for number in obj.inventory[:]:
        thing = instance.items[number]
        obj.get(thing)
        if where is not None:
            where.put(thing)
        else:
            thing.extract()  # KBK crashes on a corpse in a container; here it goes with the corpse


def obj_update() -> None:
    """KBK update.c obj_update 1400-1657: every object, newest first."""
    for obj in reversed(list(instance.items.values())):
        if obj.instance_id in instance.items:
            with boundary.guard("kbk obj_update", entity=obj, trips=False):
                object_tick(obj)


# --- mobile_update ---------------------------------------------------------------------------


def _extended_flags(ch: Living) -> int:
    held = _state().char(ch)
    return sum(1 << SPEC_BITS.index(name) for name in held.specs if name in SPEC_BITS)


def do_mob_spec(ch: Living) -> None:
    """KBK update.c do_mob_spec 2360-2408: a mob of a weapon's art uses one
    of the art's skills at random (const.c group_table, "mob sword"...)."""
    if not ch.is_npc() or ch.fighting is None:
        return
    specs = _state().char(ch).specs
    group = 0
    for name, number in MOB_SPEC_GROUPS:
        if name in specs:
            group = number
    if not group:
        logger.info("gn not found")
        return
    if ch.get_eq("main_hand") is None and group != 27:
        return
    names = list(const.group_table.values())[group].spells
    while True:
        rng = game_utils.number_range(0, 4)
        name = names[rng] if rng < len(names) else None  # a list shorter than 5 has NULLs: no command
        if name != "":
            break
    found = interp.cmd_table.get(name) if name else None
    if found is not None:
        found.do_fun(ch, "")


def mobile_tick(npc: Npc) -> None:
    """KBK update.c mobile_update 563-635, for one mob: a charmed one acts
    too; the weapon arts in a fight; a shop's gold (no silver)."""
    if npc.position == merc.POS_FIGHTING and _extended_flags(npc) > 3 and game_utils.number_percent() > 50 and npc.wait <= 0:
        do_mob_spec(npc)
        if gone(npc):
            return
    area = npc.in_area
    if area is not None and area.empty and not npc.act & ActFlag.UPDATE_ALWAYS:
        return
    if hooks.special_may_run(npc) and special.run(npc):
        return
    if npc.pShop and npc.gold < npc.wealth:
        npc.gold += game_utils.c_div(npc.wealth * game_utils.number_range(1, 20), 5000000)
    if npc.position != merc.POS_STANDING:
        return
    if area is not None and (area.player_chars or npc.act & ActFlag.UPDATE_ALWAYS):
        prog_triggers.fire_mob_pulse(npc)
        if gone(npc):
            return
    room = cast("Room", npc.in_room)  # Room: gone() above
    if npc.act & ActFlag.SCAVENGER and room.items and game_utils.number_bits(6) == 0:
        top, best = 1, None
        for number in room.items:
            item = instance.items[number]
            if item.wear_flags & WearFlag.TAKE and npc.can_loot(item) and item.cost > top and item.cost > 0:
                best, top = item, item.cost
        if best is not None:
            room.get(best)
            npc.put(best)
            handler_game.act("$n gets $p.", npc, best, None, merc.TO_ROOM)
    if (
        not npc.act & ActFlag.SENTINEL
        and game_utils.number_bits(3) == 0
        and (door := game_utils.number_bits(5)) <= 5
        and (pexit := room.exit[door])
        and pexit.to_room
        and not pexit.exit_info & ExitFlag.CLOSED
        and not instance.rooms[pexit.to_room].room_flags & RoomFlag.NO_MOB
        and (not npc.act & ActFlag.STAY_AREA or instance.rooms[pexit.to_room].area == room.area)
        and (not npc.act & ActFlag.OUTDOORS or not instance.rooms[pexit.to_room].room_flags & RoomFlag.INDOORS)
        and (not npc.act & ActFlag.INDOORS or instance.rooms[pexit.to_room].room_flags & RoomFlag.INDOORS)
    ):
        handler_ch.move_char(npc, door, False)


def mobile_update() -> None:
    """KBK update.c mobile_update 556-637: every mob, newest first."""
    for ch in reversed(list(instance.characters.values())):
        if ch.instance_id in instance.characters and ch.is_npc() and ch.in_room is not None:
            with boundary.guard("kbk mobile_update", entity=ch, trips=False):
                mobile_tick(cast("Npc", ch))


# --- aggr_update -----------------------------------------------------------------------------


def check_darkshout(ch: Living) -> int:
    """KBK tracerah.c check_darkshout 1683-1698: the devil of one's darkshout
    (the affect's modifier), or -1."""
    paf = state_checks.affect_find(ch.affected, "darkshout")
    return paf.modifier if paf is not None else -1


def _murders(wch: Living, spare: Callable[[Living, Living], bool], line: str) -> None:
    """KBK update.c aggr_update 1774-1830: ``wch`` murders those in its room
    whom ``spare`` does not spare, while it does not fight."""
    progs = api.pack_module("kbk/lib/progs_helpers.py")
    for number in cast("Room", wch.in_room).people[:]:
        if wch.fighting is not None:
            break
        vch = instance.characters.get(number)
        if vch is None or vch is wch or not wch.can_see(vch):
            continue
        if _ghost(wch) or _ghost(vch):
            continue
        if spare(wch, vch):
            continue
        wch.send(line % vch.name if "%s" in line else line)
        progs.command(wch, "murder", vch.name)


def _bloodthirst_spares(wch: Living, vch: Living) -> bool:
    if _state().char(vch).cabal == "rager":  # KBK: not in the arena, a rager is spared
        return True
    if vch.is_npc() and (_state().mob_vnum(vch) in BLOODTHIRST_SPARED or vch.is_same_group(wch)):
        return True
    return vch.is_immortal()


def _baal_spares(wch: Living, vch: Living) -> bool:
    del wch
    return bool(vch.is_npc() or vch.is_immortal() or not _state().is_good(vch))


def aggr_update() -> None:
    """KBK update.c aggr_update 1758-1903: stock's, and before it, one in a
    bloodthirst, or one whom Baal's darkshout holds, murders those near it.
    An aggressive mob's charge may be stopped (check_chargeset)."""
    chargeset = api.pack_module("kbk/lib/extra_helpers.py").check_chargeset
    for wch in reversed(list(instance.characters.values())):
        with boundary.guard("kbk aggr_update", entity=wch, trips=False):
            _aggression(wch, chargeset)


def _aggression(wch: Living, chargeset: Callable[[Living, Living], bool]) -> None:
    """KBK update.c aggr_update 1771-1900, for one character."""
    if wch.instance_id not in instance.characters or wch.in_room is None:
        return
    if wch.is_awake() and wch.is_affected("bloodthirst") and wch.fighting is None:
        _murders(wch, _bloodthirst_spares, "MORE BLOOD! MORE BLOOD! MOOORE BLOOOOOOD!!!\n")
    if wch.instance_id not in instance.characters or wch.in_room is None:
        return
    if wch.is_awake() and check_darkshout(wch) == DARKSHOUT_BAAL and wch.fighting is None:
        _murders(wch, _baal_spares, "The unholy will of Baal reaches out and attacks %s!\n")
    if wch.instance_id not in instance.characters or wch.in_room is None:
        return
    area = wch.in_area
    if wch.is_npc() or wch.level >= merc.LEVEL_IMMORTAL or area is None or area.empty:
        return
    room = wch.in_room
    for number in room.people[:]:
        ch = instance.characters.get(number)
        if (
            ch is None
            or not ch.is_npc()
            or not ch.act & ActFlag.AGGRESSIVE
            or room.room_flags & RoomFlag.SAFE
            or ch.is_affected(AffectFlag.CALM)
            or ch.fighting is not None
            or ch.is_affected(AffectFlag.CHARM)
            or not ch.is_awake()
            or (ch.act & ActFlag.WIMPY and wch.is_awake())
            or not ch.can_see(wch)
            or game_utils.number_bits(1) == 0
        ):
            continue
        count, victim = 0, None
        for vch_id in room.people[:]:
            vch = instance.characters.get(vch_id)
            if (
                vch is not None
                and not vch.is_npc()
                and vch.level < merc.LEVEL_IMMORTAL
                and ch.level >= vch.level - 5
                and (not ch.act & ActFlag.WIMPY or not vch.is_awake())
                and ch.can_see(vch)
            ):
                if game_utils.number_range(0, count) == 0:
                    victim = vch
                count += 1
        if victim is None:
            continue
        chargeset(ch, victim)
        fight.multi_hit(ch, victim, merc.TYPE_UNDEFINED)


# --- track_update ----------------------------------------------------------------------------


def track_char(ch: Living, tracking: Living) -> None:
    """KBK act_move.c track_char 2723-2752: a mob follows the tracks its
    foe left (pcdata->track_dir, lib/sys_world.py move_char): it checks the
    ground and walks the way its foe last left this room, when that way
    stays in its area. Not the aprat, a charmed mob, a static tracker or one
    that does not track. KBK reads a missing exit or a mob's tracks (it has
    none) and crashes; here the mob stays."""
    state = _state()
    if ch.in_room is None or not ch.is_npc() or state.mob_vnum(ch) == MOB_VNUM_APRAT or tracking.is_npc():
        return
    track_dir = state.char(tracking).track_dir.get(ch.in_room.vnum, 0) - 1
    if ch.is_affected(AffectFlag.CHARM):
        return
    if cast("Npc", ch).off_flags & state.flag(OffFlag, "static_tracking") or track_dir == -1:  # Npc: is_npc() above
        return
    if ch.act & state.flag(ActFlag, "no_track"):
        return
    pexit = ch.in_room.exit[track_dir]
    if pexit is None or not pexit.to_room or pexit.to_room not in instance.rooms:
        return
    to_area = instance.rooms[pexit.to_room].in_area
    if to_area is None:
        return
    if to_area is ch.in_room.in_area:
        handler_game.act("$n checks the ground for tracks.", ch, None, None, merc.TO_ROOM)
        api.hooks.char_moves(ch, track_dir, True)


def track_update() -> None:
    """KBK update.c track_update 1663-1708 (each 20 seconds): a mob that
    remembers its foe (last_fought) goes after it, and attacks it on sight.
    The stalker goes to its prey's area by half a chance."""
    specials = api.pack_module("kbk/lib/specials_helpers.py")
    progs = api.pack_module("kbk/lib/progs_helpers.py")
    yell = api.pack_module("kbk/lib/skills_fight_helpers.py").myell
    for tch in reversed(list(instance.characters.values())):
        with boundary.guard("kbk track_update", entity=tch, trips=False):
            _tracks(tch, specials, progs, yell)


def _tracks(tch: Living, specials: types.ModuleType, progs: types.ModuleType, yell: Callable[[Living, str], None]) -> None:
    """KBK update.c track_update 1673-1706, for one mob."""
    if tch.instance_id not in instance.characters or not tch.is_npc() or tch.in_room is None:
        return
    foe = specials.last_fought(tch)
    if foe is None or foe.in_room is None:
        return
    if tch.fighting is not None or tch.position != merc.POS_STANDING or tch.is_affected("power word stun"):
        return
    track_char(tch, foe)
    if _state().mob_vnum(tch) == MOB_VNUM_STALKER:
        if tch.in_room.area != foe.in_room.area:
            if game_utils.number_percent() < 50:
                progs.command(tch, "goto", foe.name)
                if tch.in_room is not None:
                    tch.in_room.get(tch)
                foe.in_room.put(tch)
        else:
            for _ in range(3):
                track_char(tch, foe)
    if tch.in_room is foe.in_room and tch.can_see(foe):
        yell(tch, "%s, now you die!" % foe.name)
        fight.multi_hit(tch, foe, merc.TYPE_UNDEFINED)


# --- weather_update --------------------------------------------------------------------------


def _moon(day: int) -> str:
    """KBK update.c weather_update 667-683: the moon that rises, by the day
    of the month (1 to 28)."""
    if day == 1:
        return "A new moon rises in the night sky.\n"
    if 2 <= day <= 7:
        return "A waxing half moon rises in the night sky.\n"
    if day in (8, 22):
        return "A half moon rises in the night sky.\n"
    if 9 <= day <= 14:
        return "A waxing full moon rises in the night sky.\n"
    if day == 15:
        return "A full moon rises in the night sky.\n"
    if 16 <= day <= 21:
        return "A waning full moon rises in the night sky.\n"
    if 23 <= day <= 28:
        return "A waning half moon rises in the night sky.\n"
    return ""


def weather_update() -> None:
    """KBK update.c weather_update 639-793: the sun sets at 18 and night
    falls at 19; the moon rises at 20; a month is 28 days. The weather is
    stock's."""
    time_info, weather = handler_game.time_info, handler_game.weather_info
    buf = ""
    time_info.hour += 1
    if time_info.hour == 5:
        weather.sunlight = merc.SUN_LIGHT
        buf += "The day has begun.\n"
    elif time_info.hour == 6:
        weather.sunlight = merc.SUN_RISE
        buf += "The sun rises in the east.\n"
    elif time_info.hour == 18:
        weather.sunlight = merc.SUN_SET
        buf += "The sun slowly disappears in the west.\n"
    elif time_info.hour == 19:
        weather.sunlight = merc.SUN_DARK
        buf += "The night has begun.\n"
    elif time_info.hour == 20:
        buf += _moon(time_info.day + 1)
    elif time_info.hour == 24:
        time_info.hour = 0
        time_info.day += 1
    if time_info.day >= 28:
        time_info.day = 0
        time_info.month += 1
    if time_info.month >= 17:
        time_info.month = 0
        time_info.year += 1
    if 9 <= time_info.month <= 16:
        diff = -2 if weather.mmhg > 985 else 2
    else:
        diff = -2 if weather.mmhg > 1015 else 2
    weather.change += diff * game_utils.dice(1, 4) + game_utils.dice(2, 6) - game_utils.dice(2, 6)
    weather.change = max(-12, min(weather.change, 12))
    weather.mmhg += weather.change
    weather.mmhg = max(960, min(weather.mmhg, 1040))
    if weather.sky == merc.SKY_CLOUDLESS:
        if weather.mmhg < 990 or (weather.mmhg < 1010 and game_utils.number_bits(2) == 0):
            buf += "The sky is getting cloudy.\n"
            weather.sky = merc.SKY_CLOUDY
    elif weather.sky == merc.SKY_CLOUDY:
        if weather.mmhg < 970 or (weather.mmhg < 990 and game_utils.number_bits(2) == 0):
            buf += "It starts to rain.\n"
            weather.sky = merc.SKY_RAINING
        if weather.mmhg > 1030 and game_utils.number_bits(2) == 0:
            buf += "The clouds disappear.\n"
            weather.sky = merc.SKY_CLOUDLESS
    elif weather.sky == merc.SKY_RAINING:
        if weather.mmhg < 970 and game_utils.number_bits(2) == 0:
            buf += "Lightning flashes in the sky.\n"
            weather.sky = merc.SKY_LIGHTNING
        if weather.mmhg > 1030 or (weather.mmhg > 1010 and game_utils.number_bits(2) == 0):
            buf += "The rain stopped.\n"
            weather.sky = merc.SKY_CLOUDY
    elif weather.sky == merc.SKY_LIGHTNING:
        if weather.mmhg > 1010 or (weather.mmhg > 990 and game_utils.number_bits(2) == 0):
            buf += "The lightning has stopped.\n"
            weather.sky = merc.SKY_RAINING
    else:
        logger.error("BUG: Weather_update: bad sky %d.", weather.sky)
        weather.sky = merc.SKY_CLOUDLESS
    if buf:
        from rom24 import nanny

        for d in list(merc.descriptor_list):
            char = d.character
            if (
                d.is_connected(nanny.con_playing)
                and char is not None
                and state_checks.IS_OUTSIDE(cast("Living", char))
                and state_checks.IS_AWAKE(cast("Living", char))
            ):
                char.send(buf)
