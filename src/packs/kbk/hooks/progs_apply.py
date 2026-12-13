"""The locations of KBK's affects that stock has not (KBK merc.h 1711-1715:
regeneration, damage, attacks, enhanced damage, size). An affect keeps its
location; KBK's code that reads it (its damage, its regeneration) is not here
yet, so for now it changes nothing."""

from __future__ import annotations

from typing import TYPE_CHECKING, Literal

from rom24 import api

if TYPE_CHECKING:
    from rom24.living import Living

KBK_LOCATIONS = range(27, 32)


@api.hook(api.hooks.location_kept)
def kept(ch: Living, location: int, modifier: int) -> Literal[True] | None:
    return True if location in KBK_LOCATIONS else None
