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
import collections
import logging
import time

from rom24 import notify

logger = logging.getLogger(__name__)

HALT_ERRORS = 50
HALT_WINDOW = 10.0


class CircuitBreaker:
    """Trips when more than `limit` errors land inside `window` seconds."""

    def __init__(self, limit=HALT_ERRORS, window=HALT_WINDOW, clock=time.monotonic):
        self.limit = limit
        self.window = window
        self.tripped = False
        self._clock = clock
        self._times = collections.deque()

    def record(self):
        now = self._clock()
        self._times.append(now)
        while self._times and now - self._times[0] > self.window:
            self._times.popleft()
        if len(self._times) > self.limit:
            self.tripped = True
        return self.tripped


breaker = CircuitBreaker()


def describe(entity):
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

    def __init__(self, subsystem, *, ch=None, cmd=None, room=None, entity=None, trips=True):
        self.subsystem = subsystem
        self.trips = trips  # False: the failure is contained; do not count it toward a halt
        self.ch = ch
        self.cmd = cmd
        self.room = room
        self.entity = entity
        self.failed = False

    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc, tb):
        if exc is None or not isinstance(exc, Exception):
            return False
        self.failed = True
        logger.error(
            "Exception in %s caught - continuing.", self.subsystem, exc_info=(exc_type, exc, tb)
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
