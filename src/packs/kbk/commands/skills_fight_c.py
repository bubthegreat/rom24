"""KBK's fight skills of fight.c 7403-8202: throw, palm, nerve, blindness
dust, poison dust, warcry, enlist, tame, find water and track."""

from __future__ import annotations

from typing import TYPE_CHECKING, cast

from rom24 import (
    api,
    fight as engine_fight,
    game_utils,
    handler_game,
    handler_magic,
    instance,
    merc,
    object_creator,
    state_checks,
)
from rom24.flags import ActFlag, AffectFlag, OffFlag

if TYPE_CHECKING:
    from rom24.handler_npc import Npc
    from rom24.handler_room import Room
    from rom24.living import Living

# KBK fight.c do_throw 7476-7499: the damage of a throw, by the levels (drained ones too).
THROW_DAMAGE = (
    (18, 30),
    (22, 35),
    (25, 40),
    (28, 45),
    (32, 48),
    (35, 52),
    (38, 56),
    (40, 60),
    (43, 64),
    (45, 68),
    (48, 70),
)


def _neutral(ch: Living) -> bool:
    """KBK merc.h IS_NEUTRAL: neither good nor evil."""
    return not ch.is_good() and not ch.is_evil()


def _here(ch: Living) -> Room:
    return cast("Room", ch.in_room)  # Room: one who acts is somewhere


def do_throw(ctx: api.CommandCtx) -> None:
    """KBK fight.c do_throw 7403-7520: ``ch`` throws the one it fights to the
    ground. hands_full (act_obj.c 3169) is two hands or more in use."""
    fight = api.pack_module("kbk/lib/fight.py")
    state = api.pack_module("kbk/lib/state.py")
    helpers = api.pack_module("kbk/lib/skills_fight_helpers.py")
    ch = ctx.ch
    chance = state.skill(ch, "throw")
    if chance == 0 or ch.level < state.skill_level(ch, "throw"):
        ch.send("Throwing? What's that?\n")
        return
    arg = ctx.word()
    victim = ch.fighting if not arg else ch.get_char_room(arg)
    if victim is None:
        ch.send("They aren't here.\n")
        return
    if victim is ch:
        ch.send("Now that would be a bit stupid.\n")
        return
    if victim.fighting is not ch and ch.fighting is not victim:
        ch.send("But you aren't engaged in combat with them.\n")
        return
    if state.count_hands(ch) >= 2:
        ch.send("You can't throw, your hands are filled with items.\n")
        return
    if victim.is_affected("protective shield"):
        handler_game.act("$N's throw seems to slide around you.", victim, None, ch, merc.TO_CHAR)
        handler_game.act("$N's throw seems to slide around $n.", victim, None, ch, merc.TO_NOTVICT)
        handler_game.act("Your throw seems to slide around $n.", victim, None, ch, merc.TO_VICT)
        state_checks.WAIT_STATE(ch, merc.PULSE_VIOLENCE * 2)
        return
    chance += helpers.drain(ch) + ch.level - victim.level - helpers.drain(victim)
    chance -= victim.stat(merc.STAT_DEX)
    chance += game_utils.c_div(ch.stat(merc.STAT_DEX), 2)
    chance = game_utils.c_div(chance * 9, 10)
    chance = max(5, min(chance, 90))
    if game_utils.number_percent() > chance:
        dam = 0
        state.improve(ch, "throw", False, 3)
    else:
        if helpers.check_roll(ch, victim, "throw"):
            state.improve(ch, "throw", True, 2)
            handler_game.act("$N rolls free of $n's throw.", ch, None, victim, merc.TO_NOTVICT)
            handler_game.act("You roll out of $n's throw attempt.", ch, None, victim, merc.TO_VICT)
            handler_game.act("$N rolls free of your throw attempt.", ch, None, victim, merc.TO_CHAR)
            return
        levels = helpers.drain(ch) + ch.level
        dam = next((most_dam for most, most_dam in THROW_DAMAGE if levels <= most), 72)
        handler_game.act(
            "$n grabs $N and throws $M to the ground with stunning force!", ch, None, victim, merc.TO_NOTVICT
        )
        handler_game.act("You grab $N and throw $M to the ground with stunning force!", ch, None, victim, merc.TO_CHAR)
        handler_game.act(
            "$n grabs you and throws you to the ground with stunning force!", ch, None, victim, merc.TO_VICT
        )
        dam += api.pack_module("kbk/lib/skills_fight_helpers.py").str_todam(ch)
        state.improve(ch, "throw", True, 3)
        state_checks.WAIT_STATE(victim, 2 * merc.PULSE_VIOLENCE)
    fight.damage(ch, victim, dam, "throw", merc.DAM_BASH, True)
    state_checks.WAIT_STATE(ch, 2 * merc.PULSE_VIOLENCE)
    if ch.fighting is victim:
        helpers.check_ground_control(ch, victim, chance, dam)


def do_palm(ctx: api.CommandCtx) -> None:
    """KBK fight.c do_palm 7522-7577: ``ch`` fights with open palms."""
    state = api.pack_module("kbk/lib/state.py")
    helpers = api.pack_module("kbk/lib/skills_fight_helpers.py")
    ch = ctx.ch
    chance = state.skill(ch, "palm")
    if chance == 0 or ch.level < state.skill_level(ch, "palm"):
        ch.send("You don't have the ability to use palm striking martial arts.\n")
        return
    if ch.is_affected("palm"):
        ch.send("You're already fighting with concentrated open hand martial arts.\n")
        return
    if ch.mana <= 60:
        ch.send("You don't have the mana.\n")
        return
    if ch.get_eq("main_hand") is not None or state.second_weapon(ch) is not None:
        ch.send("You can't start using open palm striking while using weapons.\n")
        return
    if game_utils.number_percent() >= chance:
        ch.send("You flex your hands but cannot grasp the concentration required.\n")
        state.improve(ch, "palm", False, 2)
        ch.mana -= 30
        return
    handler_game.act(
        "$n slowly spreads $s hands and a look of deadly concentration clouds $s eyes.", ch, None, None, merc.TO_ROOM
    )
    ch.send("You feel your mind relax and pass power to your opened hands.\n")
    levels = helpers.drain(ch) + ch.level
    af = handler_game.AFFECT_DATA(
        where=merc.TO_AFFECTS, type="palm", location=0, modifier=0, duration=game_utils.c_div(levels, 3), level=levels
    )
    state.affect(af).aftype = state.AFT_SKILL
    state.affect(af).affect_list_msg = "utilizing open palm martial arts"
    ch.affect_add(af)
    state.improve(ch, "palm", True, 2)


def do_nerve(ctx: api.CommandCtx) -> None:
    """KBK fight.c do_nerve 7579-7662: pressure points weaken the victim's
    strength."""
    extra = api.pack_module("kbk/lib/extra_helpers.py")
    fight = api.pack_module("kbk/lib/fight.py")
    state = api.pack_module("kbk/lib/state.py")
    helpers = api.pack_module("kbk/lib/skills_fight_helpers.py")
    ch = ctx.ch
    chance = state.skill(ch, "nerve")
    if chance == 0 or ch.level < state.skill_level(ch, "nerve"):
        ch.send("You don't know how to use nerve pressure tactics.\n")
        return
    arg = ctx.word()
    victim = ch.fighting if not arg else ch.get_char_room(arg)
    if victim is None:
        ch.send("Attempt to put pressure on who's nerves?\n")
        return
    if victim is ch:
        ch.send("You can't do that.\n")
        return
    if fight_is_safe(ch, victim):
        return
    if victim.is_affected("nerve"):
        ch.send("They have already been weakened using nerve pressure.\n")
        return
    chance += (helpers.drain(ch) + ch.level - victim.level - helpers.drain(victim)) * 3
    chance -= game_utils.c_div(victim.stat(merc.STAT_DEX), 3)
    chance += game_utils.c_div(ch.stat(merc.STAT_DEX), 2)
    chance -= game_utils.c_div(victim.stat(merc.STAT_CON), 3)
    if game_utils.number_percent() > chance:
        handler_game.act(
            "$n grasps $N's arm but fails to apply the right pressure point.", ch, None, victim, merc.TO_NOTVICT
        )
        handler_game.act(
            "You grasp $N's arm but fail to apply the right pressure point.", ch, None, victim, merc.TO_CHAR
        )
        handler_game.act(
            "$n grasps your arm but fails to apply the right pressure point.", ch, None, victim, merc.TO_VICT
        )
        state.improve(ch, "nerve", False, 3)
        state_checks.WAIT_STATE(ch, merc.PULSE_VIOLENCE)
        return
    handler_game.act("$n grasps $N's arm and weakens $m with pressure points.", ch, None, victim, merc.TO_NOTVICT)
    handler_game.act("You grasp $N's arm and weaken $m with pressure points.", ch, None, victim, merc.TO_CHAR)
    handler_game.act("$n grasps your arm and weakens you with pressure point.", ch, None, victim, merc.TO_VICT)
    state.improve(ch, "nerve", True, 3)
    levels = helpers.drain(ch) + ch.level
    af = handler_game.AFFECT_DATA(
        where=merc.TO_AFFECTS,
        type="nerve",
        location=merc.APPLY_STR,
        duration=game_utils.c_div(levels, 5),
        modifier=-3,
        level=levels,
    )
    state.affect(af).aftype = state.AFT_SKILL
    victim.affect_add(af)
    state_checks.WAIT_STATE(ch, merc.PULSE_VIOLENCE)
    if ch.is_pc and victim.is_pc and (ch.fighting is None or victim.fighting is None):
        extra.myell(victim, "Help, %s is attacking me!" % state_checks.PERS(ch, victim))
    if victim.fighting is None:
        fight.multi_hit(victim, ch, merc.TYPE_UNDEFINED)


def fight_is_safe(ch: Living, victim: Living) -> bool:
    """KBK is_safe: the engine's (lib/fight.py uses it too)."""
    return engine_fight.is_safe(ch, victim)


def _dust(ctx: api.CommandCtx, sn: str, kind: str) -> None:
    """KBK fight.c do_blindness_dust 7695-7764 and do_poison_dust 7766-7834,
    written alike: dust thrown into the room blinds (or poisons) all but
    ``ch``'s group, and each one it reaches fights back."""
    extra = api.pack_module("kbk/lib/extra_helpers.py")
    fight = api.pack_module("kbk/lib/fight.py")
    state = api.pack_module("kbk/lib/state.py")
    helpers = api.pack_module("kbk/lib/skills_fight_helpers.py")
    ch = ctx.ch
    blind = kind == "blindness"
    cost = 18 if blind else 20
    chance = state.skill(ch, sn)
    if chance == 0 or ch.level < state.skill_level(ch, sn):
        ch.send("You don't know how to make %s dust to throw.\n" % kind)
        return
    if ch.mana < cost:
        ch.send("You don't have the mana.\n")
        return
    if game_utils.number_percent() > chance:
        handler_game.act("$n hurls some dust into the air but it is blown away.", ch, None, None, merc.TO_ROOM)
        ch.send("You throw out some dust but it is blown away.\n")
        ch.mana -= cost // 2
        if blind:
            state.improve(ch, sn, False, 2)
            state_checks.WAIT_STATE(ch, 12)
        else:
            state_checks.WAIT_STATE(ch, 12)
            state.improve(ch, sn, False, 2)
        return
    handler_game.act("$n hurls a handful of dust into the room!", ch, None, None, merc.TO_ROOM)
    ch.send("You throw a handful of %s dust into the room!\n" % kind)
    state.improve(ch, sn, True, 2)
    fighting = ch.fighting is not None
    levels = helpers.drain(ch) + ch.level
    af = handler_game.AFFECT_DATA(
        where=merc.TO_AFFECTS,
        type=sn,
        level=levels,
        duration=1 if blind else game_utils.c_div(levels, 5),
        bitvector=AffectFlag.BLIND if blind else AffectFlag.POISON,
        location=merc.APPLY_HIT if blind else merc.APPLY_STR,
        modifier=-3,
    )
    state.affect(af).aftype = state.AFT_SKILL
    ch.mana -= cost
    state_checks.WAIT_STATE(ch, 12)
    for number in engine_fight._char_list_from_room_head(_here(ch)):  # KBK's order: the newest first
        vch = instance.characters.get(number)
        if vch is None or vch.in_room is not ch.in_room:
            continue
        if fight_is_safe(ch, vch) or ch.is_same_group(vch):
            continue
        flag = AffectFlag.BLIND if blind else AffectFlag.POISON
        if not vch.is_affected(flag) and not handler_magic.saves_spell(levels, vch, merc.DAM_OTHER):
            if blind:
                handler_game.act("$n appears blinded.", vch, None, None, merc.TO_ROOM)
                vch.send("You get dust in your eyes.\n")
            else:
                handler_game.act("$n turns green and looks sick.", vch, None, None, merc.TO_ROOM)
                vch.send("You suddenly feel very sick.\n")
            vch.affect_add(af)
        if vch.is_pc and ch.is_pc and (vch.fighting is None or not fighting):
            extra.myell(vch, "Help! %s just threw dust in my eyes!" % state_checks.PERS(ch, vch))
        if vch.fighting is None:
            fight.multi_hit(vch, ch, merc.TYPE_UNDEFINED)


def do_blindness_dust(ctx: api.CommandCtx) -> None:
    """KBK fight.c do_blindness_dust 7695-7764."""
    _dust(ctx, "blindness dust", "blindness")


def do_poison_dust(ctx: api.CommandCtx) -> None:
    """KBK fight.c do_poison_dust 7766-7834 (its skill is "poisondust")."""
    _dust(ctx, "poisondust", "poison")


def do_warcry(ctx: api.CommandCtx) -> None:
    """KBK fight.c do_warcry 7857-7907: a warcry gives hitroll and saves."""
    state = api.pack_module("kbk/lib/state.py")
    helpers = api.pack_module("kbk/lib/skills_fight_helpers.py")
    ch = ctx.ch
    chance = state.skill(ch, "warcry")
    if chance == 0 or ch.level < state.skill_level(ch, "warcry"):
        ch.send("You don't know how to warcry properly.\n")
        return
    if ch.is_affected("warcry"):
        ch.send("You are already affected by a warcry.\n")
        return
    if ch.mana < 20:
        ch.send("You don't have the mana.\n")
        return
    if game_utils.number_percent() > chance:
        handler_game.act("$n makes some soft grunting noises.", ch, None, None, merc.TO_ROOM)
        ch.send("You make soft grunting sounds but nothing happens.\n")
        state.improve(ch, "warcry", False, 2)
        ch.mana -= 10
        state_checks.WAIT_STATE(ch, 12)
        return
    handler_game.act("$n lets out a blood freezing warcry!", ch, None, None, merc.TO_ROOM)
    ch.send("You let out a fierce warcry!\n")
    state.improve(ch, "warcry", True, 2)
    levels = helpers.drain(ch) + ch.level
    af = handler_game.AFFECT_DATA(
        where=merc.TO_AFFECTS,
        type="warcry",
        modifier=game_utils.c_div(levels, 7),
        location=merc.APPLY_HITROLL,
        duration=levels,
        level=levels,
    )
    state.affect(af).aftype = state.AFT_SKILL
    ch.affect_add(af)
    af.location = merc.APPLY_SAVES
    af.modifier = -game_utils.c_div(ch.level, 10)
    ch.affect_add(af)
    ch.mana -= 20
    state_checks.WAIT_STATE(ch, 12)


def do_enlist(ctx: api.CommandCtx) -> None:
    """KBK fight.c do_enlist 7953-8055: ``ch`` enlists a warrior mob, which
    follows it, charmed; or the mob scorns it and attacks."""
    extra = api.pack_module("kbk/lib/extra_helpers.py")
    fight = api.pack_module("kbk/lib/fight.py")
    state = api.pack_module("kbk/lib/state.py")
    helpers = api.pack_module("kbk/lib/skills_fight_helpers.py")
    ch = ctx.ch
    chance = state.skill(ch, "enlist")
    if chance <= 10 or ch.level < state.skill_level(ch, "enlist"):
        ch.send("You do not have the skills required to enlist mercenary aid.\n")
        return
    arg = ctx.word()
    if ch.is_affected("enlist"):
        ch.send("You haven't built up the nerve to recruit anyone else yet.\n")
        return
    if not arg:
        ch.send("Who do you wish to enlist as a follower?\n")
        return
    victim = ch.get_char_room(arg)
    if victim is None:
        ch.send("They aren't here.\n")
        return
    if victim is ch:
        ch.send("You can't recruit yourself.\n")
        return
    if victim.is_pc:
        ch.send("Why not just ask them to join you?\n")
        return
    for check in list(instance.characters.values()):
        if check.is_affected("enlist") and check.master == ch.instance_id:
            ch.send("You already have a devoted recruit following you.\n")
            return
    if not victim.act & ActFlag.WARRIOR:
        ch.send("You may only enlist the aid of those trained as warriors.\n")
        return
    level = helpers.drain(ch) + ch.level
    if (ch.is_good() and victim.is_evil()) or (ch.is_evil() and victim.is_good()):
        level = 0
    if _neutral(victim) or _neutral(ch):
        level -= 4
    if victim.is_affected(AffectFlag.CHARM):
        level = 0
    if victim.level + 8 > level:
        level = 0
    if handler_magic.saves_spell(level, victim, merc.DAM_OTHER) or level == 0:
        if game_utils.number_percent() < 50:
            victim.do_say("I don't follow scum such as you!")
        else:
            victim.do_say("You couldn't recruit a mangy dog to your company!")
        extra.myell(ch, "Help! I'm being attacked by %s!" % state_checks.PERS(victim, ch))
        fight.multi_hit(victim, ch, merc.TYPE_UNDEFINED)
        return
    victim.leader = ch.instance_id
    victim.master = ch.instance_id
    levels = helpers.drain(ch) + ch.level
    af = handler_game.AFFECT_DATA(
        where=merc.TO_AFFECTS,
        type="enlist",
        modifier=0,
        level=levels,
        bitvector=AffectFlag.CHARM,
        duration=levels,
        location=0,
    )
    state.affect(af).aftype = state.AFT_SKILL
    victim.affect_add(af)
    af.bitvector = 0
    af.duration = 15
    state.affect(af).affect_list_msg = "unable to enlist aid"
    ch.affect_add(af)
    handler_game.act("$N salutes you and prepares to follow into combat.", ch, None, victim, merc.TO_CHAR)
    handler_game.act("$N salutes $n and falls into line with $s.", ch, None, victim, merc.TO_NOTVICT)


def do_tame(ctx: api.CommandCtx) -> None:
    """KBK fight.c do_tame 8057-8106: ``ch`` calms an aggressive mob for good.
    KBK asks for no skill: one without it tames by levels alone."""
    state = api.pack_module("kbk/lib/state.py")
    helpers = api.pack_module("kbk/lib/skills_fight_helpers.py")
    ch = ctx.ch
    chance = state.skill(ch, "tame")
    arg = ctx.word()
    victim = ch.fighting if not arg else ch.get_char_room(arg)
    if victim is None:
        ch.send("They aren't here to tame though.\n")
        return
    if victim.is_pc:
        ch.send("Why not just talk to them about your problems?\n")
        return
    mob = cast("Npc", victim)  # Npc: is_pc above
    spam_murder = state.flag(OffFlag, "spam_murder")
    if not mob.act & ActFlag.AGGRESSIVE and not mob.off_flags & spam_murder:
        ch.send("They are as tame as they can be.\n")
        return
    chance += (helpers.drain(ch) + ch.level - victim.level - helpers.drain(victim)) * 3
    chance = min(chance, 90)
    state_checks.WAIT_STATE(ch, 12)
    if game_utils.number_percent() > chance:
        handler_game.act("$n tries to calm down $N but fails.", ch, None, victim, merc.TO_NOTVICT)
        handler_game.act("$n tries to calm you down but fails.", ch, None, victim, merc.TO_VICT)
        handler_game.act("You try to calm $N down but fail.", ch, None, victim, merc.TO_CHAR)
        state.improve(ch, "tame", False, 2)
        return
    handler_game.act("$n calms $N down.", ch, None, victim, merc.TO_NOTVICT)
    handler_game.act("You calm $N down.", ch, None, victim, merc.TO_CHAR)
    handler_game.act("$n calms you down.", ch, None, victim, merc.TO_VICT)
    state.improve(ch, "tame", True, 2)
    engine_fight.stop_fighting(victim, True)
    state.char(victim).last_fought = 0
    mob.act &= ~ActFlag.AGGRESSIVE
    mob.off_flags &= ~spam_murder


def do_find_water(ctx: api.CommandCtx) -> None:
    """KBK fight.c do_find_water 8108-8147: ``ch`` digs up a spring."""
    state = api.pack_module("kbk/lib/state.py")
    ch = ctx.ch
    chance = min(state.skill(ch, "find water"), 95)
    if chance == 0 or ch.level < state.skill_level(ch, "find water"):
        ch.send("You poke the ground with a stick but find no water that way.\n")
        return
    if ch.mana < 15:
        ch.send("You don't have the mana.\n")
        return
    room = _here(ch)
    if room.sector_type in (merc.SECT_WATER_SWIM, merc.SECT_WATER_NOSWIM):
        ch.send("Water water all around but not a drop to drink..\n")
        return
    if game_utils.number_percent() > chance:
        handler_game.act("$n pokes the ground with a stick then scratches $s head.", ch, None, None, merc.TO_ROOM)
        ch.send("You poke about on the ground but fail to find any water.\n")
        state.improve(ch, "find water", False, 1)
        ch.mana -= 7
        state_checks.WAIT_STATE(ch, 18)
        return
    handler_game.act("$n pokes at the ground and digs up a spring of natural water!", ch, None, None, merc.TO_ROOM)
    ch.send("You poke about for a bit and eventually dig up a spring of water.\n")
    state_checks.WAIT_STATE(ch, 18)
    ch.mana -= 15
    spring = object_creator.create_item(instance.item_templates[merc.OBJ_VNUM_SPRING], 0)
    state.improve(ch, "find water", True, 1)
    room.put(spring)
    api.hooks.brought(ch, spring)


def do_track(ctx: api.CommandCtx) -> None:
    """KBK fight.c do_track 8149-8201. KBK never gives gsn_track a row (db.c
    258, none in const.c), so it is 0, the row "reserved", which no one below
    level 99 has. Past that, KBK reads the tracks only of a player and then
    asks for a mob: the track is never found (the draw is still made)."""
    state = api.pack_module("kbk/lib/state.py")
    ch = ctx.ch
    sn = "reserved"  # gsn_track
    chance = state.skill(ch, sn)
    if chance == 0 or ch.level < state.skill_level(ch, sn):
        ch.send("You peer intently at the ground but discern nothing.\n")
        return
    victim = ch.get_char_world(ctx.word())
    chance = game_utils.c_div(chance * 2, 3)
    sector = _here(ch).sector_type
    if sector == merc.SECT_INSIDE:
        chance -= 40
    elif sector == merc.SECT_CITY:
        chance -= 35
    elif merc.SECT_WATER_SWIM <= sector < merc.SECT_DESERT:
        chance = 0
    elif sector == merc.SECT_FOREST:
        chance += 25
    # KBK reads dir from a player's track_dir only, and a player fails the
    # !IS_NPC test below: for a mob dir stays 0 (KBK's bug, kept).
    direction = state.char(victim).track_dir.get(_here(ch).vnum, 0) if victim is not None and victim.is_pc else 0
    if game_utils.number_percent() > chance or victim is None or victim.is_pc or direction == 0:
        handler_game.act(
            "$n peers intently at the ground but doesn't seem to find anything.", ch, None, None, merc.TO_ROOM
        )
        ch.send("You peer intently at the ground but uncover nothing new.\n")
        state.improve(ch, sn, False, 2)
        state_checks.WAIT_STATE(ch, 18)
        return
    handler_game.act("$n peers at the ground and seems more enlightened.", ch, None, None, merc.TO_ROOM)
    way = {1: "north", 2: "east", 3: "south", 4: "west", 5: "up"}.get(direction, "down")
    ch.send("You peer at the surroundings and find that %s left %s last time they were here.\n" % (victim.name, way))
    state_checks.WAIT_STATE(ch, 18)
    state.improve(ch, sn, True, 2)


api.register("throw", do_throw, pos=merc.POS_FIGHTING)
api.register("blindness", do_blindness_dust, pos=merc.POS_FIGHTING)
api.register("poisondust", do_poison_dust, pos=merc.POS_FIGHTING)
api.register("warcry", do_warcry, pos=merc.POS_FIGHTING)
api.register("palm", do_palm, pos=merc.POS_FIGHTING)
api.register("nerve", do_nerve, pos=merc.POS_FIGHTING)
api.register("enlist", do_enlist, pos=merc.POS_STANDING)
api.register("tame", do_tame, pos=merc.POS_FIGHTING)
api.register("find water", do_find_water, pos=merc.POS_STANDING)
api.register("fw", do_find_water, pos=merc.POS_STANDING, show=0)
api.register("track", do_track, pos=merc.POS_RESTING)
