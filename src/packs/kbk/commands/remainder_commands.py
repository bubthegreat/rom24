"""KBK's own bodies of commands that stock also has (part remainder): hit,
wield, wizhelp, credits, teleport, freset and info. Each takes the place of
core's (override=True); its docstring says what KBK changes."""

from __future__ import annotations

from typing import TYPE_CHECKING, cast

from rom24 import api, comm, db, flags, game_utils, handler_game, instance, interp, merc

if TYPE_CHECKING:
    import types

    from rom24.handler_item import Items
    from rom24.handler_pc import Pc
    from rom24.handler_room import Room

# KBK const.c 37-72 item_table: the names `info type` lists and matches.
ITEM_TYPES = (
    "light", "scroll", "wand", "staff", "weapon", "treasure", "armor", "potion", "clothing", "furniture",
    "trash", "container", "drink", "key", "food", "money", "boat", "npc_corpse", "pc_corpse", "fountain",
    "pill", "protect", "map", "portal", "warp_stone", "room_key", "gem", "jewelry", "jukebox", "skeleton",
    "instrument",
)  # fmt: skip


def _state() -> types.ModuleType:
    return api.pack_module("kbk/lib/state.py")


# --- hit -------------------------------------------------------------------------------------


@api.command("hit", pos=merc.POS_FIGHTING, show=0, override=True)
def do_hit(ctx: api.CommandCtx) -> None:
    """KBK fight.c do_hit 5596-5635: in a fight, turn one's blows on another
    who fights one. Stock's hit is kill."""
    ch = ctx.ch
    _rest, arg = game_utils.read_word(ctx.arg)
    if ch.position != merc.POS_FIGHTING:
        ch.send("You're not fighting anyone.\n")
        return
    if not arg:
        ch.send("Switch targets to whom?\n")
        return
    victim = ch.get_char_room(arg)
    if victim is None:
        ch.send("They aren't here.\n")
        return
    if victim is ch:
        ch.send("Are you crazy?\n")
        return
    if victim.fighting is not ch:
        ch.send("That person isn't fighting you.\n")
        return
    ch.fighting = victim


# --- wield -----------------------------------------------------------------------------------


@api.command("wield", pos=merc.POS_RESTING, override=True)
def do_wield(ctx: api.CommandCtx) -> None:
    """KBK act_obj.c do_wield 1923-1950, and wield_obj 4496-4658
    (lib/remainder_helpers.py). Stock's wield is wear."""
    ch = ctx.ch
    _rest, arg = game_utils.read_word(ctx.arg)
    if not arg:
        ch.send("Wield what?\n")
        return
    if ch.is_npc() and ch.is_affected(api.AffectFlag.CHARM):
        ch.send("A mob wearing eq? Ha!\n")
        return
    obj = ch.get_item_carry(arg, ch)
    if obj is None:
        ch.send("You do not have that item.\n")
        return
    api.pack_module("kbk/lib/remainder_helpers.py").wield_obj(ch, obj, True)


# --- wizhelp ---------------------------------------------------------------------------------


@api.command("wizhelp", pos=merc.POS_DEAD, level=merc.IM, override=True)
def do_wizhelp(ctx: api.CommandCtx) -> None:
    """KBK interp.c do_wizhelp 1003-1027: the immortal commands by level, each
    with its level, five to a line, up to one's level (stock: trust, six to
    a line, in the table's order)."""
    ch = ctx.ch
    col = 0
    commands = interp.ordered_commands()
    for level in range(merc.LEVEL_HERO + 1, merc.MAX_LEVEL + 1):
        for name, cmd in commands:
            if cmd.level >= merc.LEVEL_HERO and cmd.show and cmd.level == level and cmd.level <= ch.level:
                ch.send("(%2d) %-12s" % (cmd.level, name))
                col += 1
                if col % 5 == 0:
                    ch.send("\n")
    if col % 5 != 0:
        ch.send("\n")


# --- credits ---------------------------------------------------------------------------------


@api.command("credits", pos=merc.POS_DEAD, override=True)
def do_credits(ctx: api.CommandCtx) -> None:
    """KBK bounty.c do_credits 56-92: the bounty hunters' ranks and one's
    credits; an immortal reads or sets another's. Stock's credits is the
    help on Diku."""
    ch = ctx.ch
    if ch.is_npc():
        return
    pc = cast("Pc", ch)  # Pc: is_npc() above
    mine = _state().char(pc)
    cabal = api.pack_module("kbk/lib/cabals_helpers.py").of(pc)
    if not mine.bounty_credits and cabal != "bounty" and not pc.is_immortal():
        ch.send("You are not in that cabal.\n")
        return
    if pc.is_immortal() and ctx.arg:
        rest, buf = game_utils.read_word(ctx.arg)
        _rest, buf2 = game_utils.read_word(rest)
        victim = ch.get_char_world(buf)
        if victim is None:
            ch.send("They aren't here.\n")
            return
        if victim.is_npc():
            ch.send("Mobs have no bounty credits.\n")
            return
        theirs = _state().char(victim)
        if not buf2:
            ch.send("%s has %i bounty credits.\n" % (victim.name, theirs.bounty_credits))
            return
        if game_utils.is_number(buf2):
            theirs.bounty_credits = int(buf2)
            ch.send("%s now has %i bounty credits.\n" % (victim.name, theirs.bounty_credits))
            return
    for rank in api.pack_module("kbk/hooks/cabals_bounty.py").BOUNTY_TABLE:
        ch.send("%-15s - %i\n" % (game_utils.capitalize(rank.rank_name), rank.credits_required))
    ch.send("You have %i bounty credits.\n" % mine.bounty_credits)


# --- teleport --------------------------------------------------------------------------------


@api.command("teleport", pos=merc.POS_DEAD, level=merc.L5, log=merc.LOG_ALWAYS, override=True)
def do_teleport(ctx: api.CommandCtx) -> None:
    """KBK act_wiz.c do_teleport 6628-6658: send one to a random room (KBK's,
    never a no_gate one). Stock's teleport is transfer."""
    ch = ctx.ch
    _rest, arg = game_utils.read_word(ctx.arg)
    if not arg:
        ch.send("Teleport who?\n")
        return
    victim = ch.get_char_world(arg)
    if victim is None:
        ch.send("They aren't here.\n")
        return
    room = cast("Room", api.pack_module("kbk/lib/progs_helpers.py").random_room(victim))
    if victim is not ch:
        victim.send("Whoosh, The world spins around you and you are somewhere else!\n")
    handler_game.act("$n vanishes!", victim, None, None, merc.TO_ROOM)
    if victim.in_room is not None:
        victim.in_room.get(victim)
    room.put(victim)
    handler_game.act("$n slams into the ground from the sky!", victim, None, None, merc.TO_ROOM)
    victim.do_look("auto")


# --- freset ----------------------------------------------------------------------------------


@api.command("freset", pos=merc.POS_DEAD, level=merc.L5, log=merc.LOG_ALWAYS, override=True)
def do_freset(ctx: api.CommandCtx) -> None:
    """KBK db.c do_force_reset 4458-4480: the area resets, its age a new 0 to
    3, and the implementors hear who did it (stock: level L4, "Area
    reset.")."""
    ch = ctx.ch
    area = ch.in_area
    if area is None:
        return  # KBK's ch->in_room->area would crash
    db.reset_area(area)
    area.age = game_utils.number_range(0, 3)
    ch.send("Area: %s reset.\n" % area.name)
    told = "Area: %s reset by %s.\n" % (area.name, ch.name)
    for ich in list(instance.characters.values()):
        if not ich.is_npc() and ich is not ch and (ich.level == 60 or ich.trust == 60):
            ich.send(told)


# --- info ------------------------------------------------------------------------------------


def _item_type(template: Items) -> str:
    """An object's type as KBK names it: the pack's own (skeleton,
    instrument) where the engine has none."""
    own = cast("str", template.packs["kbk"].item_type)  # sections.py Object
    return own or str(template.item_type)


@api.command("info", pos=merc.POS_DEAD, level=55, override=True)
def do_info(ctx: api.CommandCtx) -> None:
    """KBK act_wiz.c do_info 7949-8060 and print_obj_types 8062-8082: lists
    of the area's rooms, room flags, objects and mobs. Stock's info is
    groups."""
    ch = ctx.ch
    rest, arg = game_utils.read_word(ctx.arg)
    _rest, arg2 = game_utils.read_word(rest)
    area = ch.in_area
    if area is None:
        return  # KBK's ch->in_room->area would crash
    low, high = area.min_vnum, area.max_vnum
    if not arg:
        ch.send("Syntax:                 Short Description:\n")
        ch.send("info room             - Print room information.\n")
        ch.send("info rflag            - Print room flags.\n")
        ch.send("info obj              - Print obj information.\n")
        ch.send("info type <argument>  - Print obj type list, argument is obj type.\n")
        ch.send("info mob              - Print mob information.\n")
        return
    buffer = game_utils.Buffer()
    limit = 0
    found = False
    if arg == "obj":
        buffer.add("Vnum    Lvl  Lim  Material   Short Desc\n")
        for vnum in range(low, high + 1):
            obj = instance.item_templates.get(vnum)
            if obj is not None:
                limit = obj.packs["kbk"].limit
                buffer.add("[%5d] [%2d] [%2d] %-20s %s\n" % (vnum, obj.level, limit, obj.material, obj.short_descr))
    elif arg == "type":
        if not arg2:
            col = 0
            text = ""
            for name in ITEM_TYPES:
                text += "%-14s" % name
                col += 1
                if col % 4 == 0:
                    text += "\n"
            if col % 4 != 0:
                text += "\n"
            ch.send("Possible object types are:\n\n")
            ch.send(text)
            return
        for vnum in range(low, high + 1):
            obj = instance.item_templates.get(vnum)
            if obj is not None and _item_type(obj) == arg2:
                found = True
                limit = obj.packs["kbk"].limit
                buffer.add("[%5d] [%2d] [%2d] %-10s %s\n" % (vnum, obj.level, limit, obj.material, obj.short_descr))
    elif arg == "mob":
        buffer.add("Vnum    Lvl  #Mob Wealth     Short Desc\n")
        for vnum in range(low, high + 1):
            mob = instance.npc_templates.get(vnum)
            if mob is not None:
                buffer.add("[%5d] [%2d] [%2d] [%8d] %s\n" % (vnum, mob.level, mob.count, mob.wealth, mob.short_descr))
    elif arg == "room":
        buffer.add("Vnum    Heal  Mana  Room Name\n")
        for vnum in range(low, high + 1):
            room = instance.room_templates.get(vnum)
            if room is not None:
                buffer.add("[%5d] [%3d] [%3d] %s\n" % (vnum, room.heal_rate, room.mana_rate, room.name))
    elif arg == "rflag":
        buffer.add("Vnum    RoomFlags\n")
        for vnum in range(low, high + 1):
            room = instance.room_templates.get(vnum)
            if room is not None:
                buffer.add("[%5d] %s\n" % (vnum, flags.text(api.RoomFlag(room.room_flags))))
    else:
        buffer.add("Syntax: info room|rflag|obj|type|mob\n")
    if arg == "type":
        if found:
            ch.send("Vnum    Lev  Lim #Obj Material   Short Desc\n")
        else:
            buffer.add("No object of this type found in this area.\n")
    comm.page_to_char(buffer.string, ch)
