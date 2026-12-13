"""KBK's own movement and woodcraft commands (KBK act_move.c): awareness,
blending, animalcall, door, creep, acute, shadowgate, camouflage, camp,
hometown and cloak.

What KBK keeps on an affect and this engine does not (aftype,
affect_list_msg) is left out. KBK's move_char shows its own messages for one
who creeps or bashes through a door (the affects of "creep" and "door bash");
the engine's move_char has none, so the mover is shown as any other.
"""

from __future__ import annotations

from typing import TYPE_CHECKING, cast

from rom24 import (
    api,
    const,
    fight,
    game_utils,
    handler_ch,
    handler_game,
    handler_magic,
    instance,
    merc,
    object_creator,
    state_checks,
)
from rom24.flags import AffectFlag, ExitFlag, ImmFlag, PlrFlag, RoomFlag

if TYPE_CHECKING:
    from collections.abc import Callable

    from rom24.handler_pc import Pc
    from rom24.handler_room import Room
    from rom24.living import Living

# KBK's own bits (flags/flags.py names them; pack files cannot import each other).
AFF_CAMOUFLAGE = AffectFlag(1 << 30)
EX_NOBASH = ExitFlag(1 << 12)
ROOM_NO_GATE = RoomFlag(1 << 20)

MOB_VNUM_FALCON, MOB_VNUM_WOLF, MOB_VNUM_BEAR, MOB_VNUM_LION = 2906, 2907, 2908, 2909  # KBK merc.h 842-845
ROOM_VNUM_HOMETOWNS = 3008  # KBK merc.h 1788
MIN_LEVEL_TO_PK = 10  # KBK merc.h 2015
WILDERNESS = (merc.SECT_FIELD, merc.SECT_FOREST, merc.SECT_HILLS, merc.SECT_MOUNTAIN, merc.SECT_DESERT)
SNEAKING_RACES = ("elf", "svirfnebli", "dark-elf")  # KBK race_table 3, 4 and 5 (un_sneak)


# --- KBK's small helpers --------------------------------------------------------------


def _room(ch: Living) -> Room:
    return cast("Room", ch.in_room)  # Room: a command is typed by one who is somewhere


def _skill_level(ch: Living, name: str) -> int:
    """KBK's skill_table[sn].skill_level[ch->class]. A mob's class is 0 in
    KBK, the warrior."""
    guild = ch.guild or next(iter(const.guild_table.values()))
    return guild.level_of(const.skill_table[name])


def _affect(ch: Living, sn: str, duration: int, bitvector: int = 0) -> None:
    af = handler_game.AFFECT_DATA()
    af.where = merc.TO_AFFECTS
    af.type = sn
    af.level = ch.level
    af.duration = duration
    af.location = merc.APPLY_NONE
    af.modifier = 0
    af.bitvector = AffectFlag(bitvector)
    ch.affect_add(af)


def _do(ch: Living, command: str, argument: str) -> None:
    """ch.do_<name>(argument): whichever pack's command has that function now
    (living.py declares only some of them for the type checker)."""
    cast("Callable[[str], None]", getattr(ch, command))(argument)


def _improve(ch: Living, sn: str, success: bool, mult: int) -> None:
    if ch.is_pc:
        cast("Pc", ch).check_improve(sn, success, mult)  # Pc: is_pc above


def is_in_wilderness(ch: Living) -> bool:
    """KBK act_move.c 3463 isInWilderness."""
    return _room(ch).sector_type in WILDERNESS


def _revealed(ch: Living) -> bool:
    """KBK's faerie fog, faerie fire or incandescense. KBK's const.c never
    sets gsn_incandescense, so that test there is of skill 0 and never true;
    here it is of a skill nothing gives yet."""
    return any(ch.is_affected(sn) for sn in ("faerie fog", "faerie fire", "incandescense"))


def un_camouflage(ch: Living) -> None:
    """KBK act_move.c 2289."""
    if ch.affected_by & AFF_CAMOUFLAGE:
        ch.affected_by &= ~AFF_CAMOUFLAGE
        handler_game.act("$n steps out from their cover.", ch, None, None, merc.TO_ROOM)
        ch.send("You step out from your cover.\n")


def un_hide(ch: Living) -> None:
    """KBK act_move.c 2314."""
    if ch.affected_by & AffectFlag.HIDE:
        ch.affected_by &= ~AffectFlag.HIDE
        handler_game.act("$n steps out of the shadows.", ch, None, None, merc.TO_ROOM)
        ch.send("You step out of the shadows.\n")


def un_sneak(ch: Living) -> None:
    """KBK act_move.c 2337."""
    if ch.race.name in SNEAKING_RACES:
        return
    if ch.affected_by & AffectFlag.SNEAK:
        ch.affect_strip("sneak")
        ch.affected_by &= ~AffectFlag.SNEAK
        ch.send("You trample around loudly again.\n")


def un_earthfade(ch: Living) -> None:
    """KBK act_move.c 2351."""
    if ch.is_affected("earthfade"):
        ch.affect_strip("earthfade")
        handler_game.act("$n slowly emerges from the ground.", ch, None, None, merc.TO_ROOM)
        ch.send("You slowly emerge from the ground.\n")
        state_checks.WAIT_STATE(ch, 8)


def find_door(ch: Living, arg: str) -> int:
    """KBK act_move.c 759: as stock's, but it says nothing when it finds no door."""
    names = {"n": 0, "north": 0, "e": 1, "east": 1, "s": 2, "south": 2, "w": 3, "west": 3, "u": 4, "up": 4, "d": 5, "down": 5}
    room = _room(ch)
    door = names.get(arg.lower())
    if door is None:
        for door in range(6):
            pexit = room.exit[door]
            if pexit and pexit.exit_info & ExitFlag.ISDOOR and pexit.keyword and game_utils.is_name(arg, pexit.keyword):
                return door
        return -1
    pexit = room.exit[door]
    if pexit is None:
        return -2
    if not pexit.exit_info & ExitFlag.ISDOOR:
        return -3
    return door


def cabal_down(ch: Living, cabal: str = "ancient") -> bool:
    """KBK act_obj.c cabal_down 3276: cabal_down_new with its word
    (lib/cabals_helpers.py)."""
    return cast("bool", api.pack_module("kbk/lib/state.py").cabal_down(ch, cabal, True))


def can_pk(ch: Living, victim: Living) -> bool:
    """KBK handler.c 1089, without what is not here yet: KBK's short ghost
    after a death and its newbie flag."""
    if ch is victim:
        return True
    return not (ch.is_npc() or victim.is_npc() or ch.level < MIN_LEVEL_TO_PK or victim.level < MIN_LEVEL_TO_PK)


# --- the commands -----------------------------------------------------------------------


@api.command("awareness", pos=merc.POS_RESTING)
def do_awareness(ctx: api.CommandCtx) -> None:
    """KBK act_move.c 2789."""
    ch = ctx.ch
    if ch.is_affected("awareness"):
        ch.send("You are already alert to the forests.\n")
        return
    chance = ch.get_skill("awareness")
    if chance == 0 or ch.level < _skill_level(ch, "awareness"):
        ch.send("You don't know which part of the forests to be alert to.\n")
        return
    if ch.mana < 10:
        ch.send("You don't have the mana.\n")
        return
    if game_utils.number_percent() > chance:
        ch.send("You try to watch your surroundings but become distracted.\n")
        _improve(ch, "awareness", False, 1)
        ch.mana -= 5
        return
    ch.send("You start watching your surroundings more carefully.\n")
    _improve(ch, "awareness", True, 1)
    ch.mana -= 10
    _affect(ch, "awareness", ch.level)


@api.command("blending", pos=merc.POS_STANDING)
def do_forest_blending(ctx: api.CommandCtx) -> None:
    """KBK act_move.c 3333."""
    ch = ctx.ch
    chance = ch.get_skill("forest blending")
    if chance < 5 or ch.level < _skill_level(ch, "forest blending"):
        ch.send("You don't know how to blend in with the forests.\n")
        return
    if _room(ch).sector_type != merc.SECT_FOREST:
        ch.send("You aren't within a suitable forest environment.\n")
        return
    if ch.is_affected("forest blending"):
        ch.send("You're already trying to blend in with your surroundings.\n")
        return
    ch.send("You attempt to blend in with the forests.\n")
    if game_utils.number_percent() < chance:
        _improve(ch, "forest blending", True, 1)
        _affect(ch, "forest blending", 5)
    else:
        _improve(ch, "forest blending", False, 1)
        ch.affect_strip("forest blending")
    state_checks.WAIT_STATE(ch, 6)


ANIMALS = {"falcon": MOB_VNUM_FALCON, "wolf": MOB_VNUM_WOLF, "bear": MOB_VNUM_BEAR, "lion": MOB_VNUM_LION}


@api.command("animalcall", pos=merc.POS_STANDING)
def do_animal_call(ctx: api.CommandCtx) -> None:
    """KBK act_move.c 3168."""
    ch = ctx.ch
    arg = ctx.word().lower()
    chance = ch.get_skill("animal call")
    if chance == 0 or ch.level < _skill_level(ch, "animal call"):
        ch.send("You don't know how to call upon animals for aid.\n")
        return
    if not arg:
        ch.send("Call out for which animal? (Falcon, Bear, Lion, Wolf)\n")
        return
    kind = ANIMALS.get(arg)
    if kind is None:
        ch.send("call out for which animal? (Falcon, Bear, Lion, Wolf)\n")
        return
    if ch.is_affected("animal call"):
        ch.send("You aren't able to call upon anymore animals yet.\n")
        return
    if ch.mana < 50:
        ch.send("You don't have the mana.\n")
        return
    if any(
        mob.affected_by & AffectFlag.CHARM and mob.master == ch.instance_id and mob.vnum in ANIMALS.values()
        for mob in instance.npcs.values()
    ):
        ch.send("You already have an animal you should care for.\n")
        return
    if not is_in_wilderness(ch):
        ch.send("You are not within the right environment to call an animal.\n")
        return
    template = instance.npc_templates.get(kind)
    if game_utils.number_percent() > chance or template is None:
        handler_game.act("$n calls out to the wild but nothing responds.", ch, None, None, merc.TO_ROOM)
        ch.send("You call out to the wild but nothing responds.\n")
        ch.mana -= 25
        if template is not None:  # KBK 3239: a bad vnum improves nothing
            _improve(ch, "animal call", False, 1)
        return
    animal = object_creator.create_mobile(template)
    if kind == MOB_VNUM_FALCON:
        animal.max_hit = animal.hit = 3 * ch.max_hit // 4
        animal.damroll = ch.level // 2
        animal.hitroll = 10 * ch.level // 3
        animal.packs["kbk"].attacks = 2  # KBK's numAttacks
    elif kind == MOB_VNUM_WOLF:
        animal.max_hit = animal.hit = ch.max_hit // 2
        animal.damroll = 3 * ch.level // 4
        animal.hitroll = 5 * ch.level // 3
        animal.packs["kbk"].attacks = 1
    elif kind == MOB_VNUM_BEAR:
        animal.max_hit = animal.hit = 2 * ch.max_hit
        animal.damroll = 10 + ch.level // 3
        animal.hitroll = 5 * ch.level
    else:
        animal.max_hit = animal.hit = ch.max_hit
        animal.damroll = animal.hitroll = ch.level
    _room(ch).put(animal)
    animal.level = ch.level
    handler_game.act("A beast of the wilds responds to $n's call!", ch, None, animal, merc.TO_ROOM)
    handler_game.act("A beast of the wilds responds to your call!", ch, None, animal, merc.TO_CHAR)
    ch.mana -= 50
    animal.affected_by |= AffectFlag.CHARM
    animal.leader = animal.master = ch.instance_id
    api.pack_module("kbk/lib/cabals_helpers.py").set_cabal(animal, api.pack_module("kbk/lib/cabals_helpers.py").of(ch))  # KBK 3318
    _affect(ch, "animal call", 12)


@api.command("door", pos=merc.POS_FIGHTING)
def do_door_bash(ctx: api.CommandCtx) -> None:
    """KBK act_move.c 2836."""
    ch = ctx.ch
    arg = ctx.word()
    if not arg:
        ch.send("Bash door which door?\n")
        return
    chance = ch.get_skill("door bash")
    if chance == 0 or ch.level < _skill_level(ch, "door bash"):
        ch.send("You'd hurt yourself doing that.\n")
        return
    if ch.move < 5:
        ch.send("You are too exhausted.\n")
        return
    door = find_door(ch, arg)
    if door < 0:
        return
    pexit = _room(ch).exit[door]
    assert pexit is not None  # find_door found it
    if not pexit.exit_info & ExitFlag.CLOSED:
        ch.send("It's not closed.\n")
        return
    if not pexit.exit_info & ExitFlag.LOCKED:
        ch.send("It's already unlocked, why not just use the knob?\n")
        return
    chance = chance // 4 + ch.level // 5 + ch.stat(merc.STAT_STR) // 2
    if ch.race.name in ("cloud", "storm", "fire"):
        chance += 15
    _do(ch, "do_visible", "")
    direction = merc.dir_name[door]
    if game_utils.number_percent() > chance or pexit.exit_info & EX_NOBASH:
        handler_game.act("$n flies into the $T door and rebounds with a great lack of dignity!", ch, None, direction, merc.TO_ROOM)
        handler_game.act("You fly into the door $T but simply bounce off it like a lump of rock!", ch, None, direction, merc.TO_CHAR)
        fight.damage(ch, ch, game_utils.dice(3, 5), "door bash", merc.DAM_BASH, True)
        _improve(ch, "door bash", False, 1)
        state_checks.WAIT_STATE(ch, 12)
        return
    handler_game.act("$n slams into the $T door and throws it open with a mighty crash!", ch, None, direction, merc.TO_ROOM)
    handler_game.act("You slam into the $T door and it cracks open with a deafening sound!", ch, None, direction, merc.TO_CHAR)
    _improve(ch, "door bash", True, 1)
    state_checks.WAIT_STATE(ch, 12)
    pexit.exit_info &= ~(ExitFlag.LOCKED | ExitFlag.CLOSED)
    to_room = instance.rooms.get(pexit.to_room) if pexit.to_room else None
    pexit_rev = to_room.exit[merc.rev_dir[door]] if to_room else None
    if pexit_rev and pexit_rev.to_room == _room(ch).instance_id:
        pexit_rev.exit_info &= ~(ExitFlag.LOCKED | ExitFlag.CLOSED)
    if game_utils.number_percent() < ch.stat(merc.STAT_DEX):
        return
    # KBK: the affect tells its move_char to show the crash; then it goes.
    _affect(ch, "door bash", -1)
    handler_ch.move_char(ch, door, False)
    ch.affect_strip("door bash")


CREEP = {"n": 0, "north": 0, "e": 1, "east": 1, "s": 2, "south": 2, "w": 3, "west": 3, "u": 4, "up": 4, "d": 5, "down": 5}


@api.command("creep", pos=merc.POS_STANDING)
def do_creep(ctx: api.CommandCtx) -> None:
    """KBK act_move.c 2191."""
    ch = ctx.ch
    chance = ch.get_skill("creep")
    if chance == 0:
        ch.send("Creeping? What's that?\n")
        return
    if not ch.affected_by & AFF_CAMOUFLAGE:
        ch.send("You must be blended in with your surroundings to creep.\n")
        return
    if not ctx.arg:
        ch.send("Creep in which direction?\n")
        return
    direction = CREEP.get(ctx.arg.lower())
    if direction is None:
        ch.send("You can't creep there.\n")
        direction = 0  # KBK 2231 goes on, to the north
    af = handler_game.AFFECT_DATA()
    af.where, af.type, af.level, af.duration = merc.TO_AFFECTS, "creep", ch.level, 1
    af.location, af.modifier, af.bitvector = merc.APPLY_NONE, 0, AffectFlag(0)
    ch.affect_join(af)
    handler_ch.move_char(ch, direction, False)
    ch.affect_strip("creep")
    _improve(ch, "creep", True, 2)
    state_checks.WAIT_STATE(ch, 100 - chance)


@api.command("acute", pos=merc.POS_STANDING)
def do_acute_vision(ctx: api.CommandCtx) -> None:
    """KBK act_move.c 2060. Its check_improve on success comes after the
    return, so it never improves there."""
    ch = ctx.ch
    if ch.get_skill("acute vision") == 0 or ch.level < _skill_level(ch, "acute vision"):
        ch.send("You don't know which bushes to look at.\n")
        return
    if ch.is_affected("acute vision"):
        ch.send("Your eyes are already as sharp as they'll get.\n")
        return
    if ch.mana < 25:
        ch.send("You don't have the mana.\n")
        return
    if game_utils.number_percent() > ch.get_skill("acute vision"):
        ch.send("Your vision sharpens but then dulls.\n")
        _improve(ch, "acute vision", False, 1)
        ch.mana -= 12
        return
    _affect(ch, "acute vision", ch.level)
    ch.mana -= 25
    ch.send("Your vision sharpens.\n")


@api.command("shadowgate", pos=merc.POS_STANDING)
def do_shadowgate(ctx: api.CommandCtx) -> None:
    """KBK act_move.c 2662."""
    ch = ctx.ch
    arg1 = ctx.word()
    if ch.get_skill("shadowgate") == 0:
        ch.send("Huh?\n")
        return
    if cabal_down(ch):
        return
    if ch.is_affected("insectswarm"):
        ch.send("You attempt to transport yourself to safety but loose your concentration as you are bitten by yet another insect.\n")
        return
    if ch.mana < 70:
        ch.send("You do not have the mana.\n")
        return
    learned = cast("Pc", ch).learned.get("shadowgate", 0) if ch.is_pc else 0  # KBK reads pcdata->learned
    if game_utils.number_percent() > learned - 10:
        ch.send("You fail to pass through the shadowplanes.\n")
        _improve(ch, "shadowgate", False, 1)
        ch.mana -= 35
        return
    level = ch.level
    victim = ch.get_char_world(arg1)
    if not _may_gate_to(ch, victim, level):
        ch.send("You failed.\n")
        state_checks.WAIT_STATE(ch, 12)
        return
    there = cast("Room", cast("Living", victim).in_room)  # _may_gate_to: a victim in a room
    ch.mana -= 70
    un_camouflage(ch)
    un_earthfade(ch)
    un_hide(ch)
    un_sneak(ch)
    handler_game.act("$n becomes enshrouded in darkness and disappears!", ch, None, None, merc.TO_ROOM)
    _room(ch).get(ch)
    there.put(ch)
    ch.send("You step into the shadowplane and vanish.\n")
    handler_game.act("A vortex of shadows blasts into the room and $n step forth!", ch, None, None, merc.TO_ROOM)
    ch.do_look("auto")
    state_checks.WAIT_STATE(ch, 12)


def _may_gate_to(ch: Living, victim: Living | None, level: int) -> bool:
    """KBK act_move.c 2699, in its order: a saving throw is rolled only when
    the tests before it pass."""
    if victim is None or victim is ch or victim.in_room is None or not ch.can_see_room(victim.in_room):
        return False
    room = victim.in_room
    if room.room_flags & (ROOM_NO_GATE | RoomFlag.PRIVATE):
        return False
    cabals = api.pack_module("kbk/lib/cabals_helpers.py")
    if cabals.of(room) and cabals.of(room) != cabals.of(ch):  # a cabal's room other than ch's
        return False
    if room.room_flags & RoomFlag.SOLITARY or _room(ch).room_flags & RoomFlag.NO_RECALL or victim.level >= level + 4:
        return False
    if victim.is_npc():
        return not (victim.imm_flags & ImmFlag.SUMMON or handler_magic.saves_spell(level, victim, merc.DAM_OTHER))
    if not can_pk(ch, victim) and victim.act & PlrFlag.NOSUMMON:
        return False
    return not (handler_magic.saves_spell(level, victim, merc.DAM_OTHER) or victim.level > merc.LEVEL_HERO)


@api.command("camouflage", pos=merc.POS_STANDING)
def do_camouflage(ctx: api.CommandCtx) -> None:
    """KBK act_move.c 2149."""
    ch = ctx.ch
    if _revealed(ch) or ch.affected_by & AffectFlag.FAERIE_FIRE:
        ch.send("You can't camouflage while revealed.\n")
        return
    if not is_in_wilderness(ch):
        ch.send("There is no cover here.\n")
        handler_game.act("$n tries to cover $mself on the single leaf on the ground.", ch, None, None, merc.TO_ROOM)
        return
    ch.send("You attempt to blend in with your surroundings.\n")
    if game_utils.number_percent() < ch.get_skill("camouflage"):
        ch.affected_by |= AFF_CAMOUFLAGE
        _improve(ch, "camouflage", True, 2)
    else:
        _improve(ch, "camouflage", False, 2)
        ch.affected_by &= ~AFF_CAMOUFLAGE
        state_checks.WAIT_STATE(ch, 8)


@api.command("camp", pos=merc.POS_RESTING)
def do_camp(ctx: api.CommandCtx) -> None:
    """KBK act_move.c 2108."""
    ch = ctx.ch
    if ch.get_skill("camp") == 0 or ch.level < _skill_level(ch, "camp"):
        ch.send("You don't know how to effectively camp.\n")
        return
    if ch.is_affected("bloodthirst"):
        ch.send("You can't camp while bloodthirsty.\n")
        return
    if ch.position == merc.POS_SLEEPING:
        ch.send("You are already asleep.")  # KBK sends no new line
        return
    if not is_in_wilderness(ch):
        ch.send("This land is not wild enough for you to camp out in.\n")
        return
    _affect(ch, "camp", -1)
    handler_game.act("$n settles down and sets up camp.", ch, None, None, merc.TO_ROOM)
    ch.send("You settle down and set up camp.\n")
    _do(ch, "do_sleep", "")


@api.command("hometown", pos=merc.POS_RESTING, log=merc.LOG_ALWAYS)
def do_hometown(ctx: api.CommandCtx) -> None:
    """KBK act_move.c do_hometown 2936-3011: in the room of hometowns, the
    list of those one may live in, or a move to one for 50 gold a level
    squared (KBK deduct_cost: gold only). A word that names no town is KBK's
    hometown_lookup 0, where none may live; so KBK's last line ("That city
    doesn't exist...") is never reached."""
    ch = ctx.ch
    if ch.is_npc():
        return
    if _room(ch).vnum != ROOM_VNUM_HOMETOWNS:
        ch.send("You can't do that here.\n")
        return
    tables = api.pack_module("kbk/lib/creation_helpers.py")
    held = api.pack_module("kbk/lib/state.py").char(ch)
    arg = ctx.word()
    cost = 50 * (ch.level * ch.level)
    if not arg:
        ch.send("Available hometowns to you are: \n")
        for number, town in enumerate(tables.HOMETOWNS):
            if tables.can_live_in(ch, number):
                if held.hometown == number:
                    ch.send("%-18s (Current hometown)\n" % town.name)
                else:
                    ch.send("%-18s %d gold.\n" % (town.name, cost))
        return
    if ch.gold < cost:
        ch.send("You don't have enough money.\n")
        return
    hometown = max(0, tables.lookup(tuple(town.name for town in tables.HOMETOWNS), arg))
    if hometown == held.hometown:
        ch.send("That is your current hometown already.\n")
        return
    if not tables.can_live_in(ch, hometown):
        ch.send("You cannot live there.\n")
        return
    ch.send("Your hometown is now %s.\n" % tables.HOMETOWNS[hometown].name)
    ch.gold -= min(ch.gold, cost)  # KBK handler.c deduct_cost 2929: gold only
    held.hometown = hometown


@api.command("cloak", pos=merc.POS_STANDING, show=0)
def do_cloak(ctx: api.CommandCtx) -> None:
    """KBK act_move.c 3394. KBK renames the cloaked one "cloaked figure" and
    keeps the true name in original_name; the engine has no second name, so
    the name is not hidden yet (a stub, which says so)."""
    ch = ctx.ch
    arg = ctx.word()
    if ch.is_affected("cloak"):
        ch.affect_strip("cloak")
        if ch.is_affected("eye of the predator"):
            ch.affect_strip("eye of the predator")
        if arg.lower() != "auto":
            ch.send("You throw your cloak to the side, exposing yourself.\n")
        return
    if game_utils.number_percent() < ch.get_skill("cloak"):
        af = handler_game.AFFECT_DATA()
        af.where, af.type, af.level, af.duration, af.bitvector = merc.TO_AFFECTS, "cloak", ch.level, -1, AffectFlag.SNEAK
        for location, modifier in (
            (merc.APPLY_NONE, 0),
            (merc.APPLY_HIT, ch.level * 5),
            (merc.APPLY_MOVE, ch.level * 2),
            (merc.APPLY_MANA, ch.level * 2),
            (merc.APPLY_DAMROLL, 5),
            (merc.APPLY_HITROLL, 5),
        ):
            af.location, af.modifier = location, modifier
            ch.affect_add(af)
        _improve(ch, "cloak", True, 6)
        ch.send("You cloak your presence.\n")
        ch.send("Your name is not hidden yet: that part of the cloak does not work here.\n")
    else:
        _improve(ch, "cloak", False, 3)
        ch.send("You fail to cloak yourself.\n")
