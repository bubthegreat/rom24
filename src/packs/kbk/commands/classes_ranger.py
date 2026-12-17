"""KBK's ranger skills (ranger.c): serpent strike, clear brush and
dragsnare. check_fam (ranger.c 198-285) is in lib/skills_fight_helpers.py.

Clear brush makes a new room in play (a room template of its own, made
live by object_creator.create_room) and marks both rooms with a room
affect. Dragsnare marks a room with a room affect
(lib/room_affects_helpers.py) that a walk springs.
"""

from __future__ import annotations

from typing import TYPE_CHECKING, cast

from rom24 import (
    api,
    const,
    game_utils,
    handler_game,
    handler_room,
    instance,
    merc,
    object_creator,
    state_checks,
    world_classes,
)
from rom24.flags import AffectFlag

if TYPE_CHECKING:
    from rom24.handler_room import Room


# --- serpent strike -------------------------------------------------------------------------


def do_serpent_strike(ctx: api.CommandCtx) -> None:
    """KBK ranger.c do_serpent_strike 289-387: a blow at 150% that no
    defense stops, and anaconda venom. Venom already in the foe grows
    stronger. KBK's first venom has no location and no poison bit, so it
    takes nothing; that is kept. A miss is a blow of 0%."""
    fight = api.pack_module("kbk/lib/fight.py")
    state = api.pack_module("kbk/lib/state.py")
    ch = ctx.ch
    chance = state.skill(ch, "serpent strike")
    if chance == 0 or ch.level < state.skill_level(ch, "serpent strike"):
        ch.send("You don't know how to move with the speed of a serpent.\n")
        return
    victim = ch.fighting
    if victim is None:
        ch.send("You aren't fighting anyone.\n")
        return
    chance -= victim.stat(merc.STAT_DEX)
    chance += game_utils.c_div(ch.stat(merc.STAT_STR), 3)
    chance += game_utils.c_div(ch.stat(merc.STAT_DEX), 2)
    poison = state_checks.affect_find(victim.affected, "poison")
    level, duration, str_loss = ch.level, 3, -1
    beats = const.skill_table["serpent strike"].beats
    if game_utils.number_percent() < chance:
        state.improve(ch, "serpent strike", True, 1)
        state_checks.WAIT_STATE(ch, beats)
        handler_game.act("$n strikes forward suddenly, piercing through your defenses!", ch, None, victim, merc.TO_VICT)
        handler_game.act(
            "$n strikes forward suddenly, piercing through $N's defenses!", ch, None, victim, merc.TO_NOTVICT
        )
        handler_game.act("With the speed of an Anaconda, you penetrate $N's defenses!", ch, None, victim, merc.TO_CHAR)
        fight.one_hit_new(
            ch,
            victim,
            merc.TYPE_UNDEFINED,
            fight.HIT_NOSPECIALS,
            fight.HIT_UNBLOCKABLE,
            fight.HIT_NOADD,
            150,
            "serpent strike",
        )
        venom = handler_game.AFFECT_DATA(where=merc.TO_AFFECTS, type="poison")
        if poison is not None:
            if state.affect(poison).name != "anaconda venom":
                return
            level = min(poison.level + 2, 100)
            duration = min(poison.duration + 3 if poison.duration < 10 else poison.duration, 100)
            str_loss = min(poison.modifier - 1, 100)
            handler_game.act(
                "You feel your body tingle as poison seeps into your veins.", ch, None, victim, merc.TO_VICT
            )
            handler_game.act("$N looks very sick.", ch, None, victim, merc.TO_NOTVICT)
            handler_game.act("You release poison into $N's veins!", ch, None, victim, merc.TO_CHAR)
            victim.affect_remove(poison)
            venom.location = merc.APPLY_STR
            venom.bitvector = AffectFlag.POISON
        else:
            handler_game.act(
                "You feel your body tingle as poison seeps into your veins.", ch, None, victim, merc.TO_VICT
            )
            handler_game.act("$N looks very sick.", ch, None, victim, merc.TO_ROOM)
            handler_game.act("You release poison into $N's veins!", ch, None, victim, merc.TO_CHAR)
        venom.level, venom.duration, venom.modifier = level, duration, str_loss
        kbk = state.affect(venom)
        kbk.aftype = state.AFT_SKILL
        kbk.name = "anaconda venom"
        kbk.owner_name = state.original_name(ch)
        victim.affect_add(venom)
        return
    state.improve(ch, "serpent strike", False, 1)
    state_checks.WAIT_STATE(ch, beats)
    handler_game.act("$n strikes forward suddenly, but cannot penetrate your defenses!", ch, None, victim, merc.TO_VICT)
    handler_game.act(
        "$n strikes forward suddenly, but cannot penetrate through $N's defenses!", ch, None, victim, merc.TO_NOTVICT
    )
    handler_game.act("Your serpent strike is blocked by $N's defenses!", ch, None, victim, merc.TO_CHAR)
    fight.one_hit_new(
        ch,
        victim,
        merc.TYPE_UNDEFINED,
        fight.HIT_NOSPECIALS,
        fight.HIT_UNBLOCKABLE,
        fight.HIT_NOADD,
        0,
        "serpent strike",
    )


api.register("serpentstrike", do_serpent_strike, pos=merc.POS_FIGHTING, show=1)


# --- clear brush ----------------------------------------------------------------------------


ROOM_VNUM_CLEARING = 1299  # KBK ranger.c 41: droom, whose name and description a clearing takes


def _clearing(room: Room, door: int) -> Room:
    """KBK ranger.c 74-111: a new forest room (new_room_index), of ``room``'s
    area, at ``room``'s vnum + 10000, with room 1299's name and description
    and no flags. A hidden way leads each way between the two rooms. KBK
    puts it in no list of rooms, and saves it nowhere: it lasts until the
    game stops."""
    droom = instance.room_templates[ROOM_VNUM_CLEARING]
    template = handler_room.Room(
        vnum=room.vnum + 10000,
        area=room.area,
        name=droom.name,
        description=droom.description,
        sector_type=merc.SECT_FOREST,
    )
    made = object_creator.create_room(template)
    area = room.in_area
    made.environment = area.instance_id if area is not None else None  # its area (Room.in_area)
    hidden = api.pack_module("kbk/lib/state.py").flag(api.ExitFlag, "nonobvious")
    made.exit[merc.rev_dir[door]] = world_classes.Exit(
        to_room=room.instance_id, to_room_vnum=room.vnum, exit_info=hidden
    )
    room.exit[door] = world_classes.Exit(to_room=made.instance_id, to_room_vnum=made.vnum, exit_info=hidden)
    return made


def do_clearbrush(ctx: api.CommandCtx) -> None:
    """KBK ranger.c do_clearbrush 38-143: in the wild, a way cut through the
    brush to a new clearing (``_clearing``), where the ranger steps. Both
    rooms are marked for good ("clear brush", no brush is cleared there
    again), and the ranger rests a twelfth of its level in hours. KBK's
    test for up and down comes after the one that takes only n, e, s and
    w, so it is never reached."""
    world = api.pack_module("kbk/lib/sys_world.py")
    extra = api.pack_module("kbk/lib/extra_helpers.py")
    raffects = api.pack_module("kbk/lib/room_affects_helpers.py")
    ch = ctx.ch
    argument = ctx.rest
    if ch.is_affected("clear brush"):
        ch.send("You don't have the energy to clear more brush right now.\n")
        return
    if raffects.room_affected(ch.in_room, "clear brush"):
        ch.send("The brush here is too thin to clear.\n")
        return
    if not world.in_wilderness(ch):
        ch.send("You must be in the wilderness to clear brush.\n")
        return
    if not argument or not any(extra.prefix(word, argument) for word in "nesw"):
        ch.send("Invalid direction.\n")
        return
    door = merc.DIR_NORTH
    for word, number in (("e", merc.DIR_EAST), ("n", merc.DIR_NORTH), ("s", merc.DIR_SOUTH), ("w", merc.DIR_WEST)):
        if extra.prefix(word, argument):
            door = number
    room = cast("Room", ch.in_room)  # Room: one who acts is somewhere
    if room.exit[door]:
        ch.send("That way is already clear!\n")
        return
    made = _clearing(room, door)
    way = merc.dir_name[door]
    if door == merc.DIR_SOUTH:  # KBK tells the room first only here
        handler_game.act("$n rustles the trees to the %s, then disappears." % way, ch, None, None, merc.TO_ROOM)
        ch.send("You clear the brush away to the %s and step into the clearing.\n" % way)
    else:
        ch.send("You clear the brush away to the %s and step into the clearing.\n" % way)
        handler_game.act("$n rustles the trees to the %s, then disappears." % way, ch, None, None, merc.TO_ROOM)
    room.get(ch)
    made.put(ch)
    ch.do_look("auto")
    state = api.pack_module("kbk/lib/state.py")
    af = handler_game.AFFECT_DATA(where=merc.TO_AFFECTS, type="clear brush", duration=game_utils.c_div(ch.level, 12))
    state.affect(af).aftype = state.AFT_SKILL
    ch.affect_add(af)
    raf = raffects.new_affect("clear brush", 0, -1)
    raffects.affect_to_room(room, raf)
    raffects.affect_to_room(made, raf)


api.register("clearbrush", do_clearbrush, pos=merc.POS_STANDING, show=1)


# --- dragsnare ------------------------------------------------------------------------------


def do_dragsnare(ctx: api.CommandCtx) -> None:
    """KBK ranger.c do_dragsnare 145-196 ("under construction" in KBK): a
    snare laid in the wild in this room, and one steps back by an exit to
    wait. Who walks in next is pulled to its maker (hooks/room_affects.py
    arrived). KBK asks for no skill; only n, s, e and w pass its test of the
    direction."""
    world = api.pack_module("kbk/lib/sys_world.py")
    extra = api.pack_module("kbk/lib/extra_helpers.py")
    state = api.pack_module("kbk/lib/state.py")
    raffects = api.pack_module("kbk/lib/room_affects_helpers.py")
    ch = ctx.ch
    argument = ctx.rest
    room = cast("Room", ch.in_room)  # Room: one who acts is somewhere
    if not world.in_wilderness(ch):
        ch.send("You must be in the wilds to set a dragging snare.\n")
        return
    if ch.is_affected("drag snare"):
        ch.send("You already have a snare waiting for someone!\n")
        return
    if raffects.room_affected(room, "drag snare"):
        ch.send("This room can't be prepared for a dragsnare right now.\n")
        return
    if not argument or not any(extra.prefix(word, argument) for word in "nsew"):
        ch.send("Invalid direction.\n")
        return
    door = merc.DIR_NORTH
    for word, number in (("n", merc.DIR_NORTH), ("s", merc.DIR_SOUTH), ("e", merc.DIR_EAST), ("w", merc.DIR_WEST)):
        if extra.prefix(word, argument):
            door = number
    pexit = room.exit[door]
    if pexit is None or not pexit.to_room:
        ch.send("Alas, you cannot go that way.\n")
        return
    name = state.original_name(ch)
    af = handler_game.AFFECT_DATA(where=merc.TO_AFFECTS, type="drag snare", duration=6)
    state.affect(af).aftype = state.AFT_SKILL
    state.affect(af).owner_name = name
    ch.affect_add(af)
    raffects.affect_to_room(room, raffects.new_affect("drag snare", 0, 6, aftype=state.AFT_SKILL, owner=name))
    handler_game.act(
        "You carefully lay down a snare to catch the foot of the next passerby and step back to catch them.",
        ch,
        None,
        None,
        merc.TO_CHAR,
    )
    room.get(ch)
    instance.rooms[pexit.to_room].put(ch)
    ch.do_look("auto")


api.register("dragsnare", do_dragsnare, pos=merc.POS_STANDING, show=1)
