"""The skills and player commands of KBK's extra.c that are no blows:
stance, march, lightwalk, snare, assess, newbie, powers and dedicate."""

from __future__ import annotations

from typing import TYPE_CHECKING, cast

from rom24 import api, const, game_utils, handler_game, handler_magic, merc, state_checks
from rom24.flags import AffectFlag, ImmFlag, PlrFlag, RoomFlag

if TYPE_CHECKING:
    import types

    from rom24.handler_pc import Pc
    from rom24.handler_room import Room
    from rom24.living import Living

# KBK merc.h 1244 AC_PER_ONE_PERCENT_DECREASE_DAMAGE (a double): -75.0
AC_PER_PERCENT = -75.0


def _state() -> types.ModuleType:
    return api.pack_module("kbk/lib/state.py")


def _helpers() -> types.ModuleType:
    return api.pack_module("kbk/lib/extra_helpers.py")


def _room(ch: Living) -> Room:
    return cast("Room", ch.in_room)  # Room: one who types a command stands somewhere


# --- stance -------------------------------------------------------------------------------


def _stance(ch: Living, level: int, name: str, *applies: tuple[int, int]) -> None:
    """The affects of a stance: one for each (location, modifier)."""
    handler = api.pack_module("kbk/lib/sys_handler.py")
    state = _state()
    for location, modifier in applies:
        ch.affect_add(
            handler.init_affect(
                "stance",
                level,
                -1,
                location=location,
                modifier=modifier,
                aftype=state.AFT_SKILL,
                name=name,
            )
        )


@api.command("stance", pos=merc.POS_FIGHTING)
def do_stance(ctx: api.CommandCtx) -> None:
    """KBK extra.c 4189-4379. Some stances are for some races only."""
    handler = api.pack_module("kbk/lib/sys_handler.py")
    state = _state()
    prefix = _helpers().prefix
    ch, argument = ctx.ch, ctx.arg
    if not argument:
        ch.send("Which combat stance do you wish to take?\n")
        return
    if prefix(argument, "none"):
        if not ch.is_affected("stance"):
            ch.send("You aren't in a combat stance!\n")
            return
        ch.affect_strip("stance")
        for paf in ch.affected[:]:
            if paf.type == "body of diamond" and state.affect(paf).name == "diamondback stance":
                ch.affect_remove(paf)
        ch.send("You come up from your fighting stance.\n")
        return
    if state.skill(ch, "stance") < 5:
        ch.send("You do not know how to take an effective combat stance.\n")
        return
    if ch.is_affected("stance"):
        ch.send("You are already in a combat stance!\n")
        return
    race = ch.race.name
    if prefix(argument, "black bear"):
        if race not in ("cloud", "troll"):
            ch.send("Only cloud giants and trolls are capable of adopting the Black Bear stance.\n")
            return
        _stance(ch, 1, "black bear stance", (state.APPLY_ENHANCED_MOD, 20))
        shown = "Black Bear"
    elif prefix(argument, "rabbit"):
        if race not in ("elf", "wood-elf"):
            ch.send("Only elves and wood-elves are capable of adopting the Rabbit stance.\n")
            return
        _stance(ch, 2, "rabbit stance", (merc.APPLY_AC, int(20 * AC_PER_PERCENT)))
        shown = "Rabbit"
    elif prefix(argument, "deer"):
        if race != "centaur":
            ch.send("Only centaurs are capable of adopting the Deer stance.\n")
            return
        _stance(ch, 3, "deer stance", (state.APPLY_ATTACK_MOD, 2))
        shown = "Deer"
    elif prefix(argument, "wolf"):
        _stance(ch, 4, "wolf stance", (state.APPLY_ATTACK_MOD, 1), (state.APPLY_ENHANCED_MOD, 5))
        shown = "Wolf"
    elif prefix(argument, "mongoose"):
        _stance(ch, 6, "mongoose stance", (merc.APPLY_HITROLL, 45), (merc.APPLY_DAMROLL, 5))
        shown = "Mongoose"
    elif prefix(argument, "ent"):
        _stance(ch, 7, "ent stance", (merc.APPLY_AC, int(60 * AC_PER_PERCENT)), (state.APPLY_ENHANCED_MOD, -60))
        shown = "Ent"
    elif prefix(argument, "hawk"):
        _stance(ch, 8, "hawk stance", (state.APPLY_ENHANCED_MOD, 6), (merc.APPLY_HITROLL, 20))
        flight = handler.init_affect(
            "stance",
            8,
            -1,
            bitvector=AffectFlag.FLYING,
            aftype=state.AFT_SKILL,
            name="hawk stance",
        )
        state.affect(flight).affect_list_msg = "grants flight"
        ch.affect_add(flight)
        shown = "Hawk"
    elif prefix(argument, "diamondback"):
        ch.affect_add(handler.init_affect("stance", 8, -1, aftype=state.AFT_INVIS, name="diamondback stance"))
        diamond = handler.init_affect("body of diamond", 8, -1, aftype=state.AFT_SKILL, name="diamondback stance")
        state.affect(diamond).affect_list_msg = "grants a chance to reflect spellcasting"
        ch.affect_add(diamond)
        shown = "Diamondback"
    else:
        ch.send("That is not a valid stance.\n")
        return
    handler_game.act("$n drops into a combat stance.", ch, None, None, merc.TO_ROOM)
    handler_game.act("You drop into the %s stance." % shown, ch, None, None, merc.TO_CHAR)


# --- march, lightwalk, snare, assess ------------------------------------------------------------


@api.command("march", pos=merc.POS_STANDING)
def do_march(ctx: api.CommandCtx) -> None:
    """KBK extra.c 4381-4409: moves for life. KBK's number_range(1.2, 1.3)
    takes ints, 1 and 1: one's moves are doubled."""
    handler = api.pack_module("kbk/lib/sys_handler.py")
    state = _state()
    ch = ctx.ch
    if state.skill(ch, "march") < 75:
        ch.send("You do not know how to march effectively.\n")
        return
    if ch.is_affected("march"):
        ch.send("You are already marching effectively.\n")
        return
    move, hp = ch.move, ch.hit
    ch.move = min(ch.move + move * game_utils.number_range(1, 1), ch.max_move)
    ch.hit = int(ch.hit - hp * 0.2)
    paf = handler.init_affect(
        "march",
        duration=10,
        location=merc.APPLY_DEX,
        modifier=2,
        bitvector=AffectFlag.FLYING,
        aftype=state.AFT_SKILL,
        name="march of the zephyr",
    )
    state.affect(paf).affect_list_msg = "grants flight and raises dexterity by 2"
    ch.affect_add(paf)
    handler_game.act(
        "Sacrificing some of your life energy, you summon divine winds to aid you!", ch, None, None, merc.TO_CHAR
    )
    handler_game.act("The winds sweep under your feet and you begin marching upon them.", ch, None, None, merc.TO_CHAR)
    handler_game.act(
        "The wind sweeps under $n's feet and lifts him slightly into the air.", ch, None, None, merc.TO_ROOM
    )
    state_checks.WAIT_STATE(ch, merc.PULSE_VIOLENCE)


def _lightwalk_fails(ch: Living, victim: Living | None, level: int) -> bool:
    """KBK extra.c 2370: where one cannot walk to, in KBK's order (the saves
    draw only where they are reached)."""
    handler = api.pack_module("kbk/lib/sys_handler.py")
    state = _state()
    if victim is None or victim is ch or victim.in_room is None:
        return True
    room, here = victim.in_room, _room(ch)
    no_gate = state.flag(RoomFlag, "no_gate")
    if not ch.can_see_room(room) or room.room_flags & (no_gate | RoomFlag.PRIVATE):
        return True
    cabal = room.packs["kbk"].cabal
    if (
        (cabal and cabal != state.char(ch).cabal)
        or room.room_flags & RoomFlag.SOLITARY
        or here.room_flags & RoomFlag.NO_RECALL
    ):
        return True
    if victim.level >= level + 4:
        return True
    if victim.is_pc:
        if not handler.can_pk(ch, victim) and victim.act & PlrFlag.NOSUMMON:
            return True
        return bool(handler_magic.saves_spell(level, victim, merc.DAM_OTHER) or victim.level > merc.LEVEL_HERO)
    return bool(victim.imm_flags & ImmFlag.SUMMON or handler_magic.saves_spell(level, victim, merc.DAM_OTHER))


@api.command("lightwalk", pos=merc.POS_STANDING)
def do_lightwalk(ctx: api.CommandCtx) -> None:
    """KBK extra.c 2338-2400: the knights' walk to anyone, in a flash."""
    cabals = api.pack_module("kbk/lib/cabals_helpers.py")
    world = api.pack_module("kbk/lib/sys_world.py")
    state = _state()
    ch = ctx.ch
    arg1 = ctx.word()
    if state.skill(ch, "lightwalk") == 0:
        ch.send("Huh?\n")
        return
    if cabals.cabal_down(ch, "knight", True):
        return
    if ch.is_affected("insectswarm"):
        ch.send(
            "You attempt to transport yourself to safety but loose your concentration as you are bitten by yet another insect.\n"
        )
        return
    if ch.mana < 70:
        ch.send("You do not have the mana.\n")
        return
    learned = cast("Pc", ch).learned.get("lightwalk", 0) if ch.is_pc else state.skill(ch, "lightwalk")
    if game_utils.number_percent() > learned:
        ch.send("You fail to be transported.\n")
        state.improve(ch, "lightwalk", False, 1)
        ch.mana -= 35
        return
    victim = ch.get_char_world(arg1)
    if _lightwalk_fails(ch, victim, ch.level):
        ch.mana -= 35
        ch.send("You failed.\n")
        state_checks.WAIT_STATE(ch, 12)
        return
    target = cast("Living", victim)  # Living: _lightwalk_fails is true for none
    world.un_camouflage(ch)
    world.un_earthfade(ch)
    world.un_hide(ch)
    world.un_sneak(ch)
    ch.mana -= 70
    handler_game.act("$n becomes enshrouded in a bright white light and vanishes!", ch, None, None, merc.TO_ROOM)
    _room(ch).get(ch)
    cast("Room", target.in_room).put(ch)  # Room: _lightwalk_fails tested it
    ch.send("You become enshrouded in a bright white light and appear at your target.\n")
    handler_game.act("$n appears in a bright flash of light.", ch, None, None, merc.TO_ROOM)
    ch.do_look("auto")
    state_checks.WAIT_STATE(ch, 12)


@api.command("snare", pos=merc.POS_STANDING)
def do_snare(ctx: api.CommandCtx) -> None:
    """KBK extra.c 430-489: a snare on the room, which holds the next player
    who walks in (hooks/room_affects.py arrived)."""
    world = api.pack_module("kbk/lib/sys_world.py")
    handler = api.pack_module("kbk/lib/sys_handler.py")
    state = _state()
    raffects = api.pack_module("kbk/lib/room_affects_helpers.py")
    ch = ctx.ch
    if state.skill(ch, "snare") < 5:
        ch.send("You lay some sticks down in a threatening snare to anyone under an inch tall.\n")
        return
    if ch.is_affected("snaretimer"):
        ch.send("You do not feel ready to lay a new snare yet.\n")
        return
    room = _room(ch)
    if raffects.room_affected(room, "snare"):
        ch.send("There is already a snare here.\n")
        return
    if (
        (not world.in_wilderness(ch) and not state_checks.IS_IMMORTAL(ch))
        or room.vnum == 5700
        or room.packs["kbk"].cabal
    ):
        ch.send("You cannot create a snare in this environment.\n")
        return
    raffects.affect_to_room(
        room, raffects.new_affect("snare", ch.level, 24, aftype=state.AFT_SKILL, owner=state.original_name(ch))
    )
    paf = handler.init_affect("snaretimer", ch.level, 24, aftype=state.AFT_SKILL)
    state.affect(paf).affect_list_msg = "unable to create a snare"
    ch.affect_add(paf)
    ch.send("You lay down vines and plants in a cunningly concealed snare to trap the unwary.\n")
    handler_game.act(
        "$n lays down vines and plants in a cunningly concealed snare to trap the unwary.\n",
        ch,
        None,
        None,
        merc.TO_ROOM,
    )
    state_checks.WAIT_STATE(ch, merc.PULSE_VIOLENCE * 4)


@api.command("assess", pos=merc.POS_STANDING)
def do_assess(ctx: api.CommandCtx) -> None:
    """KBK extra.c 1253-1327: what one sees of another's affects, their
    hours a little off."""
    state = _state()
    ch = ctx.ch
    if not ctx.arg:
        ch.send("Syntax: assess <target>\n")
        return
    arg = ctx.word()
    skill = state.skill(ch, "assess")
    if skill < 5:
        ch.send("You don't know how to assess people's conditions.\n")
        return
    victim = ch.get_char_room(arg)
    if victim is None:
        ch.send("They aren't here.\n")
        return
    if victim is ch:
        ch.send("Why not just use affects?\n")
        return
    handler_game.act("You study $N intently, searching for signs of affliction.", ch, None, victim, merc.TO_CHAR)
    if game_utils.number_percent() > skill:
        ch.send("You lose your concentration before finding any telltale signs of affliction.\n")
        state.improve(ch, "assess", False, 1)
        state_checks.WAIT_STATE(ch, merc.PULSE_VIOLENCE)
        ch.mana -= 20
        return
    if not victim.affected:
        ch.send("You are unable to find any signs of affliction.\n")
    who = victim.short_descr if victim.is_npc() else victim.name
    for paf in victim.affected[:]:
        name = paf.type if isinstance(paf.type, str) else "reserved"
        line = "%s seems to be affected by %s.\n" % (who, name)
        fuzzy = game_utils.number_range(0, 2)
        if paf.duration > -1:
            shown = paf.duration + fuzzy if game_utils.number_range(0, 1) == 0 else paf.duration - fuzzy
            line = "%s seems to be affected by %s for about %d hours.\n" % (who, name, shown)
        if paf.duration == -1:
            line = "%s seems to be affected by %s permanently.\n" % (who, name)
        ch.send(line)
    state.improve(ch, "assess", True, 1)
    state_checks.WAIT_STATE(ch, merc.PULSE_VIOLENCE)
    ch.mana -= 40


# --- a player's own -----------------------------------------------------------------------------


@api.command("newbie", pos=merc.POS_DEAD, log=merc.LOG_NEVER)
def do_newbie(ctx: api.CommandCtx) -> None:
    """KBK extra.c 341-355: a new player is protected until it says no."""
    ch = ctx.ch
    if ch.is_npc():
        return
    held = _state().char(ch)
    if not held.newbie:
        ch.send("You are not a newbie.\n")
        return
    if ctx.arg == "off":
        held.newbie = False
        ch.send("You are no longer a protected newbie.\n")
        return
    ch.send("To remove newbie protection, type newbie off.\n")


@api.command("powers", pos=merc.POS_DEAD)
def do_powers(ctx: api.CommandCtx) -> None:
    """KBK extra.c 3464-3596: the powers of one's cabal (its group) that one
    has, by level, as `spells` shows spells."""
    ch = ctx.ch
    if ch.is_npc():
        return
    cabal = _state().char(ch).cabal
    if not cabal:
        ch.send("You are homeless; you have no powers.\n")
        return
    lists = api.pack_module("kbk/commands/cmds_world_skills.py")
    magic = api.pack_module("kbk/lib/magic.py")
    found = magic.level_range(ch, ctx.arg, filtering=False)  # KBK's do_powers reads its levels as do_spells
    if found is None:
        return
    min_lev, max_lev, _name = found
    pc = cast("Pc", ch)  # Pc: is_npc() above
    group = const.group_table.get(cabal)
    guild = cast("const.Guild", pc.guild)  # const.Guild: a player has a class
    rows = []
    for sn in group.spells if group else []:
        skill = const.skill_table.get(sn)
        if skill is None:
            continue
        level = guild.level_of(skill)
        if level < merc.LEVEL_HERO + 1 and min_lev <= level <= max_lev and pc.learned.get(sn, 0) > 0:
            if pc.level < level:
                rows.append((level, "%-18s n/a      " % skill.name))
            else:
                rows.append((level, "%-18s %3d%%      " % (skill.name, pc.learned[sn])))
    if not rows:
        ch.send("No powers found.\n")
        return
    lists._page_columns(ch, rows)  # noqa: SLF001 as KBK's do_spells pages them


@api.command("dedicate", pos=merc.POS_DEAD, log=merc.LOG_ALWAYS)
def do_dedicate(ctx: api.CommandCtx) -> None:
    """KBK extra.c 4136-4187: a paladin gives its life to the shield or the
    two-handed sword, and learns that group's skills (at 1%)."""
    state = _state()
    ch = ctx.ch
    if ch.is_npc() or getattr(ch.guild, "name", "") != "paladin":
        ch.send("You cannot dedicate unless you are a Paladin.\n")
        return
    pc = cast("Pc", ch)  # Pc: is_npc() above
    held = state.char(ch)
    if held.dedication != 0:
        ch.send("You've already dedicated.\n")
        return
    argument = ctx.arg.lower()
    if argument == "shield":
        held.dedication, group = state.DED_SHIELD, "ded shield"
        ch.send("You have chosen to dedicate your life to the Shield.\n")
        for name in ("Shield of Purity", "Shield of Redemption", "Shield of Truth", "Shield of Justice"):
            ch.send("You feel graced with the knowledge of %s!\n" % name)
    elif argument == "two-hand":
        held.dedication, group = state.DED_TWOHAND, "ded sword"
        ch.send("You have chosen to dedicate your life to the Two-Handed Sword.\n")
        ch.send("You feel graced with the knowledge of Swordplay!\n")
        ch.send("You feel graced with the knowledge of Drive!\n")
    else:
        ch.send("That is not a valid dedication.\nValid dedications: two-hand, shield.\n")
        return
    for sn in const.group_table[group].spells:
        skill = const.skill_table.get(sn)
        if (
            skill is not None and cast("const.Guild", pc.guild).level_of(skill) < merc.LEVEL_HERO + 1
        ):  # const.Guild: a paladin's
            pc.learned[sn] = 1
