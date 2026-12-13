"""The immortals' commands of KBK's act_wiz.c and db.c that look at or change
the world: arealinks, areset, arena, copyover, raffects, rastrip, astrip,
qcrumble, brands, unbrands, vmstat, vostat, otype and gget.

What KBK has and the engine does not, so these commands see nothing of it:

- The brand slot (WEAR_BRAND). Nobody wears a brand, so ``brands`` finds
  none to copy and ``unbrands`` none to take away.
- KBK's short ghost timer (char_data ghost) that ``arena`` sets, and the
  arena's own death (raw_kill's arena branch, its trophies).

KBK's ``element`` command has no code: its row in interp.c (line 101) is
commented out and there is no do_element in KBK's source.
"""

from __future__ import annotations

import os
from typing import TYPE_CHECKING, cast

from rom24 import (
    api,
    comm,
    db,
    flags,
    game_utils,
    handler_game,
    instance,
    interp,
    merc,
    nanny,
    object_creator,
    settings,
)
from rom24.flags import WizFlag

if TYPE_CHECKING:
    import types

    from rom24.handler_item import Items
    from rom24.handler_room import Room
    from rom24.living import Living
    from rom24.world_classes import Area

# KBK act_wiz.c 7722: arealinks names the first five ways (it never looks down).
DIR_NAME = ("north", "east", "south", "west", "up", "down")
MAX_KEY_HASH = 1024  # KBK merc.h: room_index_hash's buckets
OBJ_VNUM_ARENA_TROPHY = 26010  # KBK merc.h 1394
# KBK act_wiz.c do_arena: where the arena starts and ends.
ARENA_MORTALS, ARENA_IMMORTALS = 26000, 26060
ARENA_OUT_MORTALS, ARENA_OUT_IMMORTALS = 3014, 1200
# KBK tables.c type_flags (all settable but "pc corpse"): the name typed, and
# the engine's item type (or KBK's own, kept in the object's kbk section).
TYPE_FLAGS = {
    "light": "light", "scroll": "scroll", "wand": "wand", "staff": "staff", "weapon": "weapon",
    "treasure": "treasure", "armor": "armor", "potion": "potion", "furniture": "furniture", "trash": "trash",
    "container": "container", "drinkcontainer": "drink", "key": "key", "food": "food", "money": "money",
    "boat": "boat", "npccorpse": "npc_corpse", "fountain": "fountain", "pill": "pill", "protect": "protect",
    "map": "map", "portal": "portal", "warpstone": "warp_stone", "roomkey": "room_key", "gem": "gem",
    "jewelry": "jewelry", "jukebox": "jukebox", "instrument": "instrument",
}
# KBK tables.c wear_flags: the name typed and the engine's (or the pack's) flag.
WEAR_FLAGS = {
    "take": "take", "finger": "finger", "neck": "neck", "body": "body", "head": "head", "legs": "legs",
    "feet": "feet", "hands": "hands", "arms": "arms", "shield": "shield", "about": "about", "waist": "waist",
    "wrist": "wrist", "wield": "wield", "hold": "hold", "nosac": "no_sac", "brand": "brand", "strap": "strap",
}
# KBK tables.c weapon_class: a weapon's value[0].
WEAPON_CLASS = ("exotic", "sword", "dagger", "spear", "mace", "axe", "flail", "whip", "polearm", "staff")
WEAR_BRAND = "brand"  # KBK's slot; the engine has none yet

# KBK's global `arena` (act_wiz.c do_arena). Nothing else reads it yet; a
# reload of the pack sets it back to off.
_arena = {"on": False}


def _state() -> types.ModuleType:
    return api.pack_module("kbk/lib/state.py")


def _wiz() -> types.ModuleType:
    return api.pack_module("kbk/lib/wiz_helpers.py")


def _run(ch: Living, name: str, argument: str) -> None:
    """KBK do_<name>(ch, argument): the game's command of that name."""
    found = interp.cmd_table.get(name)
    if found is not None:
        found.do_fun(ch, argument)


def _areas() -> list[Area]:
    """KBK area_first's list: the areas in the order they load."""
    return sorted(instance.areas.values(), key=lambda area: area.index)


def _room_hash() -> list[Room]:
    """KBK room_index_hash's walk: bucket by bucket (vnum % 1024), and in a
    bucket the last loaded first (db.c puts each new room at the head)."""
    rooms = list(instance.room_templates.values())
    order = {id(room): place for place, room in enumerate(rooms)}
    return sorted(rooms, key=lambda room: (room.vnum % MAX_KEY_HASH, -order[id(room)]))


def _playing() -> list[Living]:
    """The characters of KBK's descriptors at CON_PLAYING."""
    return [
        cast("Living", d.character)
        for d in list(merc.descriptor_list)
        if d.is_connected(nanny.con_playing) and d.character is not None
    ]


def _move(ch: Living, room: Room | None) -> None:
    """KBK char_from_room, then char_to_room."""
    if room is None:
        return
    if ch.in_room is not None:
        ch.in_room.get(ch)
    room.put(ch)


# --- astrip, rastrip, raffects -------------------------------------------------------------


@api.command("astrip", pos=merc.POS_DEAD, level=merc.L5, log=merc.LOG_ALWAYS)
def do_astrip(ctx: api.CommandCtx) -> None:
    """KBK act_wiz.c do_astrip 5758-5790: every affect that may be stripped
    comes off (KBK's affect field strippable)."""
    ch = ctx.ch
    arg = ctx.word()
    victim = ch if not arg else ch.get_char_world(arg)
    if victim is None:
        ch.send("They aren't here.\n")
        return
    for paf in list(victim.affected):
        if not _state().affect(paf).strippable:
            continue
        victim.affect_remove(paf)
    if victim is not ch:
        handler_game.act("All strippable affects removed from $N.", ch, None, victim, merc.TO_CHAR)
    else:
        ch.send("All strippable affects removed from yourself.\n")


@api.command("rastrip", pos=merc.POS_DEAD, level=merc.L6)
def do_rastrip(ctx: api.CommandCtx) -> None:
    """KBK act_wiz.c do_rastrip 6445-6470: a room's affects all come off
    (here, or the one ``find_location`` names)."""
    ch = ctx.ch
    location = ch.in_room if not ctx.arg else game_utils.find_location(ch, ctx.arg)
    if location is None:
        ch.send("No such room exists.\n")
        return
    for paf in location.affected[:]:
        if paf in location.affected:
            location.affect_remove(paf)
    handler_game.act("All affects stripped from '$t'.", ch, location.name, None, merc.TO_CHAR)


# KBK const.c's word of an aftype in raffects (act_wiz.c 6488-6497).
AFTYPE_WORDS = {0: "Spell", 1: "Skill", 2: "Power", 4: "Commune"}
AFT_MALADY = 3


def raffects(ch: Living) -> None:
    """KBK act_wiz.c do_raffects 6472-6520: the room's affects. KBK's line of
    a malady's affect is what its buffer held before (the last line, or
    nothing): so here too."""
    raffects = api.pack_module("kbk/lib/room_affects_helpers.py")
    room = cast("Room", ch.in_room)  # Room: one who types a command stands somewhere
    if not room.affected:
        ch.send("The room is not affected by anything.\n")
        return
    ch.send("The room is affected by:\n")
    buf = ""
    for paf in room.affected:
        owner = raffects.owner(paf)
        kind = raffects.aftype(paf)
        if kind != AFT_MALADY:
            buf = "%s: '%s' " % (AFTYPE_WORDS.get(kind, "Spell"), paf.type)
        ch.send(buf)
        where = "flag" if paf.where == merc.TO_ROOM_FLAGS else "const" if paf.where == merc.TO_ROOM_CONST else "aff"
        buf = "modifies %s by %d for %d hours with %s-bits %s, owner %s, level %d.\n" % (
            raffects.raffect_loc_name(paf.location),
            paf.modifier,
            paf.duration,
            where,
            "NULL",
            api.pack_module("kbk/lib/state.py").original_name(owner) if owner is not None else "none",
            paf.level,
        )
        ch.send(buf)


@api.command("raffects", pos=merc.POS_DEAD, level=merc.L6)
def do_raffects(ctx: api.CommandCtx) -> None:
    """KBK act_wiz.c do_raffects 6472-6520; `look` shows it too
    (commands/cmds_info_look.py)."""
    raffects(ctx.ch)


# --- qcrumble, gget ------------------------------------------------------------------------


@api.command("qcrumble", pos=merc.POS_DEAD, level=56, log=merc.LOG_ALWAYS)
def do_qcrumble(ctx: api.CommandCtx) -> None:
    """KBK act_wiz.c do_qcrumble 6660-6691: an object one here carries is
    gone, and only the immortal is told. KBK tells of it after extract_obj,
    from freed memory; here the object's name is read first."""
    ch = ctx.ch
    arg1, arg2 = ctx.word(), ctx.word()
    if not arg1 or not arg2:
        ch.send("Quietly crumble what from whom?\n")
        return
    victim = ch.get_char_room(arg2)
    if victim is None:
        ch.send("They aren't here.\n")
        return
    obj = victim.get_item_carry(arg1, ch)
    if obj is None:
        ch.send("You can't find it.\n")
        return
    handler_game.act("$p quietly crumbles into dust.", ch, obj, None, merc.TO_CHAR)
    if _state().char(victim).dual_wield == obj.instance_id:
        _state().char(victim).dual_wield = 0
    obj.extract()


@api.command("gget", pos=merc.POS_DEAD, level=55, show=0)
def do_global_get(ctx: api.CommandCtx) -> None:
    """KBK act_wiz.c do_global_get 8195-8220: the first object of that vnum
    in the game (object_list: the newest first) comes to the immortal.
    KBK takes it with extract_obj, which destroys what it holds, and then
    gives the object itself: so here too its contents are gone. Nothing
    is said when it is found."""
    ch = ctx.ch
    if not ctx.arg:
        ch.send("Get what globally?\n")
        return
    vnum = game_utils.atoi(ctx.arg)
    obj = next((item for item in reversed(list(instance.items.values())) if item.vnum == vnum), None)
    if obj is None:
        ch.send("Object not found.\n")
        return
    if obj.environment is not None:
        holder = obj.environment
        if holder.is_living and _state().char(holder).dual_wield == obj.instance_id:
            _state().char(holder).dual_wield = 0
        holder.get(obj)
    for item_id in list(obj.inventory):
        content = instance.items[item_id]
        obj.get(content)
        content.extract()
    ch.put(obj)


# --- brands, unbrands ----------------------------------------------------------------------


@api.command("brands", pos=merc.POS_DEAD, level=54, log=merc.LOG_ALWAYS)
def do_brands(ctx: api.CommandCtx) -> None:
    """KBK act_wiz.c do_brands 7522-7575: the immortal's brand, copied onto
    another. The engine has no brand slot yet, so nobody has one."""
    ch = ctx.ch
    if ch.level < 53 or ch.is_npc():
        ch.send("Huh?\n")
        return
    arg1 = ctx.word()
    if not arg1:
        ch.send("Syntax: brands <char>\n")
        return
    victim = ch.get_char_world(arg1)
    if victim is None:
        ch.send("They aren't playing.\n")
        return
    if ch is victim:
        ch.send("Trying to brand yourself?\n")
        return
    if victim.get_eq(WEAR_BRAND) is not None:
        ch.send("That person already has a brand.\n")
        return
    brand = ch.get_eq(WEAR_BRAND)
    if brand is not None:
        copy = object_creator.create_item(instance.item_templates[brand.vnum], 0)
        object_creator.clone_item(brand, copy)
        victim.put(copy)
        victim.raw_equip(copy, WEAR_BRAND)
        ch.send("That person now has your brand.\n")
        victim.send("You wince in agony as the hot metal brands you!\n")
        if not victim.is_immortal() and not victim.is_npc():
            _wiz().add_history(None, victim, "AUTO: Branded by %s.\n" % ch.name)
        return
    ch.send("You don't have a brand yourself.\n")


@api.command("unbrands", pos=merc.POS_DEAD, level=54, log=merc.LOG_ALWAYS)
def do_unbrands(ctx: api.CommandCtx) -> None:
    """KBK act_wiz.c do_unbrands 7577-7625: a brand is taken away. The engine
    has no brand slot yet, so nobody has one."""
    ch = ctx.ch
    if ch.level < 53 or ch.is_npc():
        ch.send("Huh?\n")
        return
    arg1 = ctx.word()
    if not arg1:
        ch.send("Syntax: unbrand <char>\n")
        return
    victim = ch.get_char_world(arg1)
    if victim is None:
        ch.send("They aren't playing.\n")
        return
    if victim.is_npc():
        ch.send("Trying to unbrand a mob?\n")
        return
    if ch is victim:
        ch.send("Trying to unbrand yourself?\n")
        return
    brand = victim.get_eq(WEAR_BRAND)
    if brand is None:
        ch.send("That person doesn't have a brand.\n")
        return
    victim.unequip(brand, silent=True)
    brand.extract()
    ch.send("You have unbranded that person.\n")
    victim.send("Your brand is painfully removed.\n")
    if not victim.is_immortal():
        _wiz().add_history(None, victim, "AUTO: Unbranded by %s.\n" % ch.name)


# --- vmstat, vostat, otype -----------------------------------------------------------------


@api.command("vmstat", pos=merc.POS_DEAD, level=0)
def do_vmstat(ctx: api.CommandCtx) -> None:
    """KBK act_wiz.c do_vmstat 6522-6550: a mob of that vnum is made here,
    shown by ``mstat <its name>`` (the first of that name in the world, as
    in KBK), and taken away."""
    ch = ctx.ch
    arg = ctx.word()
    if not arg or not game_utils.is_number(arg):
        ch.send("VMSTAT Mobiles:\n")
        ch.send("Syntax: vmstat [vnum] or vmstat [name]\n")
        return
    template = instance.npc_templates.get(game_utils.atoi(arg))
    if template is None:
        ch.send("No mob has that vnum.\n")
        return
    victim = object_creator.create_mobile(template)
    cast("Room", ch.in_room).put(victim)  # Room: an immortal stands somewhere
    _run(ch, "mstat", victim.name)
    victim.extract(True)


@api.command("vostat", pos=merc.POS_DEAD, level=0)
def do_vostat(ctx: api.CommandCtx) -> None:
    """KBK act_wiz.c do_vostat 6552-6606: an object of that vnum (or the
    first by vnum whose names hold the whole argument) is made here, shown
    by ``ostat <its names>``, and taken away."""
    ch = ctx.ch
    argument = ctx.arg
    arg1 = ctx.word()
    if not arg1:
        ch.send("VOSTAT Objects:\n")
        ch.send("Syntax: vostat [vnum] or vostat [name]\n")
        return
    template: Items | None = None
    if game_utils.is_number(arg1):
        template = instance.item_templates.get(game_utils.atoi(arg1))
        if template is None:
            ch.send("No object has that vnum.\n")
            return
    else:
        template = next(
            (instance.item_templates[vnum] for vnum in sorted(instance.item_templates)
             if game_utils.is_name(argument, instance.item_templates[vnum].name)),
            None,
        )
    if template is None:
        ch.send("No objects by that name were found.\n")
        return
    obj = object_creator.create_item(template, 0)
    cast("Room", ch.in_room).put(obj)  # Room: an immortal stands somewhere
    _run(ch, "ostat", obj.name)
    obj.extract()


def _item_type(obj: Items) -> str:
    """The object's type as KBK names it: KBK's own (instrument, skeleton)
    is kept in its kbk section, where the engine has none."""
    return cast("str", obj.packs["kbk"].item_type or obj.item_type)  # str: item_type is a name (merc ITEM_*)


@api.command("otype", pos=merc.POS_DEAD, level=0)
def do_otype(ctx: api.CommandCtx) -> None:
    """KBK act_wiz.c do_otype 6785-6877: every object of a type; of armor,
    those worn there (wear_flags); of weapons, those of a class. Each row:
    its area, vnum, how many there are and may be, material, level, name.
    How many there are is the pack's count of a limited object's copies
    (hooks/limits.py real_copies): KBK's limcount."""
    ch = ctx.ch
    arg1 = ctx.word()
    arg2 = game_utils.read_word(ctx.arg)[1]
    if not arg1:
        ch.send("Type 'help otype' for usage.\n")
        return
    word = arg1.lower()
    wear = 0
    weapon: str | None = None
    if word == "armor":
        flag = flags.names(api.WearFlag).get(WEAR_FLAGS.get(arg2.lower(), "")) if arg2 else None
        if flag is None:
            ch.send("No such armor type.\n")
            return
        wear = int(flag)
    elif word == "weapon":
        if arg2.lower() not in WEAPON_CLASS:
            ch.send("No such weapon type.\n")
            return
        weapon = arg2.lower()
    elif word not in TYPE_FLAGS:
        ch.send("Unknown Type.\n")
        return
    kind = TYPE_FLAGS[word]
    copies = api.pack_module("kbk/hooks/limits.py").real_copies
    rows = []
    for vnum in sorted(instance.item_templates):
        obj = instance.item_templates[vnum]
        if _item_type(obj) != kind:
            continue
        if word == "armor":
            if not int(obj.wear_flags) & wear:
                continue
        elif word == "weapon":
            if obj.value[0] != weapon:
                continue
        rows.append(
            "Area [%-25s] %5d (%3d/%3d) %-12s L%2d - %s\n"
            % (obj.area, vnum, copies(vnum), obj.packs["kbk"].limit, obj.material, obj.level, obj.short_descr)
        )
    if not rows:
        ch.send("No objects of that type exist.\n")
    elif ch.lines:
        comm.page_to_char("".join(rows), ch)
    else:
        ch.send("".join(rows))


# --- areset, arealinks ---------------------------------------------------------------------


@api.command("areset", pos=merc.POS_DEAD, level=merc.L5, log=merc.LOG_ALWAYS)
def do_areset(ctx: api.CommandCtx) -> None:
    """KBK db.c do_areset 4415-4456: an area resets now, named by its file
    ("midgaard.are") or its number (KBK's area vnum: its place in the
    list of areas, from 0)."""
    ch = ctx.ch
    arg = ctx.word()
    choice = game_utils.atoi(arg) if game_utils.is_number(arg) else -1
    if not arg:
        ch.send("Please choose an area to reset.\n")
        ch.send("Syntax: areset <filename>.\n")
        ch.send("Syntax: areset <vnum>.\n")
        return
    for number, area in enumerate(_areas()):
        if number == choice or arg.lower() == area.file_name.lower():
            db.reset_area(area)
            area.age = game_utils.number_range(0, 3)
            ch.send("Area: %s has been reset.\n" % area.name)
            handler_game.wiznet(
                "Area: %s has just been reset by %s." % (area.name, ch.name), None, None, WizFlag.RESETS, 0, 0
            )


def _links(area: Area) -> list[str]:
    """Each exit (but down) of the area's rooms to a room of another area:
    (room vnum, way, the other area's name, its room's vnum)."""
    found = []
    for room in _room_hash():
        if not area.min_vnum <= room.vnum <= area.max_vnum:
            continue
        for door in range(5):
            pexit = room.exit[door]
            if pexit is None:
                continue
            to_room = instance.room_templates.get(cast("int", pexit.to_room_vnum))
            if to_room is not None and not area.min_vnum <= to_room.vnum <= area.max_vnum:
                found.append((room.vnum, DIR_NAME[door], to_room.area, to_room.vnum))
    return [" (%d) links %s to %s (%d)" % link for link in found]


def _file(name: str) -> str:
    """Where KBK's arealinks writes its file: here, in the system folder,
    by the file's own name (no folders)."""
    return os.path.join(settings.SYSTEM_DIR, os.path.basename(name))


@api.command("arealinks", pos=merc.POS_DEAD, level=53, log=merc.LOG_ALWAYS)
def do_arealinks(ctx: api.CommandCtx) -> None:
    """KBK act_wiz.c do_arealinks 7708-7947: the exits of an area (the one
    here, the one that holds a vnum, the first whose name starts so) or of
    every area ("all") that lead into another. KBK checks north to up, not
    down. With a second word the list goes to that file instead; here the
    file is written in the system folder."""
    ch = ctx.ch
    arg1, arg2 = ctx.word(), ctx.word()
    if arg1.lower() == "all":
        text = ""
        for area in _areas():
            text += "*** %s (%d to %d) ***\n" % (area.name, area.min_vnum, area.max_vnum)
            links = _links(area)
            text += "".join("   %s\n" % line for line in links)
            if not links and not arg2:  # KBK adds it to the screen's buffer only
                text += "    No links to other areas found.\n"
        if arg2:
            with open(_file(arg2), "w", encoding="utf-8") as fp:
                fp.write(text)
        else:
            comm.page_to_char(text, ch)
        return
    if not arg1:
        area = ch.in_room.in_area if ch.in_room is not None else None
        if area is None:
            ch.send("You aren't in an area right now, funky.\n")
            return
    elif game_utils.is_number(arg1):
        vnum = game_utils.atoi(arg1)
        if vnum <= 0 or vnum > 65536:
            ch.send("The vnum must be between 1 and 65536.\n")
            return
        area = next((one for one in _areas() if one.min_vnum <= vnum <= one.max_vnum), None)
        if area is None:
            ch.send("There is no area containing that vnum.\n")
            return
    else:
        area = next((one for one in _areas() if one.name.lower().startswith(arg1.lower())), None)
        if area is None:
            ch.send("There is no such area.\n")
            return
    links = ["%s%s\n" % (area.name, line) for line in _links(area)]
    if not links:
        ch.send("No links to other areas found.\n")
        return
    if arg2:
        with open(_file(arg2), "w", encoding="utf-8") as fp:
            fp.write("".join(links))
    else:
        for line in links:
            ch.send(line)


# --- arena, copyover -----------------------------------------------------------------------


def arena_echo(text: str) -> None:
    """KBK act_wiz.c do_arena_echo 6088-6105: a line to every player."""
    for ch in _playing():
        ch.send("ARENA> %s\n" % text)


@api.command("arena", pos=merc.POS_DEAD, level=54, log=merc.LOG_ALWAYS)
def do_arena(ctx: api.CommandCtx) -> None:
    """KBK act_wiz.c do_arena 6107-6214: the game goes into arena mode (each
    player but a newbie to the arena, the game wizlocked) or out of it
    (everyone back, each mortal's trophies counted and taken).

    Each mortal moved is a short ghost for 2 ticks (KBK's ghost = 2). What
    the arena changes in death is lib/sys_fight.py arena_death."""
    ch = ctx.ch
    _arena["on"] = not _arena["on"]
    if _arena["on"]:
        arena_echo("ARENA MODE STARTING UP...")
        mortals, immortals = ctx.room_at(ARENA_MORTALS), ctx.room_at(ARENA_IMMORTALS)
        for player in _playing():
            if player.is_npc() or _state().char(player).newbie:
                continue
            handler_game.act("$n disappears to the Arena.", player, None, None, merc.TO_ROOM)
            _move(player, immortals if player.level > merc.LEVEL_HERO else mortals)
            if player.level <= merc.LEVEL_HERO:
                _state().char(player).ghost_timer = 2
            handler_game.act("$n arrives suddenly into the Arena.", player, None, None, merc.TO_ROOM)
            player.do_look("auto")
        ch.send("Game enters arena mode.\n")
        arena_echo("WELCOME TO THE COLISEUM.")
        arena_echo("You have entered the elite fighting grounds of this realm.")
        arena_echo("You will fight others and attempt to reap as many kills as you can.")
        arena_echo("Here you are not bound to cabal, class, or alignment politics.")
        arena_echo("When you are slain, you will return to the altar with your equipment.")
        arena_echo("A prize may be awarded to the winner of the most kills.")
        arena_echo("You have a moment to move out. Good luck.")
        settings.WIZLOCK = True
        return
    mortals, immortals = ctx.room_at(ARENA_OUT_MORTALS), ctx.room_at(ARENA_OUT_IMMORTALS)
    arena_echo("ARENA MODE SHUTTING DOWN...")
    arena_echo("Results for Arena:")
    arena_echo("------------------")
    for player in _playing():
        handler_game.act("$n disappears out of the Arena.", player, None, None, merc.TO_ROOM)
        _move(player, immortals if player.level > merc.LEVEL_HERO else mortals)
        if player.level <= merc.LEVEL_HERO:
            _state().char(player).ghost_timer = 2
        handler_game.act("$n arrives suddenly from the Arena.", player, None, None, merc.TO_ROOM)
        trophies = 0
        for item_id in list(player.inventory):
            obj = instance.items[item_id]
            if obj.vnum == OBJ_VNUM_ARENA_TROPHY:
                trophies += 1
                player.get(obj)
                obj.extract()
        if not player.is_immortal():
            arena_echo("%s: %d kill(s)" % (player.name, trophies))
        player.do_look("auto")
    ch.send("Game exits arena mode.\n")
    settings.WIZLOCK = False


@api.command("copyover", pos=merc.POS_DEAD, level=60, log=merc.LOG_ALWAYS)
def do_copyover(ctx: api.CommandCtx) -> None:
    """KBK act_wiz.c do_copyover 6879-6966: KBK saves everyone and runs its
    program again over the open connections, to take in new C code. That
    is C plumbing; this game does it another way, and says how."""
    ctx.send("Copyover is KBK's C plumbing (it runs the program again over the open connections).")
    ctx.send("Here, 'reload <pack>' (or 'reload <area>') takes in new code or areas while everyone")
    ctx.send("stays connected; a change to the engine itself needs 'reboot'.")
