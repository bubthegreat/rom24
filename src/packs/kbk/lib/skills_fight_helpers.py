"""Small parts of KBK's fight.c and morefight.c that several fight skills use.
Shared code of the pack (README, "Shared code"): get it with
``api.pack_module("kbk/lib/skills_fight_helpers.py")`` inside the function that
uses it. It registers nothing and keeps no state.

    helpers = api.pack_module("kbk/lib/skills_fight_helpers.py")
    helpers.wait_state(ch, 2 * merc.PULSE_VIOLENCE)
    helpers.myell(victim, "Help! %s is bashing me!" % state_checks.PERS(ch, victim))
"""

from __future__ import annotations

from typing import TYPE_CHECKING, cast

from rom24 import api, const, game_utils, handler_game, handler_item, merc, nanny, state_checks
from rom24 import fight as rom_fight
from rom24.flags import AffectFlag, CommFlag, ExtraFlag, OffFlag

if TYPE_CHECKING:
    import types

    from rom24.handler_item import Items
    from rom24.handler_npc import Npc
    from rom24.handler_pc import Pc
    from rom24.handler_room import Room
    from rom24.living import Living

# KBK merc.h 1732-1734: how is_wielded looks at the hands.
WIELD_ONE, WIELD_TWO, WIELD_PRIMARY = 1, 2, 3
# KBK merc.h 1244: armor class for one percent less damage.
AC_PER_ONE_PERCENT_DECREASE_DAMAGE = -75.0
OBJ_VNUM_SPIKE_TOED_BOOTS = 29801  # KBK fight.c spike_toed_boots 10338


def _fight() -> types.ModuleType:
    return api.pack_module("kbk/lib/fight.py")


def _state() -> types.ModuleType:
    return api.pack_module("kbk/lib/state.py")


def c_div(a: int, b: int) -> int:
    """C's ``/`` of two ints."""
    return game_utils.c_div(a, b)


def off(ch: Living, flag: OffFlag) -> bool:
    """KBK IS_SET(ch->off_flags, flag): a player's off_flags are 0."""
    return bool(ch.is_npc() and cast("Npc", ch).off_flags & flag)


def skill_level(ch: Living, name: str) -> int:
    """KBK skill_table[sn].skill_level[ch->class]: a mob's class is 0, the
    warrior."""
    row = const.skill_table[name]
    if ch.is_npc() or ch.guild is None:
        return row.skill_level.get("warrior", merc.LEVEL_IMMORTAL + 1)
    return ch.guild.level_of(row)


def drain(ch: Living) -> int:
    """KBK ch->drain_level: levels drained, counted in many checks."""
    return cast("int", _state().char(ch).drain_level)


def trust(ch: Living) -> int:
    """KBK get_trust."""
    return ch.trust


def wait_state(ch: Living, npulse: int) -> None:
    """KBK tracerah.c WAIT_STATE 618-627: the highest immortal waits for
    nothing."""
    if trust(ch) == merc.MAX_LEVEL:
        npulse = 0
    ch.wait = max(ch.wait, int(npulse))


def add_wait_state(ch: Living, npulse: int) -> None:
    """KBK tracerah.c ADD_WAIT_STATE 609-616."""
    wait_state(ch, ch.wait + npulse)


def get_ac(ch: Living, kind: int) -> int:
    """KBK merc.h GET_AC: the armor and, awake, dexterity's part."""
    return state_checks.GET_AC(ch, kind)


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
    for d in merc.descriptor_list:
        other = cast("Living", d.character)  # Living: the con_playing test first (a playing descriptor holds its character)
        if (
            d.is_connected(nanny.con_playing)
            and other is not ch
            and other.in_room is not None
            and other.in_room.area == cast("Room", ch.in_room).area  # Room: the yeller is somewhere
            and not other.comm & CommFlag.QUIET
        ):
            argument = garble(ch, argument)
            handler_game.act("$n yells '$t'", ch, argument, other, merc.TO_VICT)


def is_wielded(ch: Living, weapon: str, kind: int) -> bool:
    """KBK morefight.c is_wielded 38-100: whether ``ch`` fights with that kind
    of weapon (state.WEAPON_NAMES; "hand to hand" is a bare hand), in its main
    hand (WIELD_PRIMARY), either (WIELD_ONE) or both (WIELD_TWO). A mob
    wields anything."""
    if ch.is_npc():
        return True
    state = _state()
    wield = ch.get_eq("main_hand")
    if wield is None:
        return weapon == "hand to hand" and state.second_weapon(ch) is None
    primary = False
    if wield.value[0] == weapon:
        if kind in (WIELD_ONE, WIELD_PRIMARY):
            return True
        primary = True
    elif kind == WIELD_PRIMARY:
        return False
    second = state.second_weapon(ch)
    if second is None:
        return False
    if second.value[0] == weapon:
        if kind == WIELD_TWO and primary:
            return True
    else:
        return False
    return True


def spike_toed_boots(ch: Living) -> bool:
    """KBK fight.c spike_toed_boots 10338-10348."""
    boots = ch.get_eq("feet")
    return boots is not None and boots.vnum == OBJ_VNUM_SPIKE_TOED_BOOTS


def hitroll_multiplier(ch: Living, victim: Living, most: float) -> float:
    """KBK fight.c hitroll_multiplier 2512-2529: the victim's hitroll over
    ``ch``'s (ints), at most ``most``; 1 when ``ch``'s is the higher."""
    state = _state()
    mine, theirs = state.hitroll(ch), state.hitroll(victim)
    if theirs < mine:
        return 1
    if mine == 0:
        ratio = 1
    elif mine > 0:
        ratio = c_div(theirs, mine)
    else:
        ratio = c_div(mine, theirs)
    return min(float(ratio), most)


def check_cheap_shot(ch: Living, victim: Living) -> None:
    """KBK fight.c check_cheap_shot 9719-9760: ``ch`` kicks ``victim`` while
    it is down. KBK asks is_affected(victim, AFF_HASTE), a skill of that
    number: never; so haste and flying change nothing."""
    fight = _fight()
    state = _state()
    chance = state.skill(ch, "cheap shot")
    if chance < 2:
        return
    chance = int(chance * 0.65)
    if game_utils.number_percent() < chance:
        handler_game.act("Seizing upon $N's moment of weakness, you brutally kick him while he's down!", ch, None, victim, merc.TO_CHAR)
        handler_game.act("Seizing upon your moment of weakness, $n brutally kicks you while you're down!", ch, None, victim, merc.TO_VICT)
        handler_game.act("Seizing upon $N's moment of weakness, $n brutally kicks him while he's down!", ch, None, victim, merc.TO_NOTVICT)
        dam = 40
        if game_utils.number_percent() < 10:
            handler_game.act("$N grunts in pain as you land a particularly vicious kick!", ch, None, victim, merc.TO_CHAR)
            handler_game.act("You grunt in pain as $n lands a particularly vicious kick!", ch, None, victim, merc.TO_VICT)
            handler_game.act("$N grunts in pain as $n lands a particularly vicious kick!", ch, None, victim, merc.TO_NOTVICT)
            dam = 125
            add_wait_state(victim, merc.PULSE_VIOLENCE)
        if spike_toed_boots(ch):
            dam = int(dam * 1.5)
        fight.damage(ch, victim, dam, "cheap shot", merc.DAM_PIERCE, True)
        state.improve(ch, "cheap shot", True, 1)
        add_wait_state(victim, merc.PULSE_VIOLENCE)
        return
    ch.send("You were unable to get a cheap shot in.\n")
    state.improve(ch, "cheap shot", False, 1)


def check_ground_control(ch: Living, victim: Living, chance: int, dam: int) -> None:
    """KBK fight.c check_ground_control 7102-7130: ``ch`` grinds a fallen
    ``victim`` against the ground."""
    state = _state()
    if chance < 10 or dam == 0:
        return
    chance += c_div(state.skill(ch, "ground control"), 2)
    chance = c_div(chance, 3)
    chance -= game_utils.number_range(5, 15)
    chance = max(5, min(chance, 60))
    if ch.level < skill_level(ch, "ground control"):
        return
    if game_utils.number_percent() > chance:
        state.improve(ch, "ground control", False, 3)
        return
    handler_game.act("With brutal skill you grind $N against the ground with your weight.", ch, None, victim, merc.TO_CHAR)
    handler_game.act("$n takes hold of $N and grinds $M against the ground.", ch, None, victim, merc.TO_NOTVICT)
    handler_game.act("$n grinds you against the ground with brutal skill.", ch, None, victim, merc.TO_VICT)
    dam -= 10
    state.improve(ch, "ground control", True, 2)
    _fight().damage(ch, victim, dam, "ground control", merc.DAM_BASH, True)
    wait_state(victim, 2 * merc.PULSE_VIOLENCE)


def check_follow_through(ch: Living, victim: Living, dam: int) -> None:
    """KBK fight.c check_follow_through 7664-7693: a kick that follows."""
    state = _state()
    chance = state.skill(ch, "follow through")
    if ch.level < skill_level(ch, "follow through"):
        return
    chance = c_div(chance, 2)
    chance -= game_utils.number_range(0, 15)
    if ch.is_affected(AffectFlag.HASTE):
        chance += 15
    if chance <= 0:
        return
    if game_utils.number_percent() < chance:
        handler_game.act("$n's leg sweeps around and strikes with a follow through!", ch, None, None, merc.TO_ROOM)
        handler_game.act("Your leg sweeps around to land a follow through kick!", ch, None, None, merc.TO_CHAR)
        _fight().damage(ch, victim, dam, "follow through", merc.DAM_BASH, True)
        state.improve(ch, "follow through", True, 2)
    else:
        state.improve(ch, "follow through", False, 3)


def check_roll(ch: Living, victim: Living, dt: int | str) -> bool:
    """KBK fight.c check_roll 7836-7855: ``victim`` rolls out of a fall."""
    state = _state()
    chance = state.skill(victim, "roll")
    if chance == 0 or victim.level < skill_level(victim, "roll"):
        return False
    chance = c_div(chance * 4, 5)
    chance += victim.stat(merc.STAT_DEX)
    chance -= c_div(victim.carry_weight, 100)
    if game_utils.number_percent() > chance:
        state.improve(victim, "roll", False, 2)
        return False
    state.improve(victim, "roll", True, 2)
    return True


def check_downstrike(ch: Living, victim: Living) -> None:
    """KBK fight.c check_downstrike 7909-7951: a downward thrust of a dagger
    at one who is down."""
    state = _state()
    chance = state.skill(ch, "downstrike")
    if chance <= 10 or ch.level < skill_level(ch, "downstrike"):
        return
    chance = int(chance / 4.5)
    chance += drain(ch) + ch.level - victim.level - drain(victim)
    chance -= c_div(victim.stat(merc.STAT_DEX), 3)
    chance += c_div(ch.stat(merc.STAT_DEX), 3)
    chance = max(2, min(chance, 35))
    if game_utils.number_percent() > chance:
        state.improve(ch, "downstrike", False, 1)
        return
    wield = ch.get_eq("main_hand")
    if wield is None or wield.value[0] != "dagger":
        wield = state.second_weapon(ch)
    if wield is None or wield.value[0] != "dagger":
        return
    dam = game_utils.dice(cast("int", wield.value[1]), cast("int", wield.value[2])) + ch.damroll
    handler_game.act("You strike at $N with a downward thrust of your dagger!", ch, None, victim, merc.TO_CHAR)
    handler_game.act("$n strikes at you with a downward thrust of $s dagger!", ch, None, victim, merc.TO_VICT)
    handler_game.act("$n strikes at $N with a downward thrust of $s dagger!", ch, None, victim, merc.TO_NOTVICT)
    state.improve(ch, "downstrike", True, 1)
    _fight().damage(ch, victim, dam, "downstrike", attack_damage(cast("int", wield.value[3])), True)


def attack_damage(number: int) -> int:
    """KBK attack_table[number].damage."""
    row = const.attack_table.get(number)
    return row.damage if row is not None else merc.DAM_BASH


def check_parting_blow(ch: Living, victim: Living) -> None:
    """KBK fight.c check_parting_blow 9984-10002: ``victim`` strikes once more
    at ``ch``, who flees."""
    state = _state()
    if state.skill(victim, "parting blow") <= 1:
        return
    if game_utils.number_percent() < state.skill(victim, "parting blow"):
        handler_game.act("You get in one more shot as $N flees.", victim, None, ch, merc.TO_CHAR)
        handler_game.act("$n gets in one more shot as $N flees.", victim, None, ch, merc.TO_NOTVICT)
        handler_game.act("$n gets in one more shot as you flee.", victim, None, ch, merc.TO_VICT)
        _fight().one_hit(victim, ch, "parting blow")
    state.improve(victim, "parting blow", True, 1)  # as KBK: a success either way


def affected_obj(obj: Items, name: str) -> bool:
    """KBK is_affected_obj."""
    return state_checks.affect_find(obj.affected, name) is not None


def disarm(ch: Living, victim: Living) -> None:
    """KBK fight.c disarm 4990-5052: ``ch`` disarms ``victim``. A weapon
    that knows its owner (obj->owner) returns to it."""
    state = _state()
    obj = victim.get_eq("main_hand") or state.second_weapon(victim)
    if obj is None:
        return
    if ch.is_affected(AffectFlag.BLIND):
        handler_game.act("You can't see the person to disarm them!", ch, None, victim, merc.TO_CHAR)
        return
    if obj.extra_flags & ExtraFlag.NO_REMOVE or obj.extra_flags & state.flag(ExtraFlag, "no_disarm"):
        handler_game.act("$S weapon won't budge!", ch, None, victim, merc.TO_CHAR)
        handler_game.act("$n tries to disarm you, but your weapon won't budge!", ch, None, victim, merc.TO_VICT)
        handler_game.act("$n tries to disarm $N, but fails.", ch, None, victim, merc.TO_NOTVICT)
        return
    mine = ch.get_eq("main_hand")
    if ch.is_affected("unholy affinity") and mine is not None and affected_obj(mine, "unholy bless"):
        handler_game.act("$n tries to disarm you, but you refuse to let go!", victim, None, ch, merc.TO_CHAR)
        handler_game.act("You try to disarm $n, but he won't let go of $s weapon!", victim, None, ch, merc.TO_VICT)
        handler_game.act("$N tries to disarm $n, but $n holds onto $s weapon!", victim, None, ch, merc.TO_NOTVICT)
        return
    handler_game.act("$n DISARMS you and sends your weapon flying!", ch, None, victim, merc.TO_VICT)
    handler_game.act("You disarm $N!", ch, None, victim, merc.TO_CHAR)
    handler_game.act("$n disarms $N!", ch, None, victim, merc.TO_NOTVICT)
    if state.char(victim).dual_wield == obj.instance_id:
        state.char(victim).dual_wield = 0
    victim.get(obj)
    if obj.extra_flags & (ExtraFlag.NO_DROP | ExtraFlag.INVENTORY):
        victim.put(obj)
        return
    cast("Room", victim.in_room).put(obj)  # Room: a fighter is somewhere
    api.hooks.brought(ch, obj)
    if victim.is_npc() and victim.wait == 0 and victim.can_see_item(obj):
        handler_item.get_item(victim, obj, None)
    if obj.owner == victim.name:
        handler_game.act("$N's $p twitches on the ground, then returns to $M!", ch, obj, victim, merc.TO_NOTVICT)
        handler_game.act("$p twitches on the ground, then returns to yout!", ch, obj, victim, merc.TO_VICT)
        if obj.in_room is not None:  # a mob may have picked it up already
            obj.in_room.get(obj)
            victim.put(obj)


def victim_of(ch: Living, arg: str) -> Living | None:
    """The common start of a KBK fight skill: no word, whom ``ch`` fights
    ("But you aren't fighting anyone!"); else the one of that name here
    ("They aren't here."). None: ``ch`` was told why."""
    if not arg:
        if ch.fighting is None:
            ch.send("But you aren't fighting anyone!\n")
        return ch.fighting
    victim = ch.get_char_room(arg)
    if victim is None:
        ch.send("They aren't here.\n")
    return victim


def pc(ch: Living) -> Pc:
    """``ch`` as a player (the caller has tested ch.is_pc)."""
    return cast("Pc", ch)


def check_fam(ch: Living, attack: str) -> bool:
    """KBK ranger.c check_fam 198-285, which only fight.c check_dodge calls:
    a ranger in the wild uses the land as it dodges. As KBK, it acts when
    the roll is above the chance. True: the dodge's own message is not
    shown."""
    fight = _fight()
    state = _state()
    victim = ch.fighting
    if victim is None:
        return False
    chance = state.skill(ch, "wilderness familiarity")
    if chance == 0:
        return False
    chance = c_div(chance, game_utils.number_range(5, 10))
    if game_utils.number_percent() <= chance:
        return False
    state.improve(ch, "wilderness familiarity", True, 5)
    choice = game_utils.number_range(1, 5)
    if choice == 1:
        if game_utils.number_percent() > 50 and not victim.is_affected(AffectFlag.BLIND):
            handler_game.act(
                "You dive to the ground, avoiding $N's %s, grab a handful of dirt and fling it in $S eyes!" % attack,
                ch, None, victim, merc.TO_CHAR,
            )
            handler_game.act(
                "$n dives to the ground, avoiding your %s, and sends a handful of dirt at your eyes!" % attack,
                ch, None, victim, merc.TO_VICT,
            )
            handler_game.act("$N is blinded by the dirt in $S eyes!", ch, None, victim, merc.TO_NOTVICT)
            victim.send("You can't see a thing!\n")
            fight.damage_new(
                ch, victim, game_utils.number_range(2, 10), merc.TYPE_UNDEFINED, merc.DAM_NONE, True,
                fight.HIT_UNBLOCKABLE, fight.HIT_NOADD, fight.HIT_NOMULT, "thrown dirt",
            )
            blind = handler_game.AFFECT_DATA(
                where=merc.TO_AFFECTS, type="blindness", location=merc.APPLY_HITROLL, modifier=-4, duration=0,
                bitvector=AffectFlag.BLIND,
            )
            state.affect(blind).aftype = state.AFT_SKILL
            state.affect(blind).owner_name = state.original_name(ch)
            victim.affect_add(blind)
        return True
    if choice == 2:
        handler_game.act("You use the trees to your advantage and avoid $N's %s." % attack, ch, None, victim, merc.TO_CHAR)
        handler_game.act("$n uses the trees to avoid your %s." % attack, ch, None, victim, merc.TO_VICT)
        return True
    if choice == 3 and game_utils.number_percent() > 60:
        handler_game.act("You dodge $N's %s and disappear into the trees momentarily." % attack, ch, None, victim, merc.TO_CHAR)
        handler_game.act("$n dodges your %s and disappears into the trees." % attack, ch, None, victim, merc.TO_VICT)
        rom_fight.stop_fighting(ch, True)
        fight._do(ch, "camouflage")
        if not victim.can_see(ch):
            weapon = ch.get_eq("main_hand")
            damroll = state.damroll(ch)
            fight.damage_new(
                ch, victim, game_utils.number_range(2 * damroll, 3 * damroll), merc.TYPE_UNDEFINED,
                cast("int", weapon.value[3]) if weapon else merc.DAM_BASH,  # as KBK: the attack's number as a damage type
                True, fight.HIT_UNBLOCKABLE, fight.HIT_NOADD, fight.HIT_NOMULT, "ambush",
            )
        else:
            handler_game.act("You attempt to ambush $N but $E spots you before you can strike!", ch, None, victim, merc.TO_CHAR)
            handler_game.act("$n attempts to ambush you but you spot $m before $e can strike!", ch, None, victim, merc.TO_VICT)
            rom_fight.set_fighting(ch, victim)
        return True
    return False


# KBK const.c str_app 717-747: the todam of each strength, 0 to 25.
STR_TODAM = (-4, -4, -2, -1, -1, -1, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 2, 3, 3, 4, 5, 6, 6, 7, 8, 9)


def str_todam(ch: Living) -> int:
    """KBK str_app[get_curr_stat(ch, STAT_STR)].todam (the engine's str_app
    is not KBK's)."""
    return STR_TODAM[max(0, min(ch.stat(merc.STAT_STR), len(STR_TODAM) - 1))]


def learned(ch: Living, name: str) -> int:
    """KBK ch->pcdata->learned[sn]: what a player has learned, its level
    aside; a mob, 0 (KBK would read a mob's missing pcdata)."""
    return cast("Pc", ch).learned.get(name, 0) if ch.is_pc else 0


def check_chargeset(ch: Living, victim: Living) -> bool:
    """KBK extra.c check_chargeset 3628-3666: ``victim`` stops a charge on the
    tip of its polearm and strikes at 350%. As KBK, the level that counts is
    the skill's for ``ch``'s class."""
    fight = _fight()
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
            fight.one_hit_new(victim, ch, "charge set", fight.HIT_NOSPECIALS, fight.HIT_UNBLOCKABLE, fight.HIT_NOADD, 350, None)
            return True
        handler_game.act("Your $p fails to stop $n.", ch, weapon, victim, merc.TO_VICT)
        state.improve(victim, "charge set", False, 2)
    return False
