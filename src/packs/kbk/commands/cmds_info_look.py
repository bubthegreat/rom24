"""KBK's commands that look at the world (KBK act_info.c): examine, glance,
exits, scan, where, consider, compare, count, lore, eye (of the predator) and
xlook. `look`, `read`, `inventory` and `equipment` are stock's: how KBK shows
a thing, a character and a room is in hooks/looks.py. KBK's colour codes are
left out, as the area converter leaves them out.
"""

from __future__ import annotations

from typing import TYPE_CHECKING, Any, cast

from rom24 import (
    api,
    const,
    fight,
    flags,
    game_utils,
    handler_ch,
    handler_game,
    instance,
    merc,
    state_checks,
)
from rom24.flags import AffectFlag, ContainerFlag, ExitFlag, PlrFlag, RoomFlag
from rom24.miniboa import terminal

if TYPE_CHECKING:
    from collections.abc import Iterable

    from rom24.handler_item import Items
    from rom24.handler_pc import Pc
    from rom24.handler_room import Room
    from rom24.living import Living

# KBK's own flags, as flags/flags.py has them (the same name and bit is no change).
NOBASH = api.flag(api.ExitFlag, "nobash", 1 << 12)
NONOBVIOUS = api.flag(api.ExitFlag, "nonobvious", 1 << 13)
EVALUATION = api.flag(api.PlrFlag, "evaluation", 1 << 9)

HIGHEST = 60  # KBK's MAX_LEVEL: `ch->level == 60`

DIRECTIONS = {
    "n": 0,
    "north": 0,
    "e": 1,
    "east": 1,
    "s": 2,
    "south": 2,
    "w": 3,
    "west": 3,
    "u": 4,
    "up": 4,
    "d": 5,
    "down": 5,
}


def _loc_name(location: int) -> str:
    """KBK handler.c affect_loc_name 3215-3223: its own names (tables.c
    apply_locations), those of KBK's own locations too."""
    return cast("str", api.pack_module("kbk/lib/state.py").APPLY_NAMES.get(location, "(unknown)"))


def _room(ch: Living) -> Room:
    """The room one is in. KBK reads it without asking (a NULL crashes)."""
    return cast("Room", ch.in_room)


def _to_room(exit_: Any) -> Room | None:  # noqa: ANN401 the engine's exit (world_classes.EXIT_DATA)
    """Where an exit leads (u1.to_room), or None."""
    if exit_ is None or exit_.is_broken or not exit_.to_room:
        return None
    return instance.rooms[exit_.to_room]


# --- examine and glance ------------------------------------------------------------------


_GLANCE = (  # KBK act_info.c 593-617, without evaluation
    (100, " is in perfect condition."),
    (90, " has a few scratches."),
    (75, " has some small wounds."),
    (50, " has some nasty cuts."),
    (30, " is bleeding profusely."),
    (15, " is screaming in pain."),
    (0, " is in pretty bad shape."),
)
_EVALUATION = (  # KBK act_info.c 567-591, with evaluation
    (100, " is in perfect condition."),
    (95, " has a few scratches."),
    (90, " has a few bruises."),
    (80, " has some small wounds."),
    (70, " has quite a few wounds."),
    (60, " is covered in bleeding wounds."),
    (50, " is bleeding profusely."),
    (40, " is gushing blood."),
    (30, " is screaming in pain."),
    (20, " is spasming in shock."),
    (10, " is writhing in agony."),
    (1, " is convulsing on the ground."),
)


def _glanced(victim: Living, percent: int) -> str:
    return next((words for least, words in _GLANCE if percent >= least), " is nearly dead.")


def _evaluated(victim: Living, percent: int) -> str:
    return next((words for least, words in _EVALUATION if percent >= least), " is nearly dead.")


@api.command("examine", pos=merc.POS_RESTING, override=True)
def do_examine(ctx: api.CommandCtx) -> None:
    """KBK act_info.c 1400-1447 do_examine: a look, and a look in a drink,
    a container or a corpse. Unlike stock, it says nothing of money or of a
    jukebox, and it checks one's sight and position first."""
    ch = ctx.ch
    if not ch.desc:
        return
    arg = ctx.word()
    if not arg:
        ch.send("Examine what?\n")
        return
    if ch.position < merc.POS_SLEEPING:
        ch.send("You can't see anything but stars!\n")
        return
    if ch.position == merc.POS_SLEEPING:
        ch.send("You can't see anything, you're sleeping!\n")
        return
    if not ch.check_blind():
        return
    ch.do_look(arg)
    item = ch.get_item_here(arg)
    if item is not None and item.item_type in (
        merc.ITEM_DRINK_CON,
        merc.ITEM_CONTAINER,
        merc.ITEM_CORPSE_NPC,
        merc.ITEM_CORPSE_PC,
    ):
        ch.do_look("in %s" % arg)


@api.command("glance", pos=merc.POS_RESTING)
def do_glance(ctx: api.CommandCtx) -> None:
    """KBK act_info.c 1356-1398 do_glance: how one is, and what one wears."""
    ch = ctx.ch
    if not ch.desc:
        return
    if not ctx.arg:
        ch.send("Glance at whom?\n")
        return
    if ch.position < merc.POS_SLEEPING:
        ch.send("You can't see anything but stars!\n")
        return
    if ch.position == merc.POS_SLEEPING:
        ch.send("You can't see anything, you're sleeping!\n")
        return
    if not ch.check_blind():
        return
    victim = ch.get_char_room(ctx.arg)
    if victim is None:
        ch.send("That person isn't here.\n")
        return
    if victim.is_affected("cloak"):
        ch.send(api.hooks.description_seen(victim, ch))
        return
    # KBK act_info.c 567-676 show_char_to_char_2.
    if victim.can_see(ch):
        if ch is victim:
            handler_game.act("$n glances at $mself.", ch, None, None, merc.TO_ROOM)
        else:
            handler_game.act("$n glances at you.", ch, None, victim, merc.TO_VICT)
            handler_game.act("$n glances at $N.", ch, None, victim, merc.TO_NOTVICT)
    handler_ch.show_condition(victim, ch, _evaluated if ch.act & EVALUATION else _glanced)
    handler_ch.show_worn(victim, ch)
    if ch.is_immortal() or not victim.is_immortal():
        handler_ch.peek(victim, ch)


# --- exits and scan ---------------------------------------------------------------------


def _exit_line(ch: Living, door: int, to: Room, left: str = "", right: str = "") -> str:
    """One exit in the long list: "North - A room", and " (room 3001)" for
    an immortal. ``left`` and ``right`` mark a closed door for an immortal."""
    dark = "Too dark to tell" if to.is_dark() else to.name
    line = "%s%-5s%s - %s" % (left, merc.dir_name[door].capitalize(), right, dark)
    return line + (" (room %d)\n" % to.vnum if ch.is_immortal() else "\n")


def _door_marks(info: int) -> tuple[str, str]:
    """KBK act_info.c 1834-1946: how an immortal sees a closed door, the
    first that fits."""
    if info & ExitFlag.PICKPROOF:
        return "*", "*"
    if info & ExitFlag.NOPASS:
        return "(", ")"
    if info & NOBASH:
        return ">", "<"
    if info & (ExitFlag.LOCKED | NONOBVIOUS):
        return ":", ":"
    return "[[", "]]"


@api.command("exits", pos=merc.POS_RESTING, override=True)
def do_exits(ctx: api.CommandCtx) -> None:
    """KBK act_info.c 1769-1960 do_exits. A non-obvious exit shows only to
    an immortal or one with acute vision, and in `exits auto` only; an
    immortal sees how each closed door is kept shut. A closed door is in
    a mortal's list of `exits` only by its "found"."""
    ch = ctx.ch
    auto = ctx.arg.lower() == "auto"
    if not ch.check_blind():
        return
    imm = ch.is_immortal()
    room = _room(ch)
    if auto:
        buf = "[[Exits:"
    elif imm:
        ch.send("\nExit identifiers: [[closed]] *pickproof* (nopass) >nobash< :locked:\n\n")
        buf = "Obvious exits from room %d:\n" % room.vnum
    else:
        buf = "Obvious exits:\n"
    found = False
    acute = imm or ch.is_affected("acute vision")
    for door in range(6):
        pexit = room.exit[door]
        to = _to_room(pexit)
        if pexit is None or to is None:
            continue
        info = pexit.exit_info
        word = merc.dir_name[door]
        if ch.can_see_room(to) and not info & ExitFlag.CLOSED and not info & NONOBVIOUS:
            found = True
            buf += " " + word if auto else _exit_line(ch, door, to)
        elif info & NONOBVIOUS and acute:
            found = True
            if auto:
                buf += " " + word
        elif ch.can_see_room(to) and info & ExitFlag.CLOSED:
            found = True
            if auto and imm:
                left, right = _door_marks(info)
                buf += " %s%s%s" % (left, word, right)
            elif auto:
                buf += " [[%s]]" % word
            elif imm:
                buf += _exit_line(ch, door, to, *_door_marks(info))
    if not found:
        buf += " none" if auto else "None.\n"
    if auto:
        buf += "]]\n"
    ch.send(buf)


_DISTANCE = " **** %d %s **** "  # KBK act_info.c 4620-4623 distance


def _scan_list(room: Room, ch: Living, depth: int, door: int) -> None:
    """KBK act_info.c 4691-4717 scan_list."""
    state = api.pack_module("kbk/lib/state.py")
    ch.send(_DISTANCE % (depth, merc.dir_name[door]) + "\n")
    for rch in state.people(room):
        if rch is ch or (not rch.is_npc() and rch.invis_level > ch.trust):
            continue
        if ch.can_see(rch):
            ch.send(api.hooks.char_line(rch, ch))


@api.command("scan", pos=merc.POS_RESTING, override=True)
def do_scan(ctx: api.CommandCtx) -> None:
    """KBK act_info.c 4628-4689 do_scan: one way (or all six), a room
    further for each ten levels. Each room shows its line, and those in it
    as `look` shows them."""
    ch = ctx.ch
    arg = ctx.word()
    if arg in ("a", "all"):
        for word in merc.dir_name:
            ch.do_scan(word)
        return
    door = DIRECTIONS.get(arg)
    if door is None:
        ch.send("Which way do you want to scan?\n")
        return
    handler_game.act("You scan $T.", ch, None, merc.dir_name[door], merc.TO_CHAR)
    handler_game.act("$n scans $T.", ch, None, merc.dir_name[door], merc.TO_ROOM)
    room = _room(ch)
    for depth in range(1, ch.level // 10 + 2):
        pexit = room.exit[door]
        if pexit is None or pexit.exit_info & ExitFlag.CLOSED:
            continue
        to = _to_room(pexit)
        if to is None:
            return
        room = to
        _scan_list(to, ch, depth, door)
        ch.send("\n")


# --- where, consider, compare, count -------------------------------------------------------


def _shown_where(ch: Living, victim: Living) -> bool:
    """KBK act_info.c 3402-3407: a player whose room do_where may name."""
    room = victim.in_room
    if room is None or room.room_flags & RoomFlag.NOWHERE:
        return False
    if room.room_flags & RoomFlag.IMP_ONLY and ch.level != HIGHEST:
        return False
    if not (ch.is_room_owner(room) or not room.is_private()):
        return False
    return room.area is _room(ch).area


def _where_line(ch: Living, victim: Living, name: str) -> str:
    handler = api.pack_module("kbk/lib/sys_handler.py")
    return "%s%s %s\n" % (
        "(PK) " if handler.can_pk(ch, victim) else "",
        terminal.as_typed("%-28s" % name),
        cast("Room", victim.in_room).name,
    )


@api.command("where", pos=merc.POS_RESTING, override=True)
def do_where(ctx: api.CommandCtx) -> None:
    """KBK act_info.c 3380-3451 do_where. "(PK)" marks one who may be
    fought; `where pk` lists only those. A name finds one who does not
    sneak (a hidden one too)."""
    state = api.pack_module("kbk/lib/state.py")
    handler = api.pack_module("kbk/lib/sys_handler.py")
    ch = ctx.ch
    arg = ctx.word()
    if ch.is_affected(AffectFlag.BLIND):
        ch.send("You can't see anything!")
        return
    if not arg:
        ch.send("Players near you:\n")
        found = False
        for victim in state.playing():
            if not victim.is_npc() and _shown_where(ch, victim) and ch.can_see(victim):
                found = True
                ch.send(_where_line(ch, victim, victim.name))
        if not found:
            ch.send("None.\n")
    elif "pk".startswith(arg):
        found = False
        for victim in state.playing():
            if not victim.is_npc() and _shown_where(ch, victim) and handler.can_pk(ch, victim) and ch.can_see(victim):
                found = True
                ch.send(_where_line(ch, victim, victim.name))
        if not found:
            handler_game.act("You didn't find anyone in PK.", ch, None, arg, merc.TO_CHAR)
    else:
        # KBK walks char_list, newest first.
        for victim in reversed(list(instance.characters.values())):
            room = victim.in_room
            if (
                room is not None
                and room.area is _room(ch).area
                and not victim.is_affected(AffectFlag.SNEAK)
                and (not room.room_flags & RoomFlag.IMP_ONLY or ch.level == HIGHEST)
                and ch.can_see(victim)
                and game_utils.is_name(arg, victim.name)
            ):
                ch.send(_where_line(ch, victim, state_checks.PERS(victim, ch)))
                return
        handler_game.act("You didn't find any $T.", ch, None, arg, merc.TO_CHAR)


@api.command("consider", pos=merc.POS_RESTING, override=True)
def do_consider(ctx: api.CommandCtx) -> None:
    """KBK act_info.c 3453-3511 do_consider: by levels only, and not of one
    who may not be fought."""
    ch = ctx.ch
    arg = ctx.word()
    if not arg:
        ch.send("Consider killing whom?\n")
        return
    victim = ch.get_char_room(arg)
    if victim is None:
        ch.send("They're not here.\n")
        return
    if fight.is_safe(ch, victim):
        ch.send("Don't even think about it.\n")
        return
    diff = victim.level - ch.level
    name = terminal.as_typed(victim.short_descr if victim.is_npc() else victim.name)
    if diff <= -10:
        ch.send("You could kill %s naked and weaponless.\n" % name)
    elif diff <= -5:
        ch.send("%s is no match for you.\n" % name)
    elif diff <= -2:
        ch.send("%s looks like an easy kill.\n" % name)
    elif diff <= 1:
        ch.send("The perfect match!\n")
    elif diff <= 4:
        ch.send("%s looks just a little tough.\n" % name)
    elif diff <= 9:
        ch.send("%s laughs at you mercilessly.\n" % name)
    else:
        ch.send("You must have a fascination with suicide.\n")
    if victim.alignment >= 1:
        msg = "$N smiles happily at you."
    elif victim.alignment <= -1:
        msg = "$N grins evilly at you."
    else:
        msg = "$N seems indifferent towards you."
    handler_game.act(msg, ch, None, victim, merc.TO_CHAR)


def _worth(item: Items) -> int:
    """KBK act_info.c 3340-3360: what compare weighs."""
    v = [value if isinstance(value, int) else 0 for value in item.value]
    if item.item_type == merc.ITEM_ARMOR:
        return v[0] + v[1] + v[2]
    return (1 + v[2]) * v[1] if item.new_format else v[1] + v[2]


@api.command("compare", pos=merc.POS_RESTING, override=True)
def do_compare(ctx: api.CommandCtx) -> None:
    """KBK act_info.c 3282-3378 do_compare: armor by its three armor
    values, a weapon by its dice."""
    ch = ctx.ch
    arg1, arg2 = ctx.word(), ctx.word()
    if not arg1:
        ch.send("Compare what to what?\n")
        return
    obj1 = ch.get_item_carry(arg1, ch)
    if obj1 is None:
        ch.send("You do not have that item.\n")
        return
    if not arg2:
        obj2 = None
        for number in ch.inventory:
            item = instance.items[number]
            if (
                item.equipped_to
                and ch.can_see_item(item)
                and obj1.item_type == item.item_type
                and obj1.wear_flags & item.wear_flags & ~api.WearFlag.TAKE
            ):
                obj2 = item
                break
        if obj2 is None:
            ch.send("You aren't wearing anything comparable.\n")
            return
    else:
        obj2 = ch.get_item_carry(arg2, ch)
        if obj2 is None:
            ch.send("You do not have that item.\n")
            return
    if obj1 is obj2:
        msg = "You compare $p to itself.  It looks about the same."
    elif obj1.item_type != obj2.item_type or obj1.item_type not in (merc.ITEM_ARMOR, merc.ITEM_WEAPON):
        msg = "You can't compare $p and $P."
    else:
        value1, value2 = _worth(obj1), _worth(obj2)
        if value1 == value2:
            msg = "$p and $P look about the same."
        elif value1 > value2:
            msg = "$p looks better than $P."
        else:
            msg = "$p looks worse than $P."
    handler_game.act(msg, ch, obj1, obj2, merc.TO_CHAR)


@api.command("count", pos=merc.POS_SLEEPING, override=True)
def do_count(ctx: api.CommandCtx) -> None:
    """KBK act_info.c 3196-3235 do_count. The day's most counts those one
    cannot see too, and one is told of the most when one sees fewer."""
    state = api.pack_module("kbk/lib/state.py")
    ch = ctx.ch
    on = state.playing()
    count = len([victim for victim in on if ch.can_see(victim)])
    merc.max_on = max(merc.max_on, len(on))
    if count >= merc.max_on:
        ch.send("There are %d characters on, the most so far today.\n" % count)
    else:
        ch.send("There are %d characters on, the most on today was %d.\n" % (count, merc.max_on))


# --- lore, eye of the predator, xlook ------------------------------------------------------


# KBK act_info.c 4834-4866: the weapon's class, by the engine's name of it.
_WEAPON_WORDS = {
    "exotic": "exotic",
    "sword": "sword",
    "dagger": "dagger",
    "spear": "spear",
    "mace": "mace",
    "axe": "axe",
    "flail": "flail",
    "whip": "whip",
    "polearm": "polearm",
    "staff": "staff",
}


def _restrict_text(item: Items) -> str:
    index = instance.item_templates.get(item.vnum)
    held = cast("list[str]", index.packs["kbk"].restrict) if index is not None else []
    return cast("str", api.pack_module("kbk/lib/remainder_helpers.py").restrict_bit_name(held))


def _spell_names(values: Iterable[object]) -> str:
    return "".join(
        " '%s'" % const.skill_table[value].name
        for value in values
        if isinstance(value, str) and value in const.skill_table
    )


@api.command("lore", pos=merc.POS_DEAD)
def do_lore(ctx: api.CommandCtx) -> None:
    """KBK act_info.c 4719-4989 do_lore: what one carries, as identify
    tells it, by the skill lore. Extra flags are each followed by a space
    (KBK bitmask_string)."""
    ch = ctx.ch
    name = ctx.word()
    if ch.get_skill("lore") == 0:
        ch.send("You don't know how to do that.\n")
        return
    item = ch.get_item_carry(name, ch)
    if item is None:
        ch.send("You are not carrying that.\n")
        return
    short = terminal.as_typed(item.short_descr)
    if game_utils.number_percent() > ch.get_skill("lore"):
        ctx.improve("lore", False, 4)
        ch.send("You ponder %s, but fail to learn anything new.\n" % short)
        ctx.wait(merc.PULSE_VIOLENCE)
        return
    ch.send("You ponder %s.\n" % short)
    extra = "".join("%s " % word for word in flags.text(item.extra_flags).split() if word != "none")
    ch.send(
        "%s is a %s, and can be referred to as %s.\nExtra flags %s.\nRestrict flags %s.\n"
        "Weight is %d, value is %d, level is %d.\nIt is made of %s.\n"
        % (
            short,
            item.item_type,
            terminal.as_typed(item.name),
            extra,
            _restrict_text(item),
            item.weight,
            item.cost,
            item.level,
            item.material,
        )
    )
    v = item.value
    if item.item_type in (merc.ITEM_SCROLL, merc.ITEM_POTION, merc.ITEM_PILL):
        ch.send("Level %d spells of:%s.\n" % (cast("int", v[0]), _spell_names(v[1:5])))
    elif item.item_type in (merc.ITEM_WAND, merc.ITEM_STAFF):
        ch.send("Has %d charges of level %d%s.\n" % (cast("int", v[2]), cast("int", v[0]), _spell_names(v[3:4])))
    elif item.item_type == merc.ITEM_DRINK_CON:
        liquid = const.liq_table[cast("str", v[2])]
        ch.send("It holds %s-colored %s.\n" % (liquid.color, liquid.name))
    elif item.item_type == merc.ITEM_CONTAINER:
        ch.send(
            "Capacity: %d#  Maximum weight: %d#  flags: %s\n"
            % (cast("int", v[0]), cast("int", v[3]), flags.text(ContainerFlag(cast("int", v[1]))))
        )
    elif item.item_type == merc.ITEM_WEAPON:
        ch.send("Weapon type is %s.\n" % _WEAPON_WORDS.get(cast("str", v[0]), "unknown"))
        low, high = cast("int", v[1]), cast("int", v[2])
        ch.send("Average damage is %d.\n" % game_utils.c_div((1 + high) * low if item.new_format else low + high, 2))
        if item.weapon_flags:
            ch.send("Weapons flags: %s.\n" % flags.text(item.weapon_flags))
    elif item.item_type == merc.ITEM_ARMOR:
        ch.send(
            "Armor class is %d pierce, %d bash, %d slash, and %d vs. magic.\n"
            % tuple(cast("int", value) for value in v[:4])
        )
    if not item.enchanted:
        for paf in instance.item_templates[item.vnum].affected:
            if paf.location != merc.APPLY_NONE and paf.modifier != 0:
                ch.send("Affects %s by %d.\n" % (_loc_name(paf.location), paf.modifier))
                if paf.bitvector:
                    ch.send(handler_game.bit_line(paf, weapon_case=False))
    for paf in item.affected:
        if paf.location != merc.APPLY_NONE and paf.modifier != 0:
            ch.send("Affects %s by %d" % (_loc_name(paf.location), paf.modifier))
            ch.send(", %d hours.\n" % paf.duration if paf.duration > -1 else ".\n")
            if paf.bitvector:
                ch.send(handler_game.bit_line(paf, weapon_case=True))
    ctx.wait(merc.PULSE_VIOLENCE)
    ctx.improve("lore", True, 4)


@api.command("eye", pos=merc.POS_STANDING)
def do_eye(ctx: api.CommandCtx) -> None:
    """KBK act_info.c 4143-4197 do_eye_of_the_predator: to see the
    invisible and the hidden, for a level in four, while the Ancient's
    cabal has its power."""
    state = api.pack_module("kbk/lib/state.py")
    handler = api.pack_module("kbk/lib/sys_handler.py")
    ch = ctx.ch
    sn = "eye of the predator"
    guild = ch.guild
    if ch.get_skill(sn) == 0 or guild is None or ch.level < guild.level_of(const.skill_table[sn]):
        ch.send("Huh?\n")
        return
    if api.pack_module("kbk/lib/cabals_helpers.py").cabal_down(ch, "ancient", True):
        return
    if ch.is_affected(sn):
        ch.send("You already watch things through predatory eyes.\n")
        return
    if ch.mana < 40:
        ch.send("You do not have the mana.\n")
        return
    if game_utils.number_percent() > cast("Pc", ch).learned.get(sn, 0):
        ch.send("Your vision sharpens but then fades.\n")
        ctx.improve(sn, False, 1)
        ch.mana -= 20
        return
    ch.send("You begin watching things through the eyes of a hunter.\nThe shadows are revealed to you.\n")
    for bit, seen in ((AffectFlag.DETECT_INVIS, "invisible"), (AffectFlag.DETECT_HIDDEN, "hidden")):
        ch.affect_add(
            handler.init_affect(
                sn,
                ch.level,
                ch.level // 4,
                bitvector=bit,
                aftype=state.AFT_POWER,
                msg="grants the ability to detect the %s" % seen,
            )
        )
    ch.mana -= 40
    ctx.improve(sn, True, 1)


@api.command("xlook", pos=merc.POS_DEAD, level=merc.LEVEL_IMMORTAL)
def do_xlook(ctx: api.CommandCtx) -> None:
    """KBK act_info.c 4464-4566 do_xlook: where one is, who is there with
    one, whom one fights, and what one has, for an immortal."""
    state = api.pack_module("kbk/lib/state.py")
    ch = ctx.ch
    if not ctx.arg:
        ch.send("Syntax: xlook <char>\n")
        return
    victim = ch.get_char_world(ctx.arg)
    if victim is None or not ch.can_see(victim):
        ch.send("No such player found.\n")
        return
    room = _room(victim)
    name = victim.short_descr if victim.is_npc() else victim.name
    ch.send("%s is at '%s' (%d) of area '%s'\n" % (terminal.as_typed(name), room.name, room.vnum, room.area))
    ch.send("In room: ")
    found = 0
    for vch in state.people(room):
        if vch is victim or vch.is_npc() or not ch.can_see(vch):
            continue
        if vch.is_same_group(victim):
            ch.send("(GROUP)")
        ch.send(vch.name + " ")
        found += 1
    if not found:
        ch.send("none.")
    foe = victim.fighting
    if foe is not None:
        ch.send("\nFighting: " + terminal.as_typed(foe.short_descr if foe.is_npc() else foe.name))
    else:
        ch.send("\nFighting: none.")
    ch.send("\nDescription: \n%s" % terminal.as_typed(victim.description))
    ch.send("\nEquipment:\n")
    thing = api.pack_module("kbk/hooks/looks.py").thing
    for place, words in merc.eq_slot_strings.items():
        item = victim.get_eq(place)
        if item is not None and ch.can_see_item(item):
            ch.send(words + thing(item, ch, True))
            if ch.is_immortal() and ch.act & PlrFlag.HOLYLIGHT:
                ch.send("  [[%d]]" % item.vnum)
            ch.send("\n")
    ch.send("\nInventory:\n")
    handler_ch.show_list_to_char(victim.inventory, ch, True, False)
