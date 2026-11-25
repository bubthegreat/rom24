"""Area program (prog) trigger registry.

Progs are ordinary Python functions bundled with an area (``areas/<x>/progs.py``)
that react to game events. They register via decorators keyed to a mob or room
vnum and receive a curated :class:`~rom24.prog_context.Ctx` handle — the only
world surface a prog is given (the guardrail). A prog that raises is caught and
logged; it never crashes the tick.

v1 triggers: speech (a mob hears a keyword), greet (a char enters a mob's room),
entry (a char enters a room). More can be added by registering a dict + a
``fire_*`` helper and wiring one emit point.
"""
from __future__ import annotations

import logging
from typing import TYPE_CHECKING

from rom24.prog_context import Ctx

if TYPE_CHECKING:
    from collections.abc import Callable
    from typing import TypeVar

    from rom24.handler_item import Items
    from rom24.handler_npc import Npc
    from rom24.handler_room import Room
    from rom24.living import Living

    # A prog takes its Ctx; _run ignores what it returns.
    type ProgFunc = Callable[[Ctx], object]
    # The on_* decorators give back the function they were handed.
    _ProgF = TypeVar("_ProgF", bound=ProgFunc)

logger = logging.getLogger(__name__)

_speech: dict[int, list[tuple[str | None, ProgFunc]]] = {}  # mob_vnum -> [(keyword_or_None, func)]
_greet: dict[int, list[ProgFunc]] = {}   # mob_vnum -> [func]
_entry: dict[int, list[ProgFunc]] = {}   # room_vnum -> [func]
_give: dict[int, list[ProgFunc]] = {}    # mob_vnum -> [func]
_death: dict[int, list[ProgFunc]] = {}   # mob_vnum -> [func]
_random: dict[int, list[ProgFunc]] = {}  # mob_vnum -> [func]


def on_speech(mob: int, keyword: str | None = None) -> Callable[[_ProgF], _ProgF]:
    """Fire when someone speaks in the mob's room (optionally matching a keyword)."""

    def deco(func: _ProgF) -> _ProgF:
        _speech.setdefault(mob, []).append((keyword.lower() if keyword else None, func))
        return func

    return deco


def on_greet(mob: int) -> Callable[[_ProgF], _ProgF]:
    """Fire when a character enters the mob's room."""

    def deco(func: _ProgF) -> _ProgF:
        _greet.setdefault(mob, []).append(func)
        return func

    return deco


def on_entry(room: int) -> Callable[[_ProgF], _ProgF]:
    """Fire when a character enters the room."""

    def deco(func: _ProgF) -> _ProgF:
        _entry.setdefault(room, []).append(func)
        return func

    return deco


def on_give(mob: int) -> Callable[[_ProgF], _ProgF]:
    """Fire when a character gives the mob an object."""

    def deco(func: _ProgF) -> _ProgF:
        _give.setdefault(mob, []).append(func)
        return func

    return deco


def on_death(mob: int) -> Callable[[_ProgF], _ProgF]:
    """Fire when the mob is killed."""

    def deco(func: _ProgF) -> _ProgF:
        _death.setdefault(mob, []).append(func)
        return func

    return deco


def on_random(mob: int) -> Callable[[_ProgF], _ProgF]:
    """Fire periodically (each npc update tick) for the mob."""

    def deco(func: _ProgF) -> _ProgF:
        _random.setdefault(mob, []).append(func)
        return func

    return deco


def clear() -> None:
    """Drop all registered progs (called before (re)loading areas)."""
    _speech.clear()
    _greet.clear()
    _entry.clear()
    _give.clear()
    _death.clear()
    _random.clear()


def _run(func: ProgFunc, ctx: Ctx) -> None:
    try:
        func(ctx)
    except Exception:  # a bad prog must never crash the game loop
        logger.exception("Prog error in %s", getattr(func, "__name__", "?"))


def fire_speech(mob: Npc, actor: Living, argument: str | None, room: Room) -> None:
    low = (argument or "").lower()
    for keyword, func in _speech.get(mob.vnum, []):
        if keyword is None or keyword in low:
            _run(func, Ctx(mob=mob, actor=actor, arg=argument, room=room))


def fire_greet(mob: Npc, actor: Living, room: Room) -> None:
    for func in _greet.get(mob.vnum, []):
        _run(func, Ctx(mob=mob, actor=actor, arg="", room=room))


def fire_entry(room: Room, actor: Living) -> None:
    for func in _entry.get(room.vnum, []):
        _run(func, Ctx(mob=None, actor=actor, arg="", room=room))


def fire_give(mob: Npc, actor: Living, obj: Items, room: Room | None) -> None:
    for func in _give.get(mob.vnum, []):
        _run(func, Ctx(mob=mob, actor=actor, obj=obj, room=room))


def fire_death(mob: Npc, killer: Living, room: Room | None) -> None:
    for func in _death.get(mob.vnum, []):
        _run(func, Ctx(mob=mob, actor=killer, room=room))


def fire_random(mob: Npc) -> None:
    # Owner ruling 2026-10-12 (wave-4 backlog item 4): a mob with no
    # registered @on_random handler draws no random number at all. This
    # must return before any draw, not just before running a handler, so a
    # future RNG backend (Task 7) cannot see an extra call for mobs no prog
    # ever reacts to.
    handlers = _random.get(mob.vnum)
    if not handlers:
        return
    for func in handlers:
        _run(func, Ctx(mob=mob, room=mob.in_room))
