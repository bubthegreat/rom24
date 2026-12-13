"""KBK's fight skills of morefight.c: pincer, strip, choke, overhead,
bearcharge, whirl, crushing blow, fwood, carve, dash and crossslice.

The shared code (lib/fight.py, lib/state.py, lib/skills_fight_helpers.py) is
got inside each function (README, "Shared code")."""

from __future__ import annotations

from typing import TYPE_CHECKING, cast

from rom24 import (
    api,
    fight,
    game_utils,
    handler_ch,
    handler_game,
    handler_item,
    instance,
    merc,
    object_creator,
    state_checks,
)
from rom24.flags import AffectFlag, ExtraFlag, OffFlag

if TYPE_CHECKING:
    import types

    from rom24.handler_item import Items
    from rom24.handler_room import Room
    from rom24.living import Living

MOB_VNUM_ENFORCER = 4524  # KBK merc.h 864
OBJ_VNUM_RANGER_MAPLE, OBJ_VNUM_RANGER_MAGIC, OBJ_VNUM_RANGER_OAK = 2963, 2964, 2965  # KBK merc.h 1293-1295
OBJ_VNUM_WOOD_MAPLE, OBJ_VNUM_WOOD_MAGIC, OBJ_VNUM_WOOD_OAK = 2960, 2961, 2962  # KBK merc.h 1306-1308


def _fight() -> types.ModuleType:
    return api.pack_module("kbk/lib/fight.py")


def _state() -> types.ModuleType:
    return api.pack_module("kbk/lib/state.py")


def _helpers() -> types.ModuleType:
    return api.pack_module("kbk/lib/skills_fight_helpers.py")


def _act(text: str, ch: Living, arg1: Items | str | None, arg2: Living | Items | str | None, to: int) -> None:
    handler_game.act(text, ch, arg1, arg2, to)


def _room(ch: Living) -> Room:
    return cast("Room", ch.in_room)  # Room: one who acts is somewhere


def _check_chargeset(ch: Living, victim: Living) -> bool:
    """KBK extra.c check_chargeset 3628-3666: ``victim``, standing ready with
    a polearm, halts ``ch``'s charge with its tip. (KBK reads the level of
    "charge set" for ``ch``'s class, not ``victim``'s: as KBK.)"""
    fight_k = _fight()
    state = _state()
    helpers = _helpers()
    chance = state.skill(victim, "charge set")
    if chance == 0 or victim.level < helpers.skill_level(ch, "charge set"):
        return False
    weapon = victim.get_eq("main_hand")
    if weapon is None or weapon.value[0] != "polearm":
        return False
    if not victim.can_see(ch):
        chance -= 30
    if victim.position != merc.POS_FIGHTING and state_checks.IS_AWAKE(victim):
        if game_utils.number_percent() < chance:
            _act("$n's attack is suddenly halted by the tip of $p!", ch, weapon, victim, merc.TO_VICT)
            _act("Your attack is suddenly halted by the tip of $p!", ch, weapon, victim, merc.TO_CHAR)
            _act("$n's attack is suddenly halted by the tip of $p!", ch, weapon, victim, merc.TO_NOTVICT)
            state.improve(victim, "charge set", True, 1)
            fight_k.one_hit_new(
                victim, ch, "charge set", fight_k.HIT_NOSPECIALS, fight_k.HIT_UNBLOCKABLE, fight_k.HIT_NOADD, 350, None
            )
            return True
        _act("Your $p fails to stop $n.", ch, weapon, victim, merc.TO_VICT)
        state.improve(victim, "charge set", False, 2)
    return False


def do_pincer(ctx: api.CommandCtx) -> None:
    """KBK morefight.c do_pincer 102-198: two blows of two axes, the second
    at 150%."""
    fight_k = _fight()
    state = _state()
    helpers = _helpers()
    ch = ctx.ch
    arg = ctx.word()
    if state.skill(ch, "pincer") == 0:
        ch.send("Huh?\n")
        return
    victim = helpers.victim_of(ch, arg)
    if victim is None:
        return
    if victim is ch:
        ch.send("Wouldn't that hurt?\n")
        return
    obj = ch.get_eq("main_hand")
    if obj is None or obj.value[0] != "axe":
        ch.send("You must be dual wielding axes to do that.\n")
        return
    obj = state.second_weapon(ch)
    if obj is None or obj.value[0] != "axe":
        ch.send("You must be dual wielding axes to do that.\n")
        return
    if fight.is_safe(ch, victim):
        return
    if _check_chargeset(ch, victim):
        return
    if ch.is_pc and victim.is_pc and (victim.fighting is None or ch.fighting is None):
        helpers.myell(victim, "Help! %s is hacking me to pieces!" % state_checks.PERS(ch, victim))
    chance = state.skill(ch, "pincer") - 20
    chance += ch.stat(merc.STAT_DEX) - victim.stat(merc.STAT_DEX)
    if ch.is_affected(AffectFlag.HASTE):
        chance += 10
    if victim.is_affected(AffectFlag.HASTE):
        chance -= 10
    strdam = ch.stat(merc.STAT_STR)
    if game_utils.number_percent() > chance:
        _act("You try to pincer $N, but blunder it.", ch, None, victim, merc.TO_CHAR)
        _act("$n tries some fancy axe-work, but blunders it.", ch, None, None, merc.TO_ROOM)
        fight_k.damage(ch, victim, 0, "pincer", merc.DAM_NONE, True)
        state.improve(ch, "pincer", False, 2)
        helpers.wait_state(ch, merc.PULSE_VIOLENCE * 2)
        return
    _act("You brutally hack your axes together into $N, momentarily stunning $M!", ch, None, victim, merc.TO_CHAR)
    _act("$n brutally hacks $s axes together into you, momentarily stunning you!", ch, None, victim, merc.TO_VICT)
    _act("$n brutally hacks $s axes together into $N, momentarily stunning $M!", ch, None, victim, merc.TO_NOTVICT)
    fight_k.one_hit_new(ch, victim, "pincer", fight_k.HIT_NOSPECIALS, fight_k.HIT_UNBLOCKABLE, strdam, fight_k.HIT_NOMULT, None)
    fight_k.one_hit_new(ch, victim, "pincer", fight_k.HIT_NOSPECIALS, fight_k.HIT_UNBLOCKABLE, strdam, 150, None)
    state.improve(ch, "pincer", True, 2)
    helpers.wait_state(ch, 3 * merc.PULSE_VIOLENCE)
    helpers.wait_state(victim, 2 * merc.PULSE_VIOLENCE)


def strip(ch: Living, victim: Living) -> None:
    """KBK morefight.c strip 202-261: the weapon flies from ``victim``'s
    hands; at 98% of the skill ``ch`` may catch it. A second weapon then
    goes to the main hand."""
    state = _state()
    obj = victim.get_eq("main_hand") or state.second_weapon(victim)
    if obj is None:
        return
    if victim.is_affected("spiderhands"):
        _act("Your try to strip $N of his weapon, but $s grip is too tight.", ch, None, victim, merc.TO_CHAR)
        _act("$n tries to strip you of your weapon, but your grip is too tight.", ch, None, victim, merc.TO_VICT)
        _act("$n tries to strip $N of his weapon, but $s grip is too tight.", ch, None, victim, merc.TO_NOTVICT)
        return
    if obj.extra_flags & ExtraFlag.NO_REMOVE or obj.extra_flags & state.flag(ExtraFlag, "no_disarm"):
        _act("You try to strip $N of $s weapon but it won't budge!", ch, None, victim, merc.TO_CHAR)
        _act("$n tries to strip you of your weapon, but your weapon won't budge!", ch, None, victim, merc.TO_VICT)
        _act("$n tries to strip $N of $s weapon, but $s weapon won't budge.", ch, None, victim, merc.TO_NOTVICT)
        return
    _act("$n strips your weapon from your hands and sends it flying!", ch, None, victim, merc.TO_VICT)
    _act("You strip $N's weapon from $s hands and send it flying!", ch, None, victim, merc.TO_CHAR)
    _act("$n strips $N's weapon from $s hands and sends it flying!", ch, None, victim, merc.TO_NOTVICT)
    catch = game_utils.number_percent()
    if state.char(victim).dual_wield == obj.instance_id:
        state.char(victim).dual_wield = 0
    if state.skill(ch, "strip") >= 98 and catch >= 66:
        _act("$n snatches your weapon in midflight!", ch, None, victim, merc.TO_VICT)
        _act("You snatch $N's weapon in midflight!", ch, None, victim, merc.TO_CHAR)
        _act("$n snatches $N's weapon in midflight!", ch, None, victim, merc.TO_NOTVICT)
        victim.get(obj)
        ch.put(obj)
    else:
        victim.get(obj)
        _room(victim).put(obj)
        api.hooks.brought(ch, obj)
        if victim.is_npc() and victim.wait == 0 and victim.can_see_item(obj) and state_checks.IS_AWAKE(victim):
            handler_item.get_item(victim, obj, None)
    secondary = state.second_weapon(victim)
    if secondary is not None:
        state.char(victim).dual_wield = 0
        victim.equip(secondary, to_loc="main_hand")


def do_strip(ctx: api.CommandCtx) -> None:
    """KBK morefight.c do_strip 263-374: a whip or a flail tears the
    victim's weapon away."""
    fight_k = _fight()
    state = _state()
    helpers = _helpers()
    ch = ctx.ch
    arg = ctx.word()
    chance = state.skill(ch, "strip")
    if chance == 0:
        ch.send("Huh?\n")
        return
    if not arg:
        victim = ch.fighting
        if victim is None:
            ch.send("But you aren't fighting anyone.\n")
            return
    else:
        victim = ch.get_char_room(arg)
        if victim is None:
            ch.send("They aren't here.\n")
            return
    if fight.is_safe(ch, victim):
        ch.send("The gods wouldn't like that.\n")
        return
    wield = ch.get_eq("main_hand")
    if wield is None or wield.value[0] not in ("whip", "flail"):
        ch.send("You must be wielding a whip or flail to do that.\n")
        return
    if victim.get_eq("main_hand") is None and state.second_weapon(victim) is None:
        ch.send("Your opponent is not wielding a weapon.\n")
        return
    ch_weapon = ch.get_weapon_skill(ch.get_weapon_sn())
    vict_weapon = victim.get_weapon_skill(victim.get_weapon_sn())
    ch_vict_weapon = ch.get_weapon_skill(victim.get_weapon_sn())
    chance = helpers.c_div(chance * ch_weapon, 100)
    chance += helpers.c_div(helpers.c_div(ch_vict_weapon, 2) - vict_weapon, 2)
    chance += ch.stat(merc.STAT_DEX)
    chance = int(chance - 1.6 * victim.stat(merc.STAT_STR))
    chance += (helpers.drain(ch) + ch.level - helpers.drain(victim) - victim.level) * 2
    if victim.position == merc.POS_SLEEPING:
        chance -= 5
    if game_utils.number_percent() < chance:
        helpers.wait_state(ch, 2 * merc.PULSE_VIOLENCE)
        strip(ch, victim)
        state.improve(ch, "strip", True, 1)
    else:
        helpers.wait_state(ch, 2 * merc.PULSE_VIOLENCE)
        _act("You fail to strip $N of $s weapon.", ch, None, victim, merc.TO_CHAR)
        _act("$n tries to strip you of your weapon, but fails.", ch, None, victim, merc.TO_VICT)
        _act("$n tries to strip $N of $s weapon, but fails.", ch, None, victim, merc.TO_NOTVICT)
        state.improve(ch, "strip", False, 1)
    if state_checks.IS_AWAKE(victim) and victim.is_pc and victim.fighting is not ch:
        helpers.myell(victim, "%s is trying to strip me of my weapon!" % state_checks.PERS(ch, victim))
        fight_k.multi_hit(victim, ch, merc.TYPE_UNDEFINED)
    elif not state_checks.IS_AWAKE(victim) and victim.is_pc:
        victim.position = merc.POS_STANDING
        helpers.myell(victim, "%s is trying to strip me of my weapon!" % state_checks.PERS(ch, victim))
        fight_k.one_hit(victim, ch, merc.TYPE_UNDEFINED)
    elif ch.is_pc and victim.is_npc() and state_checks.IS_AWAKE(victim):
        fight_k.multi_hit(victim, ch, merc.TYPE_UNDEFINED)
    fight.check_killer(ch, victim)


def do_choke(ctx: api.CommandCtx) -> None:
    """KBK morefight.c do_choke 376-491: a whip or a flail about the neck
    knocks the victim out for 2 hours."""
    fight_k = _fight()
    state = _state()
    helpers = _helpers()
    ch = ctx.ch
    chance = state.skill(ch, "choke")
    if chance == 0:
        ch.send("Huh?\n")
        return
    victim = helpers.victim_of(ch, ctx.word())
    if victim is None:
        return
    if victim is ch:
        ch.send("You can't choke yourself.\n")
        return
    wield = ch.get_eq("main_hand")
    if wield is None or wield.value[0] not in ("whip", "flail"):
        ch.send("You must be wielding a whip or flail to do that.\n")
        return
    if fight.is_safe(ch, victim):
        return
    if victim.is_affected("choke"):
        ch.send("They are already choked.\n")
        return
    chance += helpers.drain(ch) - victim.level  # as KBK: its drained levels, not its level
    if victim.is_affected("haste"):
        chance -= 10
    if ch.is_affected("haste"):
        chance += 10
    chance -= 20
    if victim.race.name == "lich":
        chance = 0
    if ch.level == merc.MAX_LEVEL:
        chance = 100
    if state.cabal_outer_guard(victim):
        chance = 0
    _act("You lash out $p and wrap it around $N's neck!", ch, wield, victim, merc.TO_CHAR)
    _act("$n lashes out $p and wraps it around $N's neck!", ch, wield, victim, merc.TO_NOTVICT)
    _act("$n lashes out $p and wraps it around your neck!", ch, wield, victim, merc.TO_VICT)
    if game_utils.number_percent() < chance:
        _act("You pass out from the choking hold of $p.", victim, wield, None, merc.TO_CHAR)
        _act("$n passes out from the choking hold of $p.", victim, wield, None, merc.TO_ROOM)
        af = handler_game.AFFECT_DATA(
            where=merc.TO_AFFECTS, type="choke", level=ch.level, location=0, duration=2,
            bitvector=AffectFlag.SLEEP, modifier=0,
        )
        state.affect(af).aftype = state.AFT_SKILL
        state.affect(af).affect_list_msg = "knocked unconscious"
        victim.affect_add(af)
        fight.stop_fighting(victim, True)
        victim.position = merc.POS_SLEEPING
        state.improve(ch, "choke", True, 2)
        helpers.wait_state(ch, 2 * merc.PULSE_VIOLENCE)
        return
    fight_k.damage(ch, victim, 0, "choke", merc.DAM_NONE, True)
    state.improve(ch, "choke", False, 3)
    helpers.wait_state(ch, 3 * merc.PULSE_VIOLENCE)
    helpers.wait_state(victim, merc.PULSE_VIOLENCE)


def do_overhead(ctx: api.CommandCtx) -> None:
    """KBK morefight.c do_overhead 493-532: a wild axe swing at 275%."""
    fight_k = _fight()
    state = _state()
    helpers = _helpers()
    ch = ctx.ch
    if state.skill(ch, "overhead") == 0:
        ch.send("Huh?\n")
        return
    victim = ch.fighting
    if victim is None:
        ch.send("You need to be fighting someone to overhead them.\n")
        return
    if victim is ch:
        ch.send("Wouldn't that hurt?\n")
        return
    if not helpers.is_wielded(ch, "axe", helpers.WIELD_ONE):
        ch.send("You must be wielding an axe to do that.\n")
        return
    if fight.is_safe(ch, victim):
        return
    _act("You attempt to bring your axe down in a wild overhead swing!", ch, None, victim, merc.TO_CHAR)
    _act("$n attempts to bring $s axe down in a wild overhead swing!", ch, None, None, merc.TO_ROOM)
    if game_utils.number_percent() > state.skill(ch, "overhead") - 10:
        fight_k.damage(ch, victim, 0, "overhead", merc.DAM_NONE, True)
        state.improve(ch, "overhead", False, 2)
        helpers.wait_state(ch, merc.PULSE_VIOLENCE * 2)
        return
    state.improve(ch, "overhead", True, 2)
    fight_k.one_hit_new(ch, victim, "overhead", fight_k.HIT_NOSPECIALS, fight_k.HIT_UNBLOCKABLE, fight_k.HIT_NOADD, 275, None)
    helpers.wait_state(ch, 4 * merc.PULSE_VIOLENCE)


def do_bearcharge(ctx: api.CommandCtx) -> None:
    """KBK morefight.c do_bearcharge 534-678: a ranger's bash. A warrior who
    lands it may gain a point of sp."""
    fight_k = _fight()
    state = _state()
    helpers = _helpers()
    ch = ctx.ch
    arg = ctx.word()
    chance = state.skill(ch, "bearcharge")
    if (
        chance == 0
        or (ch.is_npc() and not helpers.off(ch, OffFlag.BASH) and state.mob_vnum(ch) != MOB_VNUM_ENFORCER)
        or (ch.is_pc and ch.level < helpers.skill_level(ch, "bearcharge"))
    ):
        ch.send("You dont know how to Bear Charge.\n")
        return
    if ch.is_npc() and ch.is_affected(AffectFlag.CHARM):
        return
    victim = helpers.victim_of(ch, arg)
    if victim is None:
        return
    if victim.position < merc.POS_FIGHTING:
        _act("You'll have to let $M get back up first.", ch, None, victim, merc.TO_CHAR)
        return
    if victim is ch:
        ch.send("You cannot charge yourself.\n")
        return
    if fight.is_safe(ch, victim):
        return
    if ch.is_affected(AffectFlag.CHARM) and ch.master == victim.instance_id:
        _act("But $N is your friend!", ch, None, victim, merc.TO_CHAR)
        return
    if victim.is_affected("protective shield"):
        _act("$N's charge seems to slide around you.", victim, None, ch, merc.TO_CHAR)
        _act("$N's charge seems to slide around $n.", victim, None, ch, merc.TO_NOTVICT)
        _act("Your charge seems to slide around $n.", victim, None, ch, merc.TO_VICT)
        helpers.wait_state(ch, int(merc.PULSE_VIOLENCE * 0.5))
        return
    if ch.is_affected("shadowstrike"):
        ch.send("The shadowy arms restrict you.\n")
        _act("$N's tries to bash, but is restrained by shadowy arms!", ch, None, None, merc.TO_ROOM)
        helpers.wait_state(ch, 20)
        return
    chance += helpers.c_div(ch.carry_weight, 250)
    chance -= helpers.c_div(victim.carry_weight, 200)
    if ch.size < victim.size:
        chance += (ch.size - victim.size) * 20
    else:
        chance += (ch.size - victim.size) * 10
    chance += ch.stat(merc.STAT_STR)
    chance -= helpers.c_div(victim.stat(merc.STAT_DEX) * 4, 3)
    chance -= helpers.c_div(helpers.get_ac(victim, merc.AC_BASH), 25)
    if helpers.off(ch, OffFlag.FAST) or ch.is_affected("haste"):
        chance += 10
    if helpers.off(victim, OffFlag.FAST) or victim.is_affected("haste"):
        chance -= 40
    chance += helpers.drain(ch) + ch.level - victim.level - helpers.drain(victim)
    if ch.is_pc and victim.is_pc and (victim.fighting is None or ch.fighting is None):
        helpers.myell(victim, "Help! %s is charging me like a bear!" % state_checks.PERS(ch, victim))
    if victim.is_pc and chance < state.skill(victim, "dodge"):
        chance -= 3 * (state.skill(victim, "dodge") - chance)
    if game_utils.number_percent() < chance:
        _act("$n sends you to the ground with a powerful bear charge!", ch, None, victim, merc.TO_VICT)
        _act("You slam into $N, and send $M flying!", ch, None, victim, merc.TO_CHAR)
        _act("$n sends $N sprawling with a powerful bear charge.", ch, None, victim, merc.TO_NOTVICT)
        state.improve(ch, "bearcharge", True, 1)
        helpers.wait_state(victim, 2 * merc.PULSE_VIOLENCE)
        dam = game_utils.number_range(2, 2 + 2 * ch.size + helpers.c_div(chance, 20))
        fight_k.damage(ch, victim, dam, "bearcharge", merc.DAM_BASH, True)
        helpers.wait_state(ch, ctx.skill_beats("bearcharge"))
        victim.position = merc.POS_RESTING
        if ch.is_pc and ch.guild is not None and ch.guild.name == "warrior" and game_utils.number_percent() < ch.level:
            state.char(ch).sp += 1
    else:
        fight_k.damage(ch, victim, 0, "bearcharge", merc.DAM_BASH, False)
        _act("You tumble to the ground!", ch, None, victim, merc.TO_CHAR)
        _act("$n tumbles to the ground.", ch, None, victim, merc.TO_NOTVICT)
        _act("You evade $n's charge, causing $m to tumble to the ground.", ch, None, victim, merc.TO_VICT)
        state.improve(ch, "bearcharge", False, 1)
        helpers.check_cheap_shot(victim, ch)
        ch.position = merc.POS_RESTING
        helpers.wait_state(ch, ctx.skill_beats("bearcharge"))
    fight.check_killer(ch, victim)


def do_whirl(ctx: api.CommandCtx) -> None:
    """KBK morefight.c do_whirl 680-751: an axe's points strike for 200 and
    the damroll, and weaken the victim. KBK names the blows of the second and
    third cases "pincer": as KBK."""
    fight_k = _fight()
    state = _state()
    helpers = _helpers()
    ch = ctx.ch
    chance = state.skill(ch, "whirl")
    if chance == 0 or (ch.level < helpers.skill_level(ch, "whirl") and ch.is_pc):
        ch.send("Huh??\n")
        return
    victim = ch.fighting
    if victim is None:
        ch.send("You aren't fighting anyone.\n")
        return
    if not helpers.is_wielded(ch, "axe", helpers.WIELD_ONE):
        ch.send("You must be wielding an axe to whirl.\n")
        return
    if fight.is_safe(ch, victim):
        return
    chance += helpers.c_div(ch.carry_weight, 25)
    chance -= helpers.c_div(victim.carry_weight, 20)
    chance += (ch.size - victim.size) * 20
    chance -= victim.stat(merc.STAT_DEX)
    chance += helpers.c_div(ch.stat(merc.STAT_STR), 3)
    chance += helpers.c_div(ch.stat(merc.STAT_DEX), 2)
    if ch.is_affected(AffectFlag.HASTE):
        chance += 10
    if victim.is_affected(AffectFlag.HASTE):
        chance -= 15
    _act("$n whirls $s axe in an attempt to strike $N with its points!", ch, None, victim, merc.TO_NOTVICT)
    _act("You whirl your axe in an attempt to strike $N with its points!", ch, None, victim, merc.TO_CHAR)
    _act("$n whirls $s axe in an attempt to strike you with its points!", ch, None, victim, merc.TO_VICT)
    dam = state.damroll(ch) + 200
    if game_utils.number_percent() < chance and not victim.is_affected("whirl"):
        fight_k.damage(ch, victim, dam, "whirl", merc.DAM_SLASH, True)
        for location in (merc.APPLY_DEX, merc.APPLY_STR):
            af = handler_game.AFFECT_DATA(
                type="whirl", level=ch.level, modifier=-helpers.c_div(ch.level, 10), duration=5, location=location,
            )
            state.affect(af).aftype = state.AFT_SKILL
            victim.affect_add(af)
        state.improve(ch, "whirl", True, 1)
    elif game_utils.number_percent() < chance and victim.is_affected("whirl"):
        fight_k.damage(ch, victim, dam, "pincer", merc.DAM_SLASH, True)
        state.improve(ch, "whirl", True, 1)
    else:
        fight_k.damage(ch, victim, dam, "pincer", merc.DAM_SLASH, True)
        state.improve(ch, "whirl", False, 1)
    helpers.wait_state(ch, 2 * merc.PULSE_VIOLENCE)


def do_crushing_blow(ctx: api.CommandCtx) -> None:
    """KBK morefight.c do_crushing_blow 753-804: two bare fists, a blow at
    150% that may knock the victim down."""
    fight_k = _fight()
    state = _state()
    helpers = _helpers()
    ch = ctx.ch
    victim = ch.fighting
    if state.skill(ch, "crushing blow") == 0:
        ch.send("You don't know how to land crushing blows!\n")
        return
    if victim is None:
        ch.send("You must be in combat to land a crushing blow!\n")
        return
    if any(ch.get_eq(slot) for slot in ("off_hand", "held", "light", "main_hand")) or state.second_weapon(ch):
        ch.send("You need your hands free to be able to land a crushing blow!\n")
        return
    chance = state.skill(ch, "crushing blow")
    chance -= (victim.stat(merc.STAT_DEX) + victim.stat(merc.STAT_STR)) * 2 - (
        ch.stat(merc.STAT_STR) + ch.stat(merc.STAT_DEX)
    ) * 2
    if game_utils.number_percent() > chance:
        _act("$n laces $s fingers together to jab at $N but misses.", ch, None, victim, merc.TO_NOTVICT)
        _act("$n laces $s fingers together to jab at you but misses.", ch, None, victim, merc.TO_VICT)
        _act("You lace your fingers together to jab at $N but miss.", ch, None, victim, merc.TO_CHAR)
        fight_k.damage(ch, victim, 0, "crushing blow", merc.DAM_BASH, True)
        state.improve(ch, "crushing blow", False, 2)
        helpers.wait_state(ch, merc.PULSE_VIOLENCE * 2)
        return
    _act("$n laces $s fingers together and hammers $s fists at $N!", ch, None, victim, merc.TO_NOTVICT)
    _act("$n laces $s fingers together and hammers $s fists at you!", ch, None, victim, merc.TO_VICT)
    _act("You lace your fingers together and hammer your fists at $N!", ch, None, victim, merc.TO_CHAR)
    helpers.wait_state(ch, merc.PULSE_VIOLENCE * 2)
    if game_utils.number_percent() > 60:
        _act("$n crushing blow knocks $N down!", ch, None, victim, merc.TO_NOTVICT)
        _act("Your crushing blow knocks $N down!", ch, None, victim, merc.TO_CHAR)
        _act("$n crushing blow knocks you down!", ch, None, victim, merc.TO_VICT)
        helpers.wait_state(victim, merc.PULSE_VIOLENCE * 2)
        helpers.wait_state(ch, merc.PULSE_VIOLENCE * 2)
    fight_k.one_hit_new(ch, victim, "crushing blow", fight_k.HIT_SPECIALS, fight_k.HIT_UNBLOCKABLE, fight_k.HIT_NOADD, 150, None)
    state.improve(ch, "crushing blow", True, 1)


def _make(vnum: int, ch: Living) -> Items:
    """KBK create_object(get_obj_index(vnum), 1), then obj_to_char."""
    obj = object_creator.create_item(instance.item_templates[vnum], 1)
    ch.put(obj)
    return obj


def do_findwood(ctx: api.CommandCtx) -> None:
    """KBK morefight.c do_findwood 806-869: a ranger finds a log of maple,
    magic wood or oak in a forest."""
    state = _state()
    helpers = _helpers()
    ch = ctx.ch
    arg = ctx.word()
    chance = state.skill(ch, "fwood")
    if chance == 0 or ch.level < helpers.skill_level(ch, "fwood"):
        ch.send("Huh?\n")
        return
    if _room(ch).sector_type != merc.SECT_FOREST:
        ch.send("Does it look like theres wood here?\n")
        return
    if not arg:
        ch.send("You can find: Maple, Magic or Oak.\n")
        return
    chance = min(chance, 90)
    for word, vnum in (("maple", OBJ_VNUM_WOOD_MAPLE), ("magic", OBJ_VNUM_WOOD_MAGIC), ("oak", OBJ_VNUM_WOOD_OAK)):
        if arg == word and game_utils.number_percent() < chance:
            _act("$n makes some noise and comes up with a large log.", ch, None, None, merc.TO_ROOM)
            ch.send("You search about and find yourself a large log.\n")
            state.improve(ch, "fwood", True, 2)
            _make(vnum, ch)
            return
    ch.send("You search about but fail to find that.\n")


def do_carve(ctx: api.CommandCtx) -> None:
    """KBK morefight.c do_carve 871-977: a ranger carves a staff from a log.
    A failure destroys the wood. (KBK teaches "fwood" by it: as KBK.)"""
    state = _state()
    helpers = _helpers()
    ch = ctx.ch
    argument = ctx.rest
    arg = ctx.word()
    chance = state.skill(ch, "carve")
    if chance == 0 or ch.level < helpers.skill_level(ch, "carve"):
        ch.send("Huh?\n")
        return
    if not arg:
        ch.send("You must carve either a chunk of maple, oak or magic wood.\n")
        return
    chance = min(chance, 90)
    wood = ch.get_item_list(argument, ch.inventory)
    if wood is None:
        ch.send("You aren't carrying that.\n")
        return
    if game_utils.number_percent() > chance:
        ch.send("You fail and destroy the wood!\n")
        wood.extract()  # KBK obj_from_char: the wood is gone
        return
    staffs = {
        "maple": (OBJ_VNUM_WOOD_MAPLE, OBJ_VNUM_RANGER_MAPLE, 6, 9),
        "magic": (OBJ_VNUM_WOOD_MAGIC, OBJ_VNUM_RANGER_MAGIC, 8, 7),
        "oak": (OBJ_VNUM_WOOD_OAK, OBJ_VNUM_RANGER_OAK, 8, 7),
    }
    if arg not in staffs:
        ch.send("You must either choose: oak, maple or magic.\n")
        return
    log, made, number, size = staffs[arg]
    if wood.vnum != log:
        ch.send("You can't carve that!\n")
        return
    _act("$n carves a beautiful staff out of wood.", ch, None, None, merc.TO_ROOM)
    ch.send("You make yourself a beautiful staff out of wood.\n")
    state.improve(ch, "fwood", True, 2)
    staff = object_creator.create_item(instance.item_templates[made], 1)
    staff.level = ch.level
    staff.value[1], staff.value[2] = number, size
    ch.put(staff)
    wood.extract()


def do_dash(ctx: api.CommandCtx) -> None:
    """KBK morefight.c do_dash 979-1043: ``dash <direction> <command>``:
    one moves and at once does the command there."""
    state = _state()
    helpers = _helpers()
    ch = ctx.ch
    argument = ctx.rest
    skill = state.skill(ch, "dash")
    if skill == 0:
        ch.send("Huh?\n")
        return
    if not argument:
        ch.send("Dash where and do what?\n")
        return
    if ch.fighting:
        ch.send("You can't dash while you are fighting!\n")
        return
    command, direction = game_utils.read_word(argument, to_lower=False)  # KBK half_chop
    if not command:
        ch.send("You must specify an action when you dash.\n")
        return
    if not direction:
        ch.send("Dash which direction?\n")
        return
    word = game_utils.read_word(command)[1]
    if any(name.startswith(word) for name in ("dash", "east", "north", "west", "south", "up", "down")):
        ch.send("You can't do that.\n")
        return
    where = next((door for door, name in enumerate(merc.dir_name) if direction.lower() in (name, name[0])), -1)
    if where == -1:
        ch.send("That is not a direction!\n")
        return
    came_from = merc.dir_name[merc.rev_dir[where]]
    pexit = _room(ch).exit[where]
    if pexit is None:
        ch.send("You cannot dash in that direction.\n")
        return
    to_room = instance.rooms.get(pexit.to_room) if pexit.to_room is not None else None
    if game_utils.number_percent() < skill:
        handler_ch.move_char(ch, where, True)
        if ch.in_room is not to_room:
            return
        _act("$n dashes in from the $t!", ch, came_from, None, merc.TO_ROOM)
        ch.interpret(command)
        state.improve(ch, "dash", True, 2)
    else:
        ch.send("You fail to prepare for your dash properly, and manage only to stumble in!\n")
        handler_ch.move_char(ch, where, True)
        _act("$n stumbles in from the $t!", ch, came_from, None, merc.TO_ROOM)
        state.improve(ch, "dash", False, 2)
        helpers.wait_state(ch, merc.PULSE_VIOLENCE * 2)


def do_crossslice(ctx: api.CommandCtx) -> None:
    """KBK morefight.c do_crossslice 1103-1183: two swords cross; two blows,
    and maybe a gaping wound (-3 strength)."""
    fight_k = _fight()
    state = _state()
    helpers = _helpers()
    ch = ctx.ch
    chance = state.skill(ch, "crossslice")
    if chance == 0:
        ch.send("Huh?\n")
        return
    victim = ch.fighting
    if victim is None:
        ch.send("But you aren't fighting anyone!\n")
        return
    wield, dwield = ch.get_eq("main_hand"), state.second_weapon(ch)
    if wield is None or dwield is None or wield.value[0] != "sword" or dwield.value[0] != "sword":
        ch.send("You must be dual wielding swords to cross-slice.\n")
        return
    chance = helpers.c_div(chance, 2)
    chance += helpers.c_div(ch.stat(merc.STAT_STR), 2)
    chance += helpers.c_div(ch.stat(merc.STAT_DEX), 3)
    if ch.is_affected(AffectFlag.HASTE):
        chance += 5
    if wield.vnum == 5704:
        chance += 15
    if dwield.vnum == 5704:
        chance += 5
    chance += ch.level
    chance = max(5, min(chance, 95))
    if game_utils.number_percent() >= chance:
        _act("$n tries to do something fancy with $s swords but fails.", ch, None, None, merc.TO_ROOM)
        ch.send("You mix up your swords and fail to cross them properly.\n")
        helpers.wait_state(ch, 12)
        state.improve(ch, "crossslice", False, 2)
        return
    _act("$n slices $s swords across $N in a smooth scissor motion.", ch, None, victim, merc.TO_NOTVICT)
    _act("You slice your swords across $N in a smooth scissor motion.", ch, None, victim, merc.TO_CHAR)
    _act("$n slices $s swords across you in a smooth scissor motion.", ch, None, victim, merc.TO_VICT)
    for _blow in range(2):
        fight_k.one_hit_new(
            ch, victim, "crossslice", fight_k.HIT_NOSPECIALS, fight_k.HIT_UNBLOCKABLE, fight_k.HIT_NOADD,
            fight_k.HIT_NOMULT, None,
        )
    if not victim.is_affected("crossslice") and game_utils.number_percent() < helpers.c_div(chance, 2):
        _act("A gaping wound is torn across $n's body!", victim, None, None, merc.TO_ROOM)
        _act("A gaping wound is torn across your body!", victim, None, None, merc.TO_CHAR)
        af = handler_game.AFFECT_DATA(
            where=merc.TO_AFFECTS, type="crossslice", duration=2, level=ch.level, modifier=-3, location=merc.APPLY_STR,
        )
        state.affect(af).aftype = state.AFT_SKILL
        state.affect(af).owner_name = state.original_name(ch)
        victim.affect_add(af)
    state.improve(ch, "crossslice", True, 2)
    helpers.wait_state(ch, 24)


# KBK interp.c: name, position, level, show.
api.register("pincer", do_pincer, pos=merc.POS_FIGHTING)
api.register("strip", do_strip, pos=merc.POS_FIGHTING)
api.register("choke", do_choke, pos=merc.POS_FIGHTING)
api.register("overhead", do_overhead, pos=merc.POS_FIGHTING)
api.register("bearcharge", do_bearcharge, pos=merc.POS_FIGHTING)
api.register("whirl", do_whirl, pos=merc.POS_FIGHTING)
api.register("crushing blow", do_crushing_blow, pos=merc.POS_FIGHTING)
api.register("fwood", do_findwood, pos=merc.POS_STANDING)
api.register("carve", do_carve, pos=merc.POS_STANDING)
api.register("dash", do_dash, pos=merc.POS_STANDING)
api.register("crossslice", do_crossslice, pos=merc.POS_FIGHTING)
