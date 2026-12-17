"""Discord webhook notifier for swallowed exceptions and server lifecycle events.

Off unless PYROM_DISCORD_WEBHOOK is set: every public call is then a no-op and
no thread starts. When on, reports are queued and posted by a daemon thread, so
the game loop never waits on the network. Repeats of the same failure inside
DEDUP_WINDOW are counted instead of posted.
"""

from __future__ import annotations

import importlib.metadata
import json
import logging
import os
import queue
import threading
import time
import traceback
import urllib.request
from typing import TYPE_CHECKING, NoReturn, cast

from rom24 import settings

if TYPE_CHECKING:
    from collections.abc import Callable
    from typing import TypedDict, Unpack

    from rom24.living import Living
    from rom24.nanny import CharDummy

    # One webhook post: the URL and the JSON payload (http_post).
    type Poster = Callable[[str, dict[str, object]], None]

    class ReportContext(TypedDict, total=False):
        """What a report names besides the exception (Notifier.report_exception)."""

        ch: Living | CharDummy | None
        cmd: str | None
        room: int | None
        subsystem: str | None
        entity: str | None

    class NotifierOptions(TypedDict, total=False):
        """Notifier's keyword arguments, which configure passes on."""

        env: str
        version: str | None
        poster: Poster
        clock: Callable[[], float]
        start_thread: bool


logger = logging.getLogger(__name__)

WEBHOOK_ENV = "PYROM_DISCORD_WEBHOOK"
ENV_NAME_ENV = "PYROM_ENV"
DISCORD_LIMIT = 2000
HEADROOM = 100  # room for the "reports dropped" line added at send time
DEDUP_WINDOW = 600.0
QUEUE_MAX = 100
POST_TIMEOUT = 5
USER_AGENT = "DiscordBot (https://github.com/bubthegreat/rom24, 1.0)"
FENCE_OPEN = "```py\n"
FENCE_CLOSE = "\n```"
SUPPRESS_EMBEDS = 4  # Discord message flag: no link previews

LIFECYCLE = {
    "boot": ("🟢", "ready"),
    "shutdown": ("⚪", "shutting down"),
    "crash_recovered": ("🟠", "recovered from an unclean exit"),
}


def _pack_dirs() -> tuple[str, ...]:
    """The folders of packs, PACKS_DIR then EXTRA_PACKS_DIRS, each ending in
    a separator."""
    return tuple(os.path.abspath(d) + os.sep for d in (settings.PACKS_DIR, *settings.EXTRA_PACKS_DIRS))


def _our_dirs() -> tuple[str, ...]:
    """The folders of our code: the engine's, the packs' and the areas'."""
    return (
        os.path.abspath(os.path.dirname(__file__)) + os.sep,
        *_pack_dirs(),
        os.path.abspath(settings.AREAS_DIR) + os.sep,
    )


def package_version() -> str:
    """The version of the installed rom24 package, or "unknown" if it is not installed."""
    try:
        return importlib.metadata.version("rom24")
    except importlib.metadata.PackageNotFoundError:
        return "unknown"


def http_post(url: str, payload: dict[str, object]) -> None:
    """POST one JSON payload to the webhook. Raises on any HTTP or network error."""
    data = json.dumps(payload).encode("utf-8")
    request = urllib.request.Request(
        url,
        data=data,
        headers={"Content-Type": "application/json", "User-Agent": USER_AGENT},
    )
    with urllib.request.urlopen(request, timeout=POST_TIMEOUT):
        pass


def _file_name(filename: str) -> str:
    """A file as a fingerprint names it: its path under a folder of packs
    (PACKS_DIR or one of EXTRA_PACKS_DIRS), or else its base name. Two
    packs can ship files with one name (each pack's commands/do_x.py), and
    a base name would give both one fingerprint, so only the first would
    be posted (wave-6 Task 3 minor)."""
    path = os.path.abspath(filename)
    for packs in _pack_dirs():
        if path.startswith(packs):
            return path[len(packs) :]
    return os.path.basename(filename)


def fingerprint(exc: BaseException) -> str:
    """Exception type + file:line of the deepest frame in our code (else the last frame).

    A SyntaxError that names its file and line uses those instead: compiling
    a file puts no frame in it, so every bad pack file would share the
    loader's line, and only the first would be posted (wave-6 backlog
    Robustness 2)."""
    if isinstance(exc, SyntaxError) and exc.filename and exc.lineno:
        return "%s@%s:%d" % (type(exc).__name__, _file_name(exc.filename), exc.lineno)
    frames = traceback.extract_tb(exc.__traceback__)
    ours = [f for f in frames if os.path.abspath(f.filename).startswith(_our_dirs())]
    picked = ours or frames
    if picked:
        frame = picked[-1]
        where = "%s:%d" % (_file_name(frame.filename), frame.lineno)
    else:
        where = "?"
    return "%s@%s" % (type(exc).__name__, where)


def _defence(text: str) -> str:
    return text.replace("```", "ˋˋˋ")


def _clip(text: object, limit: int) -> str:
    text = str(text)
    return text if len(text) <= limit else text[: limit - 1] + "…"


class Notifier:
    """Sends reports to a Discord webhook. Reports are queued and posted by a daemon thread, the same
    failure is not posted twice within DEDUP_WINDOW, and a full queue drops reports and counts them."""

    webhook: str
    env: str
    version: str
    dropped: int
    _poster: Poster
    _clock: Callable[[], float]
    _queue: queue.Queue[str]
    _seen: dict[str, list[float]]  # fingerprint -> [last_posted_at, suppressed_count]
    _lock: threading.Lock
    _thread: threading.Thread | None

    def __init__(
        self,
        webhook: str,
        *,
        env: str = "local",
        version: str | None = None,
        poster: Poster = http_post,
        clock: Callable[[], float] = time.monotonic,
        start_thread: bool = True,
    ) -> None:
        self.webhook = webhook
        self.env = env
        self.version = version or package_version()
        self.dropped = 0
        self._poster = poster
        self._clock = clock
        self._queue = queue.Queue(maxsize=QUEUE_MAX)
        self._seen = {}  # fingerprint -> [last_posted_at, suppressed_count]
        self._lock = threading.Lock()
        self._thread = None
        if start_thread:
            self._thread = threading.Thread(target=self._worker, name="notify", daemon=True)
            self._thread.start()

    # -- reporting (game thread) ------------------------------------------

    def report_exception(
        self,
        exc: BaseException,
        *,
        ch: Living | CharDummy | None = None,
        cmd: str | None = None,
        room: int | None = None,
        subsystem: str | None = None,
        entity: str | None = None,
    ) -> None:
        """Queue a report of ``exc``, with where it happened (the player, command, room, subsystem, entity).
        A failure already reported lately is only counted, and the count goes in the next report."""
        fp = fingerprint(exc)
        now = self._clock()
        seen = self._seen.get(fp)
        if seen and now - seen[0] < DEDUP_WINDOW:
            seen[1] += 1
            return
        # [1] is the suppressed count: it starts at 0 and only goes up by 1.
        repeats = cast("int", seen[1]) if seen else 0
        # Format first: if it raises (e.g. a broken __str__), the fingerprint
        # must not be marked as seen, or it would stay silent for DEDUP_WINDOW.
        content = self.format_exception(
            exc,
            repeats=repeats,
            ch=ch,
            cmd=cmd,
            room=room,
            subsystem=subsystem,
            entity=entity,
        )
        self._seen[fp] = [now, 0]
        self._enqueue(content)

    def report_lifecycle(self, event: str, detail: str = "") -> None:
        """Queue a one-line report of a server event (``event`` is a key of LIFECYCLE), with ``detail`` after it."""
        icon, words = LIFECYCLE[event]
        text = "%s pyrom %s (%s) %s" % (icon, self.version, self.env, words)
        if detail:
            text += " — " + detail
        self._enqueue(_clip(text, DISCORD_LIMIT - HEADROOM))

    def format_exception(
        self,
        exc: BaseException,
        *,
        repeats: int = 0,
        ch: Living | CharDummy | None = None,
        cmd: str | None = None,
        room: int | None = None,
        subsystem: str | None = None,
        entity: str | None = None,
    ) -> str:
        """The text of an exception report: a title, one line of what is known, and the traceback in a code fence.
        ``repeats`` is how many like it were held back. It is cut to fit the Discord size limit."""
        title = "🔴 **%s: %s**" % (type(exc).__name__, _clip(exc, 200))
        if repeats:
            title += " (×%d since last report)" % repeats
        fields = [
            ("env", self.env),
            ("version", self.version),
            ("player", getattr(ch, "name", None)),
            ("cmd", cmd),
            ("room", room),
            ("subsystem", subsystem),
            ("entity", entity),
        ]
        meta = " · ".join("%s=%s" % (key, _clip(value, 120)) for key, value in fields if value not in (None, ""))
        # Player text and exception messages may contain ``` - neutralize it so
        # the only code fence in the message is ours.
        title, meta = _defence(title), _defence(meta)
        tb = "".join(traceback.format_exception(type(exc), exc, exc.__traceback__))
        tb = _defence(tb.rstrip("\n"))
        budget = DISCORD_LIMIT - HEADROOM - len(title) - len(meta) - len(FENCE_OPEN) - len(FENCE_CLOSE) - 2
        if len(tb) > budget:
            tb = "…" + tb[-(budget - 1) :]
        return "%s\n%s\n%s%s%s" % (title, meta, FENCE_OPEN, tb, FENCE_CLOSE)

    def _enqueue(self, content: str) -> None:
        try:
            self._queue.put_nowait(content)
        except queue.Full:
            with self._lock:
                self.dropped += 1

    # -- delivery (worker thread, or caller via drain) ---------------------

    def _send_one(self, content: str) -> None:
        with self._lock:
            dropped, self.dropped = self.dropped, 0
        if dropped:
            content = "⚠ %d reports dropped (queue full)\n%s" % (dropped, content)
        payload: dict[str, object] = {
            "content": content,
            "allowed_mentions": {"parse": []},
            "flags": SUPPRESS_EMBEDS,
        }
        try:
            self._poster(self.webhook, payload)
        except Exception as exc:  # noqa: BLE001 - never let delivery hurt the game
            logger.warning("Discord notify failed: %s", exc)
            if dropped:
                with self._lock:
                    self.dropped += dropped  # report the count on the next successful post

    def _worker(self) -> NoReturn:
        while True:
            content = self._queue.get()
            try:
                self._send_one(content)
            finally:
                self._queue.task_done()

    def drain(self) -> None:
        """Post everything queued, on the calling thread."""
        while True:
            try:
                content = self._queue.get_nowait()
            except queue.Empty:
                return
            try:
                self._send_one(content)
            finally:
                self._queue.task_done()

    def flush(self, timeout: float) -> bool:
        """Wait until the queue is empty. Return False if `timeout` seconds pass first."""
        if self._thread is None:
            self.drain()
            return True
        deadline = time.monotonic() + timeout
        while self._queue.unfinished_tasks:
            if time.monotonic() >= deadline:
                return False
            time.sleep(0.05)
        return True


# -- module facade: no-op unless a webhook is configured -------------------

_notifier: Notifier | None = None
_configured = False


def configure(webhook: str | None = None, **kwargs: Unpack[NotifierOptions]) -> Notifier | None:
    """Build the module notifier. webhook=None reads PYROM_DISCORD_WEBHOOK; empty disables."""
    global _notifier, _configured
    if webhook is None:
        webhook = os.environ.get(WEBHOOK_ENV, "")
    kwargs.setdefault("env", os.environ.get(ENV_NAME_ENV, "local"))
    _notifier = Notifier(webhook, **kwargs) if webhook else None
    _configured = True
    return _notifier


def reset() -> None:
    """Forget the module notifier; the next call re-reads the environment."""
    global _notifier, _configured
    _notifier = None
    _configured = False


def _get() -> Notifier | None:
    if not _configured:
        configure()
    return _notifier


def report_exception(exc: BaseException, **context: Unpack[ReportContext]) -> None:
    """Report ``exc`` through the module notifier. Does nothing if no webhook is set."""
    notifier = _get()
    if notifier:
        notifier.report_exception(exc, **context)


def report_lifecycle(event: str, detail: str = "") -> None:
    """Report a server event through the module notifier. Does nothing if no webhook is set."""
    notifier = _get()
    if notifier:
        notifier.report_lifecycle(event, detail)


def flush(timeout: float) -> bool:
    """Wait up to ``timeout`` seconds for the queued reports to be posted. True if sent or no webhook is set."""
    notifier = _get()
    return notifier.flush(timeout) if notifier else True
