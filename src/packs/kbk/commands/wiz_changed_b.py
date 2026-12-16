"""KBK's versions of stock's immortal commands that KBK's act_wiz.c changed
(second half): purge, restore, transfer, poofin, poofout, gecho, mwhere,
peace, stat, string, vnum, zecho and wiznet.

Each takes the place of core's (override=True) and says what KBK changed.
KBK's owhere and snoop are stock's (only "%ld" and a loop's dead "continue"
differ), so core's stay.

KBK's colorconv turns a text's colour codes into colour; the engine's
terminal.as_typed does the same when colour codes are on.
"""

from __future__ import annotations

from typing import TYPE_CHECKING, cast

from rom24 import (
    api,
    comm,
    const,
    fight,
    game_utils,
    handler_game,
    hooks,
    instance,
    merc,
    nanny,
    special,
    state_checks,
    world_classes,
)
from rom24.flags import ActFlag, AffectFlag, ExtraFlag, WizFlag
from rom24.miniboa import terminal

if TYPE_CHECKING:
    import types

    from rom24.handler_npc import Npc
    from rom24.handler_pc import Pc
    from rom24.handler_room import Room
    from rom24.living import Living
    from rom24.miniboa.telnet import TelnetClient


def _state() -> types.ModuleType:
    return api.pack_module("kbk/lib/state.py")


def _cure(vch: Living) -> None:
    """The cure of KBK's do_restore, for one."""
    for name in ("plague", "poison", "blindness", "sleep", "curse"):
        vch.affect_strip(name)
    vch.hit = vch.max_hit
    vch.mana = vch.max_mana
    vch.move = vch.max_move
    fight.update_pos(vch)


# --- purge, restore, transfer, peace --------------------------------------------------------


@api.command("purge", pos=merc.POS_DEAD, level=merc.L4, log=merc.LOG_ALWAYS, override=True)
def do_purge(ctx: api.CommandCtx) -> None:
    """KBK act_wiz.c 3642-3715. KBK: purging a room spares a charmed mob."""
    ch = ctx.ch
    arg = ctx.word()
    room = cast("Room", ch.in_room)  # Room: an immortal stands somewhere (stock walks its in_room)
    if not arg:
        for victim_id in room.people[:]:
            victim = instance.characters.get(victim_id)
            if victim is None:
                continue
            if (
                victim.is_npc()
                and not victim.act & ActFlag.NOPURGE
                and victim is not ch
                and not victim.affected_by & AffectFlag.CHARM
            ):
                victim.extract(True)
        for item_id in room.items[:]:
            item = instance.items[item_id]
            if not item.extra_flags & ExtraFlag.NO_PURGE:
                room.get(item)
                item.extract()
        handler_game.act("$n purges the room!", ch, None, None, merc.TO_ROOM)
        ch.send("Ok.\n")
        return
    victim = ch.get_char_world(arg)
    if victim is None:
        ch.send("They aren't here.\n")
        return
    if not victim.is_npc():
        if ch is victim:
            ch.send("Ho ho ho.\n")
            return
        if ch.trust <= victim.trust:
            ch.send("Maybe that wasn't a good idea...\n")
            victim.send("%s tried to purge you!\n" % ch.name)
            return
        handler_game.act("$n disintegrates $N.", ch, None, victim, merc.TO_NOTVICT)
        player = cast("Pc", victim)  # Pc: not is_npc() above
        hooks.logged_out(player)
        if player.level > 1:
            player.save(logout=True, force=True)
        d = cast("TelnetClient | None", player.desc)  # a character's desc is the client it plays on
        player.extract(True)
        if d:
            comm.close_socket(d)
        return
    handler_game.act("$n purges $N.", ch, None, victim, merc.TO_NOTVICT)
    victim.extract(True)


@api.command("restore", pos=merc.POS_DEAD, level=merc.L5, log=merc.LOG_ALWAYS, override=True)
def do_restore(ctx: api.CommandCtx) -> None:
    """KBK act_wiz.c 3841-3924. KBK: the command is L5 (stock L4), and
    `restore all` needs trust MAX_LEVEL - 2 (stock MAX_LEVEL - 1)."""
    ch = ctx.ch
    arg = ctx.word()
    if not arg or arg == "room":
        room = cast("Room", ch.in_room)  # Room: an immortal stands somewhere
        for vch_id in room.people[:]:
            vch = instance.characters[vch_id]
            _cure(vch)
            handler_game.act("$n has restored you.", ch, None, vch, merc.TO_VICT)
        handler_game.wiznet("$N restored room %d." % room.vnum, ch, None, WizFlag.RESTORE, WizFlag.SECURE, ch.trust)
        ch.send("Room restored.\n")
        return
    if ch.trust >= merc.MAX_LEVEL - 2 and arg == "all":
        for d in list(merc.descriptor_list):
            victim = d.character
            if victim is None or isinstance(victim, nanny.CharDummy) or victim.is_npc():
                continue
            _cure(victim)
            if victim.in_room is not None:
                handler_game.act("$n has restored you.", ch, None, victim, merc.TO_VICT)
        ch.send("All active players restored.\n")
        return
    victim = ch.get_char_world(arg)
    if victim is None:
        ch.send("They aren't here.\n")
        return
    _cure(victim)
    handler_game.act("$n has restored you.", ch, None, victim, merc.TO_VICT)
    buf = "$N restored %s" % terminal.as_typed(victim.short_descr if victim.is_npc() else victim.name)
    handler_game.wiznet(buf, ch, None, WizFlag.RESTORE, WizFlag.SECURE, ch.trust)
    ch.send("Ok.\n")


@api.command("transfer", pos=merc.POS_DEAD, level=merc.L5, log=merc.LOG_ALWAYS, override=True)
def do_transfer(ctx: api.CommandCtx) -> None:
    """KBK act_wiz.c 1557-1638. KBK: a player of one's level or higher is
    "too high for you to mess with" (one's own self too)."""
    ch = ctx.ch
    arg1, arg2 = ctx.word(), ctx.word()
    if not arg1:
        ch.send("Transfer whom (and where)?\n")
        return
    if arg1 == "all":
        for d in list(merc.descriptor_list):
            if d.is_connected(nanny.con_playing) and d.character is not ch:
                other = cast("Living", d.character)  # Living: a playing descriptor holds its character
                if other.in_room is not None and ch.can_see(other):
                    do_transfer(api.CommandCtx(ch, "%s %s" % (other.name, arg2)))
        return
    if not arg2:
        location = cast("Room", ch.in_room)  # Room: an immortal stands somewhere
    else:
        found = game_utils.find_location(ch, arg2)
        if not found:
            ch.send("No such location.\n")
            return
        location = found
        if not ch.is_room_owner(location) and location.is_private() and ch.trust < merc.MAX_LEVEL:
            ch.send("That room is private right now.\n")
            return
    victim = ch.get_char_world(arg1)
    if victim is None:
        ch.send("They aren't here.\n")
        return
    if victim.in_room is None:
        ch.send("They are in limbo.\n")
        return
    if victim.level >= ch.level and not victim.is_npc():
        ch.send("They are too high for you to mess with.\n")
        return
    if victim.fighting:
        fight.stop_fighting(victim, True)
    handler_game.act("$n disappears in a mushroom cloud.", victim, None, None, merc.TO_ROOM)
    victim.in_room.get(victim)
    location.put(victim)
    handler_game.act("$n arrives from a puff of smoke.", victim, None, None, merc.TO_ROOM)
    if ch is not victim:
        handler_game.act("$n has transferred you.", ch, None, victim, merc.TO_VICT)
    victim.do_look("auto")
    ch.send("Ok.\n")


@api.command("peace", pos=merc.POS_DEAD, level=merc.L6, log=merc.LOG_NORMAL, override=True)
def do_peace(ctx: api.CommandCtx) -> None:
    """KBK act_wiz.c 4177-4193. KBK: the command is L6 (stock L5), and a mob
    forgets whom it last fought."""
    api.pack_module("core/commands/do_peace.py").do_peace(ctx)
    for number in cast("Room", ctx.ch.in_room).people:  # Room: an immortal stands somewhere
        if instance.characters[number].is_npc():
            _state().char(instance.characters[number]).last_fought = 0


# --- poofin, poofout -------------------------------------------------------------------------


@api.command("poofin", pos=merc.POS_DEAD, level=merc.L8, log=merc.LOG_NORMAL, override=True)
def do_bamfin(ctx: api.CommandCtx) -> None:
    """KBK act_wiz.c 1201-1223. KBK: a poofin need not hold one's name."""
    ch = ctx.ch
    if ch.is_npc():
        return
    pc = cast("Pc", ch)  # Pc: is_npc() above
    argument = game_utils.smash_tilde(ctx.arg)
    if not argument:
        ch.send("Your poofin is %s\n" % terminal.as_typed(pc.bamfin))
        return
    pc.bamfin = argument
    ch.send("Your poofin is now %s\n" % terminal.as_typed(pc.bamfin))


@api.command("poofout", pos=merc.POS_DEAD, level=merc.L8, log=merc.LOG_NORMAL, override=True)
def do_bamfout(ctx: api.CommandCtx) -> None:
    """KBK act_wiz.c 1225-1247. KBK: a poofout need not hold one's name."""
    ch = ctx.ch
    if ch.is_npc():
        return
    pc = cast("Pc", ch)  # Pc: is_npc() above
    argument = game_utils.smash_tilde(ctx.arg)
    if not argument:
        ch.send("Your poofout is %s\n" % terminal.as_typed(pc.bamfout))
        return
    pc.bamfout = argument
    ch.send("Your poofout is now %s\n" % terminal.as_typed(pc.bamfout))


# --- gecho, zecho ----------------------------------------------------------------------------


@api.command("zecho", pos=merc.POS_DEAD, level=merc.L4, log=merc.LOG_ALWAYS, override=True)
def do_zecho(ctx: api.CommandCtx) -> None:
    """KBK act_wiz.c 1485-1507. KBK: only an immortal of the echoer's trust
    or more sees "zone> ", and only when a player echoes."""
    ch = ctx.ch
    if not ctx.arg:
        ch.send("Zone echo what?\n")
        return
    for d in list(merc.descriptor_list):
        if not d.is_connected(nanny.con_playing):
            continue
        other = cast("Living", d.character)  # Living: a playing descriptor holds its character
        if other.in_room is not None and ch.in_room is not None and other.in_room.area == ch.in_room.area:
            if other.trust >= ch.trust and other.is_immortal() and not ch.is_npc():
                d.send("zone> ")
            d.send(terminal.as_typed(ctx.arg) + "\n")


# --- mwhere, stat, vnum ----------------------------------------------------------------------


@api.command("mwhere", pos=merc.POS_DEAD, level=merc.IM, log=merc.LOG_NORMAL, override=True)
def do_mwhere(ctx: api.CommandCtx) -> None:
    """KBK act_wiz.c 3028-3091. KBK: the list of players names each by its
    own name (original_name); a search finds only those one can see, a
    player by its own name."""
    ch = ctx.ch
    argument = ctx.arg
    count = 0
    output = game_utils.Buffer()
    if not argument:
        for d in list(merc.descriptor_list):
            if not (d.character and d.is_connected(nanny.con_playing)):
                continue
            victim = cast("Living", d.character)  # Living: a playing descriptor holds its character
            room = victim.in_room
            if room is None or not ch.can_see(victim) or not ch.can_see_room(room.instance_id):
                continue
            count += 1
            if d.original:
                output.add(
                    "%3d) %s (in the body of %s) is in %s [[%d]]\n"
                    % (count, d.original.name, terminal.as_typed(victim.short_descr), room.name, room.vnum)
                )
            else:
                output.add("%3d) %s is in %s [[%d]]\n" % (count, _state().original_name(victim), room.name, room.vnum))
        comm.page_to_char(output.string, ch)
        return
    found = False
    for victim in reversed(list(instance.characters.values())):
        room = victim.in_room
        if room is None or not ch.can_see(victim):
            continue
        if not game_utils.is_name(argument, victim.name if victim.is_npc() else _state().original_name(victim)):
            continue
        found = True
        count += 1
        output.add(
            "%3d) [[%5d]] %s [[%5d]] %s\n"
            % (
                count,
                cast("Npc", victim).vnum if victim.is_npc() else 0,  # Npc: is_npc() on the line
                terminal.as_typed("%-28s" % (victim.short_descr if victim.is_npc() else victim.name)),
                room.vnum,
                room.name,
            )
        )
    if not found:
        handler_game.act("You didn't find any $T.", ch, None, argument, merc.TO_CHAR)
    else:
        comm.page_to_char(output.string, ch)


@api.command("stat", pos=merc.POS_DEAD, level=merc.IM, log=merc.LOG_NORMAL, override=True)
def do_stat(ctx: api.CommandCtx) -> None:
    """KBK act_wiz.c 1809-1870. KBK: the syntax says "stat mob/char"."""
    ch = ctx.ch
    argument = ctx.arg
    string, arg = game_utils.read_word(argument)
    if not arg:
        ch.send("Syntax:\n")
        ch.send("  stat <name>\n")
        ch.send("  stat obj <name>\n")
        ch.send("  stat mob/char <name>\n")
        ch.send("  stat room <number>\n")
        return
    if arg == "room":
        ch.do_rstat(string)
        return
    if arg == "obj":
        ch.do_ostat(string)
        return
    if arg in ("char", "mob"):
        ch.do_mstat(string)
        return
    if ch.get_item_world(argument):
        ch.do_ostat(argument)
        return
    if ch.get_char_world(argument):
        ch.do_mstat(argument)
        return
    if game_utils.find_location(ch, argument):
        ch.do_rstat(argument)
        return
    ch.send("Nothing by that name found anywhere.\n")


# --- string ----------------------------------------------------------------------------------


@api.command("string", pos=merc.POS_DEAD, level=merc.L5, log=merc.LOG_ALWAYS, override=True)
def do_string(ctx: api.CommandCtx) -> None:
    """KBK act_wiz.c 4974-5135. KBK: each use goes to the gods' log; a
    player's name may be strung too; an object's owner is a field."""
    ch = ctx.ch
    api.pack_module("kbk/lib/wiz_helpers.py").log_naughty(ch, ctx.arg, 3)
    argument = game_utils.smash_tilde(ctx.arg)
    argument, kind = game_utils.read_word(argument)
    argument, arg1 = game_utils.read_word(argument)
    argument, arg2 = game_utils.read_word(argument)
    arg3 = argument
    if not kind or not arg1 or not arg2 or not arg3:
        ch.send("Syntax:\n")
        ch.send("  string char <name> <field> <string>\n")
        ch.send("    fields: name short long desc title spec\n")
        ch.send("  string obj  <name> <field> <string>\n")
        ch.send("    fields: name short long extended owner\n")
        return
    if "character".startswith(kind) or "mobile".startswith(kind):
        victim = ch.get_char_world(arg1)
        if victim is None:
            ch.send("They aren't here.\n")
            return
        victim.zone = None
        if "name".startswith(arg2):
            victim.name = arg3
            return
        if "description".startswith(arg2):
            victim.description = arg3
            return
        if "short".startswith(arg2):
            victim.short_descr = arg3
            return
        if "long".startswith(arg2):
            victim.long_descr = arg3 + "\n"
            return
        if "title".startswith(arg2):
            if victim.is_npc():
                ch.send("Not on NPC's.\n")
                return
            game_utils.set_title(cast("Pc", victim), arg3)  # Pc: is_npc() above
            return
        if "spec".startswith(arg2):
            if not victim.is_npc():
                ch.send("Not on PC's.\n")
                return
            mob = cast("Npc", victim)  # Npc: is_npc() above
            mob.spec_fun = state_checks.prefix_lookup({name: name for name in special.spec_table}, arg3)
            if not mob.spec_fun:
                ch.send("No such spec fun.\n")
            return
    if "object".startswith(kind):
        obj = ch.get_item_world(arg1)
        if obj is None:
            ch.send("Nothing like that in heaven or earth.\n")
            return
        if "name".startswith(arg2):
            obj.name = arg3
            return
        if "owner".startswith(arg2):
            obj.owner = arg3
            return
        if "short".startswith(arg2):
            obj.short_descr = arg3
            return
        if "long".startswith(arg2):
            obj.description = arg3
            return
        if "ed".startswith(arg2) or "extended".startswith(arg2):
            argument, keyword = game_utils.read_word(argument)
            ed = world_classes.ExtraDescrData()
            ed.keyword = keyword
            ed.description = argument + "\n"
            obj.extra_descr.insert(0, ed)
            return
    do_string(api.CommandCtx(ch, ""))


# --- wiznet ----------------------------------------------------------------------------------


@api.command("wiznet", pos=merc.POS_DEAD, level=merc.IM, log=merc.LOG_NORMAL, override=True)
def do_wiznet(ctx: api.CommandCtx) -> None:
    """KBK act_wiz.c 56-191: stock's, on KBK's options (wiznet_table.json),
    but `wiznet show` gives each option's level, five to a line. KBK shows
    the options one has in red; colour aside, it is alike."""
    word = ctx.arg.lower()
    if not word.startswith("sh") or not "show".startswith(word):  # "s" is status
        api.pack_module("core/commands/do_wiznet.py").do_wiznet(ctx)
        return
    buf = ""
    for index, option in enumerate(const.wiznet_table.values()):
        if option.level <= ctx.ch.trust:
            if index % 5 == 0:
                buf += "\n"
            buf += "[[%-2d]] %-10s " % (option.level, option.name)
    ctx.ch.send("Wiznet options available to you are:\n%s\n" % buf)
