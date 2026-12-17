"""Server lifecycle notices: boot, shutdown, and recovery from an unclean exit.

A marker file in SYSTEM_DIR is written at boot and removed at clean shutdown.
If it is still there at the next boot, the previous run crashed or was killed
(OOM, SIGKILL), and we say so.
"""

from __future__ import annotations

import json
import logging
import os
import time
from typing import TYPE_CHECKING, cast

from rom24 import hooks, notify, settings

if TYPE_CHECKING:
    from collections.abc import Callable

logger = logging.getLogger(__name__)

MARKER_NAME = "running.marker"
SHUTDOWN_FLUSH_SECONDS = 2


def marker_path() -> str:
    """The path of the run marker file in the system folder."""
    return os.path.join(settings.SYSTEM_DIR, MARKER_NAME)


def on_boot(
    path: str, *, port: int, area_count: int, boot_seconds: float, now: Callable[[], float] = time.time
) -> None:
    """Called when boot finishes. Tells the recovered hook when the last run left its marker, writes a new marker
    (start time, pid, version) and tells the boot_finished hook."""
    previous = _read_marker(path)
    if previous is not None:
        started = previous.get("started") or "at an unknown time"
        hooks.recovered(str(started))
    marker = {
        "started": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime(now())),
        "pid": os.getpid(),
        "version": notify.package_version(),
    }
    try:
        with open(path, "w") as fp:
            json.dump(marker, fp)
    except OSError as exc:
        logger.warning("Could not write run marker %s: %s", path, exc)
    hooks.boot_finished(port, area_count, boot_seconds)


def on_boot_failure(exc: BaseException) -> None:
    """A boot that raises runs outside every guard, and the process then
    exits with the traceback. pyom.pyom() calls this once, from the one
    wrap around every step before the game loop's first pulse (the game
    port's bind, load_pack_code, comm.boot_game). Report the error
    (subsystem "boot") and flush it first, so the failure reaches
    Discord, not only stderr: a crash loop on k8s is otherwise silent.
    The caller re-raises. Reporting must never hide the boot's own
    error."""
    logger.critical("Boot failed: %s", exc)
    try:
        hooks.boot_failed(exc)
        if not notify.flush(SHUTDOWN_FLUSH_SECONDS):
            logger.warning("The boot failure report may not have been delivered.")
    except Exception:  # noqa: BLE001 - the boot's own error must still propagate
        logger.warning("Could not report the boot failure.", exc_info=True)


def on_shutdown(path: str, reason: str) -> None:
    """Called when the game stops. Deletes the run marker, tells the shutting_down hook and waits briefly for pending
    notices to go out."""
    try:
        os.remove(path)
    except FileNotFoundError:
        pass
    except OSError as exc:
        logger.warning("Could not remove run marker %s: %s", path, exc)
    hooks.shutting_down(reason)
    if not notify.flush(SHUTDOWN_FLUSH_SECONDS):
        logger.warning("Shutdown notices may not have been delivered.")


def _read_marker(path: str) -> dict[str, object] | None:
    """The previous run's marker data, {} if unreadable, or None if there is none."""
    if not os.path.exists(path):
        return None
    try:
        with open(path) as fp:
            data = json.load(fp)
    except (OSError, ValueError):
        return {}
    # A JSON object's keys are always strings.
    return cast("dict[str, object]", data) if isinstance(data, dict) else {}


# --- what Discord is told -----------------------------------------------------


@hooks.hook(hooks.recovered)
def _post_recovered(started: str) -> None:
    notify.report_lifecycle("crash_recovered", "previous run started %s" % started)


@hooks.hook(hooks.boot_finished)
def _post_boot(port: int, areas: int, seconds: float) -> None:
    notify.report_lifecycle("boot", "port %d, %d areas, boot %.1f s" % (port, areas, seconds))


@hooks.hook(hooks.boot_failed)
def _post_boot_failure(error: BaseException) -> None:
    notify.report_exception(error, subsystem="boot")


@hooks.hook(hooks.shutting_down)
def _post_shutdown(reason: str) -> None:
    notify.report_lifecycle("shutdown", reason)
