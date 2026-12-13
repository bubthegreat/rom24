"""KBK's versions of stock's fight commands (KBK fight.c): berserk, bash, dirt,
trip, kill, murder, backstab, rescue, kick, disarm, slay and flee. Each takes
the place of core's command of that name: KBK's C differs from stock's in its
numbers, its messages, its yells for help and its counters (the assassin's
preparation, the shields, the cheap shot, the parting blow).

A skill that is not here yet reads 0 (state.skill), and an affect that nothing
gives yet is never on anyone, so those parts wait for their port."""

from __future__ import annotations

import logging
from typing import TYPE_CHECKING, cast

from rom24 import api, const, fight, game_utils, handler_ch, handler_game, instance, merc, state_checks
from rom24.flags import ActFlag, AffectFlag, ExitFlag, OffFlag, RoomFlag

if TYPE_CHECKING:
    from rom24.handler_npc import Npc
    from rom24.handler_room import Room
    from rom24.living import Living

logger = logging.getLogger(__name__)

MOB_VNUM_ENFORCER = 4524  # KBK merc.h 864
MOB_VNUM_CENTURION = 8102  # KBK merc.h 884
NO_DIR = 10  # KBK do_flee: no direction asked


def _vnum(ch: Living) -> int:
    return cast("Npc", ch).vnum if ch.is_npc() else 0


def _beats(name: str) -> int:
    return const.skill_table[name].beats


def _strangers(ch: Living, victim: Living) -> bool:
    """KBK's test before a victim yells: two players, one of them not yet
    fighting."""
    return ch.is_pc and victim.is_pc and (victim.fighting is None or ch.fighting is None)


def _malady(name: str, level: int, duration: int, location: int, modifier: int, bitvector: int = 0) -> handler_game.AFFECT_DATA:
    """KBK init_affect with where TO_AFFECTS and aftype AFT_MALADY."""
    state = api.pack_module("kbk/lib/state.py")
    af = handler_game.AFFECT_DATA(
        where=merc.TO_AFFECTS, type=name, level=level, duration=duration, location=location, modifier=modifier,
        bitvector=AffectFlag(bitvector),
    )
    state.affect(af).aftype = state.AFT_MALADY
    return af


def _room_affected(room: Room | None, name: str) -> bool:
    """KBK IS_ROOM_AFFECTED(room, AFF_ROOM_WALL_THORNS) (merc.h 1226, 3292)."""
    raffects = api.pack_module("kbk/lib/room_affects_helpers.py")
    bits = {"wall of thorns": raffects.AFF_ROOM_WALL_THORNS}
    return bool(raffects.room_affected(room, bits[name]))


def check_cutoff(ch: Living, victim: Living) -> bool:
    """KBK extra.c check_cutoff 3899-3942: ``victim``'s long weapon cuts off
    ``ch``'s flight. (KBK's WAIT_STATE after its return never runs.)"""
    state = api.pack_module("kbk/lib/state.py")
    chance = state.skill(victim, "cutoff")
    if chance == 0:
        return False
    weapon = victim.get_eq("main_hand")
    if weapon is None or weapon.value[0] not in ("polearm", "staff", "spear"):
        return False
    if not victim.can_see(ch):
        chance -= 30
    chance += victim.level - ch.level
    chance = min(chance, 65)
    if game_utils.number_percent() < chance:
        handler_game.act("$n's route of escape is cut off by $p.", ch, weapon, victim, merc.TO_VICT)
        handler_game.act("Your route of escape is cut off by $p.", ch, weapon, victim, merc.TO_CHAR)
        handler_game.act("$n's route of escape is cut off by $p.", ch, weapon, victim, merc.TO_NOTVICT)
        state.improve(victim, "cutoff", True, 1)
        return True
    handler_game.act("You fail to cut off $n's route of escape.", ch, weapon, victim, merc.TO_VICT)
    state.improve(victim, "cutoff", False, 2)
    return False


# --- berserk ---------------------------------------------------------------------------


def do_berserk(ctx: api.CommandCtx) -> None:
    """KBK fight.c do_berserk 5054-5141: it costs 100 mana (25 when it
    fails), heals four times one's levels, and gives 10 hitroll and damroll
    and 150 armor class for 4 to 9 hours."""
    ch = ctx.ch
    state = api.pack_module("kbk/lib/state.py")
    helpers = api.pack_module("kbk/lib/skills_fight_helpers.py")
    chance = state.skill(ch, "berserk")
    if (
        chance == 0
        or (ch.is_npc() and not helpers.off(ch, OffFlag.BERSERK))
        or (ch.is_pc and ch.level < helpers.skill_level(ch, "berserk"))
    ):
        ch.send("You turn red in the face, but nothing happens.\n")
        return
    if ch.is_affected(AffectFlag.BERSERK) or ch.is_affected("berserk") or ch.is_affected("frenzy"):
        ch.send("You get a little madder.\n")
        return
    if ch.is_affected(AffectFlag.CALM):
        ch.send("You're feeling to mellow to berserk.\n")
        return
    if ch.is_affected(AffectFlag.SLOW):
        ch.send("You're feeling way too lethargic to berserk.\n")
        return
    if ch.mana < 100:
        ch.send("You can't get up enough energy.\n")
        return
    if ch.position == merc.POS_FIGHTING:
        chance += 10
    hp_percent = 0 if ch.max_hit == 0 else game_utils.c_div(100 * ch.hit, ch.max_hit)
    chance += 25 - game_utils.c_div(hp_percent, 2)
    if game_utils.number_percent() < chance:
        helpers.wait_state(ch, merc.PULSE_VIOLENCE)
        ch.mana -= 100
        ch.move = int(ch.move / 1.2)
        ch.hit += (helpers.drain(ch) + ch.level) * 4
        ch.hit = min(ch.hit, ch.max_hit)
        ch.send("Your pulse races as you are consumed by rage!\n")
        handler_game.act("$n gets a wild look in $s eyes.", ch, None, None, merc.TO_ROOM)
        state.improve(ch, "berserk", True, 2)
        duration = game_utils.number_range(4, 9)
        for location, modifier in (
            (merc.APPLY_HITROLL, 10),
            (merc.APPLY_DAMROLL, 10),
            (merc.APPLY_AC, int(-2 * helpers.AC_PER_ONE_PERCENT_DECREASE_DAMAGE)),
        ):
            af = handler_game.AFFECT_DATA(
                where=merc.TO_AFFECTS, type="berserk", level=ch.level, duration=duration, location=location,
                modifier=modifier, bitvector=AffectFlag.BERSERK,
            )
            state.affect(af).aftype = state.AFT_SKILL
            ch.affect_add(af)
    else:
        helpers.wait_state(ch, merc.PULSE_VIOLENCE)
        ch.mana -= 25
        ch.send("Your pulse speeds up, but nothing happens.\n")
        state.improve(ch, "berserk", False, 2)


# --- bash -------------------------------------------------------------------------------


def do_bash(ctx: api.CommandCtx) -> None:
    """KBK fight.c do_bash 5143-5281. Against stock: a charmed mob does not
    bash, no rule against stealing a kill, the protective shield, the
    assassin's preparation and wraithform stop it, size counts 20 a step
    when smaller, haste on the victim takes 40, drained levels count, a
    player yells for help, a victim waits 2 rounds (not dazed), and a
    failure may give the victim a cheap shot."""
    ch = ctx.ch
    arg = ctx.word()
    fight_k = api.pack_module("kbk/lib/fight.py")
    state = api.pack_module("kbk/lib/state.py")
    helpers = api.pack_module("kbk/lib/skills_fight_helpers.py")
    chance = state.skill(ch, "bash")
    if (
        chance == 0
        or (ch.is_npc() and not helpers.off(ch, OffFlag.BASH))
        or (ch.is_pc and ch.level < helpers.skill_level(ch, "bash"))
    ):
        ch.send("Bashing? What's that?\n")
        return
    if ch.is_npc() and ch.is_affected(AffectFlag.CHARM):
        return
    victim = helpers.victim_of(ch, arg)
    if victim is None:
        return
    if victim.position < merc.POS_FIGHTING:
        handler_game.act("You'll have to let $M get back up first.", ch, None, victim, merc.TO_CHAR)
        return
    if victim == ch:
        ch.send("You try to bash your brains out, but fail.\n")
        return
    if fight.is_safe(ch, victim):
        return
    if ch.is_affected(AffectFlag.CHARM) and ch.master == victim.instance_id:
        handler_game.act("But $N is your friend!", ch, None, victim, merc.TO_CHAR)
        return
    if victim.is_affected("protective shield"):
        handler_game.act("$N's bash seems to slide around you.", victim, None, ch, merc.TO_CHAR)
        handler_game.act("$N's bash seems to slide around $n.", victim, None, ch, merc.TO_NOTVICT)
        handler_game.act("Your bash seems to slide around $n.", victim, None, ch, merc.TO_VICT)
        helpers.wait_state(ch, int(merc.PULSE_VIOLENCE * 0.5))
        return
    if victim.is_affected("preparation"):  # KBK's gsn_asscounter
        handler_game.act("You deftly sidestep $N's bash, throwing them to the ground.", victim, None, ch, merc.TO_CHAR)
        handler_game.act("$n quickly dodges $N's bash, throwing $s down in the process.", victim, None, ch, merc.TO_NOTVICT)
        handler_game.act("$n deftly dodges your bash, throwing you to the ground in the process.", victim, None, ch, merc.TO_VICT)
        helpers.wait_state(ch, 2 * merc.PULSE_VIOLENCE)
        dam = victim.level * 2 + game_utils.number_percent() * 2 - 50
        fight_k.damage(victim, ch, dam, "throw", merc.DAM_BASH, True)
        victim.affect_strip("preparation")
        return
    if victim.is_affected("wraithform"):
        handler_game.act("$N's tries to bash you but stumbles through thin air.", victim, None, ch, merc.TO_CHAR)
        handler_game.act("$N's tries to bash $n but stumbles through thin air.", victim, None, ch, merc.TO_NOTVICT)
        handler_game.act("You stumble as you try to bash $n but stumble through thin air.", victim, None, ch, merc.TO_VICT)
        helpers.wait_state(ch, merc.PULSE_VIOLENCE)
        return

    chance += game_utils.c_div(ch.carry_weight, 250)
    chance -= game_utils.c_div(victim.carry_weight, 200)
    if ch.size < victim.size:
        chance += (ch.size - victim.size) * 20
    else:
        chance += (ch.size - victim.size) * 10
    chance += ch.stat(merc.STAT_STR)
    chance -= game_utils.c_div(victim.stat(merc.STAT_DEX) * 4, 3)
    chance -= game_utils.c_div(helpers.get_ac(victim, merc.AC_BASH), 25)
    if helpers.off(ch, OffFlag.FAST) or ch.is_affected(AffectFlag.HASTE):
        chance += 10
    if helpers.off(victim, OffFlag.FAST) or victim.is_affected(AffectFlag.HASTE):
        chance -= 40
    chance += helpers.drain(ch) + ch.level - victim.level - helpers.drain(victim)
    if _strangers(ch, victim):
        helpers.myell(victim, "Help! %s is bashing me!" % state_checks.PERS(ch, victim))
    if victim.is_pc and chance < state.skill(victim, "dodge"):
        chance -= 3 * (state.skill(victim, "dodge") - chance)

    if game_utils.number_percent() < chance:
        handler_game.act("$n sends you sprawling with a powerful bash!", ch, None, victim, merc.TO_VICT)
        handler_game.act("You slam into $N, and send $M flying!", ch, None, victim, merc.TO_CHAR)
        handler_game.act("$n sends $N sprawling with a powerful bash.", ch, None, victim, merc.TO_NOTVICT)
        state.improve(ch, "bash", True, 1)
        helpers.wait_state(victim, 2 * merc.PULSE_VIOLENCE)
        dam = game_utils.number_range(2, 2 + 2 * ch.size + game_utils.c_div(chance, 20))
        fight_k.damage(ch, victim, dam, "bash", merc.DAM_BASH, True)
        helpers.wait_state(ch, _beats("bash"))
        victim.position = merc.POS_RESTING
    else:
        fight_k.damage(ch, victim, 0, "bash", merc.DAM_BASH, False)
        handler_game.act("You fall flat on your face!", ch, None, victim, merc.TO_CHAR)
        handler_game.act("$n falls flat on $s face.", ch, None, victim, merc.TO_NOTVICT)
        handler_game.act("You evade $n's bash, causing $m to fall flat on $s face.", ch, None, victim, merc.TO_VICT)
        helpers.check_cheap_shot(victim, ch)
        state.improve(ch, "bash", False, 1)
        ch.position = merc.POS_RESTING
        helpers.wait_state(ch, _beats("bash"))
    fight.check_killer(ch, victim)


# --- dirt -------------------------------------------------------------------------------


_TERRAIN = {
    merc.SECT_INSIDE: -20, merc.SECT_CITY: -10, merc.SECT_FIELD: 5, merc.SECT_MOUNTAIN: -10, merc.SECT_DESERT: 10,
}
_NO_DIRT = (merc.SECT_WATER_SWIM, merc.SECT_WATER_NOSWIM, merc.SECT_AIR)


def do_dirt(ctx: api.CommandCtx) -> None:
    """KBK fight.c do_dirt 5283-5453 (the skill "dirt kicking"). Against
    stock: the enforcer kicks dirt too, the shield of dust stops it, haste
    on the victim takes 30, drained levels count, it strikes true (DAM_
    TRUESTRIKE), a player yells, and the blindness is a malady of no hours
    (it ends at the next tick)."""
    ch = ctx.ch
    arg = ctx.word()
    fight_k = api.pack_module("kbk/lib/fight.py")
    state = api.pack_module("kbk/lib/state.py")
    helpers = api.pack_module("kbk/lib/skills_fight_helpers.py")
    chance = state.skill(ch, "dirt kicking")
    if (
        chance == 0
        or (ch.is_npc() and not helpers.off(ch, OffFlag.DIRT_KICK) and _vnum(ch) != MOB_VNUM_ENFORCER)
        or (ch.is_pc and ch.level < helpers.skill_level(ch, "dirt kicking"))
    ):
        ch.send("You get your feet dirty.\n")
        return
    if not arg:
        victim = ch.fighting
        if victim is None:
            ch.send("But you aren't in combat!\n")
            return
    else:
        victim = ch.get_char_room(arg)
        if victim is None:
            ch.send("They aren't here.\n")
            return
    if victim.is_affected(AffectFlag.BLIND):
        handler_game.act("$E's already been blinded.", ch, None, victim, merc.TO_CHAR)
        return
    if victim.position == merc.POS_SLEEPING:
        ch.send("Their eyes are closed.\n")
        return
    if victim == ch:
        ch.send("Very funny.\n")
        return
    if fight.is_safe(ch, victim):
        return
    if ch.is_affected(AffectFlag.CHARM) and ch.master == victim.instance_id:
        handler_game.act("But $N is such a good friend!", ch, None, victim, merc.TO_CHAR)
        return
    if victim.is_affected("shield of dust"):
        handler_game.act("Your dirt is blocked by $N's shield of dust!", ch, None, victim, merc.TO_CHAR)
        handler_game.act("$n kicks dirt at you but it is stoped by your shield of dust!", ch, None, victim, merc.TO_VICT)
        handler_game.act("$n's dirt is deflected by $N's shield of dust!", ch, None, victim, merc.TO_NOTVICT)
        return

    chance += ch.stat(merc.STAT_DEX)
    chance -= 2 * victim.stat(merc.STAT_DEX)
    if helpers.off(ch, OffFlag.FAST) or ch.is_affected(AffectFlag.HASTE):
        chance += 10
    if helpers.off(victim, OffFlag.FAST) or victim.is_affected(AffectFlag.HASTE):
        chance -= 30
    chance += (helpers.drain(ch) + ch.level - victim.level - helpers.drain(victim)) * 2
    if chance % 5 == 0:  # KBK: "sloppy hack to prevent false zeroes"
        chance += 1
    sector = cast("Room", ch.in_room).sector_type  # Room: ch is in the victim's room
    if sector in _NO_DIRT:
        chance = 0
    else:
        chance += _TERRAIN.get(sector, 0)
    if chance == 0:
        ch.send("There isn't any dirt to kick.\n")
        return

    if game_utils.number_percent() < chance:
        handler_game.act("$n is blinded by the dirt in $s eyes!", victim, None, None, merc.TO_ROOM)
        handler_game.act("$n kicks dirt in your eyes!", ch, None, victim, merc.TO_VICT)
        if _strangers(ch, victim):
            helpers.myell(victim, "Help! Someone just kicked dirt in my eyes!")
        fight_k.damage(ch, victim, game_utils.number_range(2, 5), "dirt kicking", fight_k.DAM_TRUESTRIKE, True)
        victim.send("You can't see a thing!\n")
        state.improve(ch, "dirt kicking", True, 2)
        helpers.wait_state(ch, _beats("dirt kicking"))
        victim.affect_add(
            _malady("dirt kicking", ch.level + helpers.drain(ch), 0, merc.APPLY_HITROLL, -4, AffectFlag.BLIND)
        )
    else:
        if _strangers(ch, victim):
            if game_utils.number_range(0, 1) == 0:
                text = "Help! %s just tried to kick dirt in my eyes!" % state_checks.PERS(ch, victim)
            else:
                text = "Die, %s you dirty fool!" % state_checks.PERS(ch, victim)
            helpers.myell(victim, text)
        fight_k.damage(ch, victim, 0, "dirt kicking", merc.DAM_NONE, True)
        state.improve(ch, "dirt kicking", False, 2)
        helpers.wait_state(ch, _beats("dirt kicking"))
    fight.check_killer(ch, victim)


# --- trip -------------------------------------------------------------------------------


def do_trip(ctx: api.CommandCtx) -> None:
    """KBK fight.c do_trip 5455-5594. Against stock: the enforcer trips too,
    earthbind brings a flyer down to be tripped, the assassin's preparation
    breaks the tripper's leg, haste on the victim takes 40, drained levels
    count, a player yells, the victim waits 2 rounds, and a downstrike and a
    cheap shot may follow."""
    ch = ctx.ch
    arg = ctx.word()
    fight_k = api.pack_module("kbk/lib/fight.py")
    state = api.pack_module("kbk/lib/state.py")
    helpers = api.pack_module("kbk/lib/skills_fight_helpers.py")
    chance = state.skill(ch, "trip")
    if (
        chance == 0
        or (ch.is_npc() and not helpers.off(ch, OffFlag.TRIP) and _vnum(ch) != MOB_VNUM_ENFORCER)
        or (ch.is_pc and ch.level < helpers.skill_level(ch, "trip"))
    ):
        ch.send("Tripping?  What's that?\n")
        return
    victim = helpers.victim_of(ch, arg)
    if victim is None:
        return
    if fight.is_safe(ch, victim):
        return
    if victim.is_affected(AffectFlag.FLYING) and not victim.is_affected("earthbind"):
        handler_game.act("$S feet aren't on the ground.", ch, None, victim, merc.TO_CHAR)
        return
    if victim.position < merc.POS_FIGHTING:
        handler_game.act("$N is already down.", ch, None, victim, merc.TO_CHAR)
        return
    if victim == ch:
        ch.send("You fall flat on your face!\n")
        helpers.wait_state(ch, 2 * _beats("trip"))
        handler_game.act("$n trips over $s own feet!", ch, None, None, merc.TO_ROOM)
        return
    if victim.is_affected("preparation"):  # KBK's gsn_asscounter
        handler_game.act("You dart to the side kicking the inside of $N's knee!", victim, None, ch, merc.TO_CHAR)
        handler_game.act("$n darts to the side kicking the inside of $N's knee!", victim, None, ch, merc.TO_NOTVICT)
        handler_game.act("$n dodges your trip, then kicks the inside of your knee!", victim, None, ch, merc.TO_VICT)
        helpers.wait_state(victim, merc.PULSE_VIOLENCE)
        dam = victim.level * 2 + game_utils.number_percent() * 2 - 50
        fight_k.damage(victim, ch, dam, "legbreak", merc.DAM_BASH, True)
        if not ch.is_affected("legbreak"):
            level = victim.level
            ch.affect_add(_malady("legbreak", level, game_utils.c_div(level, 5), merc.APPLY_DEX, 1 - game_utils.c_div(level, 5)))
        victim.affect_strip("preparation")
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
        chance -= 40
    chance += (helpers.drain(ch) + ch.level - victim.level - helpers.drain(victim)) * 2

    if game_utils.number_percent() < chance:
        handler_game.act("$n trips you and you go down!", ch, None, victim, merc.TO_VICT)
        handler_game.act("You trip $N and $N goes down!", ch, None, victim, merc.TO_CHAR)
        handler_game.act("$n trips $N, sending $M to the ground.", ch, None, victim, merc.TO_NOTVICT)
        state.improve(ch, "trip", True, 1)
        if _strangers(ch, victim):
            helpers.myell(victim, "Help! %s just tripped me!" % state_checks.PERS(ch, victim))
        helpers.wait_state(victim, 2 * merc.PULSE_VIOLENCE)
        helpers.wait_state(ch, _beats("trip"))
        victim.position = merc.POS_RESTING
        fight_k.damage(ch, victim, game_utils.number_range(2, 2 + 2 * victim.size), "trip", merc.DAM_BASH, True)
        helpers.check_downstrike(ch, victim)
        helpers.check_cheap_shot(ch, victim)
    else:
        if _strangers(ch, victim):
            helpers.myell(victim, "Help! %s just tried to trip me!" % state_checks.PERS(ch, victim))
        fight_k.damage(ch, victim, 0, "trip", merc.DAM_BASH, True)
        helpers.wait_state(ch, game_utils.c_div(_beats("trip") * 2, 3))
        state.improve(ch, "trip", False, 1)
    fight.check_killer(ch, victim)


# --- kill, murder -------------------------------------------------------------------------


def do_kill(ctx: api.CommandCtx) -> None:
    """KBK fight.c do_kill 5637-5686: a player must be murdered; no rule
    against stealing a kill."""
    ch = ctx.ch
    arg = ctx.word()
    helpers = api.pack_module("kbk/lib/skills_fight_helpers.py")
    if not arg:
        ch.send("Kill whom?\n")
        return
    victim = ch.get_char_room(arg)
    if victim is None:
        ch.send("They aren't here.\n")
        return
    if victim.is_pc:
        ch.send("You must MURDER a player.\n")
        return
    if victim == ch:
        ch.send("You hit yourself.  Ouch!\n")
        fight.multi_hit(ch, ch, merc.TYPE_UNDEFINED)
        return
    if fight.is_safe(ch, victim):
        return
    if ch.is_affected(AffectFlag.CHARM) and ch.master == victim.instance_id:
        handler_game.act("$N is your beloved master.", ch, None, victim, merc.TO_CHAR)
        return
    if ch.position == merc.POS_FIGHTING:
        ch.send("You do the best you can!\n")
        return
    helpers.wait_state(ch, merc.PULSE_VIOLENCE)
    fight.multi_hit(ch, victim, merc.TYPE_UNDEFINED)


def do_murde(ctx: api.CommandCtx) -> None:
    """KBK fight.c do_murde 5688-5692."""
    ctx.ch.send("If you want to MURDER, spell it out.\n")


def do_murder(ctx: api.CommandCtx) -> None:
    """KBK fight.c do_murder 5694-5779: a charmed one or a pet does not
    murder (a centurion does), a set polearm may halt the charge, and the
    victim yells one of KBK's cries."""
    ch = ctx.ch
    arg = ctx.word()
    helpers = api.pack_module("kbk/lib/skills_fight_helpers.py")
    if not arg:
        ch.send("Murder whom?\n")
        return
    if (ch.is_affected(AffectFlag.CHARM) or (ch.is_npc() and ch.act & ActFlag.PET)) and _vnum(ch) != MOB_VNUM_CENTURION:
        return
    victim = ch.get_char_room(arg)
    if victim is None:
        ch.send("They aren't here.\n")
        return
    if victim == ch:
        ch.send("Suicide is a mortal sin.\n")
        return
    if fight.is_safe(ch, victim):
        return
    if api.pack_module("kbk/lib/skills_fight_helpers.py").check_chargeset(ch, victim):
        return
    if ch.is_affected(AffectFlag.CHARM) and ch.master == victim.instance_id:
        handler_game.act("$N is your beloved master.", ch, None, victim, merc.TO_CHAR)
        return
    if ch.position == merc.POS_FIGHTING:
        ch.send("You do the best you can!\n")
        return
    helpers.wait_state(ch, merc.PULSE_VIOLENCE)
    if ch.is_npc():
        text = "Help! I am being attacked by %s!" % ch.short_descr
    else:
        seen = state_checks.PERS(ch, victim)
        text = {
            2: "Die %s, you dirty fool!",
            3: "Help!  %s is attacking me!",
            4: "Help!  %s is attacking me!",
            5: "How dare you attack me %s!",
            6: "Help!  %s is hurting me!",
        }.get(game_utils.number_range(1, 6), "Help!  I am being attacked by %s!") % seen
    helpers.myell(victim, text)
    fight.multi_hit(ch, victim, merc.TYPE_UNDEFINED)


# --- backstab -------------------------------------------------------------------------------


def do_backstab(ctx: api.CommandCtx) -> None:
    """KBK fight.c do_backstab 5781-5942. Against stock: a mob needs no
    skill, a dagger in the second hand serves, a set polearm may halt it, a
    sleeper is always struck by one who knows the skill, the blow is
    unblockable (one_hit_new), a player yells, and a dual backstab may
    follow."""
    ch = ctx.ch
    arg = ctx.word()
    fight_k = api.pack_module("kbk/lib/fight.py")
    state = api.pack_module("kbk/lib/state.py")
    helpers = api.pack_module("kbk/lib/skills_fight_helpers.py")
    if (state.skill(ch, "backstab") == 0 or ch.level < helpers.skill_level(ch, "backstab")) and ch.is_pc:
        ch.send("You don't know how to backstab.\n")
        return
    if not arg:
        ch.send("Backstab whom?\n")
        return
    if ch.fighting is not None:
        ch.send("You're facing the wrong end.\n")
        return
    victim = ch.get_char_room(arg)
    if victim is None:
        ch.send("They aren't here.\n")
        return
    if victim == ch:
        ch.send("How can you sneak up on yourself?\n")
        return
    obj = ch.get_eq("main_hand")
    if obj is None:
        ch.send("You must be wielding a weapon to backstab.\n")
        return
    if obj.value[0] != "dagger":
        obj = state.second_weapon(ch)
        if obj is None:
            ch.send("You must be wielding a weapon to backstab.\n")
            return
    if obj.value[0] != "dagger":
        ch.send("You need to be wielding a dagger to backstab.\n")
        return
    if fight.is_safe(ch, victim):
        return
    if api.pack_module("kbk/lib/skills_fight_helpers.py").check_chargeset(ch, victim):
        return
    if victim.fighting is not None:
        ch.send("That person is moving around too much to backstab.\n")
        return
    if victim.hit < game_utils.c_div(victim.max_hit * 9, 10):
        handler_game.act("$N is hurt and suspicious ... you can't sneak up.", ch, None, victim, merc.TO_CHAR)
        return

    helpers.wait_state(ch, _beats("backstab"))
    skill = state.skill(ch, "backstab")
    yell = ch.is_pc and victim.is_pc and victim.fighting is None
    if game_utils.number_percent() < skill or (skill >= 2 and not state_checks.IS_AWAKE(victim)):
        state.improve(ch, "backstab", True, 1)
        if yell:
            _backstab_yell(ch, victim)
        fight_k.one_hit_new(
            ch, victim, "backstab", fight_k.HIT_NOSPECIALS, fight_k.HIT_UNBLOCKABLE, fight_k.HIT_NOADD,
            fight_k.HIT_NOMULT, None,
        )
    else:
        state.improve(ch, "backstab", False, 1)
        if yell:
            _backstab_yell(ch, victim)
        fight_k.damage(ch, victim, 0, "backstab", merc.DAM_NONE, True)

    if ch.level < helpers.skill_level(ch, "dual backstab"):
        return
    if victim.instance_id not in instance.characters or victim.in_room != ch.in_room:
        return  # KBK goes on with the dead victim's freed memory; here it is gone
    dual = state.skill(ch, "dual backstab")
    if game_utils.number_range(0, 3) == 0:
        if dual != 100:
            state.improve(ch, "dual backstab", False, 1)
        return
    if game_utils.number_percent() > dual + ch.level - victim.level:
        state.improve(ch, "dual backstab", False, 1)
        dam = 0
    else:
        dam = game_utils.c_div(game_utils.dice(cast("int", obj.value[1]), cast("int", obj.value[2])) * dual, 100)
        levels = helpers.drain(ch) + ch.level
        low, high = (2, 4) if levels < 35 else (2, 5) if levels < 40 else (3, 5) if levels < 45 else (10, 25) if levels < 50 else (15, 30)
        dam *= game_utils.number_range(low, high)
        dam += game_utils.c_div(ch.damroll * dual, 100)
    fight_k.damage(ch, victim, dam, "dual backstab", merc.DAM_NONE, True)


def _backstab_yell(ch: Living, victim: Living) -> None:
    helpers = api.pack_module("kbk/lib/skills_fight_helpers.py")
    seen = state_checks.PERS(ch, victim)
    if game_utils.number_range(0, 1) == 0:
        helpers.myell(victim, "Die, %s you backstabbing fool!" % seen)
    else:
        helpers.myell(victim, "Help! I'm being backstabbed by %s!" % seen)


# --- rescue, kick, disarm -------------------------------------------------------------------


def do_rescue(ctx: api.CommandCtx) -> None:
    """KBK fight.c do_rescue 5944-6010. Against stock: no rule against
    stealing a kill or rescuing outside one's group; one may not rescue
    whom one fights, or one who attacks oneself; the rescued waits 12
    beats."""
    ch = ctx.ch
    arg = ctx.word()
    state = api.pack_module("kbk/lib/state.py")
    helpers = api.pack_module("kbk/lib/skills_fight_helpers.py")
    if not arg:
        ch.send("Rescue whom?\n")
        return
    victim = ch.get_char_room(arg)
    if victim is None:
        ch.send("They aren't here.\n")
        return
    if victim == ch:
        ch.send("What about fleeing instead?\n")
        return
    if ch.is_pc and victim.is_npc():
        ch.send("Doesn't need your help!\n")
        return
    fch = victim.fighting
    if fch is None:
        ch.send("That person is not fighting right now.\n")
        return
    if fch == ch:
        ch.send("You cannot rescue someone who is attacking you!\n")
        return
    if ch.fighting == victim:
        ch.send("Rescue the person you're fighting?\n")
        return
    if fight.is_safe(ch, fch):
        return
    helpers.wait_state(ch, _beats("rescue"))
    if game_utils.number_percent() > state.skill(ch, "rescue"):
        ch.send("You fail the rescue.\n")
        state.improve(ch, "rescue", False, 1)
        return
    helpers.wait_state(victim, 12)
    handler_game.act("You rescue $N!", ch, None, victim, merc.TO_CHAR)
    handler_game.act("$n rescues you!", ch, None, victim, merc.TO_VICT)
    handler_game.act("$n rescues $N!", ch, None, victim, merc.TO_NOTVICT)
    state.improve(ch, "rescue", True, 1)
    fight.stop_fighting(fch, False)
    fight.stop_fighting(victim, False)
    fight.set_fighting(ch, fch)
    fight.set_fighting(fch, ch)


def do_kick(ctx: api.CommandCtx) -> None:
    """KBK fight.c do_kick 6012-6070: half one's levels and seven rolls;
    spike-toed boots treble it, and a follow through may come of it. (KBK's
    three-quarters for the casters asks that one class be three at once:
    never.)"""
    ch = ctx.ch
    fight_k = api.pack_module("kbk/lib/fight.py")
    state = api.pack_module("kbk/lib/state.py")
    helpers = api.pack_module("kbk/lib/skills_fight_helpers.py")
    if ch.is_pc and ch.level < helpers.skill_level(ch, "kick"):
        ch.send("You better leave the martial arts to fighters.\n")
        return
    if ch.is_npc() and not helpers.off(ch, OffFlag.KICK):
        return
    victim = ch.fighting
    if victim is None:
        ch.send("You aren't fighting anyone.\n")
        return
    helpers.wait_state(ch, _beats("kick"))
    if state.skill(ch, "kick") > game_utils.number_percent():
        levels = helpers.drain(ch) + ch.level
        dam = game_utils.c_div(levels, 2)
        for _roll in range(6):
            dam += game_utils.number_range(0, game_utils.c_div(levels, 6))
        dam += game_utils.number_range(game_utils.c_div(ch.level, 5), game_utils.c_div(ch.level, 4))
        if helpers.spike_toed_boots(ch):
            dam *= 3
        fight_k.damage(ch, victim, dam, "kick", merc.DAM_BASH, True)
        state.improve(ch, "kick", True, 1)
        helpers.check_follow_through(ch, victim, dam)
    else:
        fight_k.damage(ch, victim, 0, "kick", merc.DAM_BASH, True)
        state.improve(ch, "kick", False, 1)
    fight.check_killer(ch, victim)


def do_disarm(ctx: api.CommandCtx) -> None:
    """KBK fight.c do_disarm 6072-6209. Against stock: no level check, the
    assassin's preparation breaks the disarmer's arm, a second weapon may be
    taken, spiderhands and an unholy blessing hold on, strength resists at
    1.25, drained levels count."""
    ch = ctx.ch
    fight_k = api.pack_module("kbk/lib/fight.py")
    state = api.pack_module("kbk/lib/state.py")
    helpers = api.pack_module("kbk/lib/skills_fight_helpers.py")
    hth = 0
    chance = state.skill(ch, "disarm")
    if chance == 0:
        ch.send("You don't know how to disarm opponents.\n")
        return
    if ch.get_eq("main_hand") is None:
        hth = state.skill(ch, "hand to hand")
        if hth == 0 or (ch.is_npc() and not helpers.off(ch, OffFlag.DISARM)):
            ch.send("You must wield a weapon to disarm.\n")
            return
    if ch.is_affected(AffectFlag.BLIND):
        handler_game.act("You can't see the person to disarm them!", ch, None, None, merc.TO_CHAR)
        return
    victim = ch.fighting
    if victim is None:
        ch.send("You aren't fighting anyone.\n")
        return
    if victim.is_affected("preparation"):  # KBK's gsn_asscounter
        handler_game.act("With blinding speed you hit $N's arm, breaking it!", victim, None, ch, merc.TO_CHAR)
        handler_game.act("With blinding speed $n hits $N's arm, breaking it!", victim, None, ch, merc.TO_NOTVICT)
        handler_game.act("With blinding speed $n hits your arm, breaking it instantly!", victim, None, ch, merc.TO_VICT)
        helpers.wait_state(victim, 2 * merc.PULSE_VIOLENCE)
        dam = victim.level * 2 + game_utils.number_percent() * 2 - 50
        fight_k.damage(victim, ch, dam, "armbreak", merc.DAM_BASH, True)
        if not ch.is_affected("armbreak"):
            level = victim.level
            for location in (merc.APPLY_DEX, merc.APPLY_STR):
                ch.affect_add(_malady("armbreak", level, game_utils.c_div(level, 5), location, 1 - game_utils.c_div(level, 5)))
        victim.affect_strip("preparation")
        return
    if victim.get_eq("main_hand") is None and state.second_weapon(victim) is None:
        ch.send("Your opponent is not wielding a weapon.\n")
        return
    if victim.is_affected("spiderhands"):
        handler_game.act("You try to disarm $N, but $s hands stick to his weapon.", ch, None, victim, merc.TO_CHAR)
        handler_game.act("$n tries to disarm you, but your hands stick to your weapon.", ch, None, victim, merc.TO_VICT)
        handler_game.act("$n tries to disarm $N, but their hands stick to their weapon.", ch, None, victim, merc.TO_NOTVICT)
        return
    held = victim.get_eq("main_hand")
    if victim.is_affected("unholy affinity") and held is not None and helpers.affected_obj(held, "unholy bless"):
        handler_game.act("$N tries to disarm you, but you refuse to let go!", victim, None, ch, merc.TO_CHAR)
        handler_game.act("You try to disarm $n, but he won't let go of $s weapon!", victim, None, ch, merc.TO_VICT)
        handler_game.act("$N tries to disarm $n, but $n holds onto $s weapon!", victim, None, ch, merc.TO_NOTVICT)
        return

    ch_weapon = ch.get_weapon_skill(ch.get_weapon_sn())
    vict_weapon = victim.get_weapon_skill(victim.get_weapon_sn())
    ch_vict_weapon = ch.get_weapon_skill(victim.get_weapon_sn())
    chance = game_utils.c_div(chance * 8, 10)
    if ch.get_eq("main_hand") is None:
        chance = game_utils.c_div(chance * hth, 150)
    else:
        chance = game_utils.c_div(chance * ch_weapon, 100)
    chance += game_utils.c_div(game_utils.c_div(ch_vict_weapon, 2) - vict_weapon, 2)
    chance += ch.stat(merc.STAT_DEX)
    chance = int(chance - 1.25 * victim.stat(merc.STAT_STR))
    chance += (helpers.drain(ch) + ch.level - helpers.drain(victim) - victim.level) * 2

    helpers.wait_state(ch, _beats("disarm"))
    if game_utils.number_percent() < chance:
        helpers.disarm(ch, victim)
        state.improve(ch, "disarm", True, 1)
    else:
        handler_game.act("You fail to disarm $N.", ch, None, victim, merc.TO_CHAR)
        handler_game.act("$n tries to disarm you, but fails.", ch, None, victim, merc.TO_VICT)
        handler_game.act("$n tries to disarm $N, but fails.", ch, None, victim, merc.TO_NOTVICT)
        state.improve(ch, "disarm", False, 1)
    fight.check_killer(ch, victim)


# --- slay -----------------------------------------------------------------------------------


def do_sla(ctx: api.CommandCtx) -> None:
    """KBK fight.c do_sla 6345-6349."""
    ctx.ch.send("If you want to SLAY, spell it out.\n")


def do_slay(ctx: api.CommandCtx) -> None:
    """KBK fight.c do_slay 6351-6387: the heart stops (KBK's raw_kill,
    lib/fight.py)."""
    ch = ctx.ch
    arg = ctx.word()
    if not arg:
        ch.send("Slay whom?\n")
        return
    victim = ch.get_char_room(arg)
    if victim is None:
        ch.send("They aren't here.\n")
        return
    if ch == victim:
        ch.send("Suicide is a mortal sin.\n")
        return
    if victim.is_pc and victim.level >= ch.trust:
        ch.send("You failed.\n")
        return
    handler_game.act("You point at $M and $S heart stops!", ch, None, victim, merc.TO_CHAR)
    handler_game.act("$n points at you and your heart suddenly stops!", ch, None, victim, merc.TO_VICT)
    handler_game.act("$n points at $N and $E falls over clenching his chest!", ch, None, victim, merc.TO_NOTVICT)
    name = victim.name
    api.pack_module("kbk/lib/fight.py").raw_kill(ch, victim)
    logger.info("%s has slain %s", ch.name, name)


# --- flee -----------------------------------------------------------------------------------

_DIRS = {"north": 0, "east": 1, "south": 2, "west": 3, "up": 4, "down": 5}


def do_flee(ctx: api.CommandCtx) -> None:
    """KBK fight.c do_flee 8732-8896. Against stock: the maladies that hold
    one (aristaeia, shadowstrike, shackles, entwine, binds), a polearm that
    cuts off the way, a parting blow, a way of one's choosing (with the
    escape skill), a closed door is no bar to one who passes doors, and no
    experience is lost."""
    ch = ctx.ch
    state = api.pack_module("kbk/lib/state.py")
    helpers = api.pack_module("kbk/lib/skills_fight_helpers.py")
    victim = ch.fighting
    if victim is None:
        if ch.position == merc.POS_FIGHTING:
            ch.position = merc.POS_STANDING
        ch.send("You aren't fighting anyone.\n")
        return
    if _room_affected(ch.in_room, "wall of thorns") and api.pack_module(
        "kbk/commands/cmds_world_move1.py"
    ).check_wall_thorns(ch):
        return
    if ch.is_affected("aristaeia"):
        ch.send("You are too filled with righteous wrath to flee!\n")
        helpers.check_parting_blow(ch, victim)
        return
    if ch.is_affected("shadowstrike") and game_utils.number_percent() < 20:
        handler_game.act("$n tries to flee but the shadowy arms stop his movements.", ch, None, None, merc.TO_ROOM)
        handler_game.act("You try to flee but the shadow arms block you.", ch, None, None, merc.TO_CHAR)
        helpers.wait_state(ch, 2 * merc.PULSE_VIOLENCE)
        return
    if ch.is_affected("shackles") and game_utils.number_percent() < 20:
        handler_game.act("$n tries to flee but trips over his shackles.", ch, None, None, merc.TO_ROOM)
        handler_game.act("You try to flee but trip over your shackles.", ch, None, None, merc.TO_CHAR)
        helpers.wait_state(ch, merc.PULSE_VIOLENCE)
        helpers.check_cheap_shot(victim, ch)
        return
    if ch.is_affected("entwine"):
        handler_game.act("$n tries to flee with $s legs entwined, but trips.", ch, None, None, merc.TO_ROOM)
        handler_game.act("You try to flee with your legs entwined, but trip.", ch, None, None, merc.TO_CHAR)
        helpers.check_downstrike(victim, ch)
        helpers.check_cheap_shot(victim, ch)
        helpers.wait_state(ch, merc.PULSE_VIOLENCE)
        return
    if ch.is_affected("bloodthirst") and game_utils.number_percent() < 70:
        ch.send("You gasp for breath as you attempt to snap out of your insanity!\n")
        handler_game.act("$n gasps for breath, attempting to snap out of $s insanity!", ch, None, None, merc.TO_ROOM)
        helpers.wait_state(ch, merc.PULSE_VIOLENCE)
    if ch.is_affected("binds"):
        handler_game.act("$n attempts to flee but his bindings cause $m to trip up and fall!", ch, None, None, merc.TO_ROOM)
        handler_game.act("You attempt to flee but your bindings cause you to trip up and fall!", ch, None, None, merc.TO_CHAR)
        helpers.wait_state(ch, merc.PULSE_VIOLENCE)
        helpers.check_cheap_shot(victim, ch)
        helpers.check_parting_blow(ch, victim)
        return
    if check_cutoff(ch, victim):
        return

    arg = ctx.word().lower()
    chance = min(state.skill(ch, "escape"), 90)
    direction = _DIRS.get(arg, NO_DIR) if arg else NO_DIR
    was_in = ch.in_room
    if was_in is None:
        logger.error("In do_flee: ch->in_room is NULL.")
        return
    if chance > 0 and game_utils.number_percent() > chance and direction != NO_DIR:
        ch.send("Trying to escape...\n")

    for attempt in range(6):
        door = game_utils.number_door() % 6 if direction == NO_DIR else direction
        pexit = was_in.exit[door]
        if not pexit:
            continue
        if (
            pexit.to_room is None
            or (pexit.exit_info & ExitFlag.CLOSED and not ch.is_affected(AffectFlag.PASS_DOOR))
            or game_utils.number_range(0, ch.daze) != 0
            or (ch.is_npc() and instance.rooms[pexit.to_room].room_flags & RoomFlag.NO_MOB)
        ):
            continue
        if attempt == 0:
            helpers.check_parting_blow(ch, victim)
        handler_ch.move_char(ch, door, False)
        now_in = ch.in_room
        if now_in == was_in:
            continue
        fight.stop_fighting(ch, True)
        state.char(ch).last_fought = 0
        if ch.is_affected("owaza"):
            ch.send("Your attempt at owaza fails as you flee.\n")
            ch.affect_strip("owaza")
        if now_in is None:
            return  # a prog of the room it fled to took it out of the game
        ch.environment = was_in.instance_id
        handler_game.act("$n has fled!", ch, None, None, merc.TO_ROOM)
        ch.environment = now_in.instance_id
        if ch.is_pc:
            ch.send("You flee from combat!\n")
            if direction != NO_DIR and state.skill(ch, "escape") > 2:
                state.improve(ch, "escape", True, 1)  # KBK passes (2, TRUE): success 2, multiplier 1
        return
    ch.send("PANIC! You couldn't escape!\n")


# KBK interp.c: name, position, level, log, show. Each takes core's place.
for _name, _func, _pos, _level, _show in (
    ("kill", do_kill, merc.POS_FIGHTING, 0, 1),
    ("backstab", do_backstab, merc.POS_FIGHTING, 0, 1),
    ("bash", do_bash, merc.POS_FIGHTING, 0, 1),
    ("bs", do_backstab, merc.POS_FIGHTING, 0, 0),
    ("berserk", do_berserk, merc.POS_FIGHTING, 0, 1),
    ("dirt", do_dirt, merc.POS_FIGHTING, 0, 1),
    ("disarm", do_disarm, merc.POS_FIGHTING, 0, 1),
    ("flee", do_flee, merc.POS_FIGHTING, 0, 1),
    ("kick", do_kick, merc.POS_FIGHTING, 0, 1),
    ("murde", do_murde, merc.POS_FIGHTING, 0, 0),
    ("murder", do_murder, merc.POS_FIGHTING, 0, 1),
    ("rescue", do_rescue, merc.POS_FIGHTING, 0, 0),
    ("trip", do_trip, merc.POS_FIGHTING, 0, 1),
    ("sla", do_sla, merc.POS_DEAD, merc.L3, 0),
):
    api.register(_name, _func, pos=_pos, level=_level, show=_show, override=True)
api.register("slay", do_slay, pos=merc.POS_DEAD, level=merc.L3, log=merc.LOG_ALWAYS, show=1, override=True)
