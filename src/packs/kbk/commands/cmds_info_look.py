"""KBK's commands that look at the world (KBK act_info.c): look, read,
examine, glance, exits, scan, where, consider, compare, count, inventory,
equipment, lore, eye (of the predator) and xlook.

KBK draws a thing and a character its own way (format_obj_to_char,
show_list_to_char, show_char_to_char_0/1/2), so this file has its own
copies of them, and every command here uses those. KBK's colour codes are
left out, as the area converter leaves them out.

Not here yet, because nothing in the pack has it:
- OLC's security: one is a builder of an area by its builders list only.
"""

from __future__ import annotations

from typing import TYPE_CHECKING, Any, cast

from rom24 import (
    api,
    const,
    fight,
    flags,
    game_utils,
    handler_game,
    instance,
    merc,
    nanny,
    state_checks,
)
from rom24.flags import AffectFlag, CommFlag, ContainerFlag, ExitFlag, ExtraFlag, PlrFlag, RoomFlag
from rom24.miniboa import terminal

if TYPE_CHECKING:
    from collections.abc import Iterable

    from rom24.handler_item import Items
    from rom24.handler_npc import Npc
    from rom24.handler_pc import Pc
    from rom24.handler_room import Room
    from rom24.living import Living
    from rom24.world_classes import Area

# KBK's own flags, as flags/flags.py has them (the same name and bit is no change).
HIDDEN = api.flag(api.ExtraFlag, "hidden", 1 << 28)
CAMOUFLAGE = api.flag(api.AffectFlag, "camouflage", 1 << 30)
NOBASH = api.flag(api.ExitFlag, "nobash", 1 << 12)
NONOBVIOUS = api.flag(api.ExitFlag, "nonobvious", 1 << 13)
EVALUATION = api.flag(api.PlrFlag, "evaluation", 1 << 9)

MIN_LEVEL_TO_PK = 10  # KBK merc.h 2015
HIGHEST = 60  # KBK's MAX_LEVEL: `ch->level == 60`

# KBK act_info.c 36-58 where_name, by the engine's places in KBK's order
# (WEAR_LIGHT 0 to WEAR_HOLD 17), then the brand and the strap (19, 20). KBK's
# dual wield has no place in the engine. Stock's "float" is not KBK's: it
# comes last, with stock's words.
WHERE = {
    "light": "<used as light>     ",
    "left_finger": "<worn on finger>    ",
    "right_finger": "<worn on finger>    ",
    "neck": "<worn around neck>  ",
    "collar": "<worn around neck>  ",
    "body": "<worn on torso>     ",
    "head": "<worn on head>      ",
    "legs": "<worn on legs>      ",
    "feet": "<worn on feet>      ",
    "hands": "<worn on hands>     ",
    "arms": "<worn on arms>      ",
    "off_hand": "<worn as shield>    ",
    "about_body": "<worn on body>      ",
    "waist": "<worn on waist>     ",
    "left_wrist": "<worn around wrist> ",
    "right_wrist": "<worn around wrist> ",
    "main_hand": "<wielded>           ",
    "held": "<held>              ",
    "dual_wield": "<dual wielded>      ",  # WEAR_DUAL_WIELD 18 (flags/progs2_wear_slots.py)
    "brand": "<branded>           ",  # WEAR_BRAND 19 (flags/progs2_wear_slots.py)
    "strapped": "<strapped on back>  ",  # WEAR_STRAPPED 20
    "float": "<floating nearby>   ",
}

# KBK tables.c 1109-1123 sector_table names, by sector.
SECTORS = (
    "inside city field forest hills mountains water water unused air desert road underwater".split()
)

DIRECTIONS = {"n": 0, "north": 0, "e": 1, "east": 1, "s": 2, "south": 2, "w": 3, "west": 3, "u": 4, "up": 4, "d": 5, "down": 5}


def _loc_name(location: int) -> str:
    """KBK handler.c affect_loc_name 3215-3223: its own names (tables.c
    apply_locations), those of KBK's own locations too."""
    return cast("str", api.pack_module("kbk/lib/state.py").APPLY_NAMES.get(location, "(unknown)"))


def _kbk(ch: Living) -> Any:  # noqa: ANN401 KBK's section of a player (sections.py)
    return cast("Pc", ch).packs["kbk"]


def _room(ch: Living) -> Room:
    """The room one is in. KBK reads it without asking (a NULL crashes)."""
    return cast("Room", ch.in_room)


def _people(room: Room) -> list[Living]:
    return [instance.characters[number] for number in room.people]


def _to_room(exit_: Any) -> Room | None:  # noqa: ANN401 the engine's exit (world_classes.EXIT_DATA)
    """Where an exit leads (u1.to_room), or None."""
    if exit_ is None or exit_.is_broken or not exit_.to_room:
        return None
    return instance.rooms[exit_.to_room]


def is_newbie(ch: Living) -> bool:
    """KBK act_info.c 4442-4451 isNewbie."""
    return not ch.is_npc() and bool(_kbk(ch).newbie)


def can_pk(ch: Living, victim: Living) -> bool:
    """KBK handler.c 1089-1108 can_pk. KBK's char_data ghost is the short
    ghost (Player.ghost_timer), and this pack's permanent ghost counts too
    (hooks/ghosts.py)."""
    if ch is victim:
        return True
    ghost = api.pack_module("kbk/lib/progs_helpers.py").is_ghost
    if ch.is_npc() or victim.is_npc() or ghost(ch) or ghost(victim):
        return False
    if ch.level < MIN_LEVEL_TO_PK or victim.level < MIN_LEVEL_TO_PK:
        return False
    return not (_kbk(victim).newbie or _kbk(ch).newbie)


def true_name(ch: Living) -> str:
    """KBK char_data original_name: one's own name under a disguise."""
    return ch.true_name


def pers(ch: Living, looker: Living) -> str:
    """KBK act_info.c 5001-5021 pers (PERS)."""
    if looker.can_see(ch):
        if ch.is_npc():
            return ch.short_descr
        return "a cloaked figure" if ch.is_affected("cloak form") else ch.name
    return "An Immortal" if ch.is_immortal() and not ch.is_npc() else "someone"


def check_blind(ch: Living) -> bool:
    """KBK act_info.c 731-745 check_blind."""
    if not ch.is_npc() and ch.act & PlrFlag.HOLYLIGHT:
        return True
    if ch.is_affected(AffectFlag.BLIND):
        ch.send("You can't see a thing!\n")
        return False
    return True


def _upper_first(text: str) -> str:
    return text[:1].upper() + text[1:]


# --- how a thing and a character look (KBK act_info.c 119-729) ---------------------------


def format_obj(item: Items, ch: Living, short: bool) -> str:
    """KBK act_info.c 119-163 format_obj_to_char."""
    if (short and not item.short_descr) or not item.description:
        return ""
    buf = ""
    if state_checks.affect_find(item.affected, "unholy bless") is not None:
        buf += "(Unholy Blessing) "
    if item.extra_flags & ExtraFlag.INVIS:
        buf += "(Invis) "
    if ch.is_affected(AffectFlag.DETECT_EVIL) and item.extra_flags & ExtraFlag.EVIL:
        buf += "(Red Aura) "
    if ch.is_affected(AffectFlag.DETECT_GOOD) and item.extra_flags & ExtraFlag.BLESS:
        buf += "(Blue Aura) "
    if ch.is_affected(AffectFlag.DETECT_MAGIC) and item.extra_flags & ExtraFlag.MAGIC:
        buf += "(Magical) "
    if item.extra_flags & ExtraFlag.GLOW:
        buf += "(Glowing) "
    if item.extra_flags & ExtraFlag.HUM:
        buf += "(Humming) "
    if item.extra_flags & HIDDEN and ch.is_immortal():
        buf += "(Hidden) "
    return buf + terminal.as_typed(item.short_descr if short else item.description)


def show_list(ids: Iterable[int], ch: Living, short: bool, nothing: bool) -> None:
    """KBK act_info.c 170-300 show_list_to_char. An NPC or one with holy
    light sees each thing's vnum."""
    if not ch.desc:
        return
    combine = ch.is_npc() or ch.comm & CommFlag.COMBINE
    shown: list[list[Any]] = []  # [text, count]
    for number in ids:
        item = instance.items[number]
        if item.extra_flags & HIDDEN and not ch.is_immortal() and not short:
            continue
        if item.equipped_to or not ch.can_see_item(item):
            continue
        text = format_obj(item, ch, short)
        if ch.is_npc() or ch.act & PlrFlag.HOLYLIGHT:
            text += "  [[%5d]]" % item.vnum
        for entry in shown if combine else ():
            if entry[0] == text:
                entry[1] += 1
                break
        else:
            shown.append([text, 1])
    from rom24 import comm  # it imports the handlers, so not at load time

    output = game_utils.Buffer()
    for text, count in shown:
        if not text:
            continue
        if combine:
            output.add("(%2d) " % count if count != 1 else "     ")
        output.add(text + "\n")
    if nothing and not shown:
        if combine:
            ch.send("     ")
        ch.send("Nothing.\n")
    comm.page_to_char(output.string, ch)


_ON = (  # KBK act_info.c 402-500: the word and the furniture bits of each position
    (merc.POS_SLEEPING, "sleeping", api.FurnitureFlag.SLEEP_AT, api.FurnitureFlag.SLEEP_ON),
    (merc.POS_RESTING, "resting", api.FurnitureFlag.REST_AT, api.FurnitureFlag.REST_ON),
    (merc.POS_SITTING, "sitting", api.FurnitureFlag.SIT_AT, api.FurnitureFlag.SIT_ON),
    (merc.POS_STANDING, "standing", api.FurnitureFlag.STAND_AT, api.FurnitureFlag.STAND_ON),
)


def show_char_0(victim: Living, ch: Living) -> None:
    """KBK act_info.c 302-541 show_char_to_char_0: one line for one who is
    in the room. KBK's "(Ghost)" (char_data ghost) is the engine's marks:
    this pack's ghosts (hooks/ghosts.py). KBK's "(GHOST)" for one who has
    just died (pc_data death_status) is not here: the pack has no such
    state."""
    buf = ""
    if ch.is_immortal() and victim.is_npc():
        buf += "[[Mob: %d]] " % cast("Npc", victim).vnum
    if is_newbie(victim):
        buf += "(NEWBIE) "
    if victim.is_affected(AffectFlag.INVISIBLE):
        buf += "(Invis) "
    if victim.invis_level > merc.LEVEL_HERO:
        buf += "(Wizi) "
    if victim.is_affected("earthfade"):
        buf += "(Earthfade) "
    if victim.is_affected(AffectFlag.HIDE):
        buf += "(Hide) "
    if victim.get_skill("veil of the opaque") == 100:
        buf += "(Veiled) "
    if victim.is_affected("aura"):
        buf += "(Aura) "
    if victim.is_affected(CAMOUFLAGE):
        buf += "(Camouflage) "
    if victim.is_affected(AffectFlag.CHARM):
        buf += "(Charmed) "
    if victim.is_affected(AffectFlag.PASS_DOOR):
        buf += "(Translucent) "
    if victim.is_affected(AffectFlag.FAERIE_FIRE):
        buf += "(Pink Aura) "
    if victim.is_affected("incandescense"):
        buf += "(Glowing) "
    if victim.is_affected("faerie fog"):
        buf += "(Purple Aura) "
    buf += terminal.as_typed(api.hooks.marks(victim))
    if victim.is_evil() and ch.is_affected(AffectFlag.DETECT_EVIL):
        buf += "(Red Aura) "
    if victim.is_good() and ch.is_affected(AffectFlag.DETECT_GOOD):
        buf += "(Golden Aura) "
    shroud = victim.is_affected("shroud")
    if victim.is_affected(AffectFlag.SANCTUARY) and not shroud:
        buf += "(White Aura) "
    if shroud:
        buf += "(Black Aura) "
    if victim.is_affected("snare"):
        buf += "(Ensnared) "
    cloaked = victim.is_affected("cloak form")
    if not victim.is_npc() and cloaked and (ch.level > merc.LEVEL_HERO or api.pack_module("kbk/lib/cabals_helpers.py").of(ch) == "ancient"):
        buf += "[[%s]] " % true_name(victim)
    if victim.is_npc():
        ch.send(buf + terminal.as_typed(victim.long_descr))
        return
    disguised = victim.is_affected("disguise")
    # KBK capitalize: the first letter up, the rest down.
    buf += terminal.as_typed(game_utils.capitalize(pers(victim, ch)))
    if not ch.comm & CommFlag.BRIEF and victim.position == merc.POS_STANDING and not ch.on and not cloaked and not disguised:
        buf += terminal.as_typed(cast("Pc", victim).title)
    if ch.is_immortal() and disguised:
        buf += " (%s in disguise)" % true_name(victim)
    on = instance.items.get(victim.on) if victim.on else None
    if victim.position == merc.POS_DEAD:
        buf += " is DEAD!!"
    elif victim.position == merc.POS_MORTAL:
        buf += " is mortally wounded."
    elif victim.position == merc.POS_INCAP:
        buf += " is incapacitated."
    elif victim.position == merc.POS_STUNNED:
        buf += " is lying here stunned."
    elif victim.position == merc.POS_FIGHTING:
        buf += " is here, fighting "
        foe = victim.fighting
        if foe is None:
            buf += "thin air??"
        elif foe is ch:
            buf += "YOU!"
        elif victim.in_room is foe.in_room:
            buf += "%s." % terminal.as_typed(pers(foe, ch))
        else:
            buf += "someone who left??"
    for position, word, at, upon in _ON:
        if victim.position != position:
            continue
        if on is None:
            buf += " is here." if position == merc.POS_STANDING else " is %s here." % word
        else:
            bits = cast("int", on.value[2])  # furniture: value[2] is its position bits
            place = "at" if bits & at else "on" if bits & upon else "in"
            buf += " is %s %s %s." % (word, place, terminal.as_typed(on.short_descr))
    ch.send(_upper_first(buf) + "\n")


def _show_desc(victim: Living, ch: Living) -> None:
    """KBK act_info.c 4303-4317 showDesc."""
    if victim.is_affected("cloak form"):
        ch.send("The figure is buried deep within a dark colored cloak.\n")
    elif victim.description:
        ch.send(terminal.as_typed(victim.description))
    else:
        handler_game.act("You see nothing special about $M.", ch, None, victim, merc.TO_CHAR)


def _percent(victim: Living) -> int:
    return game_utils.c_div(100 * victim.hit, victim.max_hit) if victim.max_hit > 0 else -1


_HEALTH = (  # KBK act_info.c 4319-4350 showHealth
    (100, " is in excellent condition."),
    (90, " has a few scratches."),
    (75, " has some small wounds and bruises."),
    (50, " has quite a few wounds."),
    (30, " is bleeding profusely."),
    (15, " is writhing in agony."),
    (0, " is convulsing on the ground."),
)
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


def _condition(victim: Living, ch: Living, table: tuple[tuple[int, str], ...], last: str) -> None:
    percent = _percent(victim)
    words = next((said for least, said in table if percent >= least), last)
    ch.send(_upper_first(terminal.as_typed(pers(victim, ch)) + words + "\n"))


def _show_worn(victim: Living, ch: Living, vnum_form: str) -> bool:
    """What one wears, as showEq and show_char_to_char_2 list it."""
    found = False
    for place, words in WHERE.items():
        item = victim.get_eq(place)
        if item is None or not ch.can_see_item(item):
            continue
        if not found:
            ch.send("\n")
            handler_game.act("$N is using:", ch, None, victim, merc.TO_CHAR)
            found = True
        ch.send(words + format_obj(item, ch, True))
        if ch.is_immortal() and ch.act & PlrFlag.HOLYLIGHT:
            ch.send(vnum_form % item.vnum)
        ch.send("\n")
    return found


def _peek(victim: Living, ch: Living) -> None:
    """KBK act_info.c 4386-4397 showInventory (and 663-668)."""
    if victim is not ch and not ch.is_npc() and game_utils.number_percent() < ch.get_skill("peek"):
        ch.send("\nYou peek at the inventory:\n")
        cast("Pc", ch).check_improve("peek", True, 4)
        show_list(victim.inventory, ch, True, True)


def show_char_1(victim: Living, ch: Living) -> None:
    """KBK act_info.c 543-565 show_char_to_char_1: a look at one."""
    if victim.can_see(ch):
        if ch is victim:
            handler_game.act("$n looks at $mself.", ch, None, None, merc.TO_ROOM)
        else:
            handler_game.act("$n looks at you.", ch, None, victim, merc.TO_VICT)
            handler_game.act("$n looks at $N.", ch, None, victim, merc.TO_NOTVICT)
    _show_desc(victim, ch)
    _condition(victim, ch, _HEALTH, " is bleeding to death.")
    cloaked = victim.is_affected("cloak form")
    if not cloaked:
        _show_worn(victim, ch, "  [[%5d]]")
        _peek(victim, ch)


def show_char_2(victim: Living, ch: Living) -> None:
    """KBK act_info.c 567-676 show_char_to_char_2: a glance at one."""
    if victim.can_see(ch):
        if ch is victim:
            handler_game.act("$n glances at $mself.", ch, None, None, merc.TO_ROOM)
        else:
            handler_game.act("$n glances at you.", ch, None, victim, merc.TO_VICT)
            handler_game.act("$n glances at $N.", ch, None, victim, merc.TO_NOTVICT)
    if ch.act & EVALUATION:
        _condition(victim, ch, _EVALUATION, " is nearly dead.")
    else:
        _condition(victim, ch, _GLANCE, " is nearly dead.")
    _show_worn(victim, ch, "  [[%5d]]")
    if victim is not ch and not ch.is_npc() and (ch.is_immortal() or not victim.is_immortal()):
        if game_utils.number_percent() < ch.get_skill("peek"):
            ch.send("\nYou peek at the inventory:\n")
            cast("Pc", ch).check_improve("peek", True, 4)
            show_list(victim.inventory, ch, True, True)


def show_chars(room: Room, ch: Living) -> None:
    """KBK act_info.c 678-729 show_char_to_char. In a globe of darkness one
    sees only the eyes of those who see in the dark (KBK reads the infrared
    of the one seen)."""
    cant_see = _dark_by_globe(ch)
    for rch in _people(room):
        if rch is ch or ch.trust < rch.invis_level:
            continue
        if cant_see and rch.is_affected(AffectFlag.INFRARED):
            ch.send("You see glowing red eyes watching YOU!\n")
        elif cant_see:
            continue
        elif ch.can_see(rch):
            show_char_0(rch, ch)
        elif _room(ch).is_dark() and rch.is_affected(AffectFlag.INFRARED):
            ch.send("You see glowing red eyes watching YOU!\n")


# --- look --------------------------------------------------------------------------------


def _area(room: Room) -> Area | None:
    """A room's area (its name is the key)."""
    return instance.area_templates.get(room.area)


def _is_builder(ch: Living, room: Room) -> bool:
    """KBK olc.h 257 IS_BUILDER, by the area's builders only (OLC's
    security is not here)."""
    area = _area(room)
    if ch.is_npc() or area is None:
        return False
    builders = cast("str", area.packs["kbk"].builders)
    return ch.name in builders or "All" in builders


def _look_in(ch: Living, what: str) -> None:
    """KBK act_info.c 1567-1622: 'look in'."""
    if not what:
        ch.send("Look in what?\n")
        return
    item = ch.get_item_here(what)
    if item is None:
        ch.send("You do not see that here.\n")
        return
    if item.item_type == merc.ITEM_DRINK_CON:
        amount, capacity = cast("int", item.value[1]), cast("int", item.value[0])
        if amount <= 0:
            ch.send("It is empty.\n")
            return
        if amount < game_utils.c_div(capacity, 4):
            share = "less than half-"
        elif amount < game_utils.c_div(3 * capacity, 4):
            share = "about half-"
        else:
            share = "more than half-"
        ch.send("It's %sfilled with  a %s liquid.\n" % (share, const.liq_table[cast("str", item.value[2])].color))
    elif item.item_type in (merc.ITEM_CONTAINER, merc.ITEM_CORPSE_NPC, merc.ITEM_CORPSE_PC):
        if cast("int", item.value[1]) & ContainerFlag.CLOSED:
            ch.send("It is closed.\n")
            return
        handler_game.act("$p holds:", ch, item, None, merc.TO_CHAR)
        show_list(item.inventory, ch, True, True)
    else:
        ch.send("That is not a container.\n")


def _look_room(ch: Living, arg1: str) -> None:
    """KBK act_info.c 1517-1565: 'look' and 'look auto'."""
    room = _room(ch)
    ch.send(room.name)
    if ch.is_immortal() and (ch.is_npc() or ch.act & PlrFlag.HOLYLIGHT or _is_builder(ch, room)):
        sector = SECTORS[room.sector_type] if 0 <= room.sector_type < len(SECTORS) else "undefined"
        ch.send(" [[Room: %d]] [[Area: %s]] [[Sector: %s]]" % (room.vnum, room.area, sector))
    ch.send("\n")
    if not arg1 or (not ch.is_npc() and not ch.comm & CommFlag.BRIEF):
        ch.send("  " + room.description)
    _room_affect_lines(ch)
    if not ch.is_npc() and ch.act & PlrFlag.AUTOEXIT:
        ch.send("\n")
        ch.do_exits("auto")
    show_list(room.items, ch, False, False)
    show_chars(room, ch)


def _look_extra(ch: Living, arg3: str, number: int) -> int | None:
    """KBK act_info.c 1630-1705: an extra description, or a thing by its
    name. None when found; else how many matched."""
    count = 0
    room = _room(ch)
    for ids, carried in ((ch.inventory, True), (room.items, False)):
        for number_ in ids:
            item = instance.items[number_]
            if not ch.can_see_item(item):
                continue
            index = instance.item_templates.get(item.vnum)
            passed = False
            for texts in (item.extra_descr, index.extra_descr if index is not None else []):
                pdesc = game_utils.get_extra_descr(arg3, texts)
                if pdesc is None:
                    continue
                count += 1
                if count == number:
                    ch.send(terminal.as_typed(pdesc))
                    return None
                if carried:
                    passed = True
                    break
            if passed:
                continue
            if game_utils.is_name(arg3, item.name.lower()):
                count += 1
                if count == number:
                    ch.send("%s\n" % terminal.as_typed(item.description))
                    return None
    pdesc = game_utils.get_extra_descr(arg3, room.extra_descr)
    if pdesc is not None:
        count += 1
        if count == number:
            ch.send(pdesc)
            return None
    return count


def _dark_by_globe(ch: Living) -> bool:
    """KBK act_info.c 685-702 and 1488-1508: a globe of darkness hides the
    room from a player who is no dark-elf, unless what one wears gives a
    light of 8 (a glowing thing 1, a light 3)."""
    raffects = api.pack_module("kbk/lib/room_affects_helpers.py")
    if ch.is_npc() or ch.race.name == "dark-elf" or not raffects.is_affected_room(ch.in_room, "globe of darkness"):
        return False
    worn = [instance.items[i] for i in ch.equipped.values() if i is not None and i in instance.items]
    second = api.pack_module("kbk/lib/state.py").second_weapon(ch)
    if second is not None and second not in worn:
        worn.append(second)  # KBK's WEAR_DUAL_WIELD is one of its MAX_WEAR
    light = 0
    for obj in worn:
        if obj.extra_flags & ExtraFlag.GLOW:
            light += 1
        if obj.item_type == merc.ITEM_LIGHT:
            light += 3
    return light < 8


def _room_affect_lines(ch: Living) -> None:
    """KBK act_info.c 1541-1554: what `look` shows of the room's affects:
    their list to an immortal who has holylight or builds the area (KBK's
    do_raffects, commands/wiz_world.py), the ice, the hurricane, and
    the blizzard. KBK asks for gsn_blizzard, which is "blizzard room
    affect" (const.c 7777), not the spell's own: that line never shows."""
    raffects = api.pack_module("kbk/lib/room_affects_helpers.py")
    room = _room(ch)
    if ch.is_immortal() and (ch.act & PlrFlag.HOLYLIGHT or _is_builder(ch, room)):
        ch.send("\n")
        api.pack_module("kbk/commands/wiz_world.py").raffects(ch)
    if raffects.room_affected(room, raffects.AFF_ROOM_ICE_SLICK):
        ch.send("\nThe ground here is covered in a sheet of ice.\n")
    if raffects.is_affected_room(room, "hurricane"):
        ch.send("\nThe billowing winds of a hurricane rage in this room.\n")
    if raffects.is_affected_room(room, "blizzard room affect"):
        ch.send("Biting winds blow furiously from a mighty blizzard here!\n")


@api.command("look", pos=merc.POS_RESTING, override=True)
def do_look(ctx: api.CommandCtx) -> None:
    """KBK act_info.c 1449-1758 do_look. Unlike stock, one with infrared
    sees in the dark, and an immortal sees the room's area and sector by
    its vnum. A bare `look <container>` shows the container, not what it
    holds (KBK has no such default)."""
    ch = ctx.ch
    if not ch.desc:
        return
    if ch.position < merc.POS_SLEEPING:
        ch.send("You can't see anything but stars!\n")
        return
    if ch.position == merc.POS_SLEEPING:
        ch.send("You can't see anything, you're sleeping!\n")
        return
    if not check_blind(ch):
        return
    room = _room(ch)
    pitch_black = not ch.is_npc() and not ch.act & PlrFlag.HOLYLIGHT and room.is_dark() and not ch.is_affected(AffectFlag.INFRARED)
    if pitch_black or (not ch.is_npc() and not ch.is_immortal() and _dark_by_globe(ch)):
        ch.send("It is pitch black ... \n")
        show_chars(room, ch)
        return
    arg1 = ctx.word()
    arg2 = ctx.word()
    number, arg3 = game_utils.number_argument(arg1)
    if not arg1 or arg1 == "auto":
        _look_room(ch, arg1)
        return
    if arg1 in ("i", "in", "on"):
        _look_in(ch, arg2)
        return
    victim = ch.get_char_room(arg1)
    if victim is not None:
        show_char_1(victim, ch)
        return
    count = _look_extra(ch, arg3, number)
    if count is None:
        return
    if count > 0 and count != number:
        if count == 1:
            ch.send("You only see one %s here.\n" % terminal.as_typed(arg3))
        else:
            ch.send("You only see %d of those here.\n" % count)
        return
    door = DIRECTIONS.get(arg1)
    if door is None:
        ch.send("You do not see that here.\n")
        return
    pexit = room.exit[door]
    if pexit is None:
        ch.send("Nothing special there.\n")
        return
    ch.send(pexit.description if pexit.description else "Nothing special there.\n")
    if pexit.keyword and pexit.keyword[0] != " ":
        if pexit.exit_info & ExitFlag.CLOSED:
            handler_game.act("The $d is closed.", ch, None, pexit.keyword, merc.TO_CHAR)
        elif pexit.exit_info & ExitFlag.ISDOOR:
            handler_game.act("The $d is open.", ch, None, pexit.keyword, merc.TO_CHAR)


api.register("l", do_look, pos=merc.POS_RESTING, override=None)
api.register("lo", do_look, pos=merc.POS_RESTING, override=None)
api.register("read", do_look, pos=merc.POS_RESTING, override=True)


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
    if not check_blind(ch):
        return
    ch.do_look(arg)
    item = ch.get_item_here(arg)
    if item is not None and item.item_type in (merc.ITEM_DRINK_CON, merc.ITEM_CONTAINER, merc.ITEM_CORPSE_NPC, merc.ITEM_CORPSE_PC):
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
    if not check_blind(ch):
        return
    victim = ch.get_char_room(ctx.arg)
    if victim is None:
        ch.send("That person isn't here.\n")
        return
    if victim.is_affected("cloak form"):
        ch.send("The figure is buried deep within a dark colored cloak.\n")
        return
    show_char_2(victim, ch)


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
    if not check_blind(ch):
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
    ch.send(_DISTANCE % (depth, merc.dir_name[door]) + "\n")
    for rch in _people(room):
        if rch is ch or (not rch.is_npc() and rch.invis_level > ch.trust):
            continue
        if ch.can_see(rch):
            show_char_0(rch, ch)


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
    return "%s%s %s\n" % ("(PK) " if can_pk(ch, victim) else "", terminal.as_typed("%-28s" % name), cast("Room", victim.in_room).name)


def _playing() -> list[Living]:
    """Each descriptor's character that is in the game, in their order."""
    return [
        cast("Living", d.character)
        for d in merc.descriptor_list
        if d.is_connected(nanny.con_playing) and d.character is not None
    ]


@api.command("where", pos=merc.POS_RESTING, override=True)
def do_where(ctx: api.CommandCtx) -> None:
    """KBK act_info.c 3380-3451 do_where. "(PK)" marks one who may be
    fought; `where pk` lists only those. A name finds one who does not
    sneak (a hidden one too)."""
    ch = ctx.ch
    arg = ctx.word()
    if ch.is_affected(AffectFlag.BLIND):
        ch.send("You can't see anything!")
        return
    if not arg:
        ch.send("Players near you:\n")
        found = False
        for victim in _playing():
            if not victim.is_npc() and _shown_where(ch, victim) and ch.can_see(victim):
                found = True
                ch.send(_where_line(ch, victim, victim.name))
        if not found:
            ch.send("None.\n")
    elif "pk".startswith(arg):
        found = False
        for victim in _playing():
            if not victim.is_npc() and _shown_where(ch, victim) and can_pk(ch, victim) and ch.can_see(victim):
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
                ch.send(_where_line(ch, victim, pers(victim, ch)))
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
    ch = ctx.ch
    on = _playing()
    count = len([victim for victim in on if ch.can_see(victim)])
    merc.max_on = max(merc.max_on, len(on))
    if count >= merc.max_on:
        ch.send("There are %d characters on, the most so far today.\n" % count)
    else:
        ch.send("There are %d characters on, the most on today was %d.\n" % (count, merc.max_on))


# --- inventory and equipment ---------------------------------------------------------------


@api.command("inventory", pos=merc.POS_DEAD, override=True)
def do_inventory(ctx: api.CommandCtx) -> None:
    """KBK act_info.c 3237-3242 do_inventory."""
    ctx.ch.send("You are carrying:\n")
    show_list(ctx.ch.inventory, ctx.ch, True, True)


api.register("i", do_inventory, pos=merc.POS_DEAD, override=None, before="inventory")
api.register("in", do_inventory, pos=merc.POS_DEAD, override=None, before="inventory")


@api.command("equipment", pos=merc.POS_DEAD, override=True)
def do_equipment(ctx: api.CommandCtx) -> None:
    """KBK act_info.c 3244-3280 do_equipment, with KBK's names of places
    and, for an immortal with holy light, each thing's vnum."""
    ch = ctx.ch
    ch.send("You are using:\n")
    found = False
    for place, words in WHERE.items():
        item = ch.get_eq(place)
        if item is None:
            continue
        ch.send(words)
        if ch.can_see_item(item):
            ch.send(format_obj(item, ch, True))
            if ch.is_immortal() and ch.act & PlrFlag.HOLYLIGHT:
                ch.send("  [[%5d]]" % item.vnum)
            ch.send("\n")
        else:
            ch.send("something.\n")
        found = True
    if not found:
        ch.send("Nothing.\n")


# --- lore, eye of the predator, xlook ------------------------------------------------------

# KBK handler.c 3358-3421 restrict_bit_name, in its order: the section's
# names (convert_areas.py _RESTRICT) and what KBK prints. KBK prints no
# sylvan, and "assassin_only" without its space.
_RESTRICT_WORDS = (
    ("human", " human_only"), ("dwarf", " dwarf_only"), ("elf", " elf_only"), ("drow", " drow_only"),
    ("giant", " giant_only"), ("centaur", " centaur_only"), ("troll", " troll_only"),
    ("draconian", " draconian_only"), ("gnome", " gnome_only"), ("warrior", " warrior_only"),
    ("thief", " thief_only"), ("zealot", " zealot_only"), ("paladin", " paladin_only"),
    ("anti_paladin", " AP_only"), ("bard", " bard_only"), ("ranger", " ranger_only"),
    ("channeler", " channeler_only"), ("assassin", "assassin_only"), ("necromancer", " necromancer_only"),
    ("elementalist", " elementalist_only"), ("healer", " healer_only"), ("rager", " rager_only"),
    ("ancient", " ancient_only"), ("mage", " mage_only"), ("arcana", " arcana_only"),
    ("knight", " knight_only"), ("outlaw", " outlaw_only"), ("bounty", " bounty_only"),
    ("newbie", " newbie_only"),
)

# KBK act_info.c 4834-4866: the weapon's class, by the engine's name of it.
_WEAPON_WORDS = {
    "exotic": "exotic", "sword": "sword", "dagger": "dagger", "spear": "spear", "mace": "mace",
    "axe": "axe", "flail": "flail", "whip": "whip", "polearm": "polearm", "staff": "staff",
}


def _restrict_text(item: Items) -> str:
    index = instance.item_templates.get(item.vnum)
    held = set(cast("list[str]", index.packs["kbk"].restrict)) if index is not None else set()
    text = "".join(words for name, words in _RESTRICT_WORDS if name in held)
    return text[1:] if text else "none"


def _spell_names(values: Iterable[object]) -> str:
    return "".join(" '%s'" % const.skill_table[value].name for value in values if isinstance(value, str) and value in const.skill_table)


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
        % (short, item.item_type, terminal.as_typed(item.name), extra, _restrict_text(item), item.weight, item.cost, item.level, item.material)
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
        ch.send("Armor class is %d pierce, %d bash, %d slash, and %d vs. magic.\n" % tuple(cast("int", value) for value in v[:4]))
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
    ch = ctx.ch
    sn = "eye of the predator"
    guild = ch.guild
    if ch.get_skill(sn) == 0 or guild is None or ch.level < guild.level_of(const.skill_table[sn]):
        ch.send("Huh?\n")
        return
    if api.pack_module("kbk/lib/state.py").cabal_down(ch, "ancient", True):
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
    for bit in (AffectFlag.DETECT_INVIS, AffectFlag.DETECT_HIDDEN):
        af = handler_game.AFFECT_DATA()
        af.where = merc.TO_AFFECTS
        af.type = sn
        af.level = ch.level
        af.modifier = 0
        af.location = merc.APPLY_NONE
        af.duration = ch.level // 4
        af.bitvector = bit
        ch.affect_add(af)
    ch.mana -= 40
    ctx.improve(sn, True, 1)


@api.command("xlook", pos=merc.POS_DEAD, level=merc.LEVEL_IMMORTAL)
def do_xlook(ctx: api.CommandCtx) -> None:
    """KBK act_info.c 4464-4566 do_xlook: where one is, who is there with
    one, whom one fights, and what one has, for an immortal."""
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
    ch.send(
        "%s is at '%s' (%d) of area '%s'\n"
        % (terminal.as_typed(name), room.name, room.vnum, room.area)
    )
    ch.send("In room: ")
    found = 0
    for vch in _people(room):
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
    for place, words in WHERE.items():
        item = victim.get_eq(place)
        if item is not None and ch.can_see_item(item):
            ch.send(words + format_obj(item, ch, True))
            if ch.is_immortal() and ch.act & PlrFlag.HOLYLIGHT:
                ch.send("  [[%d]]" % item.vnum)
            ch.send("\n")
    ch.send("\nInventory:\n")
    show_list(victim.inventory, ch, True, False)
