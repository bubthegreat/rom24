"""KBK's fight skills of fight.c 6211-7344 (part B of skills_fight): circle,
lunge, bandage, herb, cleave, deathstrike, crush, tail and spellbane. The
spells of that stretch (evil eye, power word kill) are in
spells/skills_fight_spells.py."""

from __future__ import annotations

from typing import TYPE_CHECKING, cast

from rom24 import api, fight, game_utils, handler_game, handler_magic, instance, merc, state_checks
from rom24.flags import AffectFlag, OffFlag

if TYPE_CHECKING:
    from rom24.handler_pc import Pc
    from rom24.handler_room import Room
    from rom24.living import Living

# KBK const.c str_app 717-747: the todam of each strength, 0 to 25.
STR_TODAM = [-4, -4, -2, -1, -1, -1, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 2, 3, 3, 4, 5, 6, 6, 7, 8, 9]
# KBK act_move.c isInWilderness 3463-3470: the sectors where herbs grow.
WILDERNESS = (merc.SECT_FIELD, merc.SECT_FOREST, merc.SECT_HILLS, merc.SECT_MOUNTAIN, merc.SECT_DESERT)


def _learned(ch: Living, name: str) -> int:
    """KBK ch->pcdata->learned[sn]: what a player has learned; a mob, 0 (KBK
    would read a mob's missing pcdata)."""
    return cast("Pc", ch).learned.get(name, 0) if ch.is_pc else 0


def _imp(ch: Living) -> bool:
    """KBK extra.c IS_IMP 52-57."""
    return ch.trust == merc.MAX_LEVEL


def _victim_here(ch: Living, arg: str) -> Living | None:
    """KBK get_char_room: no word finds no one."""
    return ch.get_char_room(arg) if arg else None


def raw_kill(ch: Living, victim: Living) -> None:
    """KBK fight.c raw_kill 4362: ``victim`` dies at once by ``ch``'s deed,
    with no experience given (KBK gives it in damage, not here). KBK's
    raw_kill_new when the pack has it (lib/fight.py raw_kill); until then the
    engine's death: the death's hooks (ghosts), then the corpse."""
    lib = api.pack_module("kbk/lib/fight.py")
    kbk_kill = getattr(lib, "raw_kill", None)
    if kbk_kill is not None:
        kbk_kill(ch, victim)
        return
    if fight.is_saved(victim, ch):
        return
    api.hooks.character_died(victim, ch)
    if victim.in_room is not None:
        fight.raw_kill(victim)


def check_chargeset(ch: Living, victim: Living) -> bool:
    """KBK extra.c check_chargeset 3628-3666: ``victim`` stops a charge on the
    tip of its polearm. KBK reads the level of the skill for ``ch``'s class:
    as KBK."""
    fight_lib = api.pack_module("kbk/lib/fight.py")
    state = api.pack_module("kbk/lib/state.py")
    helpers = api.pack_module("kbk/lib/skills_fight_helpers.py")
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
            handler_game.act("$n's attack is suddenly halted by the tip of $p!", ch, weapon, victim, merc.TO_VICT)
            handler_game.act("Your attack is suddenly halted by the tip of $p!", ch, weapon, victim, merc.TO_CHAR)
            handler_game.act("$n's attack is suddenly halted by the tip of $p!", ch, weapon, victim, merc.TO_NOTVICT)
            state.improve(victim, "charge set", True, 1)
            fight_lib.one_hit_new(
                victim, ch, "charge set", fight_lib.HIT_NOSPECIALS, fight_lib.HIT_UNBLOCKABLE, fight_lib.HIT_NOADD, 350, None
            )
            return True
        handler_game.act("Your $p fails to stop $n.", ch, weapon, victim, merc.TO_VICT)
        state.improve(victim, "charge set", False, 2)
    return False


# --- circle ---------------------------------------------------------------------------------


def do_circle_stab(ctx: api.CommandCtx) -> None:
    """KBK fight.c do_circle_stab 6211-6329: a thief circles the one it
    fights and stabs it with a dagger. KBK's multipliers are C's int
    fractions (3 / 2 is 1)."""
    fight_lib = api.pack_module("kbk/lib/fight.py")
    state = api.pack_module("kbk/lib/state.py")
    helpers = api.pack_module("kbk/lib/skills_fight_helpers.py")
    ch = ctx.ch
    arg = ctx.word()
    chance = state.skill(ch, "circle stab")
    if chance == 0 or ch.is_npc() or ch.level < helpers.skill_level(ch, "circle stab"):
        ch.send("Circling? What's that?\n")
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
    if ch.fighting is None:
        ch.send("You can't circle someone like that.\n")
        return
    for number in list(cast("Room", ch.in_room).people):  # Room: one who fights is somewhere
        other = instance.characters.get(number)
        if other is not None and other.fighting is ch:
            ch.send("Not while you're defending yourself!\n")
            return
    if victim is ch:
        ch.send("huh?\n")
        return
    obj = ch.get_eq("main_hand")
    if obj is None or obj.value[0] != "dagger":
        obj = state.second_weapon(ch)
    if obj is None or obj.value[0] != "dagger":
        ch.send("You must wield a dagger to circle stab.\n")
        return
    levels = helpers.drain(ch) + ch.level
    chance += levels - victim.level - helpers.drain(victim)
    chance = max(5, min(chance, 95))
    helpers.wait_state(ch, ctx.skill_beats("circle stab"))
    if game_utils.number_percent() < chance:
        handler_game.act("You circle around $N to land a critical strike.", ch, None, victim, merc.TO_CHAR)
        handler_game.act("$n cirlces around you to land a critical strike.", ch, None, victim, merc.TO_VICT)
        handler_game.act("$n circles $N to land a critical strike.", ch, None, victim, merc.TO_NOTVICT)
        state.improve(ch, "circle stab", True, 1)
        dam = game_utils.dice(cast("int", obj.value[1]), cast("int", obj.value[2])) + 40
        # KBK: *= 1, 3 / 2, 2, 7 / 3, 5 / 2, 7 / 2, 10 / 3, in ints.
        dam *= 1 if levels <= 20 else 2 if levels < 40 else 3
        fight_lib.damage(ch, victim, dam, "circle stab", helpers.attack_damage(cast("int", obj.value[3])), True)
    else:
        state.improve(ch, "circle stab", False, 1)
        fight_lib.damage(ch, victim, 0, "circle stab", merc.DAM_NONE, True)


api.register("circle", do_circle_stab, pos=merc.POS_FIGHTING, show=1)


# --- lunge ------------------------------------------------------------------------------------


def do_lunge(ctx: api.CommandCtx) -> None:
    """KBK fight.c do_lunge 6472-6575: a quick lunge with a sword, a spear or
    a polearm. KBK's enhanced damage adds dam * (60..100 / 100), in ints:
    only a roll of 100 adds anything."""
    fight_lib = api.pack_module("kbk/lib/fight.py")
    state = api.pack_module("kbk/lib/state.py")
    helpers = api.pack_module("kbk/lib/skills_fight_helpers.py")
    ch = ctx.ch
    arg = ctx.word()
    dam = 0
    chance = state.skill(ch, "lunge")
    if chance == 0 or ch.level < helpers.skill_level(ch, "lunge"):
        ch.send("Lunging? What's that?\n")
        return
    victim = helpers.victim_of(ch, arg)
    if victim is None:
        return
    if victim is ch:
        ch.send("You can't lunge at yourself!\n")
        return
    wield = ch.get_eq("main_hand")
    if wield is None or wield.value[0] not in ("sword", "spear", "polearm"):
        ch.send("You must be wielding a sword, spear or polearm to lunge.\n")
        return
    if fight.is_safe(ch, victim):
        return
    if check_chargeset(ch, victim):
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
        chance = 20  # as KBK: set, not lowered
    levels = helpers.drain(ch) + ch.level
    chance += levels - victim.level - helpers.drain(victim)
    handler_game.act("$n attempts to impale $N with a quick lunge!", ch, None, victim, merc.TO_NOTVICT)
    handler_game.act("You attempt to impale $N with a quick lunge!", ch, None, victim, merc.TO_CHAR)
    handler_game.act("$n attempts to impale you with a quick lunge!", ch, None, victim, merc.TO_VICT)
    if game_utils.number_percent() < chance:
        state.improve(ch, "lunge", True, 1)
        helpers.wait_state(ch, ctx.skill_beats("lunge"))
        low, high = cast("int", wield.value[1]), cast("int", wield.value[2])
        dam = game_utils.dice(low, high) if wield.new_format else game_utils.number_range(low, high)
        if state.skill(ch, "enhanced damage") > 0 and game_utils.number_percent() <= state.skill(ch, "enhanced damage"):
            state.improve(ch, "enhanced damage", True, 1)
            share = helpers.c_div(game_utils.number_range(60, 100), 100)
            dam += helpers.c_div(dam * share * _learned(ch, "enhanced damage"), 100)
        dam += state.damroll(ch)
        dam *= _learned(ch, "lunge")
        dam = helpers.c_div(dam, 100)
        multiplier = game_utils.number_range(helpers.c_div(levels, 8), helpers.c_div(levels, 4))
        multiplier = helpers.c_div(multiplier, 10) + 1  # KBK: += 6 / 4
        dam *= multiplier
        dam = max(dam, 1)
        fight_lib.damage(ch, victim, dam, "lunge", merc.DAM_PIERCE, True)
    else:
        fight_lib.damage(ch, victim, dam, "lunge", merc.DAM_PIERCE, True)
        state.improve(ch, "lunge", False, 1)
        helpers.wait_state(ch, ctx.skill_beats("lunge"))


api.register("lunge", do_lunge, pos=merc.POS_FIGHTING, show=1)


# --- bandage, herb ------------------------------------------------------------------------------


def _aid_affect(name: str, duration: int, level: int, aftype: int, message: str) -> handler_game.AFFECT_DATA:
    """The timer that bandage and herb leave on the one who used them."""
    state = api.pack_module("kbk/lib/state.py")
    af = handler_game.AFFECT_DATA(where=merc.TO_AFFECTS, type=name, level=level, duration=duration)
    state.affect(af).aftype = aftype
    state.affect(af).affect_list_msg = message
    return af


def do_bandage(ctx: api.CommandCtx) -> None:
    """KBK fight.c do_bandage 6577-6690: a rager's battle dressing heals,
    and may cure plague, blindness, poison and poison dust."""
    state = api.pack_module("kbk/lib/state.py")
    helpers = api.pack_module("kbk/lib/skills_fight_helpers.py")
    ch = ctx.ch
    arg = ctx.word()
    if state.skill(ch, "bandage") == 0 or ch.level < helpers.skill_level(ch, "bandage"):
        ch.send("Huh?\n")
        return
    if state.cabal_down(ch, "rager", True):
        return
    if ch.is_affected("bandage"):
        ch.send("You can't apply more aid yet.\n")
        return
    if ch.mana < 50:
        ch.send("You don't have the mana.\n")
        return
    if not arg:
        victim: Living | None = ch
    else:
        victim = ch.get_char_room(arg)
        if victim is None:
            ch.send("They aren't here.\n")
            return
    assert victim is not None
    if game_utils.number_percent() > _learned(ch, "bandage"):
        handler_game.act("You fail to apply battle dressing to $N's wounds.", ch, None, victim, merc.TO_CHAR)
        handler_game.act("$n fumbles with $s bandages but fails to use them effectively.", ch, None, None, merc.TO_ROOM)
        ch.mana -= 35
        state.improve(ch, "bandage", False, 3)
        return
    ch.mana -= 50
    if victim is not ch:
        handler_game.act("$n applies bandages to $N's battle wounds.", ch, None, victim, merc.TO_NOTVICT)
        handler_game.act("You apply bandages to $N's battle wounds.", ch, None, victim, merc.TO_CHAR)
        handler_game.act("$n applies bandages to your battle wounds.", ch, None, victim, merc.TO_VICT)
    else:
        handler_game.act("$n applies bandages to $mself.", ch, None, None, merc.TO_ROOM)
        ch.send("You apply battle dressing to yourself.\n")
    victim.send("You feel better.\n")
    victim.hit = min(victim.hit + 9 * ch.level, victim.max_hit)
    if game_utils.number_percent() < 60 and victim.is_affected(AffectFlag.PLAGUE):
        victim.affect_strip("plague")
        handler_game.act("The sores on $n's body vanish.\n", victim, None, None, merc.TO_ROOM)
        victim.send("The sores on your body vanish.\n")
    if game_utils.number_percent() < 60 and victim.is_affected("blindness"):
        victim.affect_strip("blindness")
        victim.send("Your vision returns!\n")
    if game_utils.number_percent() < 60:
        if victim.is_affected("poison"):
            victim.affect_strip("poison")
            victim.send("A warm feeling goes through your body.\n")
            handler_game.act("$n looks better.", victim, None, None, merc.TO_ROOM)
        if victim.is_affected("poisondust"):
            victim.affect_strip("poisondust")
            victim.send("The dust in your eyes is cleaned out.\n")
            handler_game.act("The dust in $n's eyes looks cleaned out.", victim, None, None, merc.TO_ROOM)
    state.improve(ch, "bandage", True, 3)
    ch.affect_add(_aid_affect("bandage", game_utils.number_range(5, 8), ch.level, state.AFT_POWER, "unable to bandage"))


api.register("bandage", do_bandage, pos=merc.POS_RESTING, show=1)


def do_herb(ctx: api.CommandCtx) -> None:
    """KBK fight.c do_herb 6693-6772: herbs found in the wild heal, and may
    cure the plague."""
    state = api.pack_module("kbk/lib/state.py")
    helpers = api.pack_module("kbk/lib/skills_fight_helpers.py")
    ch = ctx.ch
    arg = ctx.word()
    if state.skill(ch, "herb") == 0 or ch.level < helpers.skill_level(ch, "herb"):
        ch.send("Huh?\n")
        return
    if ch.is_affected("herb"):
        ch.send("You can't find any more herbs.\n")
        return
    if cast("Room", ch.in_room).sector_type not in WILDERNESS:  # Room: one who acts is somewhere
        ch.send("You can't find any herbs here.\n")
        return
    if not arg:
        victim: Living | None = ch
    else:
        victim = ch.get_char_room(arg)
        if victim is None:
            ch.send("They aren't here.\n")
            return
    assert victim is not None
    if game_utils.number_percent() > _learned(ch, "herb"):
        ch.send("You search for herbs but fail to find any.\n")
        handler_game.act("$n looks about in the bushes but finds nothing.", ch, None, None, merc.TO_ROOM)
        state.improve(ch, "herb", False, 4)
        return
    if victim is not ch:
        handler_game.act("$n applies herbs to $N.", ch, None, victim, merc.TO_NOTVICT)
        handler_game.act("You apply herbs to $N.", ch, None, victim, merc.TO_CHAR)
        handler_game.act("$n applies herbs to you.", ch, None, victim, merc.TO_VICT)
    else:
        handler_game.act("$n applies herbs to $mself.", ch, None, None, merc.TO_ROOM)
        ch.send("You find herbs and apply them to yourself.\n")
    victim.send("You feel better.\n")
    if victim.is_affected(AffectFlag.PLAGUE) and game_utils.number_percent() > 30:
        victim.affect_strip("plague")
        handler_game.act("The sores on $n's body vanish.\n", victim, None, None, merc.TO_ROOM)
        victim.send("The sores on your body vanish.\n")
    state.improve(ch, "herb", True, 4)
    levels = ch.level + helpers.drain(ch)
    victim.hit = min(victim.hit + 4 * levels, victim.max_hit)
    ch.affect_add(_aid_affect("herb", 4, levels, state.AFT_SKILL, "unable to search for herbs"))


api.register("herb", do_herb, pos=merc.POS_STANDING, show=1)


# --- cleave, deathstrike --------------------------------------------------------------------------


def do_cleave(ctx: api.CommandCtx) -> None:
    """KBK fight.c do_cleave 6774-6907: a brutal swing that may cut an
    unhurt foe in half. KBK compares (ch's levels - victim's drain + victim's
    level) with 0: as KBK."""
    fight_lib = api.pack_module("kbk/lib/fight.py")
    state = api.pack_module("kbk/lib/state.py")
    helpers = api.pack_module("kbk/lib/skills_fight_helpers.py")
    ch = ctx.ch
    chance = state.skill(ch, "cleave")
    if chance == 0 or ch.level < helpers.skill_level(ch, "cleave"):
        ch.send("You don't know how to cleave.\n")
        return
    arg = ctx.word()
    weapon = ch.get_eq("main_hand")
    if weapon is None or weapon.value[0] not in ("sword", "axe"):
        ch.send("You need to wield a sword or axe to cleave.\n")
        return
    victim = _victim_here(ch, arg)
    if victim is None:
        ch.send("They aren't here.\n")
        return
    if victim is ch:
        ch.send("You can't do such a thing.\n")
        return
    if victim.fighting is not None:
        ch.send("They are moving too much to cleave.\n")
        return
    if victim.hit < helpers.c_div(victim.max_hit * 9, 10):
        ch.send("They are too hurt and watchful to cleave right now...\n")
        return
    if fight.is_safe(ch, victim):
        return
    if check_chargeset(ch, victim):
        return
    mine, theirs = helpers.drain(ch) + ch.level, helpers.drain(victim)
    chance = helpers.c_div(chance, 5)
    if mine - theirs + victim.level < 0:
        chance -= (mine - theirs - victim.level) * 3
    else:
        chance += mine - victim.level - theirs
    chance += helpers.c_div(ch.stat(merc.STAT_STR), 2)
    chance -= helpers.c_div(victim.stat(merc.STAT_DEX), 3)
    chance -= helpers.c_div(victim.stat(merc.STAT_STR), 4)
    chance -= helpers.c_div(victim.stat(merc.STAT_CON), 4)
    dam_type = helpers.attack_damage(cast("int", weapon.value[3]))
    if not victim.can_see(ch):
        chance += 5
    chance -= game_utils.dice(2, 6)
    chance = max(2, min(chance, 10))
    if state_checks.IS_IMMORTAL(victim) or state.cabal_outer_guard(victim):
        chance = 0
    if game_utils.number_percent() < 50:
        buf = "Die, %s you butchering fool!" % state_checks.PERS(ch, victim)
    else:
        buf = "Help! %s just tried to cleave me in half!" % state_checks.PERS(ch, victim)
    sn = ch.get_weapon_sn()
    skill = ch.get_weapon_skill(sn) + _learned(ch, "cleave") + 10
    skill = max(0, min(helpers.c_div(skill, 2), 100))
    if _imp(ch):
        chance += 100
    handler_game.act("You make a brutal swing at $N in an attempt to cleave them in half.", ch, None, victim, merc.TO_CHAR)
    handler_game.act("$n attempts to cleave you in half with a brutal slice.", ch, None, victim, merc.TO_VICT)
    handler_game.act("$n makes an attempt to cleave $N in half.", ch, None, victim, merc.TO_NOTVICT)
    if _imp(victim):
        handler_game.act(
            "You make a brutal swing at $N in an attempt to cleave them in half, but miss and chop your own head off.",
            ch, None, victim, merc.TO_CHAR,
        )
        handler_game.act(
            "$n attempts to cleave you in half with a brutal slice, but misses and chops thier own head off.",
            ch, None, victim, merc.TO_VICT,
        )
        handler_game.act(
            "$n makes an attempt to cleave $N in half but misses and chops their own head off!", ch, None, victim, merc.TO_NOTVICT
        )
        raw_kill(victim, ch)
        return
    if victim.is_npc():
        state.char(victim).last_fought = ch.instance_id
    if game_utils.number_percent() > chance:
        state.improve(ch, "cleave", False, 5)
        low, high = cast("int", weapon.value[1]), cast("int", weapon.value[2])
        if weapon.new_format:
            dam = helpers.c_div(game_utils.dice(low, high) * skill, 100)
        else:
            dam = game_utils.number_range(helpers.c_div(low * skill, 100), helpers.c_div(high * skill, 100))
        dam *= game_utils.number_range(helpers.c_div(mine, 10), helpers.c_div(mine, 7))
        fight_lib.damage(ch, victim, dam, "cleave", dam_type, True)
        if victim.is_pc and ch.is_pc and victim.hit > 1:
            helpers.myell(victim, buf)
        helpers.wait_state(ch, merc.PULSE_VIOLENCE * 3)
        helpers.wait_state(victim, merc.PULSE_VIOLENCE * 2)
        return
    handler_game.act("Your cleave slices $S body in half with a clean cut!", ch, None, victim, merc.TO_CHAR)
    handler_game.act("$n cleaves you in half, tearing your body into two bloody bits!", ch, None, victim, merc.TO_VICT)
    handler_game.act("$n cleaves $N into to bits of bloody flesh!", ch, None, victim, merc.TO_NOTVICT)
    state.improve(ch, "cleave", True, 5)
    raw_kill(ch, victim)


api.register("cleave", do_cleave, pos=merc.POS_STANDING, show=1)


def do_deathstrike(ctx: api.CommandCtx) -> None:
    """KBK fight.c do_deathstrike 6910-7008: a strike at an unhurt foe's
    skull that may kill it outright."""
    fight_lib = api.pack_module("kbk/lib/fight.py")
    state = api.pack_module("kbk/lib/state.py")
    helpers = api.pack_module("kbk/lib/skills_fight_helpers.py")
    ch = ctx.ch
    arg = ctx.word()
    if ch.is_npc():
        return
    if state.skill(ch, "deathstrike") == 0 or ch.level < helpers.skill_level(ch, "deathstrike"):
        ch.send("Huh?\n")
        return
    if ch.is_affected("deathstrike"):
        ch.send("You can't build up the intensity to deathstrike yet.\n")
        return
    if not arg:
        ch.send("Attempt to destroy who's skull?\n")
        return
    victim = ch.get_char_room(arg)
    if victim is None:
        ch.send("They aren't here.\n")
        return
    if victim is ch:
        ch.send("You can't do that.\n")
        return
    if victim.fighting is not None or victim.position == merc.POS_FIGHTING:
        ch.send("They are moving around too much to get in close for the kill.\n")
        return
    if fight.is_safe(ch, victim):
        return
    if victim.hit < victim.max_hit:
        ch.send("They have too much blood on them right now to locate their strike point.\n")
        return
    chance = helpers.c_div(state.skill(ch, "deathstrike"), 2)
    chance += ch.level
    chance -= helpers.c_div(victim.level * 3, 2)
    chance -= game_utils.number_range(0, 15)
    if not victim.can_see(ch):
        chance += 10
    if victim.position == merc.POS_FIGHTING:
        chance -= 25
    elif victim.position == merc.POS_SLEEPING:
        chance += 10
    else:
        chance -= 10
    chance = helpers.c_div(chance, 2)
    chance = max(2, min(chance, 90))
    handler_game.act("$n strikes out at $N with deadly intensity.", ch, None, victim, merc.TO_NOTVICT)
    handler_game.act("You strike out at $N with deadly intensity.", ch, None, victim, merc.TO_CHAR)
    handler_game.act("$n strikes at you with deadly intensity.", ch, None, victim, merc.TO_VICT)
    if game_utils.number_percent() < chance:
        victim.send("With agonising pain your skull is smashed by the blow!\n")
        handler_game.act("Your blow shatters $N's skull into bloody fragments!", ch, None, victim, merc.TO_CHAR)
        handler_game.act("$N's skull is shattered into bits of mangled flesh and bone by $n's strike!", ch, None, victim, merc.TO_NOTVICT)
        raw_kill(ch, victim)
        state.improve(ch, "deathstrike", True, 3)
        return
    victim.send("You feel a sharp pain searing your skull!\n")
    handler_game.act("Your deathstrike smashes $N's skull but fails to kill.", ch, None, victim, merc.TO_CHAR)
    dam = ch.level * 2 + game_utils.dice(ch.level, 4)
    fight_lib.damage(ch, victim, dam, "deathstrike", merc.DAM_PIERCE, True)
    state.improve(ch, "deathstrike", False, 3)
    if victim.is_pc and victim.hit > 1:
        helpers.myell(victim, "Help! %s just tried to kill me!" % state_checks.PERS(ch, victim))
    fight_lib.multi_hit(victim, ch, merc.TYPE_UNDEFINED)


api.register("deathstrike", do_deathstrike, pos=merc.POS_STANDING, show=1)


# --- crush, tail ----------------------------------------------------------------------------------


def do_crush(ctx: api.CommandCtx) -> None:
    """KBK fight.c do_crush 7011-7100: a body crush that slams the foe to
    the ground. A mob crushes whatever its skill (KBK tests a player only)."""
    fight_lib = api.pack_module("kbk/lib/fight.py")
    state = api.pack_module("kbk/lib/state.py")
    helpers = api.pack_module("kbk/lib/skills_fight_helpers.py")
    ch = ctx.ch
    if ch.is_npc() and ch.is_affected(AffectFlag.CHARM):
        return
    chance = state.skill(ch, "crush")
    if (chance == 0 or ch.level < helpers.skill_level(ch, "crush")) and ch.is_pc:
        ch.send("Crushing, how do you do that again?\n")
        return
    victim = ch.fighting
    if victim is None:
        ch.send("You aren't fighting anyone.\n")
        return
    if victim.is_affected("protective shield") or victim.is_affected("wraithform"):
        handler_game.act("$N's crush attempt seems to slide around you.", victim, None, ch, merc.TO_CHAR)
        handler_game.act("$N's crush attempt seems to slide around $n.", victim, None, ch, merc.TO_NOTVICT)
        handler_game.act("Your crush attempt seems to slide around $n.", victim, None, ch, merc.TO_VICT)
        helpers.wait_state(ch, merc.PULSE_VIOLENCE * 2)
        return
    chance -= helpers.c_div(chance, 4)
    levels = helpers.drain(ch) + ch.level
    chance += (levels - helpers.drain(victim) - victim.level) * 2
    chance += ch.stat(merc.STAT_STR)
    chance -= helpers.c_div(victim.stat(merc.STAT_DEX), 3)
    chance -= helpers.c_div(victim.stat(merc.STAT_STR), 2)
    if ch.size < victim.size:
        chance += (ch.size - victim.size) * 25
    else:
        chance += (ch.size - victim.size) * 10
    if game_utils.number_percent() < chance:
        if helpers.check_roll(ch, victim, "crush"):
            state.improve(ch, "crush", True, 2)
            handler_game.act("$N rolls free of $n's crush.", ch, None, victim, merc.TO_NOTVICT)
            handler_game.act("You roll out of $n's crush attempt.", ch, None, victim, merc.TO_VICT)
            handler_game.act("$N rolls free of your crush attempt.", ch, None, victim, merc.TO_CHAR)
            return
        handler_game.act("$n grabs you and slams you to the ground with bone crushing force!", ch, None, victim, merc.TO_VICT)
        handler_game.act("You grab $N and slam $M to the ground with bone crushing force!", ch, None, victim, merc.TO_CHAR)
        handler_game.act("$n slams $N to the ground with bone crushing force!", ch, None, victim, merc.TO_NOTVICT)
        state.improve(ch, "crush", True, 4)
        dam = next((dam for most, dam in ((20, 20), (25, 30), (30, 40), (35, 50), (40, 60)) if levels < most), 70)
        dam += STR_TODAM[ch.stat(merc.STAT_STR)]
        helpers.wait_state(victim, 2 * merc.PULSE_VIOLENCE)
        helpers.wait_state(ch, 2 * merc.PULSE_VIOLENCE)
        fight_lib.damage(ch, victim, dam, "crush", merc.DAM_BASH, True)
        victim.position = merc.POS_RESTING
        if ch.fighting is victim:
            helpers.check_ground_control(ch, victim, chance, dam)
        return
    handler_game.act("Your crush attempt misses $N.", ch, None, victim, merc.TO_CHAR)
    handler_game.act("$n lashes out wildly with $s arms but misses.", ch, None, None, merc.TO_ROOM)
    helpers.wait_state(ch, 2 * merc.PULSE_VIOLENCE)
    state.improve(ch, "crush", False, 3)


api.register("crush", do_crush, pos=merc.POS_FIGHTING, show=1)


def do_tail(ctx: api.CommandCtx) -> None:
    """KBK fight.c do_tail 7216-7277: a lash of the tail that may knock the
    foe down."""
    fight_lib = api.pack_module("kbk/lib/fight.py")
    state = api.pack_module("kbk/lib/state.py")
    helpers = api.pack_module("kbk/lib/skills_fight_helpers.py")
    ch = ctx.ch
    arg = ctx.word()
    if ch.is_npc() and ch.is_affected(AffectFlag.CHARM):
        return
    chance = state.skill(ch, "tail")
    if (
        chance == 0
        or (ch.is_npc() and not helpers.off(ch, OffFlag.TAIL))
        or (ch.is_pc and ch.level < helpers.skill_level(ch, "tail"))
    ):
        ch.send("You don't have a tail to strike with like that.\n")
        return
    victim = helpers.victim_of(ch, arg)
    if victim is None:
        return
    chance = max(5, min(chance, 90))
    chance += ch.level - victim.level
    chance -= victim.stat(merc.STAT_DEX)
    chance += helpers.c_div(ch.stat(merc.STAT_DEX), 3)
    chance += helpers.c_div(ch.stat(merc.STAT_STR), 3)
    handler_game.act("$n violently lashes out with $s tail.", ch, None, None, merc.TO_ROOM)
    ch.send("You violently lash out with your tail!\n")
    if game_utils.number_percent() > chance:
        fight_lib.damage(ch, victim, 0, "tail", merc.DAM_BASH, True)
        return
    dam = game_utils.dice(ch.level, 3)
    knock = ch.level + 15
    fight_lib.damage(ch, victim, dam, "tail", merc.DAM_BASH, True)
    if game_utils.number_percent() < knock:
        handler_game.act("$n is sent crashing to the ground by the force of the blow!", victim, None, None, merc.TO_ROOM)
        victim.send("The tail strike sends you crashing to the ground!\n")
        helpers.wait_state(victim, helpers.c_div(3 * merc.PULSE_VIOLENCE, 2))
    helpers.wait_state(ch, 2 * merc.PULSE_VIOLENCE)


api.register("tail", do_tail, pos=merc.POS_FIGHTING, show=0)


# --- spellbane -------------------------------------------------------------------------------------


def do_spellbane(ctx: api.CommandCtx) -> None:
    """KBK fight.c do_spellbane 7280-7342: a rager's hatred of magic: better
    saves, and a chance to turn spells back (lib/fight.py spellbaned). It
    may burn away an undead drain."""
    state = api.pack_module("kbk/lib/state.py")
    helpers = api.pack_module("kbk/lib/skills_fight_helpers.py")
    ch = ctx.ch
    if state.skill(ch, "spellbane") < 10 or ch.level < helpers.skill_level(ch, "spellbane"):
        ch.send("Huh?\n")
        return
    if ch.is_affected("spellbane"):
        ch.send("You are already turning spells.\n")
        return
    if ch.mana < 50:
        ch.send("You don't have the mana.\n")
        return
    if game_utils.number_percent() > state.skill(ch, "spellbane"):
        ch.send("You think of your hatred of magic but can not sustain it.\n")
        handler_game.act("$n makes some angry gestures and goes red in the face, but nothing happens.", ch, None, None, merc.TO_ROOM)
        ch.mana -= 25
        state.improve(ch, "spellbane", False, 1)
        return
    levels = ch.level + helpers.drain(ch)
    af = handler_game.AFFECT_DATA(
        where=merc.TO_AFFECTS, type="spellbane", level=levels, duration=5 + helpers.c_div(levels, 5),
        location=merc.APPLY_SAVES, modifier=-5 - helpers.c_div(ch.level, 4),
    )
    state.affect(af).aftype = state.AFT_POWER
    ch.affect_add(af)
    state.affect(af).affect_list_msg = "grants a chance to reprise against magic"
    af.location, af.modifier = merc.APPLY_NONE, 0
    ch.affect_add(af)
    handler_game.act("$n fills the air with $s hatred of magic.", ch, None, None, merc.TO_ROOM)
    ch.send("You surround yourself with your hatred of magic.\n")
    if ch.is_affected("undead drain") and handler_magic.saves_spell(50, ch, merc.DAM_OTHER):
        ch.send("Your spellbane burns away the negative draining magic of the undead.\n")
        ch.affect_strip("undead drain")
    state.improve(ch, "spellbane", True, 1)
    ch.mana -= 50


api.register("spellbane", do_spellbane, pos=merc.POS_FIGHTING, show=0)
