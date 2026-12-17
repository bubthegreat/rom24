"""KBK's assassin skills (assassin.c): crescent kick, axe kick, scissor
kick, tigerclaw, bind wounds, vanish, endure, heightened awareness, owaza
(with check_owaza and prelag_skills) and assassinate.

KBK's ``is_affected(ch, AFF_BLIND)`` asks for an affect of skill number
AFF_BLIND (1), which is absorb; that is kept, as other ports keep it. Its
``is_affected(ch, AFF_PLAGUE)`` asks for skill number 8388608: never, but
the roll before it is still drawn. gsn_poison_dust has no row in KBK's
skill table, so it is 0, which no affect here has: never either.
"""

from __future__ import annotations

from typing import TYPE_CHECKING, Literal, cast

from rom24 import api, fight as engine_fight, game_utils, handler_game, handler_item, instance, merc, state_checks
from rom24.flags import AffectFlag, ExtraFlag, PartFlag, RoomFlag

if TYPE_CHECKING:
    from rom24.handler_room import Room
    from rom24.living import Living

# KBK tracerah.c no_vanish_area 703-738: the areas where one cannot vanish.
NO_VANISH_AREAS = (
    "shadcave.are",
    "knightcastle.are",
    "masters.are",
    "ragervillage.are",
    "entropy.are",
    "empire.are",
    "sylvangrove.are",
    "bounty.are",
)
ROOM_NO_VANISH = 1212  # KBK assassin.c do_vanish 612: neither from nor to this room


def _absorbed(ch: Living) -> bool:
    """KBK ``is_affected(ch, AFF_BLIND)``: the skill of number AFF_BLIND (1),
    absorb (see the module's note)."""
    return bool(ch.is_affected("absorb"))


def _here(ch: Living) -> Room:
    return cast("Room", ch.in_room)  # Room: one who acts is somewhere


def _kick_victim(ch: Living, arg: str) -> Living | None:
    """The common start of crescent kick, axe kick and scissor kick
    (assassin.c 92-111): whom ``ch`` fights, or the one named; one engaged
    with ``ch``. None: ``ch`` was told why."""
    victim = ch.fighting if not arg else ch.get_char_room(arg)
    if victim is None:
        ch.send("They aren't here.\n")
        return None
    if victim is ch:
        ch.send("Now that would be a bit stupid.\n")
        return None
    if victim.fighting is not ch and ch.fighting is not victim:
        ch.send("But you aren't engaged in combat with them.\n")
        return None
    return victim


def _levels(ch: Living) -> int:
    """KBK ch->drain_level + ch->level."""
    helpers = api.pack_module("kbk/lib/skills_fight_helpers.py")
    return cast("int", helpers.drain(ch)) + ch.level


def _kick_damage(ch: Living, base: int) -> int:
    """KBK assassin.c 119-126 (and 225-232): ``base`` and six rolls of up to
    a sixth of the levels, and a fifth to a quarter of ch's level."""
    sixth = game_utils.c_div(_levels(ch), 6)
    dam = base
    for _ in range(6):
        dam += game_utils.number_range(0, sixth)
    return dam + game_utils.number_range(game_utils.c_div(ch.level, 5), game_utils.c_div(ch.level, 4))


def _look(ch: Living) -> None:
    """KBK do_look(ch, "auto")."""
    api.pack_module("kbk/lib/state.py").do(ch, "look", "auto")


# --- crescent kick --------------------------------------------------------------------------


def do_crescent_kick(ctx: api.CommandCtx) -> None:
    """KBK assassin.c do_crescent_kick 77-188: a kick that may knock the
    foe's weapon away. KBK's TO_NOTVICT line names the kicker twice ($n's
    weapon); that is kept."""
    fight = api.pack_module("kbk/lib/fight.py")
    state = api.pack_module("kbk/lib/state.py")
    helpers = api.pack_module("kbk/lib/skills_fight_helpers.py")
    ch = ctx.ch
    arg = ctx.word()
    chance = state.skill(ch, "crescent kick")
    if chance == 0:
        ch.send("Huh?\n")
        return
    victim = _kick_victim(ch, arg)
    if victim is None:
        return
    if _absorbed(ch):
        chance = game_utils.c_div(chance, 2)
    if chance > game_utils.number_percent():
        handler_game.act("You begin the fluid motions of the crescent kick.", ch, None, victim, merc.TO_CHAR)
        handler_game.act("$n begins the fluid motions of the crescent kick.", ch, None, victim, merc.TO_VICT)
        handler_game.act("$n begins the fluid motions of the crescent kick.", ch, None, victim, merc.TO_NOTVICT)
        dam = _kick_damage(ch, game_utils.c_div(_levels(ch), 2))
        state_checks.WAIT_STATE(ch, merc.PULSE_VIOLENCE * 2)
        fight.damage(ch, victim, dam, "crescent kick", merc.DAM_BASH, True)
        chance = int(chance / 1.4)
        obj = victim.get_eq("main_hand") or state.second_weapon(victim)
        if chance - 30 > game_utils.number_percent() and obj is not None:
            handler_game.act(
                "As you complete the motions of your crescent kick you aim for $N's weapon.",
                ch,
                None,
                victim,
                merc.TO_CHAR,
            )
            handler_game.act(
                "As $n completes the motions of $s crescent kick $m aims for your weapon.",
                ch,
                None,
                victim,
                merc.TO_VICT,
            )
            handler_game.act(
                "As $n completes the motions of $s crescent kick $m aims for $n's weapon.",
                ch,
                None,
                victim,
                merc.TO_NOTVICT,
            )
            if (
                obj.extra_flags & ExtraFlag.NO_REMOVE
                or obj.extra_flags & state.flag(ExtraFlag, "no_disarm")
                or victim.is_affected("spiderhands")
            ):
                handler_game.act(
                    "Your heel makes solid contact with $N's weapon, but it doesn't budge!",
                    ch,
                    None,
                    victim,
                    merc.TO_CHAR,
                )
                handler_game.act(
                    "$n's heel makes solid contact with your weapon, but it doesn't budge!",
                    ch,
                    None,
                    victim,
                    merc.TO_VICT,
                )
                handler_game.act(
                    "$n's heel makes solid contact with $N's weapon, but it doesn't budge!",
                    ch,
                    None,
                    victim,
                    merc.TO_NOTVICT,
                )
                return
            handler_game.act(
                "You strike $N's weapon with your heel and send it flying!", ch, None, victim, merc.TO_CHAR
            )
            handler_game.act("$N strikes your weapon with $s heel and sends it flying!", ch, None, victim, merc.TO_VICT)
            handler_game.act(
                "$n strikes $N's weapon with $s heel and sends it flying!", ch, None, victim, merc.TO_NOTVICT
            )
            victim.get(obj)
            if obj.extra_flags & ExtraFlag.NO_DROP:
                victim.put(obj)
            else:
                _here(victim).put(obj)
                if victim.is_npc() and victim.wait == 0 and victim.can_see_item(obj):
                    state_checks.WAIT_STATE(victim, merc.PULSE_VIOLENCE * 3)
                    handler_item.get_item(victim, obj, None)
                    state.do(victim, "wear", obj.name)
        state.improve(ch, "crescent kick", True, 1)
        helpers.check_follow_through(ch, victim, dam)
    else:
        state_checks.WAIT_STATE(ch, merc.PULSE_VIOLENCE * 2)
        fight.damage(ch, victim, 0, "crescent kick", merc.DAM_BASH, True)
        state.improve(ch, "crescent kick", False, 1)


api.register("crescentkick", do_crescent_kick, pos=merc.POS_FIGHTING, show=1)


# --- axe kick -------------------------------------------------------------------------------


def do_axe_kick(ctx: api.CommandCtx) -> None:
    """KBK assassin.c do_axe_kick 190-289: a heel brought down on the
    shoulder, which may shatter it (strength and dexterity lost)."""
    handler = api.pack_module("kbk/lib/sys_handler.py")
    fight = api.pack_module("kbk/lib/fight.py")
    state = api.pack_module("kbk/lib/state.py")
    helpers = api.pack_module("kbk/lib/skills_fight_helpers.py")
    ch = ctx.ch
    arg = ctx.word()
    chance = state.skill(ch, "axe kick")
    if chance == 0:
        ch.send("Huh?\n")
        return
    victim = _kick_victim(ch, arg)
    if victim is None:
        return
    if _absorbed(ch):
        chance = game_utils.c_div(chance, 2)
    if chance > game_utils.number_percent() and victim.parts & PartFlag.ARMS:
        handler_game.act(
            "You raise your leg high above $N's shoulder and lower it in a swift strike.",
            ch,
            None,
            victim,
            merc.TO_CHAR,
        )
        handler_game.act(
            "$n raises $s leg high above your shoulder and lowers it in a swift strike.", ch, None, victim, merc.TO_VICT
        )
        handler_game.act(
            "$n raises $s leg high above $S's shoulder and lowers it in a swift strike.",
            ch,
            None,
            victim,
            merc.TO_NOTVICT,
        )
        dam = _kick_damage(ch, int(_levels(ch) / 1.5))
        state_checks.WAIT_STATE(ch, merc.PULSE_VIOLENCE * 2)
        fight.damage_new(
            ch,
            victim,
            dam,
            "axe kick",
            merc.DAM_BASH,
            True,
            fight.HIT_UNBLOCKABLE,
            fight.HIT_NOADD,
            fight.HIT_NOMULT,
            "axe kick",
        )
        chance -= (victim.size - ch.size) * 4
        if chance > game_utils.number_percent():
            if not victim.is_affected("axe kick"):
                handler_game.act(
                    "The sound of bones cracking echos from $N's shoulder as you shatter $S shoulder blade.",
                    ch,
                    None,
                    victim,
                    merc.TO_CHAR,
                )
                handler_game.act(
                    "The sound of bones cracking echos from your shoulder as $n shatters your shoulder blade.",
                    ch,
                    None,
                    victim,
                    merc.TO_VICT,
                )
                handler_game.act(
                    "The sound of bones cracking echos from $N's shoulder as $n shatters $S shoulder blade.",
                    ch,
                    None,
                    victim,
                    merc.TO_NOTVICT,
                )
                af = handler.init_affect(
                    "axe kick",
                    ch.level,
                    game_utils.c_div(ch.level, 8),
                    location=merc.APPLY_STR,
                    modifier=-game_utils.c_div(ch.level, 6),
                    aftype=state.AFT_MALADY,
                )
                victim.affect_add(af)
                af.location = merc.APPLY_DEX
                victim.affect_add(af)
            else:
                handler_game.act(
                    "You hear the shattered bone in $N's shoulder shifting as you strike $S shoulder blade squarely again.",
                    ch,
                    None,
                    victim,
                    merc.TO_CHAR,
                )
                handler_game.act(
                    "You hear the shattered bone in your shoulder shifting as $n strikes your shoulder blade squarely again.",
                    ch,
                    None,
                    victim,
                    merc.TO_VICT,
                )
                handler_game.act(
                    "You hear the shattered bone in $N's shoulder shifting as $n strikes $S shoulder blade squarely again.",
                    ch,
                    None,
                    victim,
                    merc.TO_NOTVICT,
                )
            helpers.check_follow_through(ch, victim, dam)
        state.improve(ch, "axe kick", True, 1)
    else:
        state_checks.WAIT_STATE(ch, merc.PULSE_VIOLENCE * 2)
        fight.damage(ch, victim, 0, "axe kick", merc.DAM_BASH, True)
        state.improve(ch, "axe kick", False, 1)


api.register("axekick", do_axe_kick, pos=merc.POS_FIGHTING, show=1)


# --- scissor kick ---------------------------------------------------------------------------


def do_scissor_kick(ctx: api.CommandCtx) -> None:
    """KBK assassin.c do_scissor_kick 291-360: legs wrapped round the foe,
    who may be brought to the ground (two more rounds of waiting)."""
    fight = api.pack_module("kbk/lib/fight.py")
    state = api.pack_module("kbk/lib/state.py")
    helpers = api.pack_module("kbk/lib/skills_fight_helpers.py")
    ch = ctx.ch
    arg = ctx.word()
    chance = state.skill(ch, "scissor kick")
    if chance == 0:
        ch.send("Huh?\n")
        return
    victim = _kick_victim(ch, arg)
    if victim is None:
        return
    if _absorbed(ch):
        chance = game_utils.c_div(chance, 2)
    if chance > game_utils.number_percent():
        handler_game.act(
            "You leap towards $N in an attempt to wrap your legs around $M.", ch, None, victim, merc.TO_CHAR
        )
        handler_game.act(
            "$n leaps towards you in an attempt to wrap $s legs around you.", ch, None, victim, merc.TO_VICT
        )
        handler_game.act(
            "$n leaps towards $N in an attempt to wrap $s legs around $M.", ch, None, victim, merc.TO_NOTVICT
        )
        dam = int(25 + (chance + state.damroll(ch)) / 1.5)
        fight.damage(ch, victim, dam, "scissor kick", merc.DAM_BASH, True)
        chance -= (victim.size - ch.size) * 10
        if chance > game_utils.number_percent():
            handler_game.act(
                "Upon successfully enclosing $N's upper body in your legs, you bring $M to the ground!",
                ch,
                None,
                victim,
                merc.TO_CHAR,
            )
            handler_game.act(
                "Upon successfully enclosing you in $s legs, $n brings you to the ground!",
                ch,
                None,
                victim,
                merc.TO_VICT,
            )
            handler_game.act(
                "Upon successfully enclosing $N in $s legs, $n brings $N to the ground!.",
                ch,
                None,
                victim,
                merc.TO_NOTVICT,
            )
            state.add_wait_state(victim, merc.PULSE_VIOLENCE * 2)
        state.improve(ch, "scissor kick", True, 1)
        helpers.check_follow_through(ch, victim, dam)
    else:
        fight.damage(ch, victim, 0, "scissor kick", merc.DAM_BASH, True)
        state.improve(ch, "scissor kick", False, 1)
    state_checks.WAIT_STATE(ch, merc.PULSE_VIOLENCE * 2)


api.register("scissorkick", do_scissor_kick, pos=merc.POS_FIGHTING, show=1)


# --- tigerclaw ------------------------------------------------------------------------------


def do_tigerclaw(ctx: api.CommandCtx) -> None:
    """KBK assassin.c do_tigerclaw 362-461: a knuckle to the throat, which
    closes it for a few hours (myell and spells check the affect).
    hands_full (act_obj.c 3169) is two hands or more in use."""
    extra = api.pack_module("kbk/lib/extra_helpers.py")
    handler = api.pack_module("kbk/lib/sys_handler.py")
    fight = api.pack_module("kbk/lib/fight.py")
    state = api.pack_module("kbk/lib/state.py")
    helpers = api.pack_module("kbk/lib/skills_fight_helpers.py")
    ch = ctx.ch
    arg = ctx.word()
    chance = state.skill(ch, "tigerclaw")
    if chance == 0:
        ch.send("Huh?\n")
        return
    victim = ch.fighting if not arg else ch.get_char_room(arg)
    if victim is None:
        ch.send("They aren't here.\n")
        return
    if victim is ch:
        ch.send("You jab at your own throat like an idiot.\n")
        return
    if state.count_hands(ch) >= 2:
        ch.send("You cannot tigerclaw without an open hand.\n")
        return
    if engine_fight.is_safe(ch, victim):
        return
    if victim.is_affected("tigerclaw"):
        ch.send("Their throat is already constricted.\n")
        return
    if helpers.check_chargeset(ch, victim):
        return
    api.pack_module("kbk/lib/sys_fight.py").update_pc_last_fight(ch, victim)
    if _absorbed(ch):
        chance = game_utils.c_div(chance, 5)
    chance -= victim.stat(merc.STAT_DEX) - ch.stat(merc.STAT_DEX)
    if victim.race.name == "lich":
        chance = 0
    if chance - 20 > game_utils.number_percent():
        handler_game.act(
            "You tighten your fist with a knuckle extruding and strike at $N's throat.", ch, None, victim, merc.TO_CHAR
        )
        handler_game.act(
            "$n tightens $s fist with a knuckle extruding and strikes at your throat.", ch, None, victim, merc.TO_VICT
        )
        handler_game.act(
            "$n tightens $s fist with a knuckle extruding and strikes at $N's throat.",
            ch,
            None,
            victim,
            merc.TO_NOTVICT,
        )
        dam = game_utils.number_range(0, victim.level + ch.level)
        fight.damage(ch, victim, dam, "tigerclaw", merc.DAM_BASH, True)
        handler_game.act(
            "You strike $N's throat, temporarily closing $S vocal passage!", ch, None, victim, merc.TO_CHAR
        )
        handler_game.act(
            "$n strikes your throat, temporarily closing your vocal passage!", ch, None, victim, merc.TO_VICT
        )
        handler_game.act(
            "$n strikes $N's throat, temporarily closing $S vocal passage!", ch, None, victim, merc.TO_NOTVICT
        )
        af = handler.init_affect("tigerclaw", ch.level, game_utils.number_range(1, 3), aftype=state.AFT_MALADY)
        victim.affect_add(af)
        state.improve(ch, "tigerclaw", True, 1)
    else:
        extra.myell(victim, "Help! %s is jabbing at my throat!" % state_checks.PERS(ch, victim))
        fight.damage(ch, victim, 0, "tigerclaw", merc.DAM_BASH, True)
        state.improve(ch, "tigerclaw", False, 1)
    state_checks.WAIT_STATE(ch, merc.PULSE_VIOLENCE * 2)


api.register("tigerclaw", do_tigerclaw, pos=merc.POS_FIGHTING, show=1)


# --- bind wounds ----------------------------------------------------------------------------


def do_bindwounds(ctx: api.CommandCtx) -> None:
    """KBK assassin.c do_bindwounds 463-548: a tenth of one's life back, and
    a chance, by the levels, to cure blindness, blindness dust and poison.
    For plague and poison dust see the module's note."""
    handler = api.pack_module("kbk/lib/sys_handler.py")
    state = api.pack_module("kbk/lib/state.py")
    ch = ctx.ch
    if state.skill(ch, "bindwounds") == 0 or ch.level < state.skill_level(ch, "bindwounds"):
        ch.send("Huh?\n")
        return
    if ch.is_affected("bindwounds"):
        ch.send("You can't apply more aid yet.\n")
        return
    if ch.mana < 40:
        ch.send("You don't have the mana.\n")
        return
    if game_utils.number_percent() > state.learned(ch, "bindwounds"):
        ch.send("You fail to focus on your injuries.\n")
        handler_game.act("$n fails to focus on $s injuries and bind $s wounds.", ch, None, None, merc.TO_ROOM)
        ch.mana -= 12
        state.improve(ch, "bindwounds", False, 3)
        return
    ch.mana -= 40
    handler_game.act("$n focuses on $s injuries and binds $s wounds.", ch, None, None, merc.TO_ROOM)
    ch.send("You focus on your injuries and bind your wounds.\n")
    ch.send("You feel better.\n")
    ch.hit += game_utils.c_div(ch.max_hit, 10)
    ch.hit = min(ch.hit, ch.max_hit)
    levels = _levels(ch)
    game_utils.number_percent()  # KBK: then is_affected(ch, AFF_PLAGUE), never
    if game_utils.number_percent() < max(1, levels) and ch.is_affected("blindness"):
        ch.affect_strip("blindness")
        ch.send("Your vision returns!\n")
    if game_utils.number_percent() < max(1, levels) and ch.is_affected("blindness dust"):
        ch.affect_strip("blindness dust")
        ch.send("You wipe the dust from your eyes.\n")
    if game_utils.number_percent() < max(1, game_utils.c_div(levels, 2)) and ch.is_affected("poison"):
        ch.affect_strip("poison")
        ch.send("A warm feeling goes through your body.\n")
        handler_game.act("$n looks better.", ch, None, None, merc.TO_ROOM)
    game_utils.number_percent()  # KBK: then is_affected(ch, gsn_poison_dust), never
    state.improve(ch, "bindwounds", True, 3)
    af = handler.init_affect("bindwounds", ch.level, game_utils.number_range(4, 8), aftype=state.AFT_SKILL)
    ch.affect_add(af)


api.register("bindwounds", do_bindwounds, pos=merc.POS_FIGHTING, show=1)


# --- vanish ---------------------------------------------------------------------------------


def _no_vanish_area(ch: Living) -> bool:
    """KBK tracerah.c no_vanish_area 703-738: a mob, a room of an area that
    counts for exploration, or one of the areas named, keeps one from
    vanishing."""
    state = api.pack_module("kbk/lib/state.py")
    if ch.is_npc():
        return True
    if state.is_explore(ch.in_room):
        return True
    area = _here(ch).in_area
    return area is not None and area.file_name.lower() in NO_VANISH_AREAS


def _vanish_room(ch: Living, room: Room | None) -> bool:
    """KBK assassin.c do_vanish 612: a room one may vanish to. KBK's room
    guild is 0 in every area (no room has a G line), so it is not asked."""
    here = _here(ch)
    return bool(
        room is not None
        and room.in_area is here.in_area
        and not room.room_flags & RoomFlag.PRIVATE
        and ch.can_see_room(room)
        and not room.room_flags & RoomFlag.SOLITARY
        and here.vnum != ROOM_NO_VANISH
        and room.vnum != ROOM_NO_VANISH
    )


def do_vanish(ctx: api.CommandCtx) -> None:
    """KBK assassin.c do_vanish 550-641: into the shadows, and out at a room
    of the same area picked by number_range(0, 30000) until one fits. Where
    no room of the area fits, KBK would look for ever; here one fails as in
    a no-vanish area (no roll is drawn in that case)."""
    handler = api.pack_module("kbk/lib/sys_handler.py")
    state = api.pack_module("kbk/lib/state.py")
    ch = ctx.ch
    chance = state.skill(ch, "vanish")
    if chance == 0 or ch.level < state.skill_level(ch, "vanish"):
        ch.send("Huh?\n")
        return
    if ch.is_affected("vanish"):
        ch.send("You cannot vanish again so soon.\n")
        return
    if ch.mana < 20:
        ch.send("You don't have the mana.")
        return
    chance -= 5
    victim = None
    if ch.position == merc.POS_FIGHTING:
        chance -= 50
        victim = ch.fighting
    if game_utils.number_percent() > chance:
        ch.send("You attempt to vanish without trace but fail.\n")
        handler_game.act("$n attempts to slide into the shadows but fails.", ch, None, None, merc.TO_ROOM)
        state.improve(ch, "vanish", False, 2)
        ch.mana -= 10
        state_checks.WAIT_STATE(ch, merc.PULSE_VIOLENCE * 2)
        return
    candidates = [room for room in instance.rooms.values() if room.vnum <= 30000 and _vanish_room(ch, room)]
    if _no_vanish_area(ch) or not candidates:
        ch.send("You attempt to vanish without trace but fail.\n")
        handler_game.act("$n attempts to slide into the shadows but fails.", ch, None, None, merc.TO_ROOM)
        ch.mana -= 10
        state_checks.WAIT_STATE(ch, merc.PULSE_VIOLENCE * 2)
        return
    ch.mana -= 20
    while True:
        ids = instance.instances_by_room.get(game_utils.number_range(0, 30000))
        room = instance.rooms.get(ids[0]) if ids else None
        if _vanish_room(ch, room):
            break
    handler_game.act("$n suddenly vanishes into the shadows!", ch, None, None, merc.TO_ROOM)
    ch.send("You slip into the shadows and vanish!\n")
    _here(ch).get(ch)
    cast("Room", room).put(ch)  # Room: _vanish_room found one
    handler_game.act("$n appears from the shadows.", ch, None, None, merc.TO_ROOM)
    _look(ch)
    if ch.position == merc.POS_FIGHTING:
        engine_fight.stop_fighting(ch, False)
        if victim is not None:
            engine_fight.stop_fighting(victim, False)
    ch.affect_add(handler.init_affect("vanish", ch.level, 0, aftype=state.AFT_SKILL))
    state_checks.WAIT_STATE(ch, merc.PULSE_VIOLENCE * 2)


api.register("vanish", do_vanish, pos=merc.POS_FIGHTING, show=1)


# --- endure, heightened awareness -----------------------------------------------------------


def do_endure(ctx: api.CommandCtx) -> None:
    """KBK assassin.c do_endure 643-702: better saves against spells."""
    handler = api.pack_module("kbk/lib/sys_handler.py")
    state = api.pack_module("kbk/lib/state.py")
    ch = ctx.ch
    chance = state.skill(ch, "endure")
    if chance == 0 or ch.level < state.skill_level(ch, "endure"):
        ch.send("Huh?\n")
        return
    if ch.fighting is not None:
        ch.send("You can't concentrate enough.\n")
        return
    if ch.mana < 30:
        ch.send("You don't have enough energy.\n")
        return
    if ch.is_affected("endure"):
        ch.send("You are already prepared for magical encounters.\n")
        return
    state_checks.WAIT_STATE(ch, merc.PULSE_VIOLENCE * 2)
    if game_utils.number_percent() < chance:
        handler_game.act("$n concentrates and resumes $s position.", ch, None, None, merc.TO_ROOM)
        ch.send("You prepare yourself for magical encounters.\n")
        ch.mana -= 30
        af = handler.init_affect(
            "endure",
            ch.level,
            game_utils.c_div(ch.level, 2),
            location=merc.APPLY_SAVING_SPELL,
            modifier=-game_utils.c_div(ch.level, 4),
            aftype=state.AFT_SKILL,
        )
        ch.affect_add(af)
        state.improve(ch, "endure", True, 1)
    else:
        ch.send("You fail to prepare yourself for magical encounters.\n")
        ch.mana -= 15
        state.improve(ch, "endure", False, 1)


api.register("endure", do_endure, pos=merc.POS_STANDING, show=0)


def do_heightened_awareness(ctx: api.CommandCtx) -> None:
    """KBK assassin.c do_heightened_awareness 704-768: to see the invisible
    and in the dark."""
    handler = api.pack_module("kbk/lib/sys_handler.py")
    state = api.pack_module("kbk/lib/state.py")
    ch = ctx.ch
    chance = state.skill(ch, "heightened awareness")
    if chance == 0 or ch.level < state.skill_level(ch, "heightened awareness"):
        ch.send("Huh?\n")
        return
    if ch.fighting is not None:
        ch.send("You can't concentrate enough.\n")
        return
    if ch.mana < 20:
        ch.send("You don't have enough energy.\n")
        return
    if ch.is_affected("heightened awareness"):
        ch.send("You cannot heighten your awareness any further.\n")
        return
    state_checks.WAIT_STATE(ch, merc.PULSE_VIOLENCE * 1)
    if game_utils.number_percent() < chance:
        ch.send("You feel more aware of your surroundings.\n")
        ch.mana -= 20
        af = handler.init_affect(
            "heightened awareness",
            ch.level,
            game_utils.c_div(ch.level, 2),
            bitvector=AffectFlag.DETECT_INVIS,
            aftype=state.AFT_SKILL,
            msg="grants the ability to detect the invisible",
        )
        ch.affect_add(af)
        af.bitvector = AffectFlag.INFRARED
        state.affect(af).affect_list_msg = "grants dark vision"
        ch.affect_add(af)
        state.improve(ch, "heightened awareness", True, 1)
    else:
        ch.send("You fail to heighten your awareness.\n")
        ch.mana -= 10
        state.improve(ch, "heightened awareness", False, 1)


api.register("heightenedawareness", do_heightened_awareness, pos=merc.POS_STANDING, show=0)


# --- owaza ----------------------------------------------------------------------------------


def do_owaza(ctx: api.CommandCtx) -> None:
    """KBK assassin.c do_owaza 770-830: ``ch`` prepares a chain of throws and
    strikes; prelag_skills lets it go at the next round (check_owaza)."""
    handler = api.pack_module("kbk/lib/sys_handler.py")
    state = api.pack_module("kbk/lib/state.py")
    ch = ctx.ch
    chance = state.skill(ch, "owaza")
    if chance == 0:
        ch.send("Huh?\n")
        return
    victim = ch.fighting
    if victim is None:
        ch.send("You aren't fighting anyone.\n")
        return
    if victim is ch:
        ch.send("Now that would be a bit stupid.\n")
        return
    if _absorbed(ch):
        chance = game_utils.c_div(chance, 2)
    if chance > game_utils.number_percent():
        handler_game.act("You prepare yourself for a complex manuever.", ch, None, victim, merc.TO_CHAR)
        handler_game.act("$n prepares $mself for a complex manuever.", ch, None, victim, merc.TO_VICT)
        handler_game.act("$n prepares $mself for a complex manuever.", ch, None, victim, merc.TO_NOTVICT)
        ch.affect_strip("owaza")
        af = handler.init_affect("owaza", ch.level, 2, aftype=state.AFT_INVIS, owner=state.original_name(ch))
        state.affect(af).wait = 3
        ch.affect_add(af)
    else:
        ch.send("You attempt to prepare yourself for a complex maneuver, but lose your rhythm.\n")
    state_checks.WAIT_STATE(ch, merc.PULSE_VIOLENCE * 3)


api.register("owaza", do_owaza, pos=merc.POS_FIGHTING, show=1)


def _owaza_damage(ch: Living) -> int:
    """KBK assassin.c 838: (level * 3 + number_percent() * 3) / 5 * 2."""
    return game_utils.c_div(ch.level * 3 + game_utils.number_percent() * 3, 5) * 2


def _owaza_ends(ch: Living, victim: Living) -> None:
    """KBK assassin.c 902-936: the chain ends; ``ch`` learns if the foe still
    fights it."""
    api.pack_module("kbk/lib/state.py").improve(ch, "owaza", victim.fighting is ch, 3)


def check_owaza(ch: Living, victim: Living | None) -> None:
    """KBK assassin.c check_owaza 832-939: shuto strike, and while each
    roll holds and the foe fights ``ch``, sukuinage, seiken strike and a
    throw, which may end in ground control. As KBK, the first damage is
    rolled before it looks for a foe."""
    fight = api.pack_module("kbk/lib/fight.py")
    state = api.pack_module("kbk/lib/state.py")
    helpers = api.pack_module("kbk/lib/skills_fight_helpers.py")
    base = state.skill(ch, "owaza")
    dam = _owaza_damage(ch)
    if victim is None:
        return
    if victim.fighting is not None and victim.fighting is not ch:
        ch.send("%s is not fighting you anymore, and you cannot complete your manuever.\n" % victim.name)
        ch.affect_strip("owaza")
        return
    ch.affect_strip("owaza")
    handler_game.act(
        "With $N's defenses open, you deliver a powerful shuto strike to $M!", ch, None, victim, merc.TO_CHAR
    )
    handler_game.act(
        "With your defenses open, $n delivers a powerful shuto strike to you!", ch, None, victim, merc.TO_VICT
    )
    handler_game.act(
        "With $N's defenses open, $n delivers a powerful shuto strike to $S!", ch, None, victim, merc.TO_NOTVICT
    )
    fight.damage(ch, victim, dam, "shuto strike", merc.DAM_BASH, True)
    dex = ch.stat(merc.STAT_DEX) - victim.stat(merc.STAT_DEX)
    chance = game_utils.c_div(base + dex * 2, 3) * 2
    if not (game_utils.number_percent() < chance and dam != 0 and victim.fighting is ch):
        _owaza_ends(ch, victim)
        return
    dam = _owaza_damage(ch)
    handler_game.act("Securing your grasp, you perform a sukuinage on $N.", ch, None, victim, merc.TO_CHAR)
    handler_game.act("Securing $s grasp, $n performs a sukuinage on you.", ch, None, victim, merc.TO_VICT)
    handler_game.act("Securing $s grasp, $n prepares a sukuinage on $N.", ch, None, victim, merc.TO_NOTVICT)
    fight.damage(ch, victim, dam, "sukuinage", merc.DAM_BASH, True)
    dex = ch.stat(merc.STAT_DEX) - victim.stat(merc.STAT_DEX)
    chance = game_utils.c_div(base + dex, 3) * 2
    if not (game_utils.number_percent() < chance and dam != 0 and victim.fighting is ch):
        _owaza_ends(ch, victim)
        return
    dam = _owaza_damage(ch)
    handler_game.act("With $N momentarily stunned, you execute a seiken strike!", ch, None, victim, merc.TO_CHAR)
    handler_game.act("With you momentarily stunned, $n executes a seiken strike!", ch, None, victim, merc.TO_VICT)
    handler_game.act("With $N momentarily stunned, $n executes a seiken strike!", ch, None, victim, merc.TO_NOTVICT)
    fight.damage(ch, victim, dam, "seiken strike", merc.DAM_BASH, True)
    dex = ch.stat(merc.STAT_DEX) - victim.stat(merc.STAT_DEX)
    strength = ch.stat(merc.STAT_STR) - victim.stat(merc.STAT_STR)
    chance = game_utils.c_div(base + dex + strength * 3, 3) * 2
    if not (game_utils.number_percent() < chance and dam != 0 and victim.fighting is ch):
        _owaza_ends(ch, victim)
        return
    dam = _owaza_damage(ch)
    handler_game.act("In a swift motion, you throw $N to the ground.", ch, None, victim, merc.TO_CHAR)
    handler_game.act("In a swift motion, $n throws you to the ground.", ch, None, victim, merc.TO_VICT)
    handler_game.act("Int a swift motion, $n throws $N to the ground.", ch, None, victim, merc.TO_NOTVICT)
    fight.damage(ch, victim, dam, "throw", merc.DAM_BASH, True)
    if dam != 0:
        state_checks.WAIT_STATE(victim, merc.PULSE_VIOLENCE * 2)
        dam = _owaza_damage(ch)
        helpers.check_ground_control(ch, victim, chance, dam)
    state.improve(ch, "owaza", True, 3)


@api.hook(api.hooks.pulse)
def prelag_skills(kind: Literal["area", "mobile", "violence", "tick"]) -> None:
    """KBK assassin.c prelag_skills 41-75, at each round (update.c 2165): an
    affect's wait counts down while its bearer fights its owner, and is 0
    when it does not; an owaza at 0 goes off. KBK runs it just before the
    round's blows; the engine's pulse comes just after them. As KBK, the
    owner found for one affect stays for the next ones that have none."""
    if kind != "violence":
        return
    state = api.pack_module("kbk/lib/state.py")
    owner = None
    for ch in list(instance.characters.values()):
        for paf in list(ch.affected):
            if paf not in ch.affected:
                continue  # an owaza that went off took it away
            kbk = state.affect(paf)
            if kbk.owner_name:
                owner = state.by_name(kbk.owner_name)
            if kbk.wait > 0:
                if ch.fighting is not owner:
                    kbk.wait = 0
                else:
                    kbk.wait -= 1
            if kbk.wait == 0 and paf.type == "owaza":
                check_owaza(ch, ch.fighting)


# --- assassinate ----------------------------------------------------------------------------


def do_assassinate(ctx: api.CommandCtx) -> None:
    """KBK assassin.c do_assassinate 941-1116: a kill at a stroke, by a
    small chance; else a wound that bleeds (constitution lost) and a fight."""
    extra = api.pack_module("kbk/lib/extra_helpers.py")
    handler = api.pack_module("kbk/lib/sys_handler.py")
    fight = api.pack_module("kbk/lib/fight.py")
    state = api.pack_module("kbk/lib/state.py")
    ch = ctx.ch
    arg = ctx.word()
    if ch.is_npc():
        return
    if state.skill(ch, "assassinate") == 0:
        ch.send("Huh?\n")
        return
    if not arg:
        ch.send("Attempt to assassinate who?\n")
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
    if engine_fight.is_safe(ch, victim):
        return
    if victim.hit < victim.max_hit - 200:
        ch.send("They have too much blood on them right now to locate their strike point.\n")
        return
    chance = state.skill(ch, "assassinate")
    if state.cabal_outer_guard(victim) or state.cabal_guard(victim):
        chance = 0
    if game_utils.number_percent() > chance:
        extra.myell(victim, "Help! %s just tried to assassinate me!" % state_checks.PERS(ch, victim))
        fight.damage(ch, victim, 0, "assassinate", merc.DAM_OTHER, True)
        state.improve(ch, "assassinate", True, 1)
        state_checks.WAIT_STATE(ch, merc.PULSE_VIOLENCE * 2)
        return
    chance = game_utils.c_div(chance * 2, 3)
    chance += ch.level * 3
    chance -= victim.level * 4
    if not victim.can_see(ch):
        chance += 10
    if victim.position == merc.POS_FIGHTING:
        chance -= 10
    elif victim.position == merc.POS_SLEEPING:
        chance += 10
    chance += 15 if state.char(ch).pause == 0 else -15
    chance += 15 if state.char(victim).pause == 0 else -15
    chance = game_utils.c_div(chance, 2)
    chance = max(2, min(chance, 25))
    if victim.level > ch.level + 8:
        chance = 0
    if victim.race.name == "lich":
        chance = 0
    obj = ch.get_eq("main_hand")
    if game_utils.number_percent() < chance:
        kind = obj.value[0] if obj is not None else None
        if kind == "sword":
            handler_game.act(
                "The bitter taste of blood fills your mouth as you feel the sharp pain of a blade plunge into your vital organs.",
                ch,
                None,
                victim,
                merc.TO_VICT,
            )
            handler_game.act(
                "You deftly slide from the shadows and pierce the underbelly of $N slicing your blade upwards through his innards, spilling them.",
                ch,
                None,
                victim,
                merc.TO_CHAR,
            )
            handler_game.act(
                "$N clutches at his abdomen in horror as $S innards spill to the ground in a bloody cascade.",
                ch,
                None,
                victim,
                merc.TO_NOTVICT,
            )
        elif kind == "dagger":
            handler_game.act(
                "Your neck jerks involuntarily as you feel a biting pain in the small of your neck. ",
                ch,
                None,
                victim,
                merc.TO_VICT,
            )
            handler_game.act(
                "As the unseen blade retracts from your vertabrae your whole body goes numb as you slump to the ground.",
                ch,
                None,
                victim,
                merc.TO_VICT,
            )
            handler_game.act(
                "You feel the satisfying grinding of bone on your blade as it slices through $N's spine, rendering $M a writhing mass of spasming muscles upon the ground.",
                ch,
                None,
                victim,
                merc.TO_CHAR,
            )
            handler_game.act(
                "$N's mouth opens in a silent scream as $S neck jerks to the side and crumples to the ground as the life drains out of $M.",
                ch,
                None,
                victim,
                merc.TO_NOTVICT,
            )
        elif kind == "spear":
            handler_game.act(
                "You find yourself looking at the sky as the sudden and quick blow to your knees takes you onto your back.",
                ch,
                None,
                victim,
                merc.TO_VICT,
            )
            handler_game.act(
                "A breeze of pain whips past you as you feel the searing pain erupt from your chest as your heart is pierced.",
                ch,
                None,
                victim,
                merc.TO_VICT,
            )
            handler_game.act(
                "Taking the shaft of your spear, you legsweep your unsuspecting victim bringing him to his back upon the ground.",
                ch,
                None,
                victim,
                merc.TO_CHAR,
            )
            handler_game.act(
                "Quickly switching your grip you thrust with every inch of strength in your body in a brutal downward plunge directly at the heart ending in a bloody geyser of triumph.",
                ch,
                None,
                victim,
                merc.TO_CHAR,
            )
            handler_game.act(
                "A quick breeze is felt, as a sudden eruption of blood spews from the fatal wound within $N.",
                ch,
                None,
                victim,
                merc.TO_NOTVICT,
            )
        else:
            handler_game.act("$n +++ ASSASSINATES +++ $N!", ch, None, victim, merc.TO_NOTVICT)
            handler_game.act("You +++ ASSASSINATE +++ $N!", ch, None, victim, merc.TO_CHAR)
            handler_game.act("$n +++ ASSASSINATES +++ you!", ch, None, victim, merc.TO_VICT)
        fight.raw_kill(ch, victim)
        state.improve(ch, "assassinate", True, 3)
        return
    dam = ch.damroll * 2
    if game_utils.number_percent() < state.skill(ch, "enhanced damage"):
        dam += game_utils.c_div(game_utils.number_percent() * dam, 50)
        dam += game_utils.c_div(game_utils.number_percent() * dam, 100)
    if not victim.is_affected("assassinate"):
        duration = game_utils.number_range(7, 10)
        af = handler.init_affect(
            "assassinate",
            duration=duration,
            location=merc.APPLY_CON,
            modifier=-1 * game_utils.number_range(4, 6),
            aftype=state.AFT_SKILL,
            owner=state.original_name(ch),
        )
        victim.affect_add(af)
        af.location = 0
        af.modifier = 0
        state.affect(af).affect_list_msg = "bleeding profusely"
        victim.affect_add(af)
    fight.damage(ch, victim, dam, "assassinate", merc.DAM_ENERGY, True)
    state.improve(ch, "assassinate", False, 1)
    if not victim.is_npc() and not ch.is_npc() and not state.is_ghost(victim):
        extra.myell(victim, "Help! %s just tried to assassinate me!" % state_checks.PERS(ch, victim))
    fight.multi_hit(victim, ch, merc.TYPE_UNDEFINED)


api.register("assassinate", do_assassinate, pos=merc.POS_STANDING, show=1)
