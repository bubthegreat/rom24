"""The fight skills of KBK's extra.c: gouge, stab, weaponbreaker, siton,
drum, flurry, decapitate, sbash, shieldbash, knife, preparation, bobbit,
boneshatter, stun and headclap.

KBK's blows and damage are the pack's (lib/fight.py), its yells for help
and is_wielded are lib/extra_helpers.py. A weapon's kind is its value[0]
("dagger"); KBK's second weapon (WEAR_DUAL_WIELD) is state.second_weapon."""

from __future__ import annotations

from typing import TYPE_CHECKING, cast

from rom24 import api, fight, game_utils, handler_game, merc, state_checks
from rom24.flags import AffectFlag, ExtraFlag, OffFlag

if TYPE_CHECKING:
    import types

    from rom24.handler_item import Items
    from rom24.handler_npc import Npc
    from rom24.handler_room import Room
    from rom24.living import Living

# KBK extra.c 3034: sbash's chance starts at skill_lookup("shieldbash"), the
# row's number in KBK's skill_table (const.c), not at a skill.
SHIELDBASH_ROW = 418


def _kbk() -> tuple[types.ModuleType, types.ModuleType, types.ModuleType]:
    """KBK's state, combat and extra.c helpers (lib/)."""
    return (
        api.pack_module("kbk/lib/state.py"),
        api.pack_module("kbk/lib/fight.py"),
        api.pack_module("kbk/lib/extra_helpers.py"),
    )


def _fast(ch: Living) -> bool:
    """KBK IS_SET(ch->off_flags, OFF_FAST): a player has no off_flags."""
    return bool(ch.is_npc() and cast("Npc", ch).off_flags & OffFlag.FAST)


# --- daggers ----------------------------------------------------------------------------


@api.command("gouge", pos=merc.POS_FIGHTING)
def do_gouge(ctx: api.CommandCtx) -> None:
    """KBK extra.c 59-149."""
    handler = api.pack_module("kbk/lib/sys_handler.py")
    state, kfight, _helpers = _kbk()
    ch = ctx.ch
    chance = state.skill(ch, "gouge")
    if chance == 0:
        ch.send("Huh?\n")
        return
    victim = ch.fighting
    if victim is None:
        ch.send("But you aren't fighting anyone!\n")
        return
    if ch.is_affected(AffectFlag.BLIND):
        ch.send("You can't see their eyes to gouge them!\n")
        return
    if victim.race.name == "lich":
        ch.send("They have no eyes to gouge.\n")
        return
    if victim.is_affected(AffectFlag.BLIND):
        ch.send("They're already blind.\n")
        return
    if victim is ch:
        ch.send("Huh?\n")
        return
    obj = ch.get_eq("main_hand")
    if obj is None or obj.value[0] != "dagger":
        ch.send("You must be wielding a dagger in your main hand to gouge with.\n")
        return
    state_checks.WAIT_STATE(ch, state.beats("gouge"))
    chance += (ch.stat(merc.STAT_DEX) - victim.stat(merc.STAT_DEX)) * 2
    chance += game_utils.c_div(state.hitroll(ch) - state.hitroll(victim), 2)
    if game_utils.number_percent() < chance - 30:
        handler_game.act("You attempt to gouge at $N's eye.", ch, None, victim, merc.TO_CHAR)
        handler_game.act("$n attempts to gouge at your eye.", ch, None, victim, merc.TO_VICT)
        handler_game.act("$n attempts to gouge at $N's eye.", ch, None, victim, merc.TO_NOTVICT)
        handler_game.act("$N appears to be blinded.", ch, None, victim, merc.TO_CHAR)
        handler_game.act("You are blinded.", ch, None, victim, merc.TO_VICT)
        handler_game.act("$N appears to be blinded.", ch, None, victim, merc.TO_NOTVICT)
        victim.affect_add(
            handler.init_affect(
                "gouge",
                ch.level,
                2,
                location=merc.APPLY_HITROLL,
                modifier=-10,
                bitvector=AffectFlag.BLIND,
                aftype=state.AFT_SKILL,
            )
        )
        damage_mult = 110 if state.weapon_stat(obj, "sharp") else 100
        state.improve(ch, "gouge", True, 1)
        kfight.one_hit_new(
            ch, victim, "gouge", kfight.HIT_NOSPECIALS, kfight.HIT_UNBLOCKABLE, kfight.HIT_NOADD, damage_mult, None
        )
        state_checks.WAIT_STATE(ch, merc.PULSE_VIOLENCE)
    else:
        state.improve(ch, "gouge", False, 1)
        kfight.damage(ch, victim, 0, "gouge", merc.DAM_NONE, True)


@api.command("stab", pos=merc.POS_FIGHTING)
def do_stab(ctx: api.CommandCtx) -> None:
    """KBK extra.c 151-214."""
    state, kfight, _helpers = _kbk()
    ch = ctx.ch
    chance = state.skill(ch, "stab")
    if chance == 0:
        ch.send("Huh?\n")
        return
    victim = ch.fighting
    if victim is None:
        ch.send("You must be fighting someone to stab.\n")
        return
    if victim is ch:
        ch.send("That's stupid!\n")
        return
    obj = ch.get_eq("main_hand")
    if obj is None or obj.value[0] != "dagger":
        ch.send("You must be wielding a dagger in your main hand to stab someone.\n")
        return
    chance += (ch.stat(merc.STAT_DEX) - victim.stat(merc.STAT_DEX)) * 3
    if ch.is_affected(AffectFlag.BLIND):
        chance = game_utils.c_div(chance, 2)
    if victim.is_affected(AffectFlag.BLIND):
        chance += 20
    chance = max(15, min(chance, 90))
    state_checks.WAIT_STATE(ch, state.beats("stab"))
    if game_utils.number_percent() < chance:
        handler_game.act("You unleash with a viscious stab on $N.", ch, None, victim, merc.TO_CHAR)
        handler_game.act("$n unleashes with a viscious stab.", ch, None, victim, merc.TO_VICT)
        handler_game.act("$n unleashes with a viscious stab on $N.", ch, None, victim, merc.TO_NOTVICT)
        state.improve(ch, "stab", True, 1)
        mult = 140 if state.weapon_stat(obj, "sharp") else 120
        kfight.one_hit_new(
            ch, victim, "stab", kfight.HIT_SPECIALS, kfight.HIT_UNBLOCKABLE, kfight.HIT_NOADD, mult, None
        )
    else:
        state.improve(ch, "stab", False, 1)
        kfight.damage(ch, victim, 0, "stab", merc.DAM_NONE, True)


@api.command("knife", pos=merc.POS_FIGHTING)
def do_knife(ctx: api.CommandCtx) -> None:
    """KBK extra.c 2068-2150."""
    skills = api.pack_module("kbk/lib/skills_fight_helpers.py")
    state, kfight, helpers = _kbk()
    ch = ctx.ch
    arg = ctx.word()
    if (state.skill(ch, "knife") == 0 or ch.level < state.skill_level(ch, "knife")) and not ch.is_npc():
        ch.send("You don't know how to knife.\n")
        return
    if not arg:
        ch.send("Knife whom?\n")
        return
    if ch.fighting is not None:
        ch.send("No way! You're still fighting!\n")
        return
    victim = ch.get_char_room(arg)
    if victim is None:
        ch.send("They aren't here.\n")
        return
    if victim is ch:
        ch.send("Bah, you can't knife yourself.\n")
        return
    if not skills.is_wielded(ch, "dagger", skills.WIELD_ONE):
        ch.send("You need to be wielding a dagger to knife.\n")
        return
    if fight.is_safe(ch, victim):
        return
    if skills.check_chargeset(ch, victim):
        return
    state_checks.WAIT_STATE(ch, merc.PULSE_VIOLENCE)
    if not ch.is_npc() and not victim.is_npc():
        name = state_checks.PERS(ch, victim)
        if game_utils.number_range(0, 1) == 0:
            helpers.myell(victim, "Die, %s you knifing fool!" % name)
        else:
            helpers.myell(victim, "Help! %s knifed me!" % name)
    if game_utils.number_percent() < state.skill(ch, "knife"):
        kfight.one_hit_new(
            ch, victim, "knife", kfight.HIT_NOSPECIALS, kfight.HIT_UNBLOCKABLE, kfight.HIT_NOADD, 125, None
        )
        state.improve(ch, "knife", True, 1)
    else:
        kfight.damage(ch, victim, 0, "knife", merc.DAM_NONE, True)
        state.improve(ch, "knife", False, 2)


@api.command("bobbit", pos=merc.POS_STANDING)
def do_bobbit(ctx: api.CommandCtx) -> None:
    """KBK extra.c 2402-2520. KBK asks for a dagger in either hand, not two."""
    handler = api.pack_module("kbk/lib/sys_handler.py")
    state, kfight, helpers = _kbk()
    ch = ctx.ch
    arg1 = ctx.word()
    if state.skill(ch, "bobbit") == 0:
        ch.send("Huh?\n")
        return
    if not arg1:
        ch.send("Perform the Bobbit on who?\n")
        return
    victim = ch.get_char_room(arg1)
    if victim is None or victim.is_npc():
        ch.send("They aren't here.\n")
        return
    if victim is ch:
        ch.send("You can't cut off your own wanker.\n")
        return
    weapon, weapon2 = ch.get_eq("main_hand"), state.second_weapon(ch)
    if weapon is None:
        ch.send("You first need to find a weapon to Bobbit with.\n")
        return
    if weapon2 is None:
        ch.send("You need to find another weapon to Bobbit with.\n")
        return
    if weapon.value[0] != "dagger" and weapon2.value[0] != "dagger":
        ch.send("You must be wielding two daggers to attempt to Bobbit.\n")
        return
    if victim.position != merc.POS_SLEEPING and not ch.level > merc.LEVEL_HERO:
        ch.send("You cannot do this when that person is awake!\n")
        return
    if victim.sex != merc.SEX_MALE:
        ch.send("But that isn't a guy!\n")
        return
    handler_game.act(
        "$n slowly lowers $N's pants, whips out two glinting daggers, and slashes madly!",
        ch,
        None,
        victim,
        merc.TO_NOTVICT,
    )
    handler_game.act("You feel your pants being lowered. Curious.", ch, None, victim, merc.TO_VICT)
    handler_game.act(
        "You slower lower $N's pants, brandish two glinting daggers, and slash madly!", ch, None, victim, merc.TO_CHAR
    )
    what = (
        "severing my private parts",
        "slicing off my genitalia",
        "chopping off my organs of generation",
        "chopping off my reproductive organs",
    )[game_utils.number_range(0, 3)]
    handler_game.act("You shriek in pure horror!", victim, None, None, merc.TO_CHAR)
    handler_game.act("$n shrieks in pure horror!", victim, None, None, merc.TO_ROOM)
    helpers.myell(victim, "Help! %s is %s!" % (state_checks.PERS(ch, victim), what))
    kfight.one_hit(ch, victim, "bobbit")
    state.improve(ch, "bobbit", True, 1)
    state_checks.WAIT_STATE(ch, 2 * merc.PULSE_VIOLENCE)
    duration = game_utils.c_div(ch.level, 5)
    for location, modifier in ((merc.APPLY_DEX, -15), (merc.APPLY_SEX, 2)):
        paf = handler.init_affect(
            "bobbit",
            ch.level,
            duration,
            location=location,
            modifier=modifier,
            aftype=state.AFT_SKILL,
        )
        state.affect(paf).owner_name = state.original_name(ch)
        victim.affect_add(paf)


@api.command("preparation", pos=merc.POS_FIGHTING)
def do_prep(ctx: api.CommandCtx) -> None:
    """KBK extra.c 1667-1746 (gsn_asscounter is the preparation skill)."""
    handler = api.pack_module("kbk/lib/sys_handler.py")
    state, _kfight, helpers = _kbk()
    ch = ctx.ch
    chance = state.skill(ch, "preparation")
    if chance == 0 or (not ch.is_npc() and ch.level < state.skill_level(ch, "preparation")):
        ch.send("You don't know how to do that.\n")
        return
    if ch.is_affected("preparation"):
        ch.send("You cannot counter again so soon.\n")
        return
    if ch.mana < 50:
        ch.send("You can't find the energy to concentrate on countering.\n")
        return
    victim = ch.fighting
    if victim is None:
        ch.send("But you aren't fighting anyone!\n")
        return
    if ch.size < victim.size:
        chance -= 10
    chance += ch.stat(merc.STAT_DEX)
    chance -= game_utils.c_div(victim.stat(merc.STAT_DEX) * 3, 2)
    if _fast(ch) or ch.is_affected(AffectFlag.HASTE):
        chance += 15
    if _fast(victim) or victim.is_affected(AffectFlag.HASTE):
        chance -= 15
    chance += (state.char(ch).drain_level + ch.level - victim.level - state.char(victim).drain_level) * 2
    state_checks.WAIT_STATE(ch, merc.PULSE_VIOLENCE)
    if game_utils.number_percent() < chance:
        ch.mana -= 50
        ch.send("Heightening your senses you concentrate on countering your foe!\n")
        handler_game.act("$n face grows grim as he focuses his concentration.", ch, None, None, merc.TO_ROOM)
        state.improve(ch, "preparation", True, 1)
        paf = handler.init_affect("preparation", ch.level, 1, aftype=state.AFT_INVIS)
        state.affect(paf).name = "Prep Skill Counter"
        ch.affect_add(paf)
    else:
        ch.mana -= 25
        ch.send("You attempt to focus your concentration, but fail.\n")
        state.improve(ch, "preparation", False, 1)


# --- two weapons ----------------------------------------------------------------------------


def _two_weapons(ch: Living, kind: str, what: str, plural: str) -> bool:
    """KBK do_flurry 1770-1793, do_drum 1895-1915: a weapon of ``kind`` in
    each hand."""
    state = _kbk()[0]
    weapon = ch.get_eq("main_hand")
    if weapon is None:
        ch.send("You first need to find a weapon to %s with.\n" % what)
        return False
    weapon2 = state.second_weapon(ch)
    if weapon2 is None:
        ch.send("You need to find another weapon to %s with.\n" % what)
        return False
    if weapon.value[0] != kind or weapon2.value[0] != kind:
        ch.send("You must be wielding two %s to %s.\n" % (plural, what))
        return False
    return True


@api.command("flurry", pos=merc.POS_FIGHTING)
def do_flurry(ctx: api.CommandCtx) -> None:
    """KBK extra.c 1748-1873."""
    state, kfight, _helpers = _kbk()
    ch = ctx.ch
    skill = state.skill(ch, "flurry")
    if skill == 0:
        ch.send("Huh?\n")
        return
    victim = ch.fighting
    if victim is None:
        ch.send("You aren't fighting anyone.\n")
        return
    if not _two_weapons(ch, "sword", "flurry", "swords"):
        return
    if ch.move < 0:
        ch.send("You cannot gather the energy to flurry.\n")
        return
    chance = game_utils.number_percent() - 20
    if chance > skill:
        handler_game.act("You attempt to start a flurry, but fail.", ch, None, victim, merc.TO_CHAR)
        handler_game.act("$n flails out wildly with $s swords but blunders.", ch, None, None, merc.TO_ROOM)
        state.improve(ch, "flurry", False, 2)
        state_checks.WAIT_STATE(ch, 2 * merc.PULSE_VIOLENCE)
        return
    numhits = next(
        (hits for over, hits in ((175, 7), (160, 6), (145, 5), (130, 4), (115, 3)) if chance + skill > over), 2
    )
    handler_game.act("You begin a wild flurry of attacks!", ch, None, victim, merc.TO_CHAR)
    handler_game.act("$n begins a wild flurry of attacks!", ch, None, None, merc.TO_ROOM)
    for _hit in range(numhits):
        if ch.in_room is not victim.in_room:
            break
        if game_utils.number_percent() > 95:
            kfight.damage(ch, victim, 0, "flurry", merc.DAM_NONE, True)
            continue
        if game_utils.number_percent() > skill - 30:
            handler_game.act(
                "$N partially blocks $n's attack, but $e still gets through.", ch, None, victim, merc.TO_NOTVICT
            )
            handler_game.act(
                "You partially block $n's attack, but $e still gets through.", ch, None, victim, merc.TO_VICT
            )
            handler_game.act(
                "$N partially blocks your attack, but you still get through.", ch, None, victim, merc.TO_CHAR
            )
        kfight.one_hit_new(
            ch,
            victim,
            "flurry",
            kfight.HIT_NOSPECIALS,
            kfight.HIT_UNBLOCKABLE,
            kfight.HIT_NOADD,
            kfight.HIT_NOMULT,
            None,
        )
    state.improve(ch, "flurry", True, 1)
    ch.move -= 25 * numhits
    lag = 3 if numhits < 3 else 4 if numhits < 6 else 5
    state_checks.WAIT_STATE(ch, merc.PULSE_VIOLENCE * lag)


@api.command("drum", pos=merc.POS_FIGHTING)
def do_drum(ctx: api.CommandCtx) -> None:
    """KBK extra.c 1875-1965."""
    state, kfight, _helpers = _kbk()
    ch = ctx.ch
    skill = state.skill(ch, "drum")
    if skill == 0:
        ch.send("Huh?\n")
        return
    victim = ch.fighting
    if victim is None:
        ch.send("You aren't fighting anyone.\n")
        return
    if not _two_weapons(ch, "mace", "drum", "maces"):
        return
    chance = game_utils.number_percent()
    if chance > skill:
        handler_game.act("You attempt to start drumming with your maces, but fail.", ch, None, victim, merc.TO_CHAR)
        handler_game.act("$n attempts to start drumming with two maces, but fails.", ch, None, None, merc.TO_ROOM)
        state.improve(ch, "drum", False, 1)
        state_checks.WAIT_STATE(ch, 2 * merc.PULSE_VIOLENCE)
        return
    numhits = 4 if chance + skill > 175 else 3 if chance + skill > 160 else 2
    handler_game.act("$n drums at $N with $s maces.", ch, None, victim, merc.TO_NOTVICT)
    handler_game.act("$n drums at you with $s maces.", ch, None, victim, merc.TO_VICT)
    handler_game.act("You drum at $N with your maces.", ch, None, victim, merc.TO_CHAR)
    for _hit in range(numhits):
        if ch.in_room is not victim.in_room:
            break
        if game_utils.number_percent() > 85:
            kfight.damage(ch, victim, 0, "drum", merc.DAM_NONE, True)
            continue
        kfight.one_hit_new(
            ch, victim, "drum", kfight.HIT_NOSPECIALS, kfight.HIT_UNBLOCKABLE, kfight.HIT_NOADD, 110, None
        )
    kfight.one_hit_new(ch, victim, "drum", kfight.HIT_NOSPECIALS, kfight.HIT_UNBLOCKABLE, kfight.HIT_NOADD, 150, None)
    state.improve(ch, "drum", True, 1)
    state_checks.WAIT_STATE(ch, 3 * merc.PULSE_VIOLENCE)


@api.command("decapitate", pos=merc.POS_FIGHTING)
def do_decapitate(ctx: api.CommandCtx) -> None:
    """KBK extra.c 2212-2336. A miss by little is a blow; by much, the
    second axe flies (KBK's switch falls through to it whatever it draws)."""
    skills = api.pack_module("kbk/lib/skills_fight_helpers.py")
    handler = api.pack_module("kbk/lib/sys_handler.py")
    state, kfight, helpers = _kbk()
    ch = ctx.ch
    arg = ctx.word()
    if state.skill(ch, "decapitate") == 0:
        ch.send("Huh?\n")
        return
    if not arg:
        victim = ch.fighting
        if victim is None:
            ch.send("You aren't fighting anyone.\n")
            return
    else:
        victim = ch.get_char_room(arg)
        if victim is None:
            ch.send("They aren't here.\n")
            return
    if not skills.is_wielded(ch, "axe", skills.WIELD_TWO):
        ch.send("You must be wielding two axes to attempt a decapitation.\n")
        return
    if victim is ch:
        ch.send("You cannot decapitate yourself.\n")
        return
    if victim.hit < victim.max_hit - 350:
        ch.send("They are too bloody, obscuring your judgment of a suitable decapitation spot.\n")
        return
    handler_game.act(
        "$n whirls $s axes impressively with $s hands, and brings their blades together at $N's neck!",
        ch,
        None,
        victim,
        merc.TO_NOTVICT,
    )
    handler_game.act(
        "$n whirls $s axes impressively with $s hands, and brings their blades together at your neck!",
        ch,
        None,
        victim,
        merc.TO_VICT,
    )
    handler_game.act(
        "You whirl your axes impressively with your hands, and bring their blades together at $N's neck!",
        ch,
        None,
        victim,
        merc.TO_CHAR,
    )
    chance = game_utils.number_percent()
    skill = state.skill(ch, "decapitate")
    if state.cabal_outer_guard(victim) or state.cabal_guard(victim):
        ch.send("You can't decapitate cabal guardians.\n")
        return
    tenth = game_utils.c_div(skill, 10)
    if chance > tenth and chance - tenth < 50:
        helpers.myell(victim, "Help! %s is trying to slice my head off!" % state_checks.PERS(ch, victim))
        kfight.one_hit(ch, victim, "decapitate")
        state.improve(ch, "decapitate", False, 1)
        state_checks.WAIT_STATE(ch, 3 * merc.PULSE_VIOLENCE)
        return
    if chance > tenth:
        helpers.myell(victim, "Die %s, you decapitating fool!" % state_checks.PERS(ch, victim))
        kfight.damage(ch, victim, 0, "decapitate", merc.DAM_NONE, True)
        game_utils.number_range(0, 1)  # KBK 2275: drawn, and either case ends at the second weapon
        disarmed = state.second_weapon(ch)
        if disarmed is None:
            pass  # a mob with no second weapon: KBK reads a NULL object here
        elif disarmed.extra_flags & ExtraFlag.NO_REMOVE:
            handler_game.act("Your weapon won't budge!", ch, disarmed, None, merc.TO_CHAR)
            handler_game.act("$n's weapon won't budge!", ch, disarmed, None, merc.TO_ROOM)
        else:
            handler_game.act("Your grip on $p loosens and you send it flying!", ch, disarmed, None, merc.TO_CHAR)
            handler_game.act("$n's grip on $p loosens and $m sends it flying!", ch, disarmed, None, merc.TO_ROOM)
            ch.get(disarmed)
            if disarmed.extra_flags & ExtraFlag.NO_DROP:
                ch.put(disarmed)
            else:
                cast("Room", ch.in_room).put(disarmed)  # Room: one who fights stands somewhere
        state.improve(ch, "decapitate", False, 1)
        state_checks.WAIT_STATE(ch, 3 * merc.PULSE_VIOLENCE)
        return
    handler_game.act("$n +++ DECAPITATES +++ $N!", ch, None, victim, merc.TO_NOTVICT)
    handler_game.act("$n +++ DECAPITATES +++ you!", ch, None, victim, merc.TO_VICT)
    handler_game.act("You +++ DECAPITATE +++ $N!", ch, None, victim, merc.TO_CHAR)
    victim.affect_add(handler.init_affect("decapitate", ch.level, 1, aftype=state.AFT_SKILL))
    handler_game.act(
        "You see the world from a new perspective as your head hits the ground.", victim, None, None, merc.TO_CHAR
    )
    api.pack_module("kbk/lib/fight.py").raw_kill(ch, victim)  # KBK raw_kill: KBK's death, no experience
    state.improve(ch, "decapitate", True, 3)
    state_checks.WAIT_STATE(ch, merc.PULSE_VIOLENCE)


# --- axes and maces --------------------------------------------------------------------------


@api.command("weaponbreaker", pos=merc.POS_FIGHTING)
def do_weaponbreak(ctx: api.CommandCtx) -> None:
    """KBK extra.c 616-687."""
    skills = api.pack_module("kbk/lib/skills_fight_helpers.py")
    state, kfight, helpers = _kbk()
    ch = ctx.ch
    chance = state.skill(ch, "weaponbreaker")
    if chance == 0 or (ch.level < state.skill_level(ch, "weaponbreaker") and not ch.is_npc()):
        ch.send("Huh?\n")
        return
    if not skills.is_wielded(ch, "axe", skills.WIELD_ONE):
        ch.send("You must be wielding an axe to do that.\n")
        return
    victim = ch.fighting
    if victim is None:
        ch.send("You aren't fighting anyone.\n")
        return
    wield = victim.get_eq("main_hand")
    if wield is None:
        wield = state.second_weapon(victim)
    if wield is None:
        ch.send("But they aren't using a weapon.\n")
        return
    chance = game_utils.c_div(chance * 9, 12)
    chance += (ch.level - victim.level) * 3
    chance -= wield.level
    if ch.level == 60:
        chance = 1000
    if (
        wield.extra_flags & (state.flag(ExtraFlag, "fixed") | state.flag(ExtraFlag, "no_disarm"))
    ) and ch.trust != merc.MAX_LEVEL:
        handler_game.act(
            "$n attempts to shatter $N's weapon with $s axe, but it's far too powerful for that.",
            ch,
            None,
            victim,
            merc.TO_NOTVICT,
        )
        handler_game.act(
            "$n attempts to shatter your weapon with $s axe, but it's far too powerful for that.",
            ch,
            None,
            victim,
            merc.TO_VICT,
        )
        handler_game.act(
            "You attempt to shatter $N's weapon with your axe, but it's far too powerful for that.",
            ch,
            None,
            victim,
            merc.TO_CHAR,
        )
        state_checks.WAIT_STATE(ch, 2 * merc.PULSE_VIOLENCE)
        return
    if game_utils.number_percent() > chance:
        handler_game.act(
            "$n attempts to shatter $N's weapon with $S axe, but it holds firm.", ch, None, victim, merc.TO_NOTVICT
        )
        handler_game.act(
            "$n attempts to shatter your weapon with $S axe, but it holds firm.", ch, None, victim, merc.TO_VICT
        )
        handler_game.act(
            "You attempt to shatter $N's weapon with your axe, but it holds firm.", ch, None, victim, merc.TO_CHAR
        )
        state.improve(ch, "weaponbreaker", False, 1)
        state_checks.WAIT_STATE(ch, 2 * merc.PULSE_VIOLENCE)
        kfight.multi_hit(victim, ch, merc.TYPE_UNDEFINED)
        return
    handler_game.act("$n's mighty blow shatters $p!", ch, wield, victim, merc.TO_NOTVICT)
    handler_game.act("Your mighty blow shatters $p!", ch, wield, victim, merc.TO_CHAR)
    handler_game.act("$n's mighty blow shatters $p!", ch, wield, victim, merc.TO_VICT)
    wield.extract()
    state_checks.WAIT_STATE(ch, 2 * merc.PULSE_VIOLENCE)
    state.improve(ch, "weaponbreaker", True, 1)
    kfight.multi_hit(victim, ch, merc.TYPE_UNDEFINED)


@api.command("boneshatter", pos=merc.POS_FIGHTING)
def do_boneshatter(ctx: api.CommandCtx) -> None:
    """KBK extra.c 3371-3451."""
    handler = api.pack_module("kbk/lib/sys_handler.py")
    state, kfight, _helpers = _kbk()
    ch = ctx.ch
    skill = state.skill(ch, "boneshatter")
    if skill == 0:
        ch.send("You don't know how to boneshatter properly.\n")
        return
    victim = ch.fighting
    if victim is None:
        ch.send("You can't shatter bones when you're not fighting.\n")
        return
    weapon = ch.get_eq("main_hand")
    if weapon is None:
        ch.send("You must be wielding a weapon for that.\n")
        return
    if weapon.value[0] != "mace":
        weapon = state.second_weapon(ch)
        if weapon is None:
            ch.send("You must be wielding a weapon to for that.\n")
            return
    if weapon.value[0] != "mace":
        ch.send("You need to be wielding a mace to shatter bones.\n")
        return
    if victim.is_affected("boneshatter"):
        ch.send("Those bones are already shattered.\n")
        return
    handler_game.act("You bring $p around with bone-shattering force!", ch, weapon, victim, merc.TO_CHAR)
    handler_game.act("$n brings $p around with bone-shattering force!", ch, weapon, None, merc.TO_ROOM)
    if game_utils.number_percent() < skill - 15:
        modifier = 1 - game_utils.c_div(ch.level, 5)
        for location in (merc.APPLY_DEX, merc.APPLY_STR):
            victim.affect_add(
                handler.init_affect(
                    "boneshatter",
                    ch.level,
                    game_utils.c_div(ch.level, 5),
                    location=location,
                    modifier=modifier,
                    aftype=state.AFT_SKILL,
                )
            )
        kfight.one_hit_new(
            ch, victim, "boneshatter", kfight.HIT_NOSPECIALS, kfight.HIT_UNBLOCKABLE, kfight.HIT_NOADD, 175, None
        )
        state.improve(ch, "boneshatter", True, 1)
    else:
        kfight.damage(ch, victim, 0, "boneshatter", merc.DAM_NONE, True)
        state.improve(ch, "boneshatter", False, 2)
    state_checks.WAIT_STATE(ch, merc.PULSE_VIOLENCE * 2)


# --- bare hands ---------------------------------------------------------------------------------


@api.command("stun", pos=merc.POS_FIGHTING)
def do_stun(ctx: api.CommandCtx) -> None:
    """KBK extra.c 2782-2897."""
    handler = api.pack_module("kbk/lib/sys_handler.py")
    state, kfight, _helpers = _kbk()
    ch = ctx.ch
    chance = state.skill(ch, "stun")
    if chance == 0:
        ch.send("You don't know how to stun people.\n")
        return
    victim = ch.fighting
    if victim is not None and (state.cabal_outer_guard(victim) or state.cabal_guard(victim)):
        handler_game.act("Try as you might, you can't seem to stun $N.", ch, None, victim, merc.TO_CHAR)
        state_checks.WAIT_STATE(ch, merc.PULSE_VIOLENCE)
        return
    if victim is None:
        ch.send("You can't stun anyone if you're not fighting.\n")
        return
    if victim is ch:
        ch.send("You stun yourself repeatedly to no avail.\n")
        return
    if ch.get_eq("main_hand") is not None:
        ch.send("You cannot stun while wielding a weapon.\n")
        return
    if ch.get_eq("off_hand") is not None:
        ch.send("You cannot stun while wielding a shield.\n")
        return
    if state.second_weapon(ch) is not None:
        ch.send("You cannot stun while dual-wielding a weapon.\n")
        return
    if fight.is_safe(ch, victim):
        return
    if victim.position == merc.POS_SLEEPING:
        ch.send("But that person is already asleep!\n")
        return
    if victim.is_affected("stun"):
        ch.send("They are already quite stunned.\n")
        return
    if victim.level > ch.level:
        chance -= (victim.level - ch.level) * 10
    if victim.is_affected(AffectFlag.HASTE):
        chance -= 20
    if ch.is_affected(AffectFlag.HASTE):
        chance += 10
    chance -= 25
    chance += (ch.size - victim.size) * 5
    chance += ch.stat(merc.STAT_STR) - victim.stat(merc.STAT_STR)
    chance += ch.stat(merc.STAT_DEX) - victim.stat(merc.STAT_DEX)
    handler_game.act("You pummel $N with your fists, stunning $m.", ch, None, victim, merc.TO_CHAR)
    handler_game.act("$n pummels $N with $s fists, stunning $M.", ch, None, victim, merc.TO_NOTVICT)
    handler_game.act("$n pummels at you with $s fists, stunning you.", ch, None, victim, merc.TO_VICT)
    if game_utils.number_percent() < chance:
        paf = handler.init_affect("stun", ch.level, 1, bitvector=AffectFlag.SLEEP, aftype=state.AFT_SKILL)
        state.affect(paf).affect_list_msg = "knocked unconscious"
        victim.affect_add(paf)
        fight.stop_fighting(victim, True)
        victim.position = merc.POS_SLEEPING
        state.improve(ch, "stun", True, 2)
        state_checks.WAIT_STATE(ch, 2 * merc.PULSE_VIOLENCE)
        return
    kfight.one_hit(ch, victim, "stun")
    state.improve(ch, "stun", False, 3)
    state_checks.WAIT_STATE(ch, 3 * merc.PULSE_VIOLENCE)
    state_checks.WAIT_STATE(victim, merc.PULSE_VIOLENCE)


@api.command("headclap", pos=merc.POS_FIGHTING)
def do_headclap(ctx: api.CommandCtx) -> None:
    """KBK extra.c 3669-3810 (gsn_noheadclap is the head guard skill)."""
    handler = api.pack_module("kbk/lib/sys_handler.py")
    state, kfight, helpers = _kbk()
    ch = ctx.ch
    arg = ctx.word()
    chance = state.skill(ch, "headclap")
    if chance == 0:
        ch.send("You don't know how to headclap people.\n")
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
    if victim.is_affected("head guard"):
        ch.send("They are guarding their ears to well.\n")
        return
    if victim is ch:
        ch.send("You headclap yourself repeatedly to no avail.\n")
        return
    if ch.get_eq("main_hand") is not None:
        ch.send("You cannot headclap while wielding a weapon.\n")
        return
    if ch.get_eq("off_hand") is not None:
        ch.send("You cannot headclap while wielding a shield.\n")
        return
    if fight.is_safe(ch, victim):
        return
    if victim.is_affected("deafen"):
        ch.send("Their ears are already deafened.\n")
        return
    chance += ch.level - victim.level
    chance += ch.stat(merc.STAT_STR)
    chance -= victim.stat(merc.STAT_DEX)
    if ch.is_affected(AffectFlag.HASTE):
        chance += 10
    if victim.is_affected("haste"):
        chance -= 10
    chance = min(chance - 45, 60)
    if ch.level == merc.MAX_LEVEL:
        chance = 100
    if not victim.is_npc() and victim.fighting is None:
        name = state_checks.PERS(ch, victim)
        if game_utils.number_range(0, 1) == 0:
            helpers.myell(victim, "Help! %s is slapping my head!" % name)
        else:
            helpers.myell(victim, "Help! %s is boxing my ears!" % name)
    handler_game.act("You whirl your arms at $N, slamming your palms against $S head!", ch, None, victim, merc.TO_CHAR)
    handler_game.act("$n whirls $s arms at $N, slamming $s palms against $S head!", ch, None, victim, merc.TO_NOTVICT)
    handler_game.act("$n whirls $s arms at you, slamming $s palms against your head!", ch, None, victim, merc.TO_VICT)
    if game_utils.number_percent() < chance:
        kfight.one_hit(ch, victim, "headclap")
        handler_game.act("$n appears deafened.", victim, None, None, merc.TO_ROOM)
        handler_game.act("A loud ringing fills your ears... you can't hear anything!", victim, None, None, merc.TO_CHAR)
        # KBK fills one affect for both: the head guard keeps the deafness's message.
        message = "prevents casting and induces a deafened state"
        deafen = handler.init_affect("deafen", ch.level, 2)
        state.affect(deafen).affect_list_msg = message
        victim.affect_add(deafen)
        guard = handler.init_affect("head guard", ch.level, 10, aftype=state.AFT_SKILL)
        state.affect(guard).affect_list_msg = message
        victim.affect_add(guard)
        state.improve(ch, "headclap", True, 2)
    else:
        kfight.one_hit(ch, victim, "headclap")
        state.improve(ch, "headclap", False, 3)
    state_checks.WAIT_STATE(ch, 2 * merc.PULSE_VIOLENCE)


@api.command("siton", pos=merc.POS_STANDING)
def do_siton(ctx: api.CommandCtx) -> None:
    """KBK extra.c 1967-2066."""
    state, kfight, helpers = _kbk()
    ch = ctx.ch
    arg = ctx.word()
    if (state.skill(ch, "siton") == 0 or ch.level < state.skill_level(ch, "siton")) and not ch.is_npc():
        ch.send("You don't have the skill to sit on people.\n")
        return
    if ch.position == merc.POS_FIGHTING:
        handler_game.act("You can't sit on people while you're fighting!", ch, None, None, merc.TO_CHAR)
        return
    if not arg:
        ch.send("Sit on who?\n")
        return
    victim = ch.get_char_room(arg)
    if victim is None:
        ch.send("They aren't here.\n")
        return
    if victim is ch:
        ch.send("You can't sit on yourself.\n")
        return
    if fight.is_safe(ch, victim):
        return
    if ch.is_affected(AffectFlag.CHARM) and ch.master == victim.instance_id:
        handler_game.act("But $N is your friend!", ch, None, victim, merc.TO_CHAR)
        return
    chance = 0
    if _fast(ch) or ch.is_affected(AffectFlag.HASTE):
        chance += 5
    if _fast(victim) or victim.is_affected(AffectFlag.HASTE):
        chance -= 15
    chance += game_utils.c_div(ch.stat(merc.STAT_DEX), 2)
    chance -= game_utils.c_div(victim.stat(merc.STAT_DEX), 2)
    if victim.is_affected(AffectFlag.FLYING):
        chance -= game_utils.dice(2, 5)
    chance += (ch.level - victim.level) * 3
    chance -= 55
    handler_game.act("$n shrieks, waddles furiously, and leaps forward!", ch, None, victim, merc.TO_NOTVICT)
    handler_game.act("$n shrieks, waddles furiously, and leaps forward!", ch, None, victim, merc.TO_VICT)
    handler_game.act("You shriek, waddle furiously, and leap foward!", ch, None, victim, merc.TO_CHAR)
    handler_game.act(
        "$N's eyes widen in pure terror as $n's shadow descends apon $M.", ch, None, victim, merc.TO_NOTVICT
    )
    handler_game.act("Your eyes widen in pure terror as $n's shadow descends apon you!", ch, None, victim, merc.TO_VICT)
    handler_game.act("$N's eyes widen in pure terror as your shadow descends apon $M.", ch, None, victim, merc.TO_CHAR)
    if not ch.is_npc() and not victim.is_npc() and (victim.fighting is None or ch.fighting is None):
        helpers.myell(victim, "Help! %s is sitting on me!" % state_checks.PERS(ch, victim))
    dam = ch.level * 2 + game_utils.number_percent() * 2 - 50
    kfight.damage(ch, victim, dam, "siton", merc.DAM_BASH, True)
    state.improve(ch, "siton", True, 1)
    if game_utils.number_percent() > chance:
        dam += 100
        handler_game.act(
            "Seizing upon $N's weakness, $n sits on the head of $N and releases a spurt of methane!",
            ch,
            None,
            victim,
            merc.TO_NOTVICT,
        )
        handler_game.act(
            "Seizing upon your weakness, $n sits on your head and releases a spurt of methane!",
            ch,
            None,
            victim,
            merc.TO_VICT,
        )
        handler_game.act(
            "Seizing upon $N's weakness, you sit on $S head and release a spurt of methane!",
            ch,
            None,
            victim,
            merc.TO_CHAR,
        )
        if not ch.is_npc() and not victim.is_npc():
            helpers.myell(victim, "Help! %s is farting on me!" % state_checks.PERS(ch, victim))
        kfight.damage(ch, victim, dam, "gas breath", merc.DAM_BASH, True)
    state_checks.WAIT_STATE(ch, merc.PULSE_VIOLENCE * 3)
    state_checks.WAIT_STATE(victim, merc.PULSE_VIOLENCE * 2)


# --- shields -----------------------------------------------------------------------------------


def _bash_lands(ch: Living, victim: Living, waits: tuple[int, int, int, int]) -> None:
    """KBK 3053-3092, 3222-3247: the bash lands; ``victim`` rests for one of
    ``waits`` rounds (by number_bits(2))."""
    kbk_state = api.pack_module("kbk/lib/state.py")
    state = _kbk()[0]
    handler_game.act("$n sends you sprawling with a powerful shield bash!", ch, None, victim, merc.TO_VICT)
    handler_game.act("You slam into $N with your shield, and send $M flying!", ch, None, victim, merc.TO_CHAR)
    handler_game.act("$n sends $N sprawling with a powerful bash with his shield.", ch, None, victim, merc.TO_NOTVICT)
    state.improve(ch, "shieldbash", True, 1)
    wait = waits[game_utils.number_bits(2)]
    state_checks.WAIT_STATE(victim, wait * merc.PULSE_VIOLENCE)
    state_checks.WAIT_STATE(ch, kbk_state.beats("shieldbash") + merc.PULSE_VIOLENCE)
    victim.position = merc.POS_RESTING


def _bash_misses(ch: Living, victim: Living) -> None:
    """KBK 3094-3106, 3343-3355: the bash misses, and ``ch`` falls."""
    state, kfight, _helpers = _kbk()
    kfight.damage(ch, victim, 0, "shieldbash", merc.DAM_BASH, True)
    handler_game.act("You fall flat on your face!", ch, None, victim, merc.TO_CHAR)
    handler_game.act("$n falls flat on $s face.", ch, None, victim, merc.TO_NOTVICT)
    handler_game.act("You evade $n's shield bash, causing $m to fall flat on $s face.", ch, None, victim, merc.TO_VICT)
    state.improve(ch, "shieldbash", False, 1)
    ch.position = merc.POS_RESTING
    state_checks.WAIT_STATE(ch, game_utils.c_div(state.beats("shieldbash") * 3, 2))


def _bash_yell(ch: Living, victim: Living, was_fighting: bool) -> None:
    """KBK 3107-3117, 3356-3366."""
    helpers = _kbk()[2]
    if not victim.is_npc() and not ch.is_npc() and victim.position > merc.POS_STUNNED and not was_fighting:
        if not victim.can_see(ch):
            helpers.myell(victim, "Help! Someone is bashing me with a shield!")
        else:
            helpers.myell(victim, "Help! %s is bashing me with a shield!" % state_checks.PERS(ch, victim))


def _slides_off(ch: Living, victim: Living) -> bool:
    if not victim.is_affected("protective shield"):
        return False
    handler_game.act("Your shield bash seems to slide around $N.", ch, None, victim, merc.TO_CHAR)
    handler_game.act("$n's bash slides off your protective shield.", ch, None, victim, merc.TO_VICT)
    handler_game.act("$n's bash seems to slide around $N.", ch, None, victim, merc.TO_NOTVICT)
    return True


def _sized(ch: Living, victim: Living, chance: int) -> int:
    """KBK 3036-3054, 3208-3220: size, strength, dexterity, speed and level."""
    if ch.size < victim.size:
        chance += (ch.size - victim.size) * 25
    else:
        chance += (ch.size - victim.size) * 10
    chance += ch.stat(merc.STAT_STR)
    chance -= game_utils.c_div(victim.stat(merc.STAT_DEX) * 4, 3)
    if _fast(ch):
        chance += 10
    if _fast(victim):
        chance -= 20
    return chance + (ch.level - victim.level) * 2


def _bash_dam(ch: Living, chance: int) -> int:
    return game_utils.number_range(4, 4 + 4 * ch.size + game_utils.c_div(chance, 3))


@api.command("sbash", pos=merc.POS_FIGHTING)
def do_shieldbash_templar(ctx: api.CommandCtx) -> None:
    """KBK extra.c 2961-3117, the templar's bash. As KBK's: it asks no skill,
    its chance starts at the shieldbash row's number (SHIELDBASH_ROW), and
    with no name it finds nobody, even in a fight."""
    _state, kfight, _helpers = _kbk()
    ch = ctx.ch
    was_fighting = ch.fighting is not None
    arg = ctx.word()
    if not arg and ch.fighting is None:
        ch.send("But you aren't fighting anyone!\n")
        return
    victim = ch.get_char_room(arg) if arg else None
    if victim is None:
        ch.send("They aren't here.\n")
        return
    if victim.position < merc.POS_FIGHTING:
        handler_game.act("You'll have to let $M get back up first.", ch, None, victim, merc.TO_CHAR)
        return
    if victim is ch:
        ch.send("You try to bash your head with your shield, but fail.\n")
        return
    if fight.is_safe(ch, victim):
        return
    if ch.get_eq("off_hand") is None:
        ch.send("You need a shield to bash with it!\n")
        return
    if ch.is_affected(AffectFlag.CHARM) and ch.master == victim.instance_id:
        handler_game.act("But $N is your friend!", ch, None, victim, merc.TO_CHAR)
        return
    if fight.is_safe(ch, victim) or _slides_off(ch, victim):
        return
    chance = _sized(ch, victim, SHIELDBASH_ROW)
    if game_utils.number_percent() < chance:
        _bash_lands(ch, victim, (1, 2, 4, 3))
        kfight.damage(ch, victim, _bash_dam(ch, chance), "shieldbash", merc.DAM_BASH, True)
    else:
        _bash_misses(ch, victim)
    _bash_yell(ch, victim, was_fighting)


@api.command("shieldbash", pos=merc.POS_FIGHTING)
def do_shieldbash(ctx: api.CommandCtx) -> None:
    """KBK extra.c 3119-3369, with the paladin's four divine shields.
    KBK's armor of thorns (3189) is gsn 0, which no affect has: never."""
    state, kfight, _helpers = _kbk()
    ch = ctx.ch
    was_fighting = ch.fighting is not None
    arg = ctx.word()
    chance = state.skill(ch, "shieldbash")
    if chance == 0:
        ch.send("Shield bashing? What's that?\n")
        return
    if not arg:
        victim = ch.fighting
        if victim is None:
            ch.send("But you aren't fighting anyone!\n")
            return
    else:
        victim = ch.get_char_room(arg)
        if victim is None:
            ch.send("They aren't here.\n")
            return
    if victim.position < merc.POS_FIGHTING:
        handler_game.act("You'll have to let $M get back up first.", ch, None, victim, merc.TO_CHAR)
        return
    if victim is ch:
        ch.send("You try to bash your head with your shield, but fail.\n")
        return
    if fight.is_safe(ch, victim):
        return
    if ch.get_eq("off_hand") is None:
        ch.send("You need a shield to bash it with!\n")
        return
    if ch.is_affected(AffectFlag.CHARM) and ch.master == victim.instance_id:
        handler_game.act("But $N is your friend!", ch, None, victim, merc.TO_CHAR)
        return
    if fight.is_safe(ch, victim) or _slides_off(ch, victim):
        return
    chance += game_utils.c_div(ch.carry_weight, 25)
    chance -= game_utils.c_div(victim.carry_weight, 20)
    chance = _sized(ch, victim, chance)
    if game_utils.number_percent() < chance:
        _bash_lands(ch, victim, (0, 1, 2, 3))
        _divine_shield(ch, victim, chance)
    else:
        _bash_misses(ch, victim)
    _bash_yell(ch, victim, was_fighting)


def _divine_shield(ch: Living, victim: Living, chance: int) -> None:
    """KBK extra.c 3249-3341: what the bash deals, by the paladin's shield."""
    state, kfight, _helpers = _kbk()
    if ch.is_affected("shield of purity"):
        purity = game_utils.number_percent()
        handler_game.act("Your divine shield strikes $N with unnatural force!", ch, None, victim, merc.TO_CHAR)
        handler_game.act("$n's divine shield strikes you with unnatural force!", ch, None, victim, merc.TO_VICT)
        handler_game.act("$n's divine shield strikes $N with unnatural force!", ch, None, victim, merc.TO_NOTVICT)
        times = next(
            times for below, times in ((40, 3), (60, 4), (75, 6), (85, 8), (94, 10), (101, 12)) if purity < below
        )
        kfight.damage(ch, victim, _bash_dam(ch, chance) * times, "shieldbash", merc.DAM_BASH, True)
    elif ch.is_affected("shield of redemption"):
        handler_game.act(
            "The surface of $n's divine shield jolts you as he slams into your body!", ch, None, victim, merc.TO_VICT
        )
        handler_game.act(
            "The surface of your divine shield jolts $N as you slam into him!", ch, None, victim, merc.TO_CHAR
        )
        kfight.damage_new(
            ch,
            victim,
            state.damroll(ch),
            merc.TYPE_UNDEFINED,
            merc.DAM_HOLY,
            True,
            kfight.HIT_UNBLOCKABLE,
            kfight.HIT_NOADD,
            kfight.HIT_NOMULT,
            "strike of redemption",
        )
    elif ch.is_affected("shield of justice"):
        kfight.damage(ch, victim, _bash_dam(ch, chance) * 4, "shieldbash", merc.DAM_BASH, True)
        if game_utils.number_percent() < 20 and victim.get_eq("main_hand") is not None:
            _justice(ch, victim, cast("Items", victim.get_eq("main_hand")))  # Items: tested just above
    elif ch.is_affected("shield of truth"):
        sap = int(state.damroll(ch) * 0.75)
        handler_game.act("Your god senses the proximity of $N through your shield!", ch, None, victim, merc.TO_CHAR)
        handler_game.act(
            "The shield's energy reaches out and saps $N's health, using it to fuel your own!",
            ch,
            None,
            victim,
            merc.TO_CHAR,
        )
        handler_game.act(
            "The energy surrounding $n's divine shield reaches out and saps your health!",
            ch,
            None,
            victim,
            merc.TO_VICT,
        )
        handler_game.act(
            "The energy surrounding $n's divine shield reaches out and saps $N's health!",
            ch,
            None,
            victim,
            merc.TO_NOTVICT,
        )
        kfight.damage_new(
            ch,
            victim,
            sap,
            merc.TYPE_UNDEFINED,
            merc.DAM_HOLY,
            True,
            kfight.HIT_UNBLOCKABLE,
            kfight.HIT_NOADD,
            kfight.HIT_NOMULT,
            "strike of truth",
        )
        handler_game.act("$n absorbs your lost health!", ch, None, victim, merc.TO_VICT)
        ch.hit = min(ch.hit + sap, ch.max_hit)
    else:
        kfight.damage(ch, victim, _bash_dam(ch, chance), "shieldbash", merc.DAM_BASH, True)


def _justice(ch: Living, victim: Living, weapon: Items) -> None:
    """KBK extra.c 3288-3316: the shield of justice catches the weapon; a
    second weapon then goes to the main hand."""
    state = _kbk()[0]
    if weapon.extra_flags & (ExtraFlag.NO_REMOVE | state.flag(ExtraFlag, "no_disarm")) or victim.is_affected(
        "spiderhands"
    ):
        handler_game.act(
            "The surface of your shield catches $N's weapon, but you can't pry it away!", ch, None, victim, merc.TO_CHAR
        )
        handler_game.act(
            "The surface of $n's shield catches your weapon, but he can't pry it away!", ch, None, victim, merc.TO_VICT
        )
        handler_game.act(
            "The surface of $n's shield catches $N's weapon, but he can't pry it away!",
            ch,
            None,
            victim,
            merc.TO_NOTVICT,
        )
        return
    handler_game.act(
        "The surface of your shield catches $N's weapon and you pry it away from him, hurling it to the ground!",
        ch,
        None,
        victim,
        merc.TO_CHAR,
    )
    handler_game.act(
        "The surface of $n's shield catches your weapon and he rips it from your grip, throwing it to the ground!",
        ch,
        None,
        victim,
        merc.TO_VICT,
    )
    handler_game.act(
        "The surface of $n's shield catches $N's weapon and he rips it from $N's grip, throwing it to the ground!",
        ch,
        None,
        victim,
        merc.TO_NOTVICT,
    )
    victim.get(weapon)
    cast("Room", victim.in_room).put(weapon)  # Room: one who is bashed stands somewhere
    second = state.second_weapon(victim)
    if second is not None:
        victim.raw_unequip(second)
        victim.raw_equip(second, "main_hand")
