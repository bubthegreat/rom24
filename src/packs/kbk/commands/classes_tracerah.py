"""KBK's class commands of tracerah.c: the fighters' and thieves' moves with
a weapon (cranial, entwine, legsweep, charge, kotegaeshi, impale, chop,
weapon trip, dent, crescent, pummel), the kicks of rising phoenix and double
spin, the thieves' blackjack, garrotte and intercept, the ranger's barkskin,
throwdown, darkshout, the immortal's jinx, and tripwire.

Where KBK asks ``is_affected(ch, AFF_BLIND)`` it looks for the skill of that
number (1, "absorb"); ``is_affected(victim, AFF_HASTE)`` names no skill
(2097152): never. Both are kept as KBK's C has them."""

from __future__ import annotations

import logging
from typing import TYPE_CHECKING, cast

from rom24 import (
    api,
    const,
    fight,
    game_utils,
    handler_game,
    instance,
    merc,
    object_creator,
    state_checks,
)
from rom24.flags import AffectFlag, ExtraFlag, OffFlag, PlrFlag

if TYPE_CHECKING:
    from rom24.handler_npc import Npc
    from rom24.handler_pc import Pc
    from rom24.handler_room import Room
    from rom24.living import Living

logger = logging.getLogger(__name__)

# KBK merc.h 1975-1982: the devils of darkshout (the affect's modifier).
DARKSHOUT_BELAL, DARKSHOUT_ISHMAEL, DARKSHOUT_AGAMEMNON, DARKSHOUT_MEPHISTOPHELES = 1, 2, 3, 4
DARKSHOUT_BAALZEBUB, DARKSHOUT_NECRUVIAN, DARKSHOUT_THANATOS, DARKSHOUT_BAAL = 5, 6, 7, 8
MOB_VNUM_NIGHTWALKER = 1200  # KBK tracerah.c do_darkshout 1563
AC_PER_ONE_PERCENT_DECREASE_DAMAGE = -75.0  # KBK merc.h 1244


# --- cranial ---------------------------------------------------------------------------------


def do_cranial(ctx: api.CommandCtx) -> None:
    """KBK tracerah.c do_cranial 49-176: a blow of a mace to the head knocks
    one out. As KBK, no word finds no one."""
    extra = api.pack_module("kbk/lib/extra_helpers.py")
    handler = api.pack_module("kbk/lib/sys_handler.py")
    fight_lib = api.pack_module("kbk/lib/fight.py")
    state = api.pack_module("kbk/lib/state.py")
    helpers = api.pack_module("kbk/lib/skills_fight_helpers.py")
    ch = ctx.ch
    arg = ctx.word()
    chance = state.skill(ch, "cranial")
    if chance == 0:
        ch.send("You don't know how to do that.\n")
        return
    victim = helpers.victim_here(ch, arg)
    if victim is None:
        ch.send("They aren't here.\n")
        return
    if not helpers.is_wielded(ch, "mace", helpers.WIELD_ONE):
        ch.send("You must be wielding an mace to do that.\n")
        return
    mace = ch.get_eq("main_hand")
    if victim is ch:
        ch.send("You cannot cranial yourself.\n")
        return
    if victim.is_affected("cranial"):
        ch.send("They are already dazed with a strike to the head.\n")
        return
    if fight.is_safe(ch, victim):
        return
    size = victim.size - ch.size
    if size > 2:
        ch.send("That person is too large for you to reach their head with your mace.\n")
        return
    if victim.position == merc.POS_SLEEPING:
        ch.send("But that person is already asleep!\n")
        return
    chance = game_utils.c_div(chance * 40, 100)
    chance += ch.level - victim.level
    if size > 0:
        chance -= 20 * size
    if victim.is_affected(AffectFlag.HASTE):
        chance -= 20
    if ch.is_affected(AffectFlag.HASTE):
        chance += 10
    if victim.get_eq("head") is not None:
        chance -= 20
    if state.cabal_outer_guard(victim) or state.cabal_guard(victim):
        chance = 0
    chance -= 15
    af = handler.init_affect(
        "cranial",
        ch.level + victim.level,
        2,
        bitvector=AffectFlag.SLEEP,
        aftype=state.AFT_SKILL,
        msg="knocked unconscious",
    )
    if ch.is_pc and ch.trust == merc.MAX_LEVEL:
        chance = 101
    if game_utils.number_percent() < chance:
        api.pack_module("kbk/lib/sys_fight.py").update_pc_last_fight(ch, victim)
        handler_game.act("You strike $N over the head with $p.", ch, mace, victim, merc.TO_CHAR)
        handler_game.act("$n strikes $N over the head with $p.", ch, mace, victim, merc.TO_NOTVICT)
        victim.send("You feel a crack in the back of your head, followed by a thud as you hit the ground.\n")
        victim.affect_add(af)
        fight.stop_fighting(victim, True)
        victim.position = merc.POS_SLEEPING
        state.improve(ch, "cranial", True, 1)
        state_checks.WAIT_STATE(ch, 2 * merc.PULSE_VIOLENCE)
        return
    handler_game.act("You strike $N over the head with $p.", ch, mace, victim, merc.TO_CHAR)
    handler_game.act("$n strikes $N over the head with $p.", ch, mace, victim, merc.TO_NOTVICT)
    handler_game.act("$n strikes you over the head with $p.", ch, mace, victim, merc.TO_VICT)
    state.improve(ch, "cranial", False, 1)
    fight_lib.damage(ch, victim, 2 + 8 * game_utils.number_range(2, 5), "cranial", merc.DAM_BASH, True)
    state_checks.WAIT_STATE(ch, 2 * merc.PULSE_VIOLENCE)
    wtime = victim.size - ch.size
    if wtime > 0:
        state_checks.WAIT_STATE(victim, merc.PULSE_VIOLENCE)
    if wtime == 0:
        state_checks.WAIT_STATE(victim, int(1.7 * merc.PULSE_VIOLENCE))
    if wtime < 0:
        state_checks.WAIT_STATE(victim, 2 * merc.PULSE_VIOLENCE)
    if victim.is_pc and victim.fighting is not ch:
        extra.myell(victim, "Help! %s hit me over the head!" % ch.name)
        fight.multi_hit(ch, victim, merc.TYPE_UNDEFINED)


api.register("cranial", do_cranial, pos=merc.POS_FIGHTING, show=1)


# --- entwine ---------------------------------------------------------------------------------


def do_entwine(ctx: api.CommandCtx) -> None:
    """KBK tracerah.c do_entwine 178-278: a whip or a flail wraps the legs of
    the one fought, who cannot flee for a round. As KBK, a word changes
    nothing: it is always whom one fights."""
    handler = api.pack_module("kbk/lib/sys_handler.py")
    state = api.pack_module("kbk/lib/state.py")
    helpers = api.pack_module("kbk/lib/skills_fight_helpers.py")
    ch = ctx.ch
    ctx.word()
    chance = state.skill(ch, "entwine")
    if chance == 0:
        ch.send("Huh?\n")
        return
    wield = ch.get_eq("main_hand")
    if wield is None or wield.value[0] not in ("whip", "flail"):
        ch.send("You need a whip or flail to entwine with.\n")
        return
    victim = ch.fighting
    if victim is None:
        ch.send("But you aren't fighting anyone!\n")
        return
    if victim.is_affected("entwine"):
        ch.send("Their legs are already entwined.\n")
        return
    if fight.is_safe(ch, victim):
        return
    if helpers.off(ch, OffFlag.FAST) or ch.is_affected(AffectFlag.HASTE):
        chance += 5
    if helpers.off(victim, OffFlag.FAST) or victim.is_affected(AffectFlag.HASTE):
        chance -= 15
    chance += game_utils.c_div(ch.stat(merc.STAT_DEX), 2)
    chance -= game_utils.c_div(victim.stat(merc.STAT_DEX), 2)
    if victim.is_affected(AffectFlag.FLYING):
        chance -= game_utils.dice(3, 6)
    chance += (ch.level - victim.level) * 3
    af = handler.init_affect(
        "entwine", ch.level + helpers.drain(victim), 1, aftype=state.AFT_SKILL, msg="unable to flee"
    )
    if game_utils.number_percent() > chance:
        handler_game.act(
            "$n lashes at $N's legs in an attempt to entwine $M, but fails.", ch, None, victim, merc.TO_NOTVICT
        )
        handler_game.act(
            "$n lashes at your legs in an attempt to entwine you, but fails.", ch, None, victim, merc.TO_VICT
        )
        handler_game.act(
            "You lash at $N's legs in an attempt to entwine $M, but fails.", ch, None, victim, merc.TO_CHAR
        )
        state.improve(ch, "entwine", False, 1)
        state_checks.WAIT_STATE(ch, 2 * merc.PULSE_VIOLENCE)
        return
    handler_game.act("$n wraps $p around $N's legs, entwining $M tightly!", ch, wield, victim, merc.TO_NOTVICT)
    handler_game.act("$n wraps $p around your legs, entwining you tightly!", ch, wield, victim, merc.TO_VICT)
    handler_game.act("You wrap $p around $N's legs, entwining $M tightly!", ch, wield, victim, merc.TO_CHAR)
    victim.affect_add(af)
    state.improve(ch, "entwine", True, 1)
    state_checks.WAIT_STATE(ch, 2 * merc.PULSE_VIOLENCE)


api.register("entwine", do_entwine, pos=merc.POS_FIGHTING, show=1)


# --- legsweep --------------------------------------------------------------------------------


def do_legsweep(ctx: api.CommandCtx) -> None:
    """KBK tracerah.c do_legsweep 280-384: a staff, a spear or a polearm
    sweeps the legs."""
    extra = api.pack_module("kbk/lib/extra_helpers.py")
    fight_lib = api.pack_module("kbk/lib/fight.py")
    state = api.pack_module("kbk/lib/state.py")
    helpers = api.pack_module("kbk/lib/skills_fight_helpers.py")
    ch = ctx.ch
    arg = ctx.word()
    chance = state.skill(ch, "legsweep")
    if chance == 0 or (ch.is_pc and ch.level < state.skill_level(ch, "legsweep")):
        ch.send("Huh?\n")
        return
    victim = helpers.victim_of(ch, arg)
    if victim is None:
        return
    if not any(helpers.is_wielded(ch, kind, helpers.WIELD_PRIMARY) for kind in ("staff", "spear", "polearm")):
        ch.send("You can't do that with your weapon.\n")
        return
    if fight.is_safe(ch, victim):
        return
    if victim.position < merc.POS_FIGHTING:
        handler_game.act("$N is already down.", ch, None, victim, merc.TO_CHAR)
        return
    if victim is ch:
        ch.send("You can't do that!\n")
        return
    if ch.is_affected(AffectFlag.CHARM) and ch.master == victim.instance_id:
        handler_game.act("$N is your beloved master.", ch, None, victim, merc.TO_CHAR)
        return
    if ch.size < victim.size:
        chance += (ch.size - victim.size) * 10
    chance += ch.stat(merc.STAT_DEX)
    chance -= game_utils.c_div(victim.stat(merc.STAT_DEX) * 3, 2)
    if helpers.off(ch, OffFlag.FAST) or ch.is_affected(AffectFlag.HASTE):
        chance += 10
    if helpers.off(victim, OffFlag.FAST) or victim.is_affected(AffectFlag.HASTE):
        chance -= 20
    chance += (helpers.drain(ch) + ch.level - victim.level - helpers.drain(victim)) * 2
    if game_utils.number_percent() < chance:
        handler_game.act("$n legsweeps you and you hit the ground hard!", ch, None, victim, merc.TO_VICT)
        handler_game.act("You legsweep $N and $E hits the ground hard!", ch, None, victim, merc.TO_CHAR)
        handler_game.act("$n legsweeps $N and $E hits the ground hard!", ch, None, victim, merc.TO_NOTVICT)
        state.improve(ch, "legsweep", True, 1)
        if helpers.strangers(ch, victim):
            extra.myell(victim, "Help! %s is legsweeping me!" % state_checks.PERS(ch, victim))
        if victim.is_affected(AffectFlag.FLYING) and not victim.is_affected("earthbind"):
            state_checks.WAIT_STATE(victim, merc.PULSE_VIOLENCE)
        else:
            state_checks.WAIT_STATE(victim, int(1.75 * merc.PULSE_VIOLENCE))
        state_checks.WAIT_STATE(ch, 2 * merc.PULSE_VIOLENCE)
        victim.position = merc.POS_RESTING
        fight_lib.damage(ch, victim, game_utils.number_range(2, 2 + 10 * victim.size), "legsweep", merc.DAM_BASH, True)
        helpers.check_downstrike(ch, victim)
        helpers.check_cheap_shot(ch, victim)
    else:
        if helpers.strangers(ch, victim):
            extra.myell(victim, "Help! %s is trying to legsweep me!" % state_checks.PERS(ch, victim))
        fight_lib.damage(ch, victim, 0, "legsweep", merc.DAM_BASH, True)
        state_checks.WAIT_STATE(ch, merc.PULSE_VIOLENCE)
        state.improve(ch, "legsweep", False, 1)
    fight.check_killer(ch, victim)


api.register("legsweep", do_legsweep, pos=merc.POS_FIGHTING, show=1)


# --- rising phoenix kick, double spin kick ---------------------------------------------------


def do_rising_phoenix_kick(ctx: api.CommandCtx) -> None:
    """KBK tracerah.c do_rising_phoenix_kick 386-452: a leap that kicks each
    one in the fight. KBK halves the chance for the skill number 1 (absorb),
    where it means blindness; its test of the victim's haste is never true."""
    fight_lib = api.pack_module("kbk/lib/fight.py")
    state = api.pack_module("kbk/lib/state.py")
    helpers = api.pack_module("kbk/lib/skills_fight_helpers.py")
    ch = ctx.ch
    if ch.is_npc():
        return
    chance = state.skill(ch, "rising pheonix kick")
    if chance == 0:
        ch.send("Huh?\n")
        return
    if ch.fighting is None:
        ch.send("You aren't fighting anyone.\n")
        return
    if ch.is_affected("absorb"):  # KBK: is_affected(ch, AFF_BLIND), the skill of number 1
        chance = game_utils.c_div(chance, 2)
    levels = helpers.drain(ch) + ch.level
    dam = game_utils.c_div(levels, 2)
    for _ in range(6):
        dam += game_utils.number_range(0, game_utils.c_div(levels, 6))
    dam += game_utils.number_range(game_utils.c_div(ch.level, 5), game_utils.c_div(ch.level, 4))
    dam *= 2
    for victim in state.people(ch.in_room):
        if victim.in_room is not ch.in_room:
            continue
        if victim.fighting is not ch and ch.fighting is not victim:
            continue
        if chance > game_utils.number_percent():
            handler_game.act(
                "With a powerful leap, you execute the rising pheonix kick on $M!", ch, None, victim, merc.TO_CHAR
            )
            handler_game.act(
                "With a powerful leap, $n executes the rising pheonix kick on you!", ch, None, victim, merc.TO_VICT
            )
            handler_game.act(
                "With a powerful leap, $n executes the rising pheonix kick on $M!", ch, None, victim, merc.TO_NOTVICT
            )
            fight_lib.damage(ch, victim, dam, "rising pheonix kick", merc.DAM_BASH, True)
            state_checks.WAIT_STATE(victim, 2 * merc.PULSE_VIOLENCE)
            state.improve(ch, "rising pheonix kick", True, 1)
            helpers.check_follow_through(ch, victim, dam)
        else:
            handler_game.act("$M narrowly avoids your rising phoenix kick!", ch, None, victim, merc.TO_CHAR)
            handler_game.act("You narrowly avoid $n's rising phoenix kick!", ch, None, victim, merc.TO_VICT)
            handler_game.act("$N narrowly avoids $n's rising phoenix kick!", ch, None, victim, merc.TO_NOTVICT)
            fight_lib.damage(ch, victim, 0, "rising pheonix kick", merc.DAM_BASH, True)
            state.improve(ch, "rising pheonix kick", True, 1)  # as KBK: a success either way
    state_checks.WAIT_STATE(ch, merc.PULSE_VIOLENCE * 2)


api.register("risingphoenixkick", do_rising_phoenix_kick, pos=merc.POS_FIGHTING, show=1)


def do_double_spin_kick(ctx: api.CommandCtx) -> None:
    """KBK tracerah.c do_double_spin_kick 454-517: a kick to the face, and in
    rhythm one more to the jaw. KBK's damage is 25 + (chance + damroll) / 1.5,
    a double cut to an int; its "blindness" is the skill of number 1
    (absorb)."""
    fight_lib = api.pack_module("kbk/lib/fight.py")
    state = api.pack_module("kbk/lib/state.py")
    helpers = api.pack_module("kbk/lib/skills_fight_helpers.py")
    ch = ctx.ch
    chance = state.skill(ch, "double spin kick")
    if chance == 0:
        ch.send("Huh?\n")
        return
    victim = ch.fighting
    if victim is None:
        ch.send("You aren't fighting anyone.\n")
        return
    chance += helpers.drain(ch) + ch.level - victim.level - helpers.drain(victim)
    chance = max(5, min(chance, 95))
    dam = int(25 + (chance + state.damroll(ch)) / 1.5)
    if ch.is_affected(AffectFlag.HASTE):
        chance += 20
    if victim.is_affected(AffectFlag.HASTE):
        chance -= 20
    blind = bool(ch.is_affected("absorb"))  # KBK: is_affected(ch, AFF_BLIND), the skill of number 1
    if blind:
        chance = game_utils.c_div(chance, 2)
    if game_utils.number_percent() < chance - 10:
        handler_game.act(
            "With a quick hop, you spin your leg around and smash $N square in the face!",
            ch,
            None,
            victim,
            merc.TO_CHAR,
        )
        handler_game.act(
            "With a quick hop, $n spins $s leg around and smashes $N square in the face!",
            ch,
            None,
            victim,
            merc.TO_NOTVICT,
        )
        handler_game.act(
            "With a quick hop, $n spins $s leg around and smashes you square in the face!",
            ch,
            None,
            victim,
            merc.TO_VICT,
        )
        fight_lib.damage(ch, victim, dam, "double spin kick", merc.DAM_BASH, True)
        state.improve(ch, "double spin kick", True, 2)
        helpers.check_follow_through(ch, victim, dam)
        again = True
    else:
        fight_lib.damage(ch, victim, 0, "double spin kick", merc.DAM_SLASH, True)
        state.improve(ch, "double spin kick", True, 2)  # as KBK: a success either way
        state_checks.WAIT_STATE(ch, merc.PULSE_VIOLENCE)
        return
    if blind:
        again = False
    if game_utils.number_percent() < chance - 10 and again:
        handler_game.act(
            "Seizing upon natural rhythm, you spin around again and kick $N across the jaw!",
            ch,
            None,
            victim,
            merc.TO_CHAR,
        )
        handler_game.act(
            "Seizing upon $s natural rhythm, $n spins around again and kicks $N across the jaw!",
            ch,
            None,
            victim,
            merc.TO_NOTVICT,
        )
        handler_game.act(
            "Seizing upon $s natural rhythm, $n spins around again and kicks you across the jaw!",
            ch,
            None,
            victim,
            merc.TO_VICT,
        )
        fight_lib.damage(ch, victim, dam, "double spin kick", merc.DAM_BASH, True)
        helpers.check_follow_through(ch, victim, dam)
        state_checks.WAIT_STATE(victim, merc.PULSE_VIOLENCE)
        state.improve(ch, "double spin kick", True, 2)
    state_checks.WAIT_STATE(ch, merc.PULSE_VIOLENCE * 2)


api.register("doublespinkick", do_double_spin_kick, pos=merc.POS_FIGHTING, show=1)


# --- charge ----------------------------------------------------------------------------------


def do_charge(ctx: api.CommandCtx) -> None:
    """KBK tracerah.c do_charge 519-593: a charge with a lowered polearm, a
    blow of 250%. KBK's message to one who fights ends in "n" (its typo of
    "\\n\\r")."""
    extra = api.pack_module("kbk/lib/extra_helpers.py")
    fight_lib = api.pack_module("kbk/lib/fight.py")
    state = api.pack_module("kbk/lib/state.py")
    helpers = api.pack_module("kbk/lib/skills_fight_helpers.py")
    ch = ctx.ch
    arg = ctx.word()
    if state.skill(ch, "charge") == 0:
        ch.send("Huh?\n")
        return
    if ch.fighting is not None:
        ch.send("You can't charge while fighting.n")
        return
    if not arg:
        ch.send("Charge into who?\n")
        return
    victim = ch.get_char_room(arg)
    if victim is None:
        ch.send("They aren't here.\n")
        return
    if victim is ch:
        ch.send("Wouldn't that hurt?\n")
        return
    if not helpers.is_wielded(ch, "polearm", helpers.WIELD_PRIMARY):
        ch.send("You must be wielding a polearm to do that.\n")
        return
    if fight.is_safe(ch, victim):
        return
    if victim.hit < game_utils.c_div(victim.max_hit * 9, 10):
        ch.send("They are too hurt to attempt charge.\n")
        return
    if helpers.check_chargeset(ch, victim):
        return
    handler_game.act("You lower your weapon and charge $N!", ch, None, victim, merc.TO_CHAR)
    handler_game.act("$n lowers $s weapon and charges $N!", ch, None, victim, merc.TO_NOTVICT)
    handler_game.act("$n lowers $s weapon and charges you!", ch, None, victim, merc.TO_VICT)
    if helpers.strangers(ch, victim):
        extra.myell(victim, "Help! %s is charging into me!" % state_checks.PERS(ch, victim))
    if game_utils.number_percent() > state.skill(ch, "charge"):
        fight_lib.damage(ch, victim, 0, "charge", merc.DAM_NONE, True)
        state.improve(ch, "charge", False, 2)
        state_checks.WAIT_STATE(ch, merc.PULSE_VIOLENCE * 2)
        return
    fight_lib.one_hit_new(
        ch, victim, "charge", fight_lib.HIT_NOSPECIALS, fight_lib.HIT_UNBLOCKABLE, fight_lib.HIT_NOADD, 250, None
    )
    state.improve(ch, "charge", True, 2)
    state_checks.WAIT_STATE(ch, 2 * merc.PULSE_VIOLENCE)


api.register("charge", do_charge, pos=merc.POS_STANDING, show=1)


# --- kotegaeshi ------------------------------------------------------------------------------


def do_kotegaeshi(ctx: api.CommandCtx) -> None:
    """KBK tracerah.c do_kotegaeshi 648-701: a twist of the wrist that saps
    strength and dexterity. KBK's number_range(1.5, 2) takes ints: 1 or 2."""
    handler = api.pack_module("kbk/lib/sys_handler.py")
    fight_lib = api.pack_module("kbk/lib/fight.py")
    state = api.pack_module("kbk/lib/state.py")
    ch = ctx.ch
    chance = state.skill(ch, "kotegaeshi")
    if chance < 1:
        ch.send("Huh?\n")
        return
    victim = ch.fighting
    if victim is None:
        ch.send("You aren't fighting anyone.\n")
        return
    if fight.is_safe(ch, victim):
        return
    handler_game.act("You grab $N's wrist and twist it violently.", ch, None, victim, merc.TO_CHAR)
    handler_game.act("$n grabs your wrist and twists it violently.", ch, None, victim, merc.TO_VICT)
    handler_game.act("$n grabs $N's wrist and twists it violently.", ch, None, victim, merc.TO_NOTVICT)
    dam = state.damroll(ch) * game_utils.number_range(1, 2)
    if chance < game_utils.number_percent():
        fight_lib.damage(ch, victim, 0, "kotegaeshi", merc.DAM_BASH, True)
        state.improve(ch, "kotegaeshi", False, 1)
        state_checks.WAIT_STATE(ch, int(merc.PULSE_VIOLENCE * 1.5))
        return
    fight_lib.damage(ch, victim, dam, "kotegaeshi", merc.DAM_BASH, True)
    if not victim.is_affected("kotegaeshi"):
        dex = -(6 + game_utils.number_range(3, 5))
        victim.affect_add(
            handler.init_affect(
                "kotegaeshi",
                ch.level,
                15,
                location=merc.APPLY_DEX,
                modifier=dex,
                aftype=state.AFT_MALADY,
            )
        )
        strength = -(6 + game_utils.number_range(3, 5))
        victim.affect_add(
            handler.init_affect(
                "kotegaeshi",
                ch.level,
                15,
                location=merc.APPLY_STR,
                modifier=strength,
                aftype=state.AFT_MALADY,
            )
        )
    state_checks.WAIT_STATE(ch, merc.PULSE_VIOLENCE * 2)
    state.improve(ch, "kotegaeshi", True, 1)


api.register("kotegaeshi", do_kotegaeshi, pos=merc.POS_FIGHTING, show=1)


# --- impale ----------------------------------------------------------------------------------


def do_impale(ctx: api.CommandCtx) -> None:
    """KBK tracerah.c do_impale 740-887: a spear driven through; a master's
    may pierce the heart. KBK's ``skill *= .75`` and the rest cut to ints."""
    extra = api.pack_module("kbk/lib/extra_helpers.py")
    handler = api.pack_module("kbk/lib/sys_handler.py")
    fight_lib = api.pack_module("kbk/lib/fight.py")
    state = api.pack_module("kbk/lib/state.py")
    helpers = api.pack_module("kbk/lib/skills_fight_helpers.py")
    ch = ctx.ch
    arg = ctx.word()
    if state.skill(ch, "impale") == 0:
        ch.send("Huh?\n")
        return
    spear = ch.get_eq("main_hand")
    if spear is None:
        return
    if spear.value[0] != "spear":
        ch.send("You must be wielding a spear to impale people.\n")
        return
    combat = False
    if not arg:
        victim = ch.fighting
        if victim is None:
            ch.send("Impale who?\n")
            return
        combat = True
    else:
        victim = ch.get_char_room(arg)
        if victim is None:
            ch.send("They aren't here.\n")
            return
    if fight.is_safe(ch, victim):
        return
    if victim.is_affected("impale"):
        ch.send("They already have a chest wound.\n")
        return
    if not combat and helpers.check_chargeset(ch, victim):
        return
    chance = game_utils.number_percent()
    skill = state.skill(ch, "impale")
    if skill > 90 and chance > 97 and game_utils.number_percent() < 40:
        handler_game.act(
            "$n charges towards $N and drives $p straight through $S heart!", ch, spear, victim, merc.TO_NOTVICT
        )
        handler_game.act(
            "$n charges towards you and drives $p straight through your heart!", ch, spear, victim, merc.TO_VICT
        )
        handler_game.act(
            "You charge towards $N and drive $p straight through $s heart!", ch, spear, victim, merc.TO_CHAR
        )
        handler_game.act("You gasp for breath as you feel your heart explode.", victim, None, None, merc.TO_CHAR)
        fight_lib.raw_kill(ch, victim)
        state.improve(ch, "impale", True, 3)
        state_checks.WAIT_STATE(ch, merc.PULSE_VIOLENCE * 2)
        return
    if victim.is_pc and not combat:
        seen = state_checks.PERS(ch, victim)
        text = (
            "Help! %s is trying to impale me!",
            "Help! %s is spiking my heart!",
            "Help! %s is impaling me!",
        )[game_utils.number_range(0, 2)]
        extra.myell(victim, text % seen)
    skill = int(skill * 0.75)
    if ch.is_affected(AffectFlag.HASTE):
        skill += 10
    if victim.is_affected(AffectFlag.HASTE):
        skill -= 15
    if victim.position == merc.POS_SLEEPING:
        skill = int(skill * 1.7)
    if victim.position == merc.POS_RESTING:
        skill = int(skill * 1.3)
    if skill < chance:
        handler_game.act(
            "$n tries to drive $p through $N, but misses and steps too close!", ch, spear, victim, merc.TO_NOTVICT
        )
        handler_game.act(
            "$n tries to drive $p through you, but misses and steps too close!", ch, spear, victim, merc.TO_VICT
        )
        handler_game.act(
            "You try to drive $p through $N, but miss and step too close!", ch, spear, victim, merc.TO_CHAR
        )
        state.improve(ch, "impale", False, 2)
        fight_lib.one_hit_new(
            victim,
            ch,
            merc.TYPE_UNDEFINED,
            fight_lib.HIT_NOSPECIALS,
            fight_lib.HIT_UNBLOCKABLE,
            fight_lib.HIT_NOADD,
            120,
            None,
        )
        state_checks.WAIT_STATE(ch, merc.PULSE_VIOLENCE)
        return
    handler_game.act("$n drives $p into $N, impaling $M!", ch, spear, victim, merc.TO_NOTVICT)
    handler_game.act("$n drives $p into you, impaling you!", ch, spear, victim, merc.TO_VICT)
    handler_game.act("You drive $p into $N, impaling $M!", ch, spear, victim, merc.TO_CHAR)
    fight_lib.one_hit_new(
        ch,
        victim,
        merc.TYPE_UNDEFINED,
        fight_lib.HIT_NOSPECIALS,
        fight_lib.HIT_UNBLOCKABLE,
        fight_lib.HIT_NOADD,
        180,
        None,
    )
    state.improve(ch, "impale", True, 1)
    state_checks.WAIT_STATE(ch, merc.PULSE_VIOLENCE * 2)
    loss = -game_utils.c_div(ch.level, 5)
    # KBK: aftype MALADY, then SKILL; the third keeps the modifier and adds the message.
    victim.affect_add(
        handler.init_affect(
            "impale",
            ch.level,
            5,
            location=merc.APPLY_DEX,
            modifier=loss,
            aftype=state.AFT_SKILL,
            owner=state.original_name(ch),
        )
    )
    victim.affect_add(
        handler.init_affect(
            "impale",
            ch.level,
            5,
            location=merc.APPLY_STR,
            modifier=loss,
            aftype=state.AFT_SKILL,
            owner=state.original_name(ch),
        )
    )
    victim.affect_add(
        handler.init_affect(
            "impale",
            ch.level,
            5,
            modifier=loss,
            aftype=state.AFT_SKILL,
            owner=state.original_name(ch),
            msg="induces major bleeding",
        ),
    )


api.register("impale", do_impale, pos=merc.POS_FIGHTING, show=1)


# --- chop, crescent --------------------------------------------------------------------------


def do_chop(ctx: api.CommandCtx) -> None:
    """KBK tracerah.c do_chop 889-943: an overhead blow of a polearm, 130%."""
    fight_lib = api.pack_module("kbk/lib/fight.py")
    state = api.pack_module("kbk/lib/state.py")
    ch = ctx.ch
    chance = state.skill(ch, "chop")
    if chance == 0:
        ch.send("You don't know how to chop.\n")
        return
    victim = ch.fighting
    if victim is None:
        ch.send("But you aren't fighting anyone.\n")
        return
    wield = ch.get_eq("main_hand")
    if wield is None:
        ch.send("You need a weapon to chop with.\n")
        return
    if wield.value[0] != "polearm":
        ch.send("You can only chop with a polearm.\n")
        return
    chance -= 5
    if game_utils.number_percent() > chance:
        handler_game.act("Your chop is a little too slow and $N evades it.", ch, None, victim, merc.TO_CHAR)
        handler_game.act("$n's chop is a little too slow and you evade it.", ch, None, victim, merc.TO_VICT)
        fight_lib.damage(ch, victim, 0, "chop", merc.DAM_NONE, True)
        state.improve(ch, "chop", False, 2)
        state_checks.WAIT_STATE(ch, 2 * merc.PULSE_VIOLENCE)
        return
    handler_game.act("You execute a controlled overhead attack with your polearm.", ch, None, None, merc.TO_CHAR)
    handler_game.act("$n executes a controlled overhead attack with $s polearm.", ch, None, None, merc.TO_ROOM)
    fight_lib.one_hit_new(
        ch, victim, "chop", fight_lib.HIT_NOSPECIALS, fight_lib.HIT_UNBLOCKABLE, fight_lib.HIT_NOADD, 130, None
    )
    state.improve(ch, "chop", True, 2)
    state_checks.WAIT_STATE(ch, merc.PULSE_VIOLENCE * 2)


api.register("chop", do_chop, pos=merc.POS_FIGHTING, show=1)


def do_crescent(ctx: api.CommandCtx) -> None:
    """KBK tracerah.c do_crescent 2202-2256: a wide arc of a spear across the
    chest, 135%."""
    fight_lib = api.pack_module("kbk/lib/fight.py")
    state = api.pack_module("kbk/lib/state.py")
    ch = ctx.ch
    chance = state.skill(ch, "crescent")
    if chance == 0:
        ch.send("You don't know how to do that.\n")
        return
    victim = ch.fighting
    if victim is None:
        ch.send("But you aren't fighting anyone.\n")
        return
    wield = ch.get_eq("main_hand")
    if wield is None:
        ch.send("You aren't wearing a weapon.\n")
        return
    if wield.value[0] != "spear":
        ch.send("You need a spear to perform this maneuver.\n")
        return
    chance -= 15
    if game_utils.number_percent() > chance:
        handler_game.act("You swing $p in a wide arc, but miss!", ch, wield, victim, merc.TO_CHAR)
        handler_game.act("$n swings $p in a wide arc, but fails to hit you.", ch, wield, victim, merc.TO_VICT)
        handler_game.act("$n swings $p in a wide arc, but fails to hit $N.", ch, wield, victim, merc.TO_NOTVICT)
        fight_lib.damage(ch, victim, 0, "crescent", merc.DAM_NONE, True)
        state.improve(ch, "crescent", False, 2)
        state_checks.WAIT_STATE(ch, merc.PULSE_VIOLENCE)
        return
    handler_game.act("You swing $p in a wide arc, slashing $N across the chest.", ch, wield, victim, merc.TO_CHAR)
    handler_game.act("$n swings $p in a wide arc, slashing you across the chest.", ch, wield, victim, merc.TO_VICT)
    fight_lib.one_hit_new(
        ch,
        victim,
        "crescent",
        fight_lib.HIT_NOSPECIALS,
        fight_lib.HIT_UNBLOCKABLE,
        fight_lib.HIT_NOADD,
        135,
        "crescent slash",
    )
    state.improve(ch, "crescent", True, 2)
    state_checks.WAIT_STATE(ch, merc.PULSE_VIOLENCE * 2)


# KBK interp.c 265: crescent comes long before crescentkick (321), so "crescent" is this.
api.register("crescent", do_crescent, pos=merc.POS_FIGHTING, show=1, before="crescentkick")


# --- tripwire --------------------------------------------------------------------------------


def do_trip_wire(ctx: api.CommandCtx) -> None:
    """KBK tracerah.c do_trip_wire 945-1052: a tripwire hidden in the room
    (a room affect; its level says where: 75 low, 100 high, 125 an advanced
    one). Who walks in trips (hooks/room_affects.py entered_room); its maker
    loses it by leaving the room (leaving_room). A word that is neither
    "high" nor "low" makes a wire of level 0, which trips nobody, as in KBK."""
    handler = api.pack_module("kbk/lib/sys_handler.py")
    state = api.pack_module("kbk/lib/state.py")
    raffects = api.pack_module("kbk/lib/room_affects_helpers.py")
    prefix = api.pack_module("kbk/lib/extra_helpers.py").prefix
    ch = ctx.ch
    skill = state.skill(ch, "tripwire")
    arg = ctx.word()
    if raffects.room_affected(ch.in_room, "tripwire"):
        ch.send("There is already a tripwire here.\n")
        return
    if ch.is_affected("tripwire"):
        ch.send("You already have a tripwire setup elsewhere.\n")
        return
    if ch.is_affected("wire delay"):
        ch.send("You cannot set up another tripwire yet.\n")
        return
    skill -= 10
    advanced = state.skill(ch, "advanced tripwire")
    if not arg and advanced <= 1:
        ch.send("Set a high tripwire or a low tripwire?\n")
        return
    high_or_low = 0
    if prefix(arg, "high"):
        high_or_low = 100
    if prefix(arg, "low"):
        high_or_low = 75
    if advanced > 70:
        high_or_low = 125
    if game_utils.number_percent() > skill:
        ch.send("You attempt to set up a tripwire, but botch the effort.\n")
        state.improve(ch, "tripwire", False, 1)
        return
    ch.affect_add(handler.init_affect("tripwire", ch.level, 3, aftype=state.AFT_INVIS))
    delay = handler.init_affect("wire delay", ch.level, 3, aftype=state.AFT_SKILL, msg="prevents usage of tripwire")
    state.affect(delay).name = "tripwire"
    ch.affect_add(delay)
    raffects.affect_to_room(
        ch.in_room,
        raffects.new_affect(
            "tripwire",
            high_or_low,
            3,
            aftype=state.AFT_SKILL,
            bitvector=raffects.AFF_ROOM_TRIPWIRE,
            owner=state.original_name(ch),
        ),
    )
    words = {
        100: (
            "You carefully conceal a tripwire high in the room.\n",
            "$n carefully conceals a tripwire high in the room.",
        ),
        75: (
            "You carefully conceal a tripwire low in the room.\n",
            "$n carefully conceals a tripwire low in the room.",
        ),
        125: ("You masterfully conceal a tripwire in the room.\n", "$n masterfully conceals a tripwire in the room."),
    }
    if high_or_low in words:
        ch.send(words[high_or_low][0])
        handler_game.act(words[high_or_low][1], ch, None, None, merc.TO_ROOM)
    state.improve(ch, "tripwire", True, 1)


api.register("tripwire", do_trip_wire, pos=merc.POS_STANDING, show=1)


# --- weapon trip -----------------------------------------------------------------------------


def do_weapontrip(ctx: api.CommandCtx) -> None:
    """KBK tracerah.c do_weapontrip 1055-1188: a low swing of the weapon
    knocks the legs out; a prepared assassin breaks one's leg instead."""
    extra = api.pack_module("kbk/lib/extra_helpers.py")
    handler = api.pack_module("kbk/lib/sys_handler.py")
    fight_lib = api.pack_module("kbk/lib/fight.py")
    state = api.pack_module("kbk/lib/state.py")
    helpers = api.pack_module("kbk/lib/skills_fight_helpers.py")
    ch = ctx.ch
    arg = ctx.word()
    chance = state.skill(ch, "weapon trip")
    if chance == 0:
        ch.send("You don't know how to weapon trip.\n")
        return
    weapon = ch.get_eq("main_hand")
    if weapon is None:
        ch.send("You need a weapon to trip with.\n")
        return
    victim = helpers.victim_of(ch, arg)
    if victim is None:
        return
    if fight.is_safe(ch, victim):
        return
    if victim.position < merc.POS_FIGHTING:
        handler_game.act("$N is already down.", ch, None, victim, merc.TO_CHAR)
        return
    if victim is ch:
        ch.send("That's impossible.\n")
        return
    if ch.size < victim.size:
        chance += (ch.size - victim.size) * 10
    chance += ch.stat(merc.STAT_DEX)
    chance -= game_utils.c_div(victim.stat(merc.STAT_DEX) * 3, 2)
    if helpers.off(ch, OffFlag.FAST) or ch.is_affected(AffectFlag.HASTE):
        chance += 10
    if helpers.off(victim, OffFlag.FAST) or victim.is_affected(AffectFlag.HASTE):
        chance -= 40
    dam = game_utils.number_range(40, 90)
    if victim.is_affected("preparation"):  # KBK's gsn_asscounter
        handler_game.act("You dart to the side kicking the inside of $N's knee!", victim, None, ch, merc.TO_CHAR)
        handler_game.act("$n darts to the side kicking the inside of $N's knee!", victim, None, ch, merc.TO_NOTVICT)
        handler_game.act(
            "$n dodges your weapon trip, then kicks the inside of your knee!", victim, None, ch, merc.TO_VICT
        )
        state_checks.WAIT_STATE(victim, merc.PULSE_VIOLENCE)
        dam = victim.level * 2 + game_utils.number_percent() * 2 - 30
        fight_lib.damage(victim, ch, dam, "legbreak", merc.DAM_BASH, True)
        if not ch.is_affected("legbreak"):
            level = victim.level
            ch.affect_add(
                handler.init_affect(
                    "legbreak",
                    level,
                    game_utils.c_div(level, 5),
                    location=merc.APPLY_DEX,
                    modifier=1 - game_utils.c_div(level, 5),
                    aftype=state.AFT_MALADY,
                ),
            )
        victim.affect_strip("preparation")
        return
    whose = "its" if ch.sex == 0 else "his" if ch.sex == 1 else "her"
    if game_utils.number_percent() < chance:
        handler_game.act(
            "$n swings $p low and delivers a punishing blow to your legs!", ch, weapon, victim, merc.TO_VICT
        )
        handler_game.act(
            "You swing $p low and deliver a punishing blow to $N's legs!", ch, weapon, victim, merc.TO_CHAR
        )
        handler_game.act(
            "$n swings $p low and delivers a punishing blow to $N's legs!", ch, weapon, victim, merc.TO_NOTVICT
        )
        state.improve(ch, "weapon trip", True, 1)
        if helpers.strangers(ch, victim):
            extra.myell(victim, "Help! %s just tripped me with %s weapon!" % (state_checks.PERS(ch, victim), whose))
        state_checks.WAIT_STATE(victim, merc.PULSE_VIOLENCE)
        state_checks.WAIT_STATE(ch, state.beats("weapon trip"))
        victim.position = merc.POS_RESTING
        fight_lib.damage_new(
            ch,
            victim,
            dam,
            merc.TYPE_UNDEFINED,
            fight_lib.DAM_TRUESTRIKE,
            True,
            fight_lib.HIT_UNBLOCKABLE,
            fight_lib.HIT_NOADD,
            fight_lib.HIT_NOMULT,
            "weapon trip",
        )
        helpers.check_downstrike(ch, victim)
        helpers.check_cheap_shot(ch, victim)
    else:
        if helpers.strangers(ch, victim):
            extra.myell(
                victim, "Help! %s just tried to trip me with %s weapon!" % (state_checks.PERS(ch, victim), whose)
            )
        fight_lib.damage(ch, victim, 0, "weapon trip", merc.DAM_BASH, True)
        state_checks.WAIT_STATE(ch, game_utils.c_div(state.beats("weapon trip") * 2, 3))
        state.improve(ch, "weapon trip", False, 1)
    fight.check_killer(ch, victim)


api.register("weapontrip", do_weapontrip, pos=merc.POS_FIGHTING, show=1)


# --- barkskin --------------------------------------------------------------------------------


def do_barkskin(ctx: api.CommandCtx) -> None:
    """KBK tracerah.c do_barkskin 1245-1282: skin of bark, 10% less damage
    (armor class 10 * -75)."""
    handler = api.pack_module("kbk/lib/sys_handler.py")
    state = api.pack_module("kbk/lib/state.py")
    ch = ctx.ch
    if state.skill(ch, "barkskin") == 0 or ch.level < state.skill_level(ch, "barkskin"):
        ch.send("You do not know how to turn your skin to bark.\n")
        return
    if ch.is_affected("barkskin"):
        ch.send("Your skin is already covered in bark.\n")
        return
    if ch.mana < 40:
        ch.send("You do not have the mana.\n")
        return
    modifier = int(10 * AC_PER_ONE_PERCENT_DECREASE_DAMAGE)
    ch.affect_add(
        handler.init_affect(
            "barkskin",
            ch.level,
            game_utils.c_div(ch.level, 4),
            location=merc.APPLY_AC,
            modifier=modifier,
            aftype=state.AFT_SKILL,
        )
    )
    ch.mana -= 40
    handler_game.act("$n's skin slowly becomes covered in bark.", ch, None, None, merc.TO_ROOM)
    ch.send("Your skin slowly becomes covered in hardened bark.\n")


api.register("barkskin", do_barkskin, pos=merc.POS_STANDING, show=1)


# --- jinx ------------------------------------------------------------------------------------


def do_jinx(ctx: api.CommandCtx) -> None:
    """KBK tracerah.c do_jinx 1284-1301: an immortal's count of the skills and
    list of the groups. KBK's printCabalInfo (db.c 5584) then writes the
    cabals to cinfo.txt (lib/cabals_helpers.py print_cabal_info)."""
    ch = ctx.ch
    ch.send("Entries found in skill table: %d\n" % len(const.skill_table))
    for number, name in enumerate(const.group_table):
        ch.send("%d) %s\n" % (number, name))
    api.pack_module("kbk/lib/cabals_helpers.py").print_cabal_info()


api.register("jinx", do_jinx, pos=merc.POS_DEAD, level=60, show=0)


# --- pummel ----------------------------------------------------------------------------------


def do_pummel(ctx: api.CommandCtx) -> None:
    """KBK tracerah.c do_pummel 1303-1409: blows of the bare fists, two to
    six; six may leave the foe open to more (30% more damage taken)."""
    handler = api.pack_module("kbk/lib/sys_handler.py")
    fight_lib = api.pack_module("kbk/lib/fight.py")
    state = api.pack_module("kbk/lib/state.py")
    ch = ctx.ch
    skill = state.skill(ch, "pummel")
    if skill == 0:
        ch.send("You don't know how to pummel.\n")
        return
    victim = ch.fighting
    if victim is None:
        ch.send("You aren't fighting anyone.\n")
        return
    if any(ch.get_eq(where) is not None for where in ("off_hand", "held", "light", "main_hand")) or state.second_weapon(
        ch
    ):
        ch.send("You need both hands free to pummel with.\n")
        return
    chance = game_utils.number_percent()
    if chance > skill:
        handler_game.act("You attempt to pummel $N with your fists, but fail.", ch, None, victim, merc.TO_CHAR)
        handler_game.act("$n attempts to pummel $N with $s fists, but fails.", ch, None, victim, merc.TO_ROOM)
        state.improve(ch, "pummel", False, 2)
        state_checks.WAIT_STATE(ch, merc.PULSE_VIOLENCE)
        return
    chance += ch.stat(merc.STAT_STR) * 2
    chance -= 30
    if ch.is_affected(AffectFlag.HASTE):
        chance += 20
    if victim.is_affected(AffectFlag.HASTE):
        chance -= 20
    total = chance + skill
    numhits = 6 if total > 175 else 5 if total > 160 else 4 if total > 145 else 3 if total > 130 else 2
    if ch.is_pc and ch.act & state.flag(PlrFlag, "moron"):
        numhits = 2
    handler_game.act("You pummel $N with your fists.", ch, None, victim, merc.TO_CHAR)
    handler_game.act("$n pummels $N with $s fists.", ch, None, victim, merc.TO_ROOM)
    for _ in range(numhits):
        if ch.in_room is not victim.in_room:
            break
        if game_utils.number_percent() > 95:
            fight_lib.damage(ch, victim, 0, "pummel", merc.DAM_NONE, True)
            continue
        fight_lib.one_hit_new(
            ch,
            victim,
            "pummel",
            fight_lib.HIT_NOSPECIALS,
            fight_lib.HIT_UNBLOCKABLE,
            fight_lib.HIT_NOADD,
            fight_lib.HIT_NOMULT,
            None,
        )
    if numhits == 6 and game_utils.number_percent() < 50 and not victim.is_affected("pummel"):
        victim.affect_add(
            handler.init_affect(
                "pummel",
                ch.level,
                1,
                location=state.APPLY_DAM_MOD,
                modifier=30,
                where=merc.TO_VULN,
                aftype=state.AFT_MALADY,
                owner=state.original_name(ch),
                msg="adds vulnerability to additional strikes",
            ),
        )
        handler_game.act(
            "You pummel $N with your fists, and they look battered and bruised.", ch, None, victim, merc.TO_CHAR
        )
        handler_game.act(
            "$n pummels you with their fists, leaving you battered and bruised.", ch, None, victim, merc.TO_VICT
        )
    state.improve(ch, "pummel", True, 1)
    state_checks.WAIT_STATE(ch, 2 * merc.PULSE_VIOLENCE)


api.register("pummel", do_pummel, pos=merc.POS_FIGHTING, show=1)


# --- throwdown -------------------------------------------------------------------------------


def do_throwdown(ctx: api.CommandCtx) -> None:
    """KBK tracerah.c do_throwdown 1411-1497: what one holds goes to the
    ground: the light, the shield, the second weapon, the weapon and what
    is held, but what may not be removed or dropped."""
    state = api.pack_module("kbk/lib/state.py")
    ch = ctx.ch
    room = ch.in_room
    if room is None:
        logger.info("Do_throwdown: %s is trying to throw weapons in null room.", state.original_name(ch))
        return
    count = 0
    for where in ("light", "off_hand", state.DUAL_WIELD, "main_hand", "held"):
        obj = ch.get_eq(where)
        if obj is None or obj.extra_flags & (ExtraFlag.NO_REMOVE | ExtraFlag.NO_DROP):
            continue
        handler_game.act("You throw $p to the ground.", ch, obj, None, merc.TO_CHAR)
        handler_game.act("$n throws $p to the ground.", ch, obj, None, merc.TO_ROOM)
        ch.get(obj)
        room.put(obj)
        count += 1
    if count > 2:
        logger.info("Do_throwdown: %s threw down more than 2 items.", state.original_name(ch))
    elif count == 0:
        ch.send("You have nothing to throw down.\n")


# Registered by hooks/classes_hooks.py, which loads after commands/skills_fight_c.py: in KBK
# interp.c "throw" (290) comes before "throwdown" (362), and a prefix finds the first.


# --- darkshout -------------------------------------------------------------------------------


def _nightwalker(ch: Living) -> None:
    """KBK tracerah.c do_darkshout 1595-1617: Baalzebub's nightwalker, bound
    to ``ch``. Its health is the player's own (pcdata perm_hit, by KBK's
    URANGE); a mob, which has none, gives its max_hit."""
    room = cast("Room", ch.in_room)  # Room: one who shouts is somewhere
    walker = object_creator.create_mobile(instance.npc_templates[MOB_VNUM_NIGHTWALKER])
    for i in range(merc.MAX_STATS):
        walker.perm_stat[i] = ch.perm_stat[i]
    walker.max_hit = cast("Pc", ch).perm_hit if ch.is_pc else ch.max_hit
    walker.hit = walker.max_hit
    walker.max_mana = ch.max_mana
    walker.mana = walker.max_mana
    walker.level = ch.level
    for i in range(3):
        walker.armor[i] = game_utils.interpolate(walker.level, 100, -100)
    walker.armor[3] = game_utils.interpolate(walker.level, 100, 0)
    walker.gold = 0
    walker.damage[merc.DICE_NUMBER] = game_utils.number_range(
        game_utils.c_div(ch.level, 15), game_utils.c_div(ch.level, 10)
    )
    walker.damage[merc.DICE_TYPE] = game_utils.number_range(
        game_utils.c_div(ch.level, 3), game_utils.c_div(ch.level, 2)
    )
    walker.damage[merc.DICE_BONUS] = 0
    room.put(walker)
    walker.affected_by |= AffectFlag.CHARM
    walker.master = walker.leader = ch.instance_id
    ch.send("A nightwalker appears before you, bound to your servitude.\n")


def do_darkshout(ctx: api.CommandCtx) -> None:
    """KBK tracerah.c do_darkshout 1499-1681: at night, a shout that one of
    eight devils answers. The marks of Mephistopheles, Necruvian and Baal
    (the affect's modifier) act in lib/fight.py, hooks/skills_fight_death.py
    and KBK's update.c."""
    handler = api.pack_module("kbk/lib/sys_handler.py")
    state = api.pack_module("kbk/lib/state.py")
    ch = ctx.ch
    if state.skill(ch, "darkshout") == 0:
        ch.send("You haven't the slightest idea how to invoke an unholy presence.\n")
        return
    if ch.is_affected("darkshout"):
        ch.send("You already embrace the will of an unholy shade.\n")
        return
    if handler_game.weather_info.sunlight != merc.SUN_DARK and not ch.is_immortal():
        ch.send("You can only darkshout during the night.\n")
        return
    if game_utils.number_percent() > state.skill(ch, "darkshout"):
        ch.send("You shout into the night, but no unholy presence responds.\n")
        handler_game.act("$n shouts into the night, but no unholy presence responds.", ch, None, None, merc.TO_ROOM)
        state.improve(ch, "darkshout", False, 1)
        state_checks.WAIT_STATE(ch, 24)
        return
    devil = game_utils.number_range(1, 8)
    for gch in list(instance.characters.values()):
        if (
            gch.is_npc()
            and gch.is_affected(AffectFlag.CHARM)
            and gch.master == ch.instance_id
            and cast("Npc", gch).vnum == MOB_VNUM_NIGHTWALKER
        ):
            while devil == DARKSHOUT_BAALZEBUB:
                devil = game_utils.number_range(1, 8)

    def shout(name: str, duration: int, location: int, modifier: int) -> handler_game.AFFECT_DATA:
        return cast(
            "handler_game.AFFECT_DATA",
            handler.init_affect(name, ch.level, duration, location, modifier, aftype=state.AFT_SKILL),
        )

    if devil == DARKSHOUT_BELAL:
        ch.send("The will of The Devil Be'lal overcomes you.\n")
        handler_game.act("The will of The Devil Be'lal overcomes $n.", ch, None, None, merc.TO_ROOM)
        duration = game_utils.number_fuzzy(ch.level)
        ch.affect_add(shout("darkshout", duration, merc.APPLY_DAMROLL, 20))
        ch.affect_add(shout("darkshout", duration, merc.APPLY_HITROLL, 20))
    elif devil == DARKSHOUT_ISHMAEL:
        ch.send("The will of The Devil Ishmael overcomes you.\n")
        handler_game.act("The will of The Devil Ishmael overcomes $n.", ch, None, None, merc.TO_ROOM)
        duration = game_utils.number_fuzzy(game_utils.c_div(ch.level, 4))
        ch.affect_add(shout("darkshout", duration, state.APPLY_DAM_MOD, -50))
    elif devil == DARKSHOUT_AGAMEMNON:
        ch.send("The fiery hand of Agamemnon cauterizes your wounds.\n")
        handler_game.act("The fiery hand of Agamemnon cauterizes $n's wounds.", ch, None, None, merc.TO_ROOM)
        ch.hit = min(ch.hit + 1000, ch.max_hit)
        fight.update_pos(ch)
        for wound in ("impale", "boneshatter", "gouge", "crossslice"):
            if ch.is_affected(wound):
                ch.affect_strip(wound)
    elif devil == DARKSHOUT_MEPHISTOPHELES:
        ch.send("The will of The Archdevil Mephistopheles overcomes you.\n")
        handler_game.act("The will of The Archdevil Mephistopheles overcomes $n.", ch, None, None, merc.TO_ROOM)
    elif devil == DARKSHOUT_BAALZEBUB:
        ch.send("The Archdevil Baalzebub sends forth a nightwalker to aid you.\n")
        handler_game.act("A shadowy nightwalker appears.", ch, None, None, merc.TO_ROOM)
        _nightwalker(ch)
    elif devil == DARKSHOUT_NECRUVIAN:
        ch.send("The will of The Lich Necruvian overcomes you.\n")
        handler_game.act("The will of The Lich Necruvian overcomes $n.", ch, None, None, merc.TO_ROOM)
    elif devil == DARKSHOUT_THANATOS:
        ch.send("The will of Thanatos overcomes you.\n")
        handler_game.act("The will of Thanatos overcomes $n.", ch, None, None, merc.TO_ROOM)
        duration = game_utils.number_fuzzy(game_utils.c_div(ch.level, 3))
        ch.affect_add(shout("darkshout", duration, merc.APPLY_DAMROLL, 35))
        ch.affect_add(shout("darkshout", duration, merc.APPLY_HITROLL, 35))
    else:
        ch.send("The will of Baal overcomes you.\n")
        handler_game.act("The will of Baal overcomes $n.", ch, None, None, merc.TO_ROOM)
    marks = {
        DARKSHOUT_MEPHISTOPHELES: "grants a chance for an additional attack",
        DARKSHOUT_BAAL: "relentlessly assaulting those with good hearts",
        DARKSHOUT_NECRUVIAN: "siphoning the souls of good-aligned beings",
        DARKSHOUT_BAALZEBUB: "prevents usage of darkshout",
    }
    if devil in marks:
        af = shout("darkshout", game_utils.number_fuzzy(game_utils.c_div(ch.level, 2)), merc.APPLY_NONE, devil)
        state.affect(af).affect_list_msg = marks[devil]
        ch.affect_add(af)
    state.improve(ch, "darkshout", True, 1)


api.register("darkshout", do_darkshout, pos=merc.POS_STANDING, show=1)


# --- dent ------------------------------------------------------------------------------------


def do_dent(ctx: api.CommandCtx) -> None:
    """KBK tracerah.c do_dent 1736-1795: a mace smashes a piece of the foe's
    armor (named by the argument). Energy and a brand are unharmed."""
    state = api.pack_module("kbk/lib/state.py")
    ch = ctx.ch
    chance = state.skill(ch, "dent")
    if chance == 0:
        ch.send("You don't know how to properly dent an opponents armor.\n")
        return
    victim = ch.fighting
    if victim is None:
        ch.send("But you aren't fighting anyone!\n")
        return
    mace = ch.get_eq("main_hand")
    if mace is None or mace.value[0] != "mace":
        ch.send("You need a mace in your primary hand to dent with.\n")
        return
    state_checks.WAIT_STATE(ch, merc.PULSE_VIOLENCE)

    def wild() -> None:
        handler_game.act(
            "You swing wildly at $N's armor, but fail to make contact with anything.", ch, None, victim, merc.TO_CHAR
        )
        handler_game.act(
            "$n swings wildly at your armor, but fails to make contact with anything.", ch, None, victim, merc.TO_VICT
        )
        handler_game.act(
            "$n swings wildly at $N's armor, but fails to make contact with anything.",
            ch,
            None,
            victim,
            merc.TO_NOTVICT,
        )

    if game_utils.number_percent() < chance - 70:
        item = victim.get_item_wear(ctx.rest)
        if item is None:
            wild()
            return
        if (item.material or "").lower() == "energy" or item.equipped_to == "brand":
            handler_game.act(
                "Your mace makes contact with $p, but it seems unaffected.", ch, item, victim, merc.TO_CHAR
            )
            handler_game.act("$n's mace makes contact with $p, but it seems unaffected.", ch, item, None, merc.TO_ROOM)
            return
        if item.item_type == merc.ITEM_WEAPON:
            handler_game.act("You smash your mace into $p, shattering it into pieces.", ch, item, victim, merc.TO_CHAR)
            handler_game.act("$n smashes $s mace into $p, shattering it into pieces.", ch, item, None, merc.TO_ROOM)
        else:
            handler_game.act("You dent $p with your mace, destroying it.", ch, item, victim, merc.TO_CHAR)
            handler_game.act("$n dents $p with $s mace, destroying it.", ch, item, None, merc.TO_ROOM)
        state.add_wait_state(ch, merc.PULSE_VIOLENCE)
        victim.raw_unequip(item)
        item.extract()
        state.improve(ch, "dent", True, 4)
    else:
        wild()
        state.improve(ch, "dent", False, 3)


api.register("dent", do_dent, pos=merc.POS_FIGHTING, show=1)


# --- blackjack -------------------------------------------------------------------------------


def do_blackjack(ctx: api.CommandCtx) -> None:
    """KBK tracerah.c do_blackjack 1865-2019: a heavy sack to the head puts
    one to sleep. Each try leaves the victim on guard (black guard) for 6
    hours."""
    extra = api.pack_module("kbk/lib/extra_helpers.py")
    handler = api.pack_module("kbk/lib/sys_handler.py")
    fight_lib = api.pack_module("kbk/lib/fight.py")
    state = api.pack_module("kbk/lib/state.py")
    helpers = api.pack_module("kbk/lib/skills_fight_helpers.py")
    ch = ctx.ch
    arg = ctx.word()
    chance = state.skill(ch, "blackjack")
    if chance == 0:
        ch.send("You don't know how to blackjack people.\n")
        return
    if not arg:
        ch.send("Blackjack who?\n")
        return
    victim = ch.get_char_room(arg)
    if victim is None:
        ch.send("They aren't here.\n")
        return
    if victim is ch:
        ch.send("Amusing, but not possible.\n")
        return
    if fight.is_safe(ch, victim):
        return
    if helpers.check_chargeset(ch, victim):
        return
    if ch.is_pc:
        api.pack_module("kbk/lib/sys_fight.py").update_pc_last_fight(ch, victim)
    size = victim.size - ch.size
    if size > 2:
        ch.send("%s is too large for you to blackjack.\n" % victim.name)
        return
    if victim.position == merc.POS_SLEEPING:
        ch.send("They are already sleeping.\n")
        return
    if victim.is_affected("blackjack"):
        ch.send("They are already blackjacked.\n")
        return
    if victim.is_affected("black guard"):
        ch.send("They are guarding their head too well right now.\n")
        return
    if size > 0:
        chance -= 5 * size
    if victim.is_affected("haste"):
        chance -= 10
    if ch.is_affected("haste"):
        chance += 10
    if victim.get_eq("head") is not None:
        chance -= 10
    if victim.is_affected("cloak"):  # KBK's gsn_cloak_form
        chance += 10
    if victim.position == merc.POS_FIGHTING:
        chance -= 45
    improved = state.skill(ch, "improved blackjack") == 100
    if improved:
        chance = next(
            (value for below, value in ((40, 70), (50, 75), (60, 80), (70, 85), (80, 90), (90, 95)) if chance < below),
            100,
        )
    chance = game_utils.c_div(chance * 8, 10)
    if ch.level == merc.MAX_LEVEL:
        chance = 100
    victim.affect_add(
        handler.init_affect(
            "black guard",
            51,
            6,
            aftype=state.AFT_INVIS,
            owner=state.original_name(ch),
        )
    )
    if game_utils.number_percent() < chance:
        handler_game.act("You whack $N over the head with a heavy looking sack. Ouch.", ch, None, victim, merc.TO_CHAR)
        handler_game.act(
            "$n whacks $N over the head with a heavy looking sack. Ouch.", ch, None, victim, merc.TO_NOTVICT
        )
        victim.send("You feel a sudden pain erupt through the back of your skull.\n")
        if improved:
            victim.send("You feel the pain push agonizingly forward through your head, numbing your brain.\n")
        fight.stop_fighting(victim, True)
        victim.position = merc.POS_SLEEPING
        victim.affect_add(
            handler.init_affect(
                "blackjack",
                51,
                4 if improved else 2,
                bitvector=AffectFlag.SLEEP,
                aftype=state.AFT_MALADY,
                owner=state.original_name(ch),
                msg="inflicts sleep",
            ),
        )
        if improved:
            victim.affect_add(
                handler.init_affect(
                    "confuse",
                    53,
                    2,
                    aftype=state.AFT_MALADY,
                    msg="inflicts a confused state",
                )
            )
            victim.send("The impact against your skull leaves you dazed and confused.\n")
            handler_game.act("Your brutal head impact leaves $N dazed and confused.", ch, None, victim, merc.TO_CHAR)
            handler_game.act(
                "The brutal impact leaves $N appearing dazed and confused.", ch, None, victim, merc.TO_NOTVICT
            )
        state.improve(ch, "blackjack", True, 3)
        state_checks.WAIT_STATE(ch, 2 * merc.PULSE_VIOLENCE)
        return
    handler_game.act("You attempt to blackjack $N but fail.", ch, None, victim, merc.TO_CHAR)
    handler_game.act("$n attempts to blackjack $N but misses.", ch, None, victim, merc.TO_NOTVICT)
    handler_game.act("$n hits you over the head with a heavy sack.", ch, None, victim, merc.TO_VICT)
    state.improve(ch, "blackjack", False, 2)
    fight_lib.damage_new(
        ch,
        victim,
        85,
        "blackjack",
        merc.DAM_BASH,
        True,
        fight_lib.HIT_UNBLOCKABLE,
        fight_lib.HIT_NOADD,
        fight_lib.HIT_NOMULT,
        "blow to the head",
    )
    state_checks.WAIT_STATE(ch, 2 * merc.PULSE_VIOLENCE)
    if victim.is_pc:
        extra.myell(victim, "Help! %s tried to blackjack me!" % state_checks.PERS(ch, victim))
        fight.multi_hit(ch, victim, merc.TYPE_UNDEFINED)


api.register("blackjack", do_blackjack, pos=merc.POS_STANDING, show=0)
api.register("bj", do_blackjack, pos=merc.POS_STANDING, show=0)


# --- garrotte --------------------------------------------------------------------------------


def do_garrotte(ctx: api.CommandCtx) -> None:
    """KBK tracerah.c do_garrotte 2258-2398: a cord around the neck chokes
    one to sleep; a failure leaves the victim weaker and on guard."""
    extra = api.pack_module("kbk/lib/extra_helpers.py")
    handler = api.pack_module("kbk/lib/sys_handler.py")
    fight_lib = api.pack_module("kbk/lib/fight.py")
    state = api.pack_module("kbk/lib/state.py")
    helpers = api.pack_module("kbk/lib/skills_fight_helpers.py")
    ch = ctx.ch
    arg = ctx.word()
    chance = state.skill(ch, "garrotte")
    if chance == 0:
        ch.send("You have no clue how to use a garrotte.\n")
        return
    victim = helpers.victim_here(ch, arg)
    if victim is None:
        ch.send("They aren't here.\n")
        return
    if victim is ch:
        ch.send("Just go to sleep.\n")
        return
    if victim.is_affected("garrotte") and not state_checks.IS_AWAKE(victim):
        ch.send("They are already lying on the ground unconcious.\n")
        return
    if fight.is_safe(ch, victim):
        return
    if helpers.check_chargeset(ch, victim):
        return
    api.pack_module("kbk/lib/sys_fight.py").update_pc_last_fight(ch, victim)
    if victim.is_affected("preparation"):  # KBK's gsn_asscounter
        handler_game.act(
            "Seeing $N's attack coming, you grab $S arm and throw $M to the ground.", victim, None, ch, merc.TO_CHAR
        )
        handler_game.act(
            "$n senses your attack and grabs your arm, throwing you to the ground.", victim, None, ch, merc.TO_VICT
        )
        state_checks.WAIT_STATE(ch, 2 * merc.PULSE_VIOLENCE)
        fight_lib.damage(victim, ch, state.damroll(victim) * 2, "throw", merc.DAM_BASH, True)
        victim.affect_strip("preparation")
        return
    if victim.is_affected("garrotte") or victim.is_affected("garrotte timer"):
        handler_game.act("$N is alert and too prepared to get up close.", ch, None, victim, merc.TO_CHAR)
        return
    chance = game_utils.c_div(chance, 2)
    if not victim.can_see(ch):
        chance += 25
    if victim.position == merc.POS_FIGHTING:
        chance = game_utils.c_div(chance, 2)
    chance += ch.stat(merc.STAT_DEX) - victim.stat(merc.STAT_DEX)
    chance += game_utils.c_div(ch.stat(merc.STAT_STR), 5)
    if state.char(ch).pause == 0:
        chance += 10
    pause = state.char(victim).pause
    chance += 10 if pause == 0 else -pause
    if ch.is_affected(AffectFlag.HASTE):
        chance += 5
    if victim.is_affected(AffectFlag.HASTE):
        chance -= 5
    if state.cabal_outer_guard(victim) or state.cabal_guard(victim) or victim.is_immortal():
        chance = 0
    chance = min(chance, 85)
    if game_utils.number_percent() > chance:
        duration = game_utils.number_range(1, 5)
        modifier = -game_utils.number_range(4, 6)
        af = handler.init_affect(
            "garrotte timer",
            ch.level,
            duration,
            location=merc.APPLY_CON,
            modifier=modifier,
            aftype=state.AFT_SKILL,
        )
        state.affect(af).name = "garrotte"
        victim.affect_add(af)
        fight_lib.damage(ch, victim, -modifier * game_utils.number_range(30, 50), "garrotte", merc.DAM_BASH, True)
        af.location = merc.APPLY_HITROLL
        af.modifier = game_utils.c_div(-state.hitroll(victim), 3)
        victim.affect_add(af)
        state.improve(ch, "garrotte", False, 2)
        state_checks.WAIT_STATE(ch, merc.PULSE_VIOLENCE * 2)
        if ch.is_pc and victim.is_pc:
            extra.myell(victim, "Help! %s is trying to choke me with a cord!" % state_checks.PERS(ch, victim))
        if victim.in_room is not None:  # the cord may have killed
            fight.multi_hit(victim, ch, merc.TYPE_UNDEFINED)
        return
    handler_game.act(
        "Catching $N off guard, you manage to slip a length of cord around $S neck and pull it tight.",
        ch,
        None,
        victim,
        merc.TO_CHAR,
    )
    handler_game.act(
        "Catching you off guard, $n slips a length of cord around your neck and pulls it tight.",
        ch,
        None,
        victim,
        merc.TO_VICT,
    )
    handler_game.act(
        "Catching $N off guard, $n slips a length of cord around $N's neck and pulls it tight.",
        ch,
        None,
        victim,
        merc.TO_NOTVICT,
    )
    if victim.position == merc.POS_FIGHTING:
        fight.stop_fighting(victim, True)
    victim.affect_add(
        handler.init_affect(
            "garrotte",
            ch.level,
            game_utils.number_range(2, 3),
            bitvector=AffectFlag.SLEEP,
            aftype=state.AFT_MALADY,
            msg="knocked unconscious",
        ),
    )
    victim.position = merc.POS_SLEEPING
    state.improve(ch, "garrotte", True, 2)
    state_checks.WAIT_STATE(ch, merc.PULSE_VIOLENCE * 3)


api.register("garrotte", do_garrotte, pos=merc.POS_STANDING, show=1)


# --- intercept -------------------------------------------------------------------------------


def do_intercept(ctx: api.CommandCtx) -> None:
    """KBK tracerah.c do_intercept 2429-2473: a thief turns on or off the
    lasting mark (intercept) that KBK's steal reads."""
    handler = api.pack_module("kbk/lib/sys_handler.py")
    state = api.pack_module("kbk/lib/state.py")
    ch = ctx.ch
    argument = ctx.rest
    if ch.is_npc() or state.skill(ch, "intercept") == 0:
        ch.send("You don't know how to do that.\n")
        return
    if not argument:
        ch.send("Syntax: intercept <on/off>\n")
        return
    if argument.lower() == "on":
        if ch.is_affected("intercept"):
            return
        af = handler.init_affect("intercept", ch.level, -1, aftype=state.AFT_INVIS)
        state.affect(af).strippable = False
        ch.affect_add(af)
        ch.send("You will now attempt to intercept items from other thieves.\n")
    elif argument.lower() == "off":
        if ch.is_affected("intercept"):
            ch.affect_strip("intercept")
        ch.send("You will no longer attempt to intercept items from other thieves.\n")
    else:
        ch.send("Syntax: intercept <on/off>\n")


api.register("intercept", do_intercept, pos=merc.POS_STANDING, show=0)
