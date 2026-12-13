"""Area program (prog) trigger registry.

Progs are ordinary Python functions bundled with an area (``areas/<x>/progs.py``)
that react to game events. They register via decorators keyed to the vnum of a
mob, a room or an object and receive a curated :class:`~rom24.prog_context.Ctx` handle — the only
world surface a prog is given (the guardrail). A prog that raises is caught and
logged; it never crashes the tick.

More triggers can be added with an ``on_*`` function and one emit point. Each
is added when a pack needs it.
"""
from __future__ import annotations

import logging
from typing import TYPE_CHECKING

from rom24 import registry
from rom24.prog_context import Ctx

if TYPE_CHECKING:
    from collections.abc import Callable
    from typing import TypeVar

    from rom24.handler_item import Items
    from rom24.handler_npc import Npc
    from rom24.handler_room import Room
    from rom24.living import Living

    # A prog takes its Ctx. True stops what was about to happen, where that
    # can be (on_sacrifice, on_death of an object).
    type ProgFunc = Callable[[Ctx], object]
    # The on_* decorators give back the function they were handed.
    _ProgF = TypeVar("_ProgF", bound=ProgFunc)

logger = logging.getLogger(__name__)

# (trigger, the vnum of the mob, room or object) to each handler, with the word
# a speech prog waits for (None: any). An object's trigger starts with "object".
PROGS: registry.Kind[tuple[str, int], list[tuple[str | None, ProgFunc]]] = registry.Kind("prog", {}, many=True)


def _on(trigger: str, vnum: int, override: bool, keyword: str | None = None) -> Callable[[_ProgF], _ProgF]:
    def deco(func: _ProgF) -> _ProgF:
        PROGS.add((trigger, vnum), [(keyword, func)], override)
        return func

    return deco


def _vnum_of(trigger: str, mob: int | None, obj: int | None) -> tuple[str, int]:
    """The key of a trigger that mobs and objects both have."""
    if mob is not None and obj is None:
        return trigger, mob
    if obj is not None and mob is None:
        return "object " + trigger, obj
    raise TypeError("a %s prog needs the vnum of a mob or of an object" % trigger)


def on_speech(
    mob: int | None = None, keyword: str | None = None, override: bool = False, obj: int | None = None
) -> Callable[[_ProgF], _ProgF]:
    """Fire when someone speaks in the mob's room, or says something with the
    object on them or at their feet (optionally matching a keyword)."""
    return _on(*_vnum_of("speech", mob, obj), override, keyword.lower() if keyword else None)


def on_greet(mob: int, override: bool = False) -> Callable[[_ProgF], _ProgF]:
    """Fire when a character enters the mob's room."""
    return _on("greet", mob, override)


def on_entry(room: int | None = None, override: bool = False, obj: int | None = None) -> Callable[[_ProgF], _ProgF]:
    """Fire when a character walks into the room, or when one who carries the
    object walks into a room where a player is."""
    if obj is not None and room is None:
        return _on("object entry", obj, override)
    if room is not None and obj is None:
        return _on("entry", room, override)
    raise TypeError("an entry prog needs the vnum of a room or of an object")


def on_give(mob: int, override: bool = False) -> Callable[[_ProgF], _ProgF]:
    """Fire when a character gives the mob an object."""
    return _on("give", mob, override)


def on_death(mob: int | None = None, override: bool = False, obj: int | None = None) -> Callable[[_ProgF], _ProgF]:
    """Fire when the mob, or one who carries the object, is about to die. A
    prog that returns True saves the victim (it may also have taken the mob
    out of the game)."""
    return _on(*_vnum_of("death", mob, obj), override)


def on_wear(obj: int, override: bool = False) -> Callable[[_ProgF], _ProgF]:
    """Fire when a character puts the object on."""
    return _on("object wear", obj, override)


def on_remove(obj: int, override: bool = False) -> Callable[[_ProgF], _ProgF]:
    """Fire when the object is no longer worn."""
    return _on("object remove", obj, override)


def on_get(obj: int, override: bool = False) -> Callable[[_ProgF], _ProgF]:
    """Fire when a character has picked the object up."""
    return _on("object get", obj, override)


def on_fight(mob: int | None = None, override: bool = False, obj: int | None = None) -> Callable[[_ProgF], _ProgF]:
    """Fire in each round of a fight of the one who carries the object, or of
    the mob when it is not waiting (ctx.victim is its foe)."""
    return _on(*_vnum_of("fight", mob, obj), override)


def on_invoke(obj: int, override: bool = False) -> Callable[[_ProgF], _ProgF]:
    """Fire when a character invokes the object. The engine has no command
    that does: a pack's command calls fire_object("invoke", ...)."""
    return _on("object invoke", obj, override)


def on_pulse(obj: int, override: bool = False) -> Callable[[_ProgF], _ProgF]:
    """Fire each second for the object while a player is in its area.
    ctx.actor is who carries it (None: nobody); ctx.arg is "tick" in the
    second of a tick, else ""."""
    return _on("object pulse", obj, override)


def on_sacrifice(obj: int, override: bool = False) -> Callable[[_ProgF], _ProgF]:
    """Fire when a character sacrifices the object. True: it stays."""
    return _on("object sacrifice", obj, override)


def on_random(mob: int, override: bool = False) -> Callable[[_ProgF], _ProgF]:
    """Fire periodically (each npc update tick) for the mob."""
    return _on("random", mob, override)


def _fire(trigger: str, vnum: int, ctx: Callable[[], Ctx], said: str = "") -> bool:
    """Run the handlers. True when one of them said so."""
    stopped = False
    for keyword, func in PROGS.table.get((trigger, vnum), ()):
        if keyword is None or keyword in said:
            try:
                stopped = func(ctx()) is True or stopped
            except Exception:  # a bad prog must never crash the game loop
                logger.exception("Prog error in %s", getattr(func, "__name__", "?"))
    return stopped


def fire_object(trigger: str, obj: Items, actor: Living, arg: str | None = None) -> bool:
    """Run an object's progs of one trigger ("wear", "sacrifice", ...)."""
    return _fire(
        "object " + trigger, obj.vnum, lambda: Ctx(actor=actor, arg=arg, room=actor.in_room, obj=obj), (arg or "").lower()
    )


def fire_speech(mob: Npc, actor: Living, argument: str | None, room: Room) -> None:
    _fire(
        "speech", mob.vnum, lambda: Ctx(mob=mob, actor=actor, arg=argument, room=room), (argument or "").lower()
    )


def fire_greet(mob: Npc, actor: Living, room: Room) -> None:
    _fire("greet", mob.vnum, lambda: Ctx(mob=mob, actor=actor, arg="", room=room))


def fire_entry(room: Room, actor: Living) -> None:
    _fire("entry", room.vnum, lambda: Ctx(mob=None, actor=actor, arg="", room=room))


def fire_give(mob: Npc, actor: Living, obj: Items, room: Room | None) -> None:
    _fire("give", mob.vnum, lambda: Ctx(mob=mob, actor=actor, obj=obj, room=room))


def fire_death(mob: Npc, killer: Living, room: Room | None) -> bool:
    """True: a prog saved the mob."""
    return _fire("death", mob.vnum, lambda: Ctx(mob=mob, actor=killer, room=room))


def fire_fight(mob: Npc, victim: Living) -> None:
    _fire("fight", mob.vnum, lambda: Ctx(mob=mob, actor=victim, victim=victim, room=mob.in_room))


def fire_object_entry(ch: Living, room: Room) -> None:
    """``ch`` walked into ``room``: the entry progs of what it carries, when a
    player is there (``ch`` counts)."""
    from rom24 import instance

    if not any(key == "object entry" for key, _vnum in PROGS.table):
        return
    if not any(not person.is_npc() for person in map(instance.characters.get, room.people) if person):
        return
    for number in ch.inventory[:]:
        item = instance.items.get(number)
        if item is not None:
            _fire("object entry", item.vnum, lambda item=item: Ctx(actor=ch, room=room, obj=item))


def fire_pulses(tick: bool) -> None:
    """Once a second: the pulse progs of each object in an area where a player
    is (it lies there, or is carried there, maybe in a container)."""
    from rom24 import instance

    vnums = {vnum for key, vnum in PROGS.table if key == "object pulse"}
    if not vnums:
        return
    for item in [item for item in instance.items.values() if item.vnum in vnums]:
        if item.instance_id not in instance.items:
            continue  # an earlier prog took it out of the game
        outer = item
        while outer.in_item is not None:
            outer = outer.in_item
        carrier = item.in_living
        room = outer.in_room or (outer.in_living.in_room if outer.in_living else None)
        if room is not None and room.in_area is not None and room.in_area.player_chars:
            _fire(
                "object pulse",
                item.vnum,
                lambda item=item, carrier=carrier, room=room: Ctx(actor=carrier, arg="tick" if tick else "", room=room, obj=item),
            )


def fire_random(mob: Npc) -> None:
    # Owner ruling 2026-10-12 (wave-4 backlog item 4): a mob with no
    # registered @on_random handler draws no random number at all.
    _fire("random", mob.vnum, lambda: Ctx(mob=mob, room=mob.in_room))
