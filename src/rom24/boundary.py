"""Error boundaries: contain one failure to the player, subsystem, or entity that caused it.

Use ``guard`` around one unit of work. If the block raises, the exception is
logged, reported through ``notify``, counted by the circuit breaker (unless
``trips=False``), and swallowed, so the caller moves on to the next unit:

    for npc in npcs:
        with boundary.guard("npc_update", entity=npc, trips=False):
            ...  # `continue` still works in here

The game loop halts only when ``breaker`` trips: more than HALT_ERRORS errors
inside HALT_WINDOW seconds, which means a hot loop.

Which guards trip the breaker:

- ``trips=True`` (the default): the subsystem guards in ``update.pulse_once``,
  the ``input_pass``, ``update_pass`` and ``output_pass`` guards around the
  three phases of ``comm.game_pulse``, and the ``game_loop`` guard. A failure
  there skips work for every player, so a burst of them means a hot loop.
- ``trips=False``: guards that contain a failure to one player or one entity -
  the per-player command and output (prompt, and each descriptor's turn in
  the output pass) guards in ``comm``, and the
  per-entity guards (npc_update, char_update, autosave, autoquit, aggr_update,
  violence_update). These must not count, or one player spamming a broken
  command, or one broken spec_fun shared by many mobs, would halt the live
  server for everyone.
"""
from __future__ import annotations

import collections
import logging
import time
from typing import TYPE_CHECKING, cast

from rom24 import notify

if TYPE_CHECKING:
    from collections.abc import Callable
    from types import TracebackType

    from rom24.handler_item import Items
    from rom24.living import Living
    from rom24.nanny import CharDummy

logger = logging.getLogger(__name__)

HALT_ERRORS = 50
HALT_WINDOW = 10.0


class CircuitBreaker:
    """Trips when more than `limit` errors land inside `window` seconds."""

    limit: int
    window: float
    tripped: bool
    _clock: Callable[[], float]
    _times: collections.deque[float]

    def __init__(
        self, limit: int = HALT_ERRORS, window: float = HALT_WINDOW, clock: Callable[[], float] = time.monotonic
    ) -> None:
        self.limit = limit
        self.window = window
        self.tripped = False
        self._clock = clock
        self._times = collections.deque()

    def record(self) -> bool:
        """Count one error now. Gives back True once the circuit has tripped (it stays tripped)."""
        now = self._clock()
        self._times.append(now)
        while self._times and now - self._times[0] > self.window:
            self._times.popleft()
        if len(self._times) > self.limit:
            self.tripped = True
        return self.tripped


breaker = CircuitBreaker()


def describe(entity: Living | Items | None) -> str | None:
    """Short, crash-proof label for a mob, player, or item: 'name (vnum N)'."""
    if entity is None:
        return None
    try:
        name = (
            getattr(entity, "short_descr", None)
            or getattr(entity, "name", None)
            or type(entity).__name__
        )
        vnum = getattr(entity, "vnum", None)
        return "%s (vnum %s)" % (name, vnum) if vnum else str(name)
    except Exception:  # noqa: BLE001 - a half-extracted entity must not break reporting
        return "<%s>" % type(entity).__name__


class guard:
    """Context manager that reports and swallows any Exception raised in its block."""

    subsystem: str
    trips: bool
    # The player the failure is reported for (notify reads its name).
    ch: Living | CharDummy | None
    cmd: str | None
    # The room's vnum.
    room: int | None
    # The mob, player or object the failure is reported for (describe).
    entity: Living | Items | None
    failed: bool

    def __init__(
        self,
        subsystem: str,
        *,
        ch: Living | CharDummy | None = None,
        cmd: str | None = None,
        room: int | None = None,
        entity: Living | Items | None = None,
        trips: bool = True,
    ) -> None:
        self.subsystem = subsystem
        self.trips = trips  # False: the failure is contained; do not count it toward a halt
        self.ch = ch
        self.cmd = cmd
        self.room = room
        self.entity = entity
        self.failed = False

    def __enter__(self) -> guard:
        return self

    def __exit__(
        self, exc_type: type[BaseException] | None, exc: BaseException | None, tb: TracebackType | None
    ) -> bool:
        if exc is None or not isinstance(exc, Exception):
            return False
        self.failed = True
        logger.error(
            "Exception in %s caught - continuing.",
            self.subsystem,
            # exc is set, so exc_type is its class (the with-statement passes both or neither).
            exc_info=(cast("type[BaseException]", exc_type), exc, tb),
        )
        try:
            notify.report_exception(
                exc,
                ch=self.ch,
                cmd=self.cmd,
                room=self.room,
                subsystem=self.subsystem,
                entity=describe(self.entity),
            )
        except Exception:  # noqa: BLE001 - reporting must never take the game down
            logger.warning("Could not report exception from %s.", self.subsystem, exc_info=True)
        if self.trips:
            breaker.record()
        return True
