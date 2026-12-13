"""KBK's commands of the affects of rooms: raffects and rastrip (act_wiz.c,
an immortal's) and dragsnare (ranger.c). What a drag snare does to one who
walks in is hooks/room_affects.py arrived."""

from __future__ import annotations

from typing import TYPE_CHECKING, cast

from rom24 import api, game_utils, handler_game, instance, merc

if TYPE_CHECKING:
    import types

    from rom24.handler_room import Room
    from rom24.living import Living

# KBK const.c's word of an aftype in raffects (act_wiz.c 6488-6497).
AFTYPE_WORDS = {0: "Spell", 1: "Skill", 2: "Power", 4: "Commune"}
AFT_MALADY = 3


def _raffects() -> types.ModuleType:
    return api.pack_module("kbk/lib/room_affects_helpers.py")


def raffects(ch: Living) -> None:
    """KBK act_wiz.c do_raffects 6472-6520: the room's affects. KBK's line of
    a malady's affect is what its buffer held before (the last line, or
    nothing): so here too."""
    raffects = _raffects()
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
    """KBK act_wiz.c do_raffects 6472."""
    raffects(ctx.ch)


@api.command("rastrip", pos=merc.POS_DEAD, level=merc.L6)
def do_rastrip(ctx: api.CommandCtx) -> None:
    """KBK act_wiz.c do_rastrip 6448-6470: every affect off a room (here,
    or the one ``find_location`` names)."""
    ch, argument = ctx.ch, ctx.rest
    location = ch.in_room if not argument else game_utils.find_location(ch, argument)
    if location is None:
        ch.send("No such room exists.\n")
        return
    for paf in location.affected[:]:
        if paf in location.affected:
            location.affect_remove(paf)
    handler_game.act("All affects stripped from '$t'.", ch, location.name, None, merc.TO_CHAR)


@api.command("dragsnare", pos=merc.POS_STANDING)
def do_dragsnare(ctx: api.CommandCtx) -> None:
    """KBK ranger.c do_dragsnare 140-191 ("under construction" in KBK): a
    snare in the room, and one steps back by an exit to wait. KBK asks for
    no skill. Only n, s, e and w pass its test of the direction."""
    ch, argument = ctx.ch, ctx.rest
    raffects = _raffects()
    state = api.pack_module("kbk/lib/state.py")
    prefix = api.pack_module("kbk/lib/extra_helpers.py").prefix
    room = cast("Room", ch.in_room)  # Room: as above
    if not api.pack_module("kbk/lib/fight.py").in_wilderness(ch):
        ch.send("You must be in the wilds to set a dragging snare.\n")
        return
    if ch.is_affected("drag snare"):
        ch.send("You already have a snare waiting for someone!\n")
        return
    if raffects.is_affected_room(room, "drag snare"):
        ch.send("This room can't be prepared for a dragsnare right now.\n")
        return
    if not argument or not any(prefix(letter, argument) for letter in "nsew"):
        ch.send("Invalid direction.\n")
        return
    door = 0
    for letter, way in (("n", merc.DIR_NORTH), ("s", merc.DIR_SOUTH), ("e", merc.DIR_EAST), ("w", merc.DIR_WEST)):
        if prefix(letter, argument):
            door = way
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
        ch, None, None, merc.TO_CHAR,
    )
    room.get(ch)
    instance.rooms[pexit.to_room].put(ch)
    ch.do_look("auto")
