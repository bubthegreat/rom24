"""The Timekeeper's rooms (KBK rprog.c 108-251): a door that opens at noon, a
hidden switch, an archway that leads by the hour, and the diver's draught."""

from __future__ import annotations

from typing import TYPE_CHECKING, cast

from rom24 import api, handler_game, merc

if TYPE_CHECKING:
    from rom24.handler_item import Items
    from rom24.handler_room import Room
    from rom24.living import Living
    from rom24.prog_context import Ctx
    from rom24.world_classes import Exit

CLOSED, LOCKED = api.ExitFlag.CLOSED, api.ExitFlag.LOCKED
DIVERS_DRAUGHT = 31109


def _back(pexit: Exit, door: int) -> Exit | None:
    """The exit back from where ``pexit`` leads, by ``door``."""
    if pexit.to_room is None:
        return None
    return api.instance.rooms[pexit.to_room].exit[door]


@api.on_entry(room=31050)
def rprog_entry_noon_door(ctx: Ctx) -> None:
    """KBK rprog.c 108-151: the north door yields only at noon."""
    ch, room = cast("Living", ctx.actor), cast("Room", ctx.room)
    if ch.is_npc():
        return
    pexit = room.exit[merc.DIR_NORTH]
    if pexit is None:
        return
    back = _back(pexit, merc.DIR_SOUTH)
    if handler_game.time_info.hour == 12:
        if pexit.exit_info & CLOSED:
            pexit.exit_info &= ~(CLOSED | LOCKED)
            if back is not None:
                back.exit_info &= ~(CLOSED | LOCKED)
            text = "With a deep, grinding resonance the great metal door draws back, and the noon light pours through."
            handler_game.act(text, ch, None, None, merc.TO_ROOM)
            ch.send(text + "\n")
    else:
        if not pexit.exit_info & CLOSED:
            pexit.exit_info |= CLOSED
            if back is not None:
                back.exit_info |= CLOSED
        ch.send(
            "The great metal door stands sealed and cold; its markings promise it opens only when the sun stands"
            " at its highest.\n"
        )


@api.on_entry(room=31039)
def rprog_entry_secret_switch(ctx: Ctx) -> None:
    """KBK rprog.c 153-189: the switch unseals the way from the cavern (31046,
    down) into the metal tunnel (31047, up)."""
    state = api.pack_module("kbk/lib/state.py")
    ch = cast("Living", ctx.actor)
    if ch.is_npc():
        return
    if 31046 not in api.instance.instances_by_room:
        return
    pexit = state.room(31046).exit[merc.DIR_DOWN]
    if pexit is None:
        return
    if pexit.exit_info & (CLOSED | LOCKED):
        pexit.exit_info &= ~(CLOSED | LOCKED)
        if 31047 in api.instance.instances_by_room:
            up = state.room(31047).exit[merc.DIR_UP]
            if up is not None:
                up.exit_info &= ~(CLOSED | LOCKED)
        ch.send(
            "As your hand finds the triangular stone it sinks into the wall with a heavy click, and far off in the"
            " mountain stone grinds on stone -- a sealed way, opening at last.\n"
        )
        handler_game.act(
            "The triangular stone sinks into the wall with a click, and a distant grinding shudders up through the rock.",
            ch,
            None,
            None,
            merc.TO_ROOM,
        )


# The last hour of each band, the room the archway opens on, and what is seen.
ERAS = (
    (2, 31069, "a cold vault of wheeling stars"),
    (6, 31070, "a hall of endlessly falling sand"),
    (9, 31071, "a workshop of swinging pendulums"),
    (13, 31072, "a wing of hungry, roaring fire"),
    (16, 31073, "a hall where loose lightning crawls"),
    (20, 31074, "a place that loops upon itself"),
    (23, 31075, "a wing fraying out of the world"),
)


@api.on_entry(room=31068)
def rprog_entry_threshold_route(ctx: Ctx) -> None:
    """KBK rprog.c 191-251: the archway north opens on the era of the hour."""
    state = api.pack_module("kbk/lib/state.py")
    ch, room = cast("Living", ctx.actor), cast("Room", ctx.room)
    if ch.is_npc():
        return
    pexit = room.exit[merc.DIR_NORTH]
    if pexit is None:
        return
    hour = handler_game.time_info.hour
    dest, era = next(((dest, era) for last, dest, era in ERAS if hour <= last), ERAS[-1][1:])
    if dest not in api.instance.instances_by_room:
        return
    pexit.to_room_vnum, pexit.to_room = dest, state.room(dest).instance_id
    ch.send("The sundial's shadow settles, and the archway north opens onto %s.\n" % era)


@api.on_quaff(DIVERS_DRAUGHT)
def quaff_divers_draught(ctx: Ctx) -> bool:
    """KBK act_obj.c do_quaff 2239-2258: some hours of breath under water, by
    the flag that the drowning asks for. AffectFlag.SWIM is KBK's
    AFF_WATERBREATHING (flags/flags.py)."""
    state = api.pack_module("kbk/lib/state.py")
    ch, obj = cast("Living", ctx.actor), cast("Items", ctx.obj)
    ch.affect_add(
        api.pack_module("kbk/lib/sys_handler.py").init_affect(
            "water breathing",
            cast("int", obj.value[0]),
            3,
            bitvector=api.AffectFlag.SWIM,
            aftype=state.AFT_SKILL,
            msg="lets you breathe water, for a while",
        )
    )
    if ch.is_affected("drowning"):
        ch.affect_strip("drowning")
    ch.send("Your chest tightens, then eases. The next breath tastes of pondwater.\n")
    obj.extract()
    return True
