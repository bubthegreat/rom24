"""Moving, following and looking (stock act_move.c, act_comm.c and act_info.c): move_char, followers,
the item and character lists a look shows."""
from __future__ import annotations

import logging
from typing import TYPE_CHECKING, cast

from rom24 import const, game_utils, handler_game, hooks, instance, merc, state_checks
from rom24.flags import ActFlag, AffectFlag, CommFlag, ExitFlag, FurnitureFlag, PlrFlag, RoomFlag
from rom24.miniboa import terminal

if TYPE_CHECKING:
    from collections.abc import Callable, Iterable

    from rom24.handler_npc import Npc
    from rom24.handler_pc import Pc
    from rom24.living import Descriptor, Living
    from rom24.nanny import CharDummy

logger = logging.getLogger(__name__)

depth = 0


def CH(d: Descriptor) -> Living | CharDummy | None:
    """The character a descriptor plays: the body it left (``original``) when it is switched into a mob, else its
    own."""
    return d.original if d.original else d.character


def _sector_loss(sector: int) -> int:
    """Stock act_move.c move_char 168-169 indexes movement_loss[UMIN(SECT_MAX-1,
    sector)]. UMIN clamps a sector above the table to the last entry, but does
    not stop sector -1 (immort.are 1221, sewer.are 7426): an out-of-bounds read.
    Global Constraints "Out-of-range sector": a negative sector counts as
    SECT_INSIDE (move cost 1)."""
    if sector < 0:
        sector = merc.SECT_INSIDE
    return merc.movement_loss[min(merc.SECT_MAX - 1, sector)]


def move_char(ch: Living, door: int, follow: bool) -> None:
    """``ch`` goes through the exit ``door``: hooks.char_moves, whose stock
    answer is stock_move_char."""
    hooks.char_moves(ch, door, follow)


def stock_move_char(ch: Living, door: int, follow: bool) -> None:
    """Stock act_move.c move_char."""
    if door < 0 or door > 5:
        logger.error("BUG: Do_move: bad door %d." % door)
        return
    in_room = ch.in_room
    if not ch._room_vnum:
        ch._room_vnum = in_room.vnum  # ty: ignore[missing-union-attribute] a mover in no room raises AttributeError here, as before: stock move_char (act_move.c 79-80) reads the NULL in_room's exit
    pexit = in_room.exit[door]  # ty: ignore[missing-union-attribute] a mover in no room raises AttributeError here, as before: stock move_char (act_move.c 79-80) reads the NULL in_room's exit
    if not pexit or not pexit.to_room or not ch.can_see_room(pexit.to_room):
        ch.send("Alas, you cannot go that way.\n")
        return
    to_room = instance.rooms[pexit.to_room]
    turned = hooks.move_direction(ch, door, to_room)
    if turned < 0:
        return
    if turned != door:
        door = turned
        pexit = in_room.exit[door]  # ty: ignore[missing-union-attribute] as above
        if not pexit or not pexit.to_room or not ch.can_see_room(pexit.to_room):
            ch.send("Alas, you cannot go that way.\n")
            return
        to_room = instance.rooms[pexit.to_room]
    if (
        pexit.exit_info & ExitFlag.CLOSED
        and (
            not ch.is_affected(AffectFlag.PASS_DOOR)
            or pexit.exit_info & ExitFlag.NOPASS
        )
        and not state_checks.IS_TRUSTED(ch, merc.L7)
    ):
        handler_game.act("The $d is closed.", ch, None, pexit.keyword, merc.TO_CHAR)
        return
    if (
        ch.is_affected(AffectFlag.CHARM)
        and ch.master
        and in_room == instance.characters[ch.master].in_room
    ):
        ch.send("What?  And leave your beloved master?\n")
        return
    if not ch.is_room_owner(to_room) and to_room.is_private():
        ch.send("That room is private right now.\n")
        return
    if not ch.is_npc():
        for gn, guild in const.guild_table.items():
            for room_vnum in guild.guild_rooms:
                if room_vnum in instance.instances_by_room:
                    room_id = instance.instances_by_room[room_vnum][0]
                    room = instance.rooms[room_id]
                    if guild != ch.guild and to_room.instance_id == room.instance_id:
                        ch.send("You aren't allowed in there.\n")
                        return
        if in_room.sector_type == merc.SECT_AIR or to_room.sector_type == merc.SECT_AIR:  # ty: ignore[missing-union-attribute] the mover's room is a room here: in_room.exit[door] above raised AttributeError for None (a None here would raise it too, as before)
            if not ch.is_affected(AffectFlag.FLYING) and not ch.is_immortal():
                ch.send("You can't fly.\n")
                return
        if (
            in_room.sector_type == merc.SECT_WATER_NOSWIM  # ty: ignore[missing-union-attribute] the mover's room is a room here: in_room.exit[door] above raised AttributeError for None (a None here would raise it too, as before)
            or to_room.sector_type == merc.SECT_WATER_NOSWIM
        ) and not ch.is_affected(AffectFlag.FLYING):
            # Look for a boat.
            boats = [
                item_id
                for item_id in ch.inventory
                if instance.items[item_id].item_type == merc.ITEM_BOAT
            ]
            if not boats and not ch.is_immortal():
                ch.send("You need a boat to go there.\n")
                return
        # A mob's move prog may keep a player in (api.on_move). Stock has none.
        from rom24 import prog_triggers

        if prog_triggers.move_stopped(ch, in_room, door):  # ty: ignore[invalid-argument-type] the mover's room is a room here, as above
            return
        move = _sector_loss(in_room.sector_type) + _sector_loss(to_room.sector_type)  # ty: ignore[missing-union-attribute] the mover's room is a room here: in_room.exit[door] above raised AttributeError for None (a None here would raise it too, as before)
        move = game_utils.c_div(move, 2)  # i.e. the average */ (movement_loss entries are non-negative)
        # conditional effects */
        if ch.is_affected(AffectFlag.FLYING) or ch.is_affected(AffectFlag.HASTE):
            move = game_utils.c_div(move, 2)
        if ch.is_affected(AffectFlag.SLOW):
            move *= 2
        if ch.move < move:
            ch.send("You are too exhausted.\n")
            return
        state_checks.WAIT_STATE(ch, 1, "walk")
        ch.move -= move
    # Stock act_move.c move_char (192-200): every character without
    # AFF_SNEAK and below invis level LEVEL_HERO is seen leaving and
    # arriving, mobs included.
    if not ch.is_affected(AffectFlag.SNEAK) and ch.invis_level < merc.LEVEL_HERO:
        handler_game.act("$n leaves $T.", ch, None, merc.dir_name[door], merc.TO_ROOM)
    ch.in_room.get(ch)  # ty: ignore[missing-union-attribute] the mover's room is a room here: in_room.exit[door] above raised AttributeError for None (a None here would raise it too, as before)
    to_room.put(ch)
    if not ch.is_affected(AffectFlag.SNEAK) and ch.invis_level < merc.LEVEL_HERO:
        handler_game.act("$n has arrived.", ch, None, None, merc.TO_ROOM)
    # Fire entry/greet progs for the room the character just entered.
    from rom24 import prog_triggers

    if hooks.walk_runs_entry_progs(ch, to_room):
        prog_triggers.fire_entry(to_room, ch)
    for mob_id in to_room.people[:]:
        mob = instance.characters.get(mob_id)
        if mob is not None and mob is not ch and mob.is_npc():
            prog_triggers.fire_greet(cast("Npc", mob), ch, to_room)  # Npc: is_npc() above (see Living.is_npc)
    ch.do_look("auto")
    if hooks.arrived(ch, in_room, to_room):  # ty: ignore[invalid-argument-type] the mover's room is a room here (see above)
        return
    prog_triggers.fire_object_entry(ch, to_room)
    if in_room.instance_id == to_room.instance_id:  # no circular follows */  # ty: ignore[missing-union-attribute] the mover's room is a room here: in_room.exit[door] above raised AttributeError for None (a None here would raise it too, as before)
        return

    for fch_id in in_room.people[:]:  # ty: ignore[missing-union-attribute] the mover's room is a room here: in_room.exit[door] above raised AttributeError for None (a None here would raise it too, as before)
        fch = instance.characters.get(fch_id)
        if fch is None:
            continue  # extracted while an earlier follower moved
        if (
            fch.master == ch.instance_id
            and fch.is_affected(AffectFlag.CHARM)
            and fch.position < merc.POS_STANDING
        ):
            fch.do_stand("")

        if (
            fch.master == ch.instance_id
            and fch.position == merc.POS_STANDING
            and fch.can_see_room(to_room.instance_id)
        ):
            if ch.in_room.room_flags & RoomFlag.LAW and (  # ty: ignore[missing-union-attribute] to_room.put(ch) above put ch in a room (a None here would raise AttributeError, as before)
                fch.is_npc() and fch.act & ActFlag.AGGRESSIVE
            ):
                handler_game.act(
                    "You can't bring $N into the city.", ch, None, fch, merc.TO_CHAR
                )
                handler_game.act(
                    "You aren't allowed in the city.", fch, None, None, merc.TO_CHAR
                )
                continue
            handler_game.act("You follow $N.", fch, None, ch, merc.TO_CHAR)
            move_char(fch, door, True)
    hooks.moved(ch, in_room, to_room)  # ty: ignore[invalid-argument-type] the mover's room is a room here (see above)


def add_follower(ch: Living, master: Living) -> None:
    """Stock act_comm.c add_follower: ``ch`` follows ``master``. Logs a bug and does nothing if it already
    follows someone. Tells the master only if the master can see it."""
    if ch.master:
        logger.error("BUG: Add_follower: non-null master.")
        return
    ch.master = master.instance_id
    ch.leader = None
    if master.can_see(ch):
        handler_game.act("$n now follows you.", ch, None, master, merc.TO_VICT)
    handler_game.act("You now follow $N.", ch, None, master, merc.TO_CHAR)
    return


def answers_for(ch: Living) -> Living:
    """Whose deeds these are: a charmed mob's are its master's."""
    master = instance.characters.get(ch.master) if ch.master and ch.is_npc() else None
    return master if master and ch.is_affected(AffectFlag.CHARM) else ch


# nukes charmed monsters and pets */
def nuke_pets(ch: Living) -> None:
    """Stock act_comm.c nuke_pets: ``ch``'s pet stops following and leaves the game ("slowly fades away").
    It forgets the pet."""
    # ch.pet is an instance id; stop_follower clears it, so resolve it first.
    pet = instance.characters.get(ch.pet) if ch.pet else None
    if pet:
        stop_follower(pet)
        if pet.in_room:
            handler_game.act("$N slowly fades away.", ch, None, pet, merc.TO_NOTVICT)
        pet.extract(True)
    ch.pet = None
    return


def die_follower(ch: Living) -> None:
    """Stock act_comm.c die_follower: ``ch`` is gone, so it stops following its master, and all who followed
    it, or had it as leader, are freed (a leader's group becomes its own leaders)."""
    if ch.master:
        if instance.characters[ch.master].pet == ch.instance_id:
            instance.characters[ch.master].pet = None
        stop_follower(ch)
    ch.leader = None

    # Stock act_comm.c die_follower walks char_list, newest first (new
    # characters go to its head); instance.characters is oldest first.
    for fch in reversed(list(instance.characters.values())):
        if fch.master == ch.instance_id:
            stop_follower(fch)
        if fch.leader == ch.instance_id:
            fch.leader = fch.instance_id
    return


def stop_follower(ch: Living) -> None:
    """Stock act_comm.c stop_follower: ``ch`` stops following its master. A charm ends. The master sees it
    stop if the master can see it. Logs a bug and does nothing if it has no master."""
    if not ch.master:
        logger.error("BUG: Stop_follower: null master.")
        return

    if ch.is_affected(AffectFlag.CHARM):
        ch.affected_by &= ~AffectFlag.CHARM
        ch.affect_strip("charm person")

    if instance.characters[ch.master].can_see(ch) and ch.in_room:
        handler_game.act(
            "$n stops following you.",
            ch,
            None,
            instance.characters[ch.master],
            merc.TO_VICT,
        )
        handler_game.act(
            "You stop following $N.",
            ch,
            None,
            instance.characters[ch.master],
            merc.TO_CHAR,
        )
    if instance.characters[ch.master].pet == ch.instance_id:
        instance.characters[ch.master].pet = None
    ch.master = None
    ch.leader = None
    return

    # * Show a list to a character.


# * Can coalesce duplicated items.
def show_list_to_char(clist: Iterable[int], ch: Living, fShort: bool, fShowNothing: bool) -> None:
    """Stock act_info.c show_list_to_char: send ``ch`` the list of item ids ``clist``, one line each, from
    hooks.item_line (``fShort``: the short form). Those it cannot see, or that are worn, are left out.
    A player who combines (or a mob) gets a count for each text shown more than once.
    ``fShowNothing``: say "Nothing." if no line was shown."""
    # Stock act_info.c show_list_to_char (127-239).
    if not ch.desc:
        return
    combine = ch.is_npc() or ch.comm & CommFlag.COMBINE
    # One [text, count] per line shown, in list order. Only a combining
    # viewer folds a repeated text into the line that first showed it.
    shown: list[list[str | int]] = []
    for item_id in clist:
        item = instance.items[item_id]
        if not item.equipped_to and ch.can_see_item(item):
            frmt = hooks.item_line(item, ch, fShort)
            for entry in shown if combine else ():
                if entry[0] == frmt:
                    entry[1] += 1  # ty: ignore[unsupported-operator] entry[1] is the count: each entry is [text, count]
                    break
            else:
                shown.append([frmt, 1])

    # * Output the formatted list.
    # comm imports this module at load time, so import it here.
    from rom24 import comm

    # Stock builds the list in a BUFFER (146), three adds a line (206-219).
    output = game_utils.Buffer()
    for frmt, count in shown:
        # An empty text (no description) is skipped, but it still counts
        # as shown, so "Nothing." is not printed for it (stock 200-204).
        if not frmt:
            continue
        if combine:
            output.add("(%2d) " % count if count != 1 else "     ")
        # Each entry is [text, count].
        output.add(cast(str, frmt))
        output.add("\n")

    if fShowNothing and not shown:
        if combine:
            ch.send("     ")
        ch.send("Nothing.\n")
    comm.page_to_char(output.string, ch)


def position_words(victim: Living, ch: Living) -> str:
    """What one is doing, as ``ch`` sees it: " is resting at a bench.",
    " is here, fighting YOU!" (stock act_info.c show_char_to_char_0 285-397)."""
    buf = ""
    # A missing furniture id reads as no furniture (stock never has one).
    # Only furniture is sat on (do_sit, do_rest, do_sleep, do_stand), and its
    # value[2] is its position bits (a number).
    on_item = instance.items.get(victim.on) if victim.on else None
    on_short = terminal.as_typed(on_item.short_descr) if on_item else ""
    if victim.position == merc.POS_DEAD:
        buf += " is DEAD!!"
    elif victim.position == merc.POS_MORTAL:
        buf += " is mortally wounded."
    elif victim.position == merc.POS_INCAP:
        buf += " is incapacitated."
    elif victim.position == merc.POS_STUNNED:
        buf += " is lying here stunned."
    elif victim.position == merc.POS_SLEEPING:
        if on_item:
            if cast(int, on_item.value[2]) & FurnitureFlag.SLEEP_AT:
                buf += " is sleeping at %s." % on_short
            elif cast(int, on_item.value[2]) & FurnitureFlag.SLEEP_ON:
                buf += " is sleeping on %s." % on_short
            else:
                buf += " is sleeping in %s." % on_short
        else:
            buf += " is sleeping here."
    elif victim.position == merc.POS_RESTING:
        if on_item:
            if cast(int, on_item.value[2]) & FurnitureFlag.REST_AT:
                buf += " is resting at %s." % on_short
            elif cast(int, on_item.value[2]) & FurnitureFlag.REST_ON:
                buf += " is resting on %s." % on_short
            else:
                buf += " is resting in %s." % on_short
        else:
            buf += " is resting here."
    elif victim.position == merc.POS_SITTING:
        if on_item:
            if cast(int, on_item.value[2]) & FurnitureFlag.SIT_AT:
                buf += " is sitting at %s." % on_short
            elif cast(int, on_item.value[2]) & FurnitureFlag.SIT_ON:
                buf += " is sitting on %s." % on_short
            else:
                buf += " is sitting in %s." % on_short
        else:
            buf += " is sitting here."
    elif victim.position == merc.POS_STANDING:
        if on_item:
            if cast(int, on_item.value[2]) & FurnitureFlag.STAND_AT:
                buf += " is standing at %s." % on_short
            elif cast(int, on_item.value[2]) & FurnitureFlag.STAND_ON:
                buf += " is standing on %s." % on_short
            else:
                buf += " is standing in %s." % on_short
        else:
            buf += " is here."
    elif victim.position == merc.POS_FIGHTING:
        buf += " is here, fighting "
        if not victim.fighting:
            buf += "thin air??"
        elif victim.fighting == ch:
            buf += "YOU!"
        elif victim.in_room == victim.fighting.in_room:
            buf += "%s." % terminal.as_typed(state_checks.PERS(victim.fighting, ch))
        else:
            buf += "someone who left??"
    return buf


def stock_char_marks(victim: Living, ch: Living) -> str:
    """Stock act_info.c show_char_to_char_0 249-263, then the packs' marks."""
    buf = ""
    if victim.comm & CommFlag.AFK:
        buf += "[[AFK]] "
    if victim.is_affected(AffectFlag.INVISIBLE):
        buf += "(Invis) "
    if victim.invis_level >= merc.LEVEL_HERO:
        buf += "(Wizi) "
    if victim.is_affected(AffectFlag.HIDE):
        buf += "(Hide) "
    if victim.is_affected(AffectFlag.CHARM):
        buf += "(Charmed) "
    if victim.is_affected(AffectFlag.PASS_DOOR):
        buf += "(Translucent) "
    if victim.is_affected(AffectFlag.FAERIE_FIRE):
        buf += "(Pink Aura) "
    if victim.is_evil() and ch.is_affected(AffectFlag.DETECT_EVIL):
        buf += "(Red Aura) "
    if victim.is_good() and ch.is_affected(AffectFlag.DETECT_GOOD):
        buf += "(Golden Aura) "
    if victim.is_affected(AffectFlag.SANCTUARY):
        buf += "(White Aura) "
    if not victim.is_npc() and victim.act & PlrFlag.KILLER:
        buf += "(KILLER) "
    if not victim.is_npc() and victim.act & PlrFlag.THIEF:
        buf += "(THIEF) "
    return buf + terminal.as_typed(hooks.marks(victim))


def stock_char_line(victim: Living, ch: Living) -> str:
    """Stock act_info.c show_char_to_char_0 265-401, after the marks."""
    buf = hooks.char_marks(victim, ch)
    if victim.is_npc() and victim.position == cast("Npc", victim).start_pos and victim.long_descr:  # Npc: victim.is_npc() first (see Living.is_npc)
        # Stock 265-270 sends the long description as it is: area text
        # ends in a newline (db.c fread_string keeps it), and stock adds
        # none. `string` can set it, so it goes in as typed.
        buf += terminal.as_typed(victim.long_descr)
        # PLR_OMNI is ACT_GAIN's bit: a player's only.
        if not ch.is_npc() and ch.act & PlrFlag.OMNI and buf.endswith("\n"):
            buf = buf[:-1] + "(%d)\n" % cast("Npc", victim).vnum  # Npc: victim.is_npc() above (see Living.is_npc)
        return buf

    # Stock 272-275 copies the name (a mob's short description, which
    # `string` can set) and the title as they are; both go in as typed.
    buf += terminal.as_typed(state_checks.PERS(victim, ch))
    if (
        not victim.is_npc()
        and not ch.comm & CommFlag.BRIEF
        and victim.position == merc.POS_STANDING
        and not ch.on
    ):
        buf += terminal.as_typed(cast("Pc", victim).title)  # Pc: not victim.is_npc() above (see Living.is_npc)

    buf += position_words(victim, ch)
    # Stock 399-401: add the line end, then raise only the first letter
    # (buf[0] = UPPER(buf[0])). str.capitalize() lower-cased the rest.
    buf = buf[:1].upper() + buf[1:]
    if victim.is_npc() and not ch.is_npc() and ch.act & PlrFlag.OMNI:
        buf += "(%s)" % cast("Npc", victim).vnum  # Npc: victim.is_npc() above (see Living.is_npc)
    return buf + "\n"


def show_char_to_char_0(victim: Living, ch: Living) -> None:
    """One who is in a room, in one line (hooks.char_line)."""
    ch.send(hooks.char_line(victim, ch))


def show_char_to_char_1(victim: Living, ch: Living) -> None:
    """Stock act_info.c show_char_to_char_1: ``ch`` looks at ``victim``. The victim is told if it can see
    ``ch``. Shows its description (or "nothing special"), its health, and, if hooks.gear_seen allows,
    what it wears and what ``ch`` can peek in its pack."""
    if victim.can_see(ch):
        if ch == victim:
            handler_game.act("$n looks at $mself.", ch, None, None, merc.TO_ROOM)
        else:
            handler_game.act("$n looks at you.", ch, None, victim, merc.TO_VICT)
            handler_game.act("$n looks at $N.", ch, None, victim, merc.TO_NOTVICT)
    description = hooks.description_seen(victim, ch)
    if description:
        # Stock 426-429 sends the description as it is; it ends in a
        # newline (do_description adds one, and db.c fread_string keeps
        # an area's). A player's own text (or `string`'s): as typed.
        ch.send(terminal.as_typed(description))
    else:
        handler_game.act(
            "You see nothing special about $M.", ch, None, victim, merc.TO_CHAR
        )
    show_condition(victim, ch)
    if hooks.gear_seen(victim, ch):
        show_worn(victim, ch)
        peek(victim, ch)


def show_condition(victim: Living, ch: Living, words: Callable[[Living, int], str] = hooks.condition_words) -> None:
    """The line of one's health (stock act_info.c show_char_to_char_1 431-460)."""
    # victim.hit can be negative (mortally wounded); c_div truncates
    # toward zero like stock's `/` instead of floor `//`.
    percent = game_utils.c_div(100 * victim.hit, victim.max_hit) if victim.max_hit > 0 else -1
    buf = terminal.as_typed(state_checks.PERS(victim, ch)) + words(victim, percent) + "\n"
    # Stock 459: buf[0] = UPPER(buf[0]); the rest keeps its case.
    ch.send(buf[:1].upper() + buf[1:])


def stock_condition_words(percent: int) -> str:
    """Stock act_info.c show_char_to_char_1 438-457."""
    for least, words in (
        (100, " is in excellent condition."),
        (90, " has a few scratches."),
        (75, " has some small wounds and bruises."),
        (50, " has quite a few wounds."),
        (30, " has some big nasty wounds and scratches."),
        (15, " looks pretty hurt."),
        (0, " is in awful condition."),
    ):
        if percent >= least:
            return words
    return " is bleeding to death."


def show_worn(victim: Living, ch: Living) -> None:
    """What one wears (stock act_info.c show_char_to_char_1 462-478)."""
    found = False
    # Stock 463 walks iWear 0..MAX_WEAR; eq_slot_strings is that order
    # (the equipped dict puts the shield after the weapon).
    for location in merc.eq_slot_strings:
        item = victim.get_eq(location)
        if item and ch.can_see_item(item):
            if not found:
                ch.send("\n")
                handler_game.act("$N is using:", ch, None, victim, merc.TO_CHAR)
                found = True
            ch.send(merc.eq_slot_strings[location])
            ch.send(hooks.item_line(item, ch, True) + "\n")


def peek(victim: Living, ch: Living) -> None:
    """A thief may see what one carries (stock act_info.c
    show_char_to_char_1 480-488)."""
    if (
        victim != ch
        and not ch.is_npc()
        and game_utils.number_percent() < ch.get_skill("peek")
    ):
        ch.send("\nYou peek at the inventory:\n")
        if ch.is_pc:
            cast("Pc", ch).check_improve("peek", True, 4)  # Pc: ch.is_pc above (see Living.is_npc)
        show_list_to_char(victim.inventory, ch, True, True)


def show_char_to_char(plist: Iterable[int], ch: Living) -> None:
    """Those in a room, each in one line (hooks.show_people)."""
    hooks.show_people(ch, plist)


def stock_show_people(ch: Living, plist: Iterable[int]) -> None:
    """Stock act_info.c show_char_to_char 494-518."""
    for rch in plist:
        character = instance.characters[rch]
        if character == ch:
            continue
        if ch.trust < character.invis_level:
            continue
        if ch.can_see(character):
            show_char_to_char_0(character, ch)
        elif ch.in_room.is_dark() and character.is_affected(AffectFlag.INFRARED):  # ty: ignore[missing-union-attribute] a viewer in no room raises AttributeError here, as before: stock show_char_to_char (act_info.c 510) passes the NULL in_room to room_is_dark
            ch.send("You see glowing red eyes watching YOU!\n")
