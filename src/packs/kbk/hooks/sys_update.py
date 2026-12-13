"""KBK's update.c on the engine's decisions: its tick of 30 seconds, its
characters', objects' and mobs' updates, its aggression, its weather, and
what a level brings. The code is lib/sys_update.py."""

from __future__ import annotations

import types
from typing import TYPE_CHECKING, Literal

from rom24 import api, merc

if TYPE_CHECKING:
    from rom24.handler_pc import Pc

# KBK merc.h 213 and 215: a tick is 30 seconds, and the mobs track each 20.
PULSE_TICK = 30 * merc.PULSE_PER_SECOND
PULSE_TRACK = 20 * merc.PULSE_PER_SECOND


def _lib() -> types.ModuleType:
    return api.pack_module("kbk/lib/sys_update.py")


@api.hook(api.hooks.pulse_length)
def pulse_length(kind: Literal["area", "mobile", "violence", "tick"]) -> int | None:
    """KBK merc.h 210-214: the tick is half of stock's; the rest are stock's."""
    return PULSE_TICK if kind == "tick" else None


@api.hook(api.hooks.level_gained)
def level_gained(ch: Pc, hide: bool) -> bool:
    """KBK update.c advance_level 66-77: a title, and nothing more."""
    _lib().advance_level(ch, hide)
    return True


@api.hook(api.hooks.update_characters)
def update_characters() -> bool:
    """KBK update.c char_update 795-1398."""
    _lib().char_update()
    return True


@api.hook(api.hooks.update_objects)
def update_objects() -> bool:
    """KBK update.c obj_update 1400-1657."""
    _lib().obj_update()
    return True


@api.hook(api.hooks.update_mobiles)
def update_mobiles() -> bool:
    """KBK update.c mobile_update 556-637."""
    _lib().mobile_update()
    return True


@api.hook(api.hooks.update_aggression)
def update_aggression() -> bool:
    """KBK update.c aggr_update 1758-1903."""
    _lib().aggr_update()
    return True


@api.hook(api.hooks.update_weather)
def update_weather() -> bool:
    """KBK update.c weather_update 639-793."""
    _lib().weather_update()
    return True


# How many mobile pulses have come since the mobs last tracked.
_mobile_pulses = [0]


@api.hook(api.hooks.pulse)
def track(kind: Literal["area", "mobile", "violence", "tick"]) -> None:
    """KBK update.c update_handler 2146-2150: track_update each PULSE_TRACK
    (20 seconds): each fifth mobile pulse, the first one included, as KBK's
    counters start at 0. KBK runs it before the mobs act; here, after."""
    if kind != "mobile":
        return
    if _mobile_pulses[0] % (PULSE_TRACK // merc.PULSE_MOBILE) == 0:
        _lib().track_update()
    _mobile_pulses[0] += 1
