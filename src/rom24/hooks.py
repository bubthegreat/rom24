"""What a pack may listen to, and which rules it may change.

This module is the whole list. The engine calls each function below where the
thing happens. A pack's handler is a function with the same parameters:

    @api.hook(api.hooks.character_died)
    def count_the_death(victim, killer):
        ...

An event tells every listener and gives nothing back. A decision has one
answer: the pack's, or, when no pack answers or its handler returns None, the
stock rule, which is the body of the function below. Only one file may take a
decision, unless it says `override=True`.

What belongs to one race, class, item or area is no hook: it is a method of
that race, or a function registered for that thing.

A handler that raises is reported, and the game goes on as if it had not been
there.
"""

from __future__ import annotations

import functools
import inspect
from typing import TYPE_CHECKING, Any, Literal, cast

import pluggy

from rom24 import boundary, registry

if TYPE_CHECKING:
    from collections.abc import Callable

    from rom24.handler_pc import Pc
    from rom24.living import Living

_manager = pluggy.PluginManager("rom24")
_spec = pluggy.HookspecMarker("rom24")
_impl = pluggy.HookimplMarker("rom24")
# Each hook's name to its parameters and, for a decision, the type of its answer.
_points: dict[str, tuple[tuple[str, ...], type | None]] = {}


def _holder(name: str, func: object) -> type:
    """pluggy finds a spec or a handler by its name on an object."""
    return type("Holder", (), {name: func})


def _point[**P, R](answer: type[R] | None) -> Callable[[Callable[P, R]], Callable[P, R]]:
    def deco(spec: Callable[P, R]) -> Callable[P, R]:
        name = cast("Any", spec).__name__  # a def
        names = tuple(inspect.signature(spec).parameters)
        _points[name] = names, answer
        _manager.add_hookspecs(_holder(name, _spec(spec, firstresult=answer is not None)))
        if answer:
            _manager.register(_holder(name, _impl(spec, trylast=True)), name="stock " + name)
        call = getattr(_manager.hook, name)

        @functools.wraps(spec)
        def ask(*args: P.args, **kwargs: P.kwargs) -> R:
            result = call(**dict(zip(names, args)), **kwargs)
            return cast("R", result if answer else None)

        return ask

    return deco


# --- events ---------------------------------------------------------------------


@_point(None)
def boot_finished(port: int, areas: int, seconds: float) -> None:
    """The world is up, and players can connect."""


@_point(None)
def boot_failed(error: BaseException) -> None:
    """The boot raised. The process ends after this."""


@_point(None)
def recovered(started: str) -> None:
    """At a boot: the run that started then did not end cleanly."""


@_point(None)
def shutting_down(reason: str) -> None:
    """The game loop has ended. A shutdown or a reboot has saved and
    disconnected the players by then; that is no logged_out."""


@_point(None)
def load_failed(source: str, error: str) -> None:
    """A pack's code file or an area did not load. The rest did."""


@_point(None)
def reload_finished(target: str) -> None:
    """A pack or an area has its new version."""


@_point(None)
def reload_failed(target: str, error: str) -> None:
    """A pack or an area keeps its old version."""


@_point(None)
def logged_in(ch: Pc) -> None:
    """A player has entered the game and stands in a room."""


@_point(None)
def logged_out(ch: Pc) -> None:
    """A player quits, by hand or sent off for idling. The last save comes
    right after. A lost link is no quit: the character stays in the game."""


@_point(None)
def character_died(victim: Living, killer: Living) -> None:
    """A kill, or an immortal's slay. After the killer's experience and the
    victim's loss, before the corpse: the victim is still in its room with all
    that it wears."""


@_point(None)
def pulse(kind: Literal["area", "mobile", "violence", "tick"]) -> None:
    """After the engine's own work of that pulse (merc.PULSE_*)."""


# --- decisions --------------------------------------------------------------------


@_point(int)
def exp_for_kill(ch: Pc, victim: Living, group_levels: int, members: int) -> int:
    """The experience one player gets for a kill, alone or in a group.
    ``group_levels`` is the sum of the group's levels in the room (a mob counts
    half) and ``members`` how many they are."""
    from rom24 import fight

    return fight.xp_compute(ch, victim, group_levels)


@_point(int)
def exp_change_at_death(victim: Pc) -> int:
    """What a dying player's experience changes by. Stock fight.c damage
    874-884: two thirds of the way back to the level's start, and 50 up."""
    from rom24 import game_utils

    start = victim.exp_per_level(victim.points) * victim.level
    return game_utils.c_div(2 * (start - victim.exp), 3) + 50 if victim.exp > start else 0


# --- handlers ----------------------------------------------------------------------


def _changed(key: tuple[str, ...], handler: Callable[..., object] | None) -> None:
    plugin = ":".join(key)
    if _manager.has_plugin(plugin):
        _manager.unregister(name=plugin)
    if handler:
        _manager.register(_holder(key[0], handler), name=plugin)


# A decision's key is its name, so that two files cannot both take it. An
# event's has its file and function too.
HOOKS: registry.Kind[tuple[str, ...], Callable[..., object]] = registry.Kind("hook", {}, _changed)


def hook[**P, R](
    point: Callable[P, R], *, override: bool = False
) -> Callable[[Callable[P, R | None]], Callable[P, R | None]]:
    """Register a handler for one of the functions above."""
    name = getattr(point, "__name__", "")
    if globals().get(name) is not point or name not in _points:
        raise TypeError("%r is no hook of rom24.hooks" % (point,))
    names, answer = _points[name]

    def deco(func: Callable[P, R | None]) -> Callable[P, R | None]:
        source = registry.loading()
        for parameter in inspect.signature(func).parameters.values():
            # One with a default would never get its value from pluggy.
            if parameter.name not in names or parameter.default is not parameter.empty:
                raise TypeError("%r is no parameter of the hook %s(%s)" % (str(parameter), name, ", ".join(names)))

        @functools.wraps(func)
        def guarded(*args: P.args, **kwargs: P.kwargs) -> R | None:
            with boundary.guard("hook %s (%s)" % (name, source), trips=False):
                result = func(*args, **kwargs)
                if answer and result is not None and type(result) is not answer:
                    raise TypeError("the answer must be of type %s, not %r" % (answer.__name__, result))
                return result
            return None

        key = (name, source, cast("Any", func).__name__) if answer is None else (name,)
        HOOKS.add(key, _impl(guarded), override)
        return func

    return deco
