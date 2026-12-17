"""KBK morecabal.c: the cabal commands of the Enforcers, the Outlaws, the
Sylvan and the Knights, and the hacksaw that frees one from shackles.
The Empire's are in cabals_morecabal_empire.py.

A permanent ghost (hooks/ghosts.py) has no part in cabals: after the test
that one has the power, a ghost is told so and stops. The hacksaw is no
cabal's power, and has no such test.
"""

from __future__ import annotations

import types
from typing import TYPE_CHECKING, cast

from rom24 import api, fight, game_utils, handler_game, instance, merc, object_creator, state_checks
from rom24.flags import AffectFlag, PlrFlag, RoomFlag

if TYPE_CHECKING:
    from rom24.handler_room import Room
    from rom24.living import Living

MOB_VNUM_ZOMBIE = 2901  # KBK merc.h 837
MOB_VNUM_STALKER = 2925  # KBK merc.h 861
OBJ_VNUM_DRAGONSWORD, OBJ_VNUM_DRAGONPLATE, OBJ_VNUM_DRAGONARMOR = 4503, 4506, 4507  # KBK merc.h 1447-1450
ROOM_FORCE_DUEL = 4510  # KBK merc.h 1767
CAMOUFLAGE = api.flag(api.AffectFlag, "camouflage", 1 << 30)  # flags/flags.py, KBK merc.h AFF_CAMOUFLAGE
PULSE = merc.PULSE_VIOLENCE

# KBK morecabal.c 2087-2200: dragonarmor's kinds: the words, the name, where
# it lies ("lies" or "lie"), where it is worn and its weight.
ARMOR_KINDS = (
    (("helm", "head"), "a gleaming dragonscale helm", " lies here.", api.WearFlag.HEAD, 15),
    (("legs",), "gleaming dragonscale leggings", " lie here.", api.WearFlag.LEGS, 20),
    (("arms",), "gleaming dragonscale sleeves", " lie here.", api.WearFlag.ARMS, 18),
    (("hands", "gloves"), "gleaming dragonscale gauntlets", " lie here.", api.WearFlag.HANDS, 12),
    (("feet", "boots"), "gleaming dragonscale boots", " lie here.", api.WearFlag.FEET, 14),
    (("shield",), "a gleaming dragonscale shield", " lies here.", api.WearFlag.SHIELD, 25),
    (("waist", "belt"), "a gleaming dragonscale belt", " lies here.", api.WearFlag.WAIST, 8),
    (("wrists", "wrist"), "gleaming dragonscale bracers", " lie here.", api.WearFlag.WRIST, 10),
)

# KBK morecabal.c 340-361: the names a golden weapon may have.
DRAGONSWORDS = (
    "an ornate longsword of pure gold named 'Honorbound'",
    "an intricate rapier of pure gold named 'Shadowbane'",
    "a heavy claymore of pure gold named 'Divine Wrath'",
    "a fine blade of pure gold named 'Vengeance'",
    "a runed scimitar of pure gold named 'Soulforge'",
    "a cutlass of pure gold named 'Storm Cleaver'",
    "a broadsword of pure gold named 'Glory'",
)


# --- small helpers --------------------------------------------------------------------


def _state() -> types.ModuleType:
    return api.pack_module("kbk/lib/state.py")


def _cabals() -> types.ModuleType:
    return api.pack_module("kbk/lib/cabals_helpers.py")


def _fight() -> types.ModuleType:
    return api.pack_module("kbk/lib/fight.py")


def _room(ch: Living) -> Room:
    return cast("Room", ch.in_room)  # Room: one who types a command is somewhere


# --- the Enforcers ---------------------------------------------------------------------


@api.command("wanted", pos=merc.POS_DEAD, log=merc.LOG_ALWAYS)
def do_wanted(ctx: api.CommandCtx) -> None:
    """KBK morecabal.c do_wanted 2789-2861: an Enforcer (or an immortal)
    flags a player a criminal, or clears the flag."""
    ch = ctx.ch
    arg = ctx.word()
    status = ctx.word().lower()
    if ch.is_npc():
        return
    if _cabals().of(ch) != "enforcer" and not ch.is_immortal():
        ch.send("Huh?\n")
        return
    if _cabals().ghost_refused(ch):
        return
    if status == "yes":
        wanted = True
    elif status == "no":
        wanted = False
    else:
        ch.send("Syntax: wanted <player> <yes/no>\n")
        return
    criminal = ch.get_char_world(arg)
    if criminal is None:
        ch.send("That person isn't here.\n")
        return
    if criminal.is_npc():
        ch.send("You can only flag other players.\n")
        return
    state = _state()
    crime = state.flag(PlrFlag, "criminal")
    if wanted:
        if criminal.act & crime:
            ch.send("That person is already a criminal.\n")
            return
        criminal.act |= crime
        criminal.send("You are now WANTED!!\n")
        ch.send("%s is now a criminal.\n" % state.original_name(criminal))
        state.char(criminal).wanteds += 1
        return
    if not criminal.act & crime:
        ch.send("That person is not a criminal.\n")
        return
    criminal.act &= ~crime
    criminal.send("You are no longer wanted.\n")
    ch.send("%s is no longer a criminal.\n" % state.original_name(criminal))
    state.char(criminal).wanteds -= 1


@api.command("shackles", pos=merc.POS_FIGHTING)
def do_shackles(ctx: api.CommandCtx) -> None:
    """KBK morecabal.c do_shackles 156-235: barbed shackles on a criminal."""
    handler = api.pack_module("kbk/lib/sys_handler.py")
    ch = ctx.ch
    state = _state()
    if state.skill(ch, "shackles") == 0 and not (ch.is_npc() and state.mob_vnum(ch) == MOB_VNUM_STALKER):
        ch.send("Huh?\n")
        return
    if _cabals().ghost_refused(ch):
        return
    if _cabals().cabal_down(ch, "enforcer", True):
        return
    arg = ctx.word()
    if not arg:
        ch.send("Shackle who?\n")
        return
    victim = ch.get_char_room(arg)
    if victim is None:
        ch.send("They aren't here.\n")
        return
    if state.is_permanent_ghost(victim):
        ch.send("But they're a ghost!\n")
        return
    if victim.is_affected("bloody shackles"):
        ch.send("They are already bound with shackles.\n")
        return
    if not victim.act & state.flag(PlrFlag, "criminal"):
        handler_game.act("You can't do that.", ch, None, None, merc.TO_CHAR)
        return
    if victim.is_affected("fly"):
        victim.affect_strip("fly")
        victim.send("You fall to the ground.\n")
        handler_game.act("Restrained by your shackles, $N falls to the ground.", ch, None, victim, merc.TO_CHAR)
        return
    for location, modifier in (
        (merc.APPLY_DEX, -10),
        (merc.APPLY_DAMROLL, -5),
        (merc.APPLY_HITROLL, -5),
        (state.APPLY_ATTACK_MOD, -2),
    ):
        victim.affect_add(
            handler.init_affect(
                "bloody shackles",
                ch.level,
                6,
                location=location,
                modifier=modifier,
                aftype=_state().AFT_POWER,
            )
        )
    handler_game.act("You clasp barbed shackles onto $N wrists.", ch, None, victim, merc.TO_CHAR)
    handler_game.act("$n clasps barbed shackles onto $N wrists.", ch, None, victim, merc.TO_NOTVICT)
    handler_game.act(
        "Your hands involuntarily flinch from the stabbing pain as $n clasps barbed shackles onto your wrists.",
        ch,
        None,
        victim,
        merc.TO_VICT,
    )
    _fight().damage(ch, victim, game_utils.number_range(20, 30), "bloody shackles", merc.DAM_NONE, True)


@api.command("hacksaw", pos=merc.POS_STANDING, show=1)
def do_hacksaw(ctx: api.CommandCtx) -> None:
    """KBK morecabal.c do_hacksaw 621-676. As in KBK, a success strips the
    affect "shackles", not the "bloody shackles" that it tests for."""
    ch = ctx.ch
    state = _state()
    skill = state.skill(ch, "hacksaw")
    if skill == 0:
        ch.send("Huh?\n")
        return
    arg = ctx.word()
    if not arg:
        ch.send("Hacksaw who?\n")
        return
    victim = ch.get_char_room(arg)
    if victim is None:
        ch.send("They aren't here.\n")
        return
    if not victim.is_affected("bloody shackles"):
        ch.send("They aren't bound with shackles!\n")
        return
    if game_utils.number_percent() < skill - 15:
        handler_game.act("You release $N's legs by sawing off the shackles.", ch, None, victim, merc.TO_CHAR)
        handler_game.act("$n releases $N's legs by sawing off the shackles.", ch, None, victim, merc.TO_NOTVICT)
        handler_game.act("$n releases your legs by sawing off the shackles.", ch, None, victim, merc.TO_VICT)
        victim.affect_strip("shackles")
        state_checks.WAIT_STATE(ch, PULSE * 2)
        state_checks.WAIT_STATE(victim, PULSE)
        state.improve(ch, "hacksaw", True, 1)
        return
    handler_game.act("You attempt to saw off $N's shackles, and fail.", ch, None, victim, merc.TO_CHAR)
    handler_game.act("$n attempts to saw off $N's shackles, and fails.", ch, None, victim, merc.TO_NOTVICT)
    handler_game.act("$n attempts to saw off your shackles, and fails.", ch, None, victim, merc.TO_VICT)
    state_checks.WAIT_STATE(ch, PULSE * 2)
    state_checks.WAIT_STATE(victim, PULSE * 2)
    state.improve(ch, "hacksaw", False, 4)


# --- the Outlaws -----------------------------------------------------------------------


@api.command("disperse", pos=merc.POS_STANDING)
def do_disperse(ctx: api.CommandCtx) -> None:
    """KBK morecabal.c do_disperse 237-322: each player in the room goes to a
    random room. KBK's check_improve after each failure's return never runs."""
    world = api.pack_module("kbk/lib/sys_world.py")
    handler = api.pack_module("kbk/lib/sys_handler.py")
    ch = ctx.ch
    state = _state()
    if state.skill(ch, "disperse") == 0:
        ch.send("Huh?\n")
        return
    if _cabals().ghost_refused(ch):
        return
    if _cabals().cabal_down(ch, "outlaw", True):
        return
    if ch.is_affected("disperse"):
        ch.send("This power was used too recently.\n")
        return
    room = ch.in_room
    if room is None or room.room_flags & RoomFlag.NO_RECALL:
        ch.send("You failed.\n")
        return
    here = _cabals().of(room)
    if here and here != _cabals().of(ch):
        ch.send("You failed.\n")
        return
    chance = state.skill(ch, "disperse") + 10
    if game_utils.number_percent() > chance:
        ch.send("You failed.\n")
        return
    for vch in state.people(room):
        if vch.is_npc():
            continue
        while True:
            to = world.random_room(vch)
            if not to.room_flags & RoomFlag.NO_RECALL:
                break
        vch.send("The world spins around you and you find yourself somewhere else!\n")
        handler_game.act("$n disappears!", vch, None, None, merc.TO_ROOM)
        state.move(vch, to)
        handler_game.act("$n appears!", vch, None, None, merc.TO_ROOM)
        vch.do_look("auto")
    ch.mana -= ch.level * 2
    state.improve(ch, "disperse", True, 1)
    ch.affect_add(
        handler.init_affect("disperse", ch.level, 15, aftype=_state().AFT_POWER, msg="prevents usage of disperse")
    )
    state_checks.WAIT_STATE(ch, PULSE * 2)


# --- the Sylvan ------------------------------------------------------------------------


@api.command("chameleon", pos=merc.POS_STANDING)
def do_chameleon(ctx: api.CommandCtx) -> None:
    """KBK morecabal.c do_chameleon 2296-2327: camouflage outside of town."""
    ch = ctx.ch
    state = _state()
    if state.skill(ch, "chameleon") == 0:
        ch.send("Huh?\n")
        return
    if _cabals().ghost_refused(ch):
        return
    if ch.is_affected("faerie fog") or ch.is_affected("faerie fire"):
        ch.send("You stand out too much to blend with your surroundings.\n")
        return
    if _room(ch).sector_type in (merc.SECT_CITY, merc.SECT_INSIDE):
        ch.send("You would feel too dirty if you took on the colors of civilization.\n")
        return
    if ch.affected_by & CAMOUFLAGE:
        ch.send("You are already camouflaged.\n")
        return
    ch.send("You change color to blend with your surroundings.\n")
    ch.affected_by |= AffectFlag(CAMOUFLAGE)
    state.improve(ch, "chameleon", True, 1)
    state_checks.WAIT_STATE(ch, 12)


@api.command("insectswarm", pos=merc.POS_STANDING, show=1)
def do_insectswarm(ctx: api.CommandCtx) -> None:
    """KBK morecabal.c do_insectswarm 2329-2416: a swarm of insects on a foe,
    in the wilds. KBK sums a chance it never reads; the roll is the skill's."""
    extra = api.pack_module("kbk/lib/extra_helpers.py")
    handler = api.pack_module("kbk/lib/sys_handler.py")
    ch = ctx.ch
    state = _state()
    arg = ctx.word()
    chance = state.skill(ch, "insectswarm")
    if chance == 0 or (not ch.is_npc() and ch.level < state.skill_level(ch, "insectswarm")):
        ch.send("You don't know how to do that.\n")
        return
    if _cabals().ghost_refused(ch):
        return
    if not arg:
        ch.send("Call insects on who?\n")
        return
    victim = ch.get_char_room(arg)
    if victim is None:
        ch.send("They aren't here.\n")
        return
    if victim.is_affected("insectswarm"):
        ch.send("They are already being swarmed.\n")
        return
    if ch.mana < 50:
        ch.send("You can't find the energy.\n")
        return
    if victim is ch:
        ch.send("You can't call that on yourself!\n")
        return
    if fight.is_safe(ch, victim):
        return
    if not api.pack_module("kbk/lib/sys_world.py").in_wilderness(ch):
        ch.send("You must be in more of a wilderness area to call insects.\n")
        return
    if game_utils.number_percent() < state.skill(ch, "insectswarm") - 15:
        extra.myell(victim, "Help! %s is calling down insects on me!" % state_checks.PERS(ch, victim))
        state_checks.WAIT_STATE(ch, PULSE)
        ch.mana -= 50
        victim.affect_add(
            handler.init_affect(
                "insectswarm",
                ch.level,
                ch.level // 6,
                location=merc.APPLY_DEX,
                modifier=-3,
                aftype=_state().AFT_POWER,
                owner=state.original_name(ch),
            )
        )
        victim.send("You frantically wave your arms as a cloud of insects descends upon you.\n")
        handler_game.act("$n waves $s arms as a cloud of insects descends upon $m.", victim, None, None, merc.TO_ROOM)
        state.improve(ch, "insectswarm", True, 1)
        return
    state_checks.WAIT_STATE(ch, PULSE)
    ch.mana -= 25
    ch.send("You fail to call down insects.\n")
    state.improve(ch, "insectswarm", False, 1)


# --- the Knights -----------------------------------------------------------------------


@api.command("dragonsword", pos=merc.POS_STANDING)
def do_dragonsword(ctx: api.CommandCtx) -> None:
    """KBK morecabal.c do_dragonsword 324-382: a golden weapon, one of seven names."""
    handler = api.pack_module("kbk/lib/sys_handler.py")
    ch = ctx.ch
    state = _state()
    if state.skill(ch, "dragonsword") == 0:
        ch.send("You don't know how to forge golden weapons.\n")
        return
    if _cabals().ghost_refused(ch):
        return
    if ch.is_affected("dragonsword"):
        ch.send("You're not up to forging another dragonsword yet.\n")
        return
    sword = object_creator.create_item(instance.item_templates[OBJ_VNUM_DRAGONSWORD], 0)
    ch.put(sword)
    sword.short_descr = DRAGONSWORDS[game_utils.number_range(0, 6)]
    ch.affect_add(
        handler.init_affect("dragonsword", 51, 40, aftype=_state().AFT_POWER, msg="prevents usage of dragonsword")
    )
    handler_game.act("$n forges a golden weapon!", ch, None, None, merc.TO_ROOM)
    handler_game.act("You forge a golden weapon!", ch, None, None, merc.TO_CHAR)
    state.improve(ch, "dragonsword", True, 3)


@api.command("dragonplate", pos=merc.POS_STANDING)
def do_dragonplate(ctx: api.CommandCtx) -> None:
    """KBK morecabal.c do_dragonplate 384-416."""
    handler = api.pack_module("kbk/lib/sys_handler.py")
    ch = ctx.ch
    state = _state()
    if state.skill(ch, "dragonplate") == 0:
        ch.send("You don't know how to forge a dragonplate.\n")
        return
    if _cabals().ghost_refused(ch):
        return
    if ch.is_affected("dragonplate"):
        ch.send("You're not up to forging another dragonplate yet.\n")
        return
    plate = object_creator.create_item(instance.item_templates[OBJ_VNUM_DRAGONPLATE], 0)
    ch.put(plate)
    ch.affect_add(
        handler.init_affect("dragonplate", 51, 40, aftype=_state().AFT_POWER, msg="prevents usage of dragonplate")
    )
    handler_game.act("$n forges a golden dragonplate!", ch, None, None, merc.TO_ROOM)
    handler_game.act("You forge a golden dragonplate!", ch, None, None, merc.TO_CHAR)
    state.improve(ch, "dragonplate", True, 4)


@api.command("dragonarmor", pos=merc.POS_STANDING)
def do_dragonarmor(ctx: api.CommandCtx) -> None:
    """KBK morecabal.c do_dragonarmor 2066-2275: a piece of dragonscale armor
    of one's level, which lasts 24 hours. As in KBK, it is worn but cannot be
    picked up again once dropped (its wear flags are only the place)."""
    handler = api.pack_module("kbk/lib/sys_handler.py")
    ch = ctx.ch
    state = _state()
    if state.skill(ch, "dragonarmor") == 0:
        ch.send("You don't know how to forge dragonarmor.\n")
        return
    if _cabals().ghost_refused(ch):
        return
    if ch.is_affected("dragonarmor"):
        ch.send("You're not up to forging more dragonarmor yet.\n")
        return
    arg = ctx.word()
    if not arg:
        ch.send("Syntax: dragonarmor <type>\n")
        ch.send("Possible armor types: helm, legs, arms, hands, feet, shield, waist, wrists\n")
        return
    level = ch.level
    obj = object_creator.create_item(instance.item_templates[OBJ_VNUM_DRAGONARMOR], level)
    ac_value = level // 10
    kind = next((kind for kind in ARMOR_KINDS if arg.lower() in kind[0]), None)
    if kind is None:
        ch.send("You can't make dragonarmor like that!\n")
        ch.send("Possible armor types: helm, legs, arms, hands, feet, shield, waist, wrists\n")
        obj.extract()
        return
    _words, name, lies, wear, weight = kind
    obj.name = obj.short_descr = name
    obj.description = (name + lies)[:1].upper() + (name + lies)[1:]
    obj.wear_flags = wear
    obj.weight = weight
    if wear == api.WearFlag.SHIELD:
        ac_value = ac_value * 3 // 2
    obj.value[0] = obj.value[1] = obj.value[2] = obj.value[3] = ac_value
    obj.level = level
    obj.timer = 24
    for location, modifier in ((merc.APPLY_HITROLL, 5), (merc.APPLY_DAMROLL, 5), (merc.APPLY_AC, -(level // 8))):
        paf = handler_game.AFFECT_DATA(
            type="dragonarmor", level=level, duration=-1, location=location, modifier=modifier
        )
        obj.affected.insert(0, paf)  # KBK prepends each (paf->next = obj->affected)
    ch.put(obj)
    handler_game.act("You forge $p from gleaming dragonscales!", ch, obj, None, merc.TO_CHAR)
    handler_game.act("$n forges $p from gleaming dragonscales!", ch, obj, None, merc.TO_ROOM)
    ch.affect_add(
        handler.init_affect("dragonarmor", 51, 40, aftype=_state().AFT_POWER, msg="prevents usage of dragonarmor")
    )
    state.improve(ch, "dragonarmor", True, 4)
    state_checks.WAIT_STATE(ch, PULSE)


@api.command("honorable", pos=merc.POS_STANDING)
def do_honorable_combat(ctx: api.CommandCtx) -> None:
    """KBK morecabal.c do_honorable_combat 418-535: the Light takes both to
    the dueling room (4510), with up to three of the victim's zombies."""
    extra = api.pack_module("kbk/lib/extra_helpers.py")
    handler = api.pack_module("kbk/lib/sys_handler.py")
    ch = ctx.ch
    state = _state()
    if state.skill(ch, "honorable combat") == 0:
        ch.send("Huh?\n")
        return
    if _cabals().ghost_refused(ch):
        return
    if _cabals().cabal_down(ch, "knight", True):
        return
    if ch.is_affected("honorable combat"):
        ch.send("You don't feel up to challenging someone to honorable combat yet.\n")
        return
    arg = ctx.word()
    if not arg:
        ch.send("Challenge who to honorable combat?\n")
        return
    victim = ch.get_char_room(arg)
    if victim is None:
        ch.send("They aren't here.\n")
        return
    if victim.is_npc() or ch.fighting is not None or victim.fighting is not None or ch is victim:
        ch.send("You can't do that.\n")
        return
    if victim.is_affected("honorable combat"):
        ch.send("They cannot yet be called away again to honorable combat.\n")
        return
    arena = cast("Room", state.room(ROOM_FORCE_DUEL))  # Room: knightcastle's dueling room is in the pack
    if any(not vch.is_npc() and not vch.is_immortal() for vch in state.people(arena)):
        ch.send("The arena is in use!\n")
        return
    if game_utils.number_percent() > state.skill(ch, "honorable combat") * 0.75:
        handler_game.act(
            "$n tries to call upon the Light to take $N away to fight to the death, but fails!",
            ch,
            None,
            victim,
            merc.TO_NOTVICT,
        )
        handler_game.act("You failed to call $N away to honorable combat.\n", ch, None, victim, merc.TO_CHAR)
        handler_game.act(
            "$n tries to call upon the Light to take you away to fight to the death, but fails!\n",
            ch,
            None,
            victim,
            merc.TO_VICT,
        )
        ch.mana -= 200
        state_checks.WAIT_STATE(ch, PULSE * 3)
        _fight().multi_hit(victim, ch, merc.TYPE_UNDEFINED)
        return
    pronoun = "her" if ch.sex == merc.SEX_FEMALE else "him"
    if game_utils.number_range(0, 1) == 0:
        cry = "Help! %s is calling me away to duel %s!" % (state_checks.PERS(ch, victim), pronoun)
    else:
        cry = "Help! %s is forcing me to duel %s!" % (state_checks.PERS(ch, victim), pronoun)
    extra.myell(victim, cry)
    handler_game.act("$n calls upon the Light to take $N away to duel to the death!", ch, None, victim, merc.TO_NOTVICT)
    handler_game.act("$n calls upon the Light to take you away to duel to the death!", ch, None, victim, merc.TO_VICT)
    handler_game.act("You call upon the Light to take $N away to duel to the death!", ch, None, victim, merc.TO_CHAR)
    state.improve(ch, "honorable combat", True, 3)
    here = _room(ch)
    if not ch.is_npc():  # KBK writes ch->pcdata (a mob has none)
        state.char(ch).old_room = here.vnum
    state.char(victim).old_room = here.vnum
    zombies = 0
    for zombie in state.people(_room(victim)):
        if (
            zombie.is_npc()
            and zombie.affected_by & AffectFlag.CHARM
            and state.mob_vnum(zombie) == MOB_VNUM_ZOMBIE
            and zombies < 3
        ):
            state.move(zombie, arena)
            zombies += 1
    state.move(ch, arena)
    state.move(victim, arena)
    ch.mana -= 200
    victim.hit = victim.max_hit
    victim.do_look("auto")
    ch.do_look("auto")
    _fight().multi_hit(victim, ch, merc.TYPE_UNDEFINED)
    state_checks.WAIT_STATE(ch, PULSE)
    ch.affect_add(
        handler.init_affect(
            "honorable combat",
            ch.level,
            24,
            aftype=_state().AFT_POWER,
            msg="prevents usage of honorable combat",
        )
    )
