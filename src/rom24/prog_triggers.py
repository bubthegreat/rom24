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


def on_entry(room: int, override: bool = False) -> Callable[[_ProgF], _ProgF]:
    """Fire when a character enters the room."""
    return _on("entry", room, override)


def on_give(mob: int, override: bool = False) -> Callable[[_ProgF], _ProgF]:
    """Fire when a character gives the mob an object."""
    return _on("give", mob, override)


def on_death(mob: int | None = None, override: bool = False, obj: int | None = None) -> Callable[[_ProgF], _ProgF]:
    """Fire when the mob is killed, or when one who carries the object is about
    to die. An object's prog that returns True saves the victim."""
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


def on_fight(obj: int, override: bool = False) -> Callable[[_ProgF], _ProgF]:
    """Fire in each round of a fight of the one who carries the object."""
    return _on("object fight", obj, override)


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


def fire_death(mob: Npc, killer: Living, room: Room | None) -> None:
    _fire("death", mob.vnum, lambda: Ctx(mob=mob, actor=killer, room=room))


def fire_random(mob: Npc) -> None:
    # Owner ruling 2026-10-12 (wave-4 backlog item 4): a mob with no
    # registered @on_random handler draws no random number at all.
    _fire("random", mob.vnum, lambda: Ctx(mob=mob, room=mob.in_room))
